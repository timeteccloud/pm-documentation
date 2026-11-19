#!/usr/bin/env bash
# One-time setup: sudo bash install.sh <deployment-user> [legacy-project-dir] [legacy-memory-db]
set -euo pipefail
umask 077

root=/opt/otus-assistant
deploy_user=${1:-${SUDO_USER:-}}
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
legacy_project=${2:-$script_dir/ts/docs-chatbot}
legacy_memory=${3:-}

fail() { printf 'OTUS install: %s\n' "$*" >&2; exit 1; }
[[ $EUID -eq 0 ]] || fail 'Run with sudo or as root.'
[[ $deploy_user =~ ^[a-z_][a-z0-9_-]*$ && $deploy_user != root ]] || fail 'Pass the non-root SSH deployment user, for example: bash install.sh myadmin'
id "$deploy_user" >/dev/null 2>&1 || fail "User does not exist: $deploy_user"
for command in node npm git curl python3 tar flock systemctl visudo runuser; do
  command -v "$command" >/dev/null || fail "Missing $command. Install Node >=22.13 and the Ubuntu packages git curl python3 util-linux sudo."
done
node_bin=$(readlink -f "$(command -v node)")
[[ $node_bin =~ ^/[a-zA-Z0-9_./+-]+$ ]] || fail 'Node executable path contains unsupported characters.'
"$node_bin" -e 'const [major,minor]=process.versions.node.split(".").map(Number);if(major<22||(major===22&&minor<13))process.exit(1)' || fail 'Node >=22.13 is required.'

# Do not copy SQLite/WAL files while the old manually launched server is writing.
if ! systemctl is-active --quiet otus-assistant.service; then
  "$node_bin" --input-type=module - <<'JS' || fail 'Port 4111 is occupied. Stop the old manually launched assistant, then rerun install.sh. No process was killed.'
import net from 'node:net';
const server=net.createServer();
server.once('error',()=>process.exit(1));
server.listen(4111,'127.0.0.1',()=>server.close());
JS
fi

group=$(id -gn "$deploy_user")
for directory in "$root" "$root/shared" "$root/incoming" "$root/releases"; do
  [[ ! -L $directory ]] || fail "Installation directories must not be symlinks: $directory"
done
install -d -o "$deploy_user" -g "$group" -m 0750 "$root"
# Child paths are deployment-user writable; never follow them with privileged writes.
runuser -u "$deploy_user" -- install -d -m 0750 "$root/shared" "$root/incoming" "$root/releases"

# Parse dotenv as data, never as shell commands; run migration without root privileges.
runuser -u "$deploy_user" -- "$node_bin" --input-type=module - "$legacy_project" "$root" "$legacy_memory" <<'JS'
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parseEnv} from 'node:util';
const [legacy,root]=process.argv.slice(2).map(value=>path.resolve(value));
const explicitMemory=process.argv[4];
const shared=path.join(root,'shared'), envFile=path.join(shared,'.env');
for (const filename of ['.env','node-path']) {
  const target=path.join(shared,filename);
  if (fs.lstatSync(target,{throwIfNoEntry:false})?.isSymbolicLink()) throw new Error('Shared configuration must not be a symlink: '+filename);
}
fs.writeFileSync(path.join(shared,'node-path'),process.execPath+'\n',{mode:0o600});
if (!fs.existsSync(envFile)) {
  const oldEnv=path.join(legacy,'.env');
  fs.writeFileSync(envFile,fs.existsSync(oldEnv)?fs.readFileSync(oldEnv):'OPENAI_API_KEY=\nOTUS_CORS_ORIGIN=https://docs-sentritec.sentritec.io\n',{mode:0o600});
}
const env=parseEnv(fs.readFileSync(envFile,'utf8'));
function localFile(url,fallback) {
  if (!url) return fallback;
  if (!url.startsWith('file:')) return null;
  if (url==='file::memory:') return fallback;
  return url.startsWith('file://')?fileURLToPath(url):path.resolve(legacy,url.slice(5));
}
function preserve(source,destination,suffixes) {
  if (!source || !fs.existsSync(source) || fs.existsSync(destination)) return;
  const staging=fs.mkdtempSync(path.join(shared,'.migration-'));
  const copied=[];
  try {
    for (const suffix of suffixes) {
      if (fs.existsSync(source+suffix)) {
        const temporary=path.join(staging,path.basename(destination)+suffix);
        fs.copyFileSync(source+suffix,temporary,fs.constants.COPYFILE_EXCL);
        fs.chmodSync(temporary,0o600);
        copied.push(suffix);
      }
    }
    // Publish the base database last, after its recovery files have copied successfully.
    for (const suffix of copied.filter(suffix=>suffix!=='')) fs.renameSync(path.join(staging,path.basename(destination)+suffix),destination+suffix);
    fs.renameSync(path.join(staging,path.basename(destination)),destination);
  } finally {
    for (const suffix of suffixes) fs.rmSync(path.join(staging,path.basename(destination)+suffix),{force:true});
    fs.rmdirSync(staging);
  }
}
const oldDev=path.join(legacy,'src/mastra/public/mastra.db');
const oldRoot=path.join(legacy,'mastra.db');
if (!env.TURSO_DATABASE_URL && !explicitMemory && fs.existsSync(oldDev) && fs.existsSync(oldRoot)) {
  throw new Error('Two legacy memory databases exist. Rerun install.sh with the actual memory database path as its third argument; inspect the old process working directory/open files before stopping it.');
}
if (explicitMemory && env.TURSO_DATABASE_URL && !env.TURSO_DATABASE_URL.startsWith('file:')) {
  throw new Error('A remote TURSO_DATABASE_URL is configured; do not pass a local memory database override.');
}
const memory=explicitMemory?path.resolve(legacy,explicitMemory):localFile(env.TURSO_DATABASE_URL,fs.existsSync(oldRoot)?oldRoot:oldDev);
if (explicitMemory && !fs.existsSync(memory)) throw new Error('The specified legacy memory database does not exist.');
const vector=localFile(env.OTUS_VECTOR_DATABASE_URL||env.TURSO_DATABASE_URL,path.join(legacy,'mastra.db'));
preserve(memory,path.join(shared,'mastra.db'),['','-wal','-shm']);
preserve(vector,path.join(shared,'docs.db'),['','-wal','-shm']);
preserve(path.join(legacy,'mastra.duckdb'),path.join(shared,'mastra.duckdb'),['','.wal']);
function set(key,value) {
  if (env[key]!==value) {
    fs.appendFileSync(envFile,`\n${key}=${JSON.stringify(value)}\n`);
    env[key]=value;
  }
}
if (memory!==null) set('TURSO_DATABASE_URL','file:'+path.join(shared,'mastra.db'));
if (vector!==null) set('OTUS_VECTOR_DATABASE_URL','file:'+path.join(shared,'docs.db'));
set('OTUS_REPO_DIR',path.join(root,'current'));
set('OTUS_DOCS_DIR',path.join(root,'current/docs'));
set('MASTRA_HOST','127.0.0.1');
set('PORT','4111');
fs.chmodSync(envFile,0o600);
JS

cat > /etc/systemd/system/otus-assistant.service <<UNIT
[Unit]
Description=Sentritec OTUS documentation assistant
Wants=network-online.target
After=network-online.target
StartLimitIntervalSec=60
StartLimitBurst=5

[Service]
Type=exec
User=$deploy_user
Group=$group
WorkingDirectory=$root/shared
ExecStart="$node_bin" "--env-file=$root/shared/.env" "$root/current/docs/assistant/ts/docs-chatbot/.mastra/output/index.mjs"
Environment=NODE_ENV=production
Restart=on-failure
RestartSec=3
TimeoutStopSec=30
UMask=0077
NoNewPrivileges=true
PrivateTmp=true
StandardOutput=journal
StandardError=journal
SyslogIdentifier=otus-assistant

[Install]
WantedBy=multi-user.target
UNIT

# CI can control this service, without receiving general passwordless sudo.
systemctl_bin=$(command -v systemctl)
sudoers_file=$(mktemp)
trap 'rm -f -- "$sudoers_file"' EXIT
printf '%s ALL=(root) NOPASSWD: %s restart otus-assistant.service, %s stop otus-assistant.service\n' "$deploy_user" "$systemctl_bin" "$systemctl_bin" > "$sudoers_file"
visudo -cf "$sudoers_file" >/dev/null
install -m 0440 -o root -g root "$sudoers_file" /etc/sudoers.d/otus-assistant
systemctl daemon-reload
systemctl enable otus-assistant.service
printf 'Installed otus-assistant.service for %s.\nEdit %s/shared/.env, then run the Deploy Docs workflow.\nLogs: journalctl -u otus-assistant.service -f\n' "$deploy_user" "$root"
