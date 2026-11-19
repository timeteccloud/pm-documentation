#!/usr/bin/env bash
# Run as the SSH deployment user: bash deploy.sh <CI-release.tar.gz>
set -euo pipefail
umask 027

root=${OTUS_ROOT:-/opt/otus-assistant}
archive=${1:-}
service=otus-assistant.service
fail() { printf 'OTUS deploy: %s\n' "$*" >&2; exit 1; }
[[ -d $root/shared && -d $root/releases ]] || fail 'Run install.sh on the server first.'
root=$(cd -- "$root" && pwd -P)
[[ $root != / && -f $archive ]] || fail 'Pass a release archive and use a dedicated installation directory.'
[[ $(id -u) == $(stat -c '%u' "$root") ]] || fail 'Run deployment as the non-root SSH user configured by install.sh.'
archive=$(readlink -f -- "$archive")
[[ -f $root/shared/.env && -f $root/shared/node-path ]] || fail 'Server environment or Node configuration is missing; rerun install.sh.'
for command in git python3 flock curl sudo systemctl; do
  command -v "$command" >/dev/null || fail "Missing required command: $command"
done
systemctl_bin=$(command -v systemctl)
for operation in restart stop; do
  sudo -n -l -- "$systemctl_bin" "$operation" "$service" >/dev/null 2>&1 \
    || fail "SSH user $(id -un) needs passwordless sudo for: $systemctl_bin $operation $service. Configure /etc/sudoers.d/otus-assistant for this user before retrying."
done
node_bin=$(cat "$root/shared/node-path")
[[ -x $node_bin ]] || fail 'The installed Node executable is unavailable; rerun install.sh.'
export PATH="$(dirname -- "$node_bin"):$PATH"
command -v npm >/dev/null || fail 'npm is unavailable alongside the installed Node executable.'
"$node_bin" --env-file="$root/shared/.env" --input-type=module - <<'JS'
if (!process.env.OPENAI_API_KEY?.trim()) throw new Error('Set OPENAI_API_KEY in the shared server .env before deploying.');
if (process.env.PORT!=='4111') throw new Error('This service and readiness check require PORT=4111.');
JS

exec 9>"$root/deploy.lock"
flock -n 9 || fail 'Another assistant deployment is running.'
previous=''
if [[ -L $root/current ]]; then
  previous=$(readlink -f -- "$root/current")
  [[ $previous == "$root/releases/"* && -d $previous ]] || fail 'Current release points outside the releases directory.'
elif [[ -e $root/current ]]; then
  fail 'The current path must be a release symlink, not a real directory.'
fi
# shortcut: Releases are retained for rollback; add bounded cleanup when disk usage warrants it.
release=$(mktemp -d "$root/releases/release-$(date -u +%Y%m%d%H%M%S)-XXXXXX")
promoted=false
next_link="$root/.current-$$"
rollback() {
  status=$?
  trap - EXIT
  [[ ! -L $next_link ]] || rm -- "$next_link"
  if [[ $status -ne 0 && $promoted == true ]]; then
    printf 'OTUS deploy failed; restoring the previous service release.\n' >&2
    if [[ -n $previous ]]; then
      ln -s -- "$previous" "$next_link"
      mv -Tf -- "$next_link" "$root/current"
      sudo -n "$systemctl_bin" restart "$service" || printf 'Rollback restart failed; inspect journalctl -u %s.\n' "$service" >&2
    else
      sudo -n "$systemctl_bin" stop "$service" || true
      [[ ! -L $root/current ]] || rm -- "$root/current"
    fi
  fi
  exit "$status"
}
trap rollback EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM

# A release is data until validated; reject links/devices and escaping tar paths.
python3 - "$archive" "$release" <<'PY'
import pathlib
import sys
import tarfile
with tarfile.open(sys.argv[1], 'r:gz') as archive:
    members = archive.getmembers()
    for member in members:
        name = pathlib.PurePosixPath(member.name)
        if name.is_absolute() or '..' in name.parts or not (member.isfile() or member.isdir()):
            raise SystemExit('Unsafe release archive entry: ' + member.name)
    archive.extractall(sys.argv[2], members=members)
PY

project="$release/docs/assistant/ts/docs-chatbot"
[[ -f $project/package-lock.json && -f $project/src/mastra/index.ts && -f $project/.mastra/output/index.mjs ]] || fail 'Release is missing the repository source, dependency lockfile, or built assistant.'
[[ ! -e $release/.git ]] || fail 'Release archives must not include Git credentials or metadata.'
git -C "$release" init --quiet
git -C "$release" add -A
(
  cd -- "$project"
  npm ci --include=dev --no-audit --no-fund
  if [[ -f .mastra/output/package-lock.json ]]; then
    npm ci --prefix .mastra/output --omit=dev --no-audit --no-fund
  fi
)

ln -s -- "$release" "$next_link"
promoted=true
mv -Tf -- "$next_link" "$root/current"
sudo -n "$systemctl_bin" restart "$service"

attempts=${OTUS_HEALTH_ATTEMPTS:-30}
[[ $attempts =~ ^[1-9][0-9]*$ ]] || fail 'OTUS_HEALTH_ATTEMPTS must be a positive integer.'
for ((attempt=1; attempt<=attempts; attempt++)); do
  if curl --fail --silent --max-time 2 http://127.0.0.1:4111/health >/dev/null \
      && curl --fail --silent --max-time 2 http://127.0.0.1:4111/api/agents/otus >/dev/null; then
    printf 'OTUS deployed successfully: %s\n' "$release"
    exit 0
  fi
  sleep 1
done
fail "Readiness check failed. Inspect journalctl -u $service."
