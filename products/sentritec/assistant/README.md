# Otus — Docs AI Assistant

**Otus** is the in-document assistant. The name is the genus of scops owls
(Greek *otos*, "eared owl") — the ear tufts on the mark are the namesake.
Answers come from the real Otus agent in `ts/docs-chatbot`, a Mastra server
that searches the current repository and indexed docs, streams its answer,
and cites the files and sections it used.

## Files

| File | What it is |
| --- | --- |
| `assistant_widget.py` | The whole widget — markup, CSS and JS — as one `ASSISTANT` string. The single source of truth. |
| `inject_assistant.py` | Adds the widget to the docs pages that have no generator (the hub shell and the standalone pages). |
| `ts/docs-chatbot/` | The agent: a Mastra server on `gpt-6-luna` using OpenAI Responses, with SRS HTML search/read tools, live repository discovery, search, reading, and optional semantic docs search. |
| `a2ui-catalog.json` | The trusted A2UI 1.0 SourceList component contract used for source cards. |

## Where it appears

- **The four SRS documents** — their generators in `docs/srs/` import
  `ASSISTANT` and splice it into `SHELL_TAIL` just before `</body>`.
- **The hub shell and standalone pages** — `inject_assistant.py` writes it in.

Mailers are **deliberately excluded**. They are email deliverables and email
clients strip `<script>`, so injecting the widget would only corrupt them. They
are still reachable through the hub shell's own bubble when previewed there.

A document opened *inside* the hub's iframe hides its own bubble, so the hub's
shell bubble is the only one on screen rather than two stacked.

## Changing it

Edit `assistant_widget.py`, then refresh all existing widgets without changing
document content:

```sh
python docs/assistant/inject_assistant.py
```

SRS generators also import the widget, so rebuilding documents picks up the same
change. When changing the SRS content itself, rebuild the relevant document:

```sh
# 1. the generated SRS documents (--inline keeps screenshots embedded)
cd docs/srs
python gen_dashboard_srs.py --inline
python gen_users_srs.py org-admin-users-srs.html --inline
python gen_admins_roles_srs.py org-admin-admins-roles-srs.html --inline
python gen_access_structure.py

# 2. the hub shell and standalone pages
python ../assistant/inject_assistant.py
```

`inject_assistant.py` is idempotent — it replaces an existing widget rather
than stacking a second copy.

Note that `gen_users_srs.py` and `gen_admins_roles_srs.py` default to writing
`srs.html`; pass the real filename as shown above.

## Behaviour

- **Bubble** fixed bottom-right, clear of the zoom control. A greeting bubble
  shows above it on every page load until it is dismissed or the panel opens.
- **Copy and rate** appear on hover under each answer; a rating opens a short
  feedback box.
- **History** opens saved conversations from this browser across the docs site.
  New chat and the 12-hour stale threshold preserve the earlier transcript in
  History. Reopening a chat restores its original agent thread, text, tool
  activity, and A2UI cards. Existing per-page transcripts are migrated without
  deleting them. Conversations and turns are not automatically evicted; a visible
  warning reports full or blocked browser storage. History is local to this
  browser and origin, not synchronized across devices.
- **Session** under 10 minutes resumes immediately; 10 minutes to 12 hours offers
  Continue or New chat. `otus.pause()` and `otus.state()` still simulate idle time.
- **Maximize** docks the panel as a full-height right rail and shifts the
  document left so the two never overlap. Below 900px the rail overlays
  instead.
- **Esc** closes. Closing always clears the docked page shift, so the document
  can never be left pushed aside with no panel visible.
- Hidden in `@media print`, so it never appears in a PDF.

## Connecting to the agent

The widget posts each question to `<base>/api/agents/otus/stream`, consumes
Mastra's native SSE events, and presents the answer through A2UI cards. Tool
calls, inputs/results, and the duplicate plain chat answer are hidden, including
when reopening saved chats. Retrieval still runs normally. OTUS puts the complete
answer and citations inside `render_answer_ui`; a valid layout needs no duplicate
text response. Text-only replies are presented through safe fallback cards.
Interrupted answers retain their available content and a warning; New chat cancels
the browser request and isolates the new transcript. `<base>` is:

- `window.OTUS_API_BASE_URL`, when a page sets it before the widget loads;
- `http://localhost:4111` on `localhost`, `127.0.0.1` or a `file://` page;
- otherwise the page's own origin — so the deployed docs server must proxy
  `/api/` to the Mastra server.

The conversation is one agent thread, kept with the transcript; New chat
starts a new thread. If the agent cannot be reached, Otus says so rather than
answering from anything else.

To run it locally (in `ts/docs-chatbot`):

```sh
npm install
cp .env.example .env        # then set OPENAI_API_KEY
npm run ingest:docs         # optional semantic index; live repo search needs no indexing
npm run dev                 # agent on http://localhost:4111
npm run serve:docs          # docs on http://localhost:8000
```

`OTUS_CORS_ORIGIN` in `.env` lists the origins allowed to call the agent; it
defaults to `http://localhost:8000`. Add any other origin the docs are opened
from.

Live search needs Git and this checkout available on the backend. Set the optional
absolute `OTUS_REPO_DIR` when the checkout cannot be discovered automatically.
Reads stay inside the checkout and exclude hidden, ignored, secret, dependency,
and binary files. HTML is converted to text, omitting embedded scripts/styles
and the chat widget while retaining source line numbers. File and result sizes
are bounded; OTUS can request subsequent line/column ranges for long content.

For SRS questions, OTUS uses `search_srs` and `read_srs` to investigate only HTML
specifications under `docs/srs/`. These tools omit generators and other file
types and reject paths or links that resolve outside the SRS folder. The
general repository tools remain available for related implementation details.

The A2UI skill is installed under `.agents/skills/a2ui`. OTUS can now call
`render_answer_ui` after researching a question to generate a titled layout of
answer cards and citations. The generated layout is visible beside the written
answer, outside tool details, and is preserved in conversation history. Search
and read tools still return their supporting source cards.

The widget implements the `sentritec:otus-sources-v1` application catalog with
trusted `Column`, `Card`, `Text`, and `SourceList` components in A2UI 1.0 inline
`createSurface` envelopes. Unknown catalogs/components, invalid references,
cyclic trees, arbitrary actions, bindings, and executable HTML are rejected.
This is a native renderer for the application catalog, not a general A2UI SDK.
The complete detailed answer appears inside the generated cards; no second
plain-text answer is displayed beneath them.

Server conversation memory resolves to an absolute database path independent
of the runtime working directory. Existing `src/mastra/public/mastra.db` chats
are adopted in place; otherwise the default is the project-root `mastra.db`.
An explicit `TURSO_DATABASE_URL` overrides this, with relative file paths resolved
from the project root. Browser history keeps the original memory thread IDs.

Run `npx tsc --noEmit` and `npm run build` in `ts/docs-chatbot` for type and
bundle validation.

Keep the API restricted to authorized readers: repository tools make eligible
source files available to anyone who can call the agent. CORS is not authentication.
The separate `chatbot/new_ui` console preview remains a scripted demonstration.

## Production installation and deployment

`install.sh` configures an enabled `otus-assistant.service`; `deploy.sh` installs
and promotes a built release. The **Deploy Docs** GitHub workflow builds the
assistant, uploads its private release, calls `deploy.sh`, then copies
the static documentation. It uses the existing `SERVER_KEY`, `SERVER_HOST`,
`SERVER_USERNAME`, `SERVER_PORT`, and `SERVER_TARGET` secrets. The SSH user must
be the same non-root user passed to the installer (for example, `myadmin`).

The server needs Linux/systemd, Node **22.13 or newer**, npm, Git, Python 3,
curl, tar, `flock`, sudo/visudo, and `runuser`. On Ubuntu the non-Node dependencies
are supplied by `git curl python3 tar util-linux sudo`. Install Node system-wide
or make its executable available to the deployment account; the installer records
its absolute path. The scripts do not install or upgrade Node automatically.

For the first installation, copy `docs/assistant/install.sh` to the server,
for example as `/tmp/otus-install.sh`. The old Node process must be stopped
before copying SQLite/WAL files. Verify the PID and working directory first;
the historical PID below must not be reused blindly:

```sh
ps -p 367399 -o user,pid,args
readlink -f /proc/367399/cwd
# Only after confirming it is the old documentation assistant:
kill -TERM 367399

sudo bash /tmp/otus-install.sh myadmin \
  /var/www/html/docs-sentritec.sentritec.io/assistant/ts/docs-chatbot
```

Installation refuses to proceed if port 4111 is occupied by an unmanaged process;
it never kills that process itself. It copies readable legacy configuration and
local SQLite/vector/DuckDB files into private shared storage without removing the
originals. SQLite `-wal`/`-shm` and DuckDB `.wal` files are preserved when present.
If both project-root and `src/mastra/public/mastra.db` exist without an explicit
database URL, installation refuses to guess which contains the active history.
Pass the verified memory database as the third argument, for example:

```sh
sudo bash /tmp/otus-install.sh myadmin \
  /var/www/html/docs-sentritec.sentritec.io/assistant/ts/docs-chatbot \
  /var/www/html/docs-sentritec.sentritec.io/assistant/ts/docs-chatbot/mastra.db
```

Remote Turso URLs/auth tokens remain configured. If the legacy process ran from a
different directory or used another database path, inspect its files before
installation and migrate that database while stopped. The deployment user must
be able to read the legacy configuration and databases.

Review `/opt/otus-assistant/shared/.env` on the server and set `OPENAI_API_KEY` and
the production `OTUS_CORS_ORIGIN`. Do not commit this file or put API keys in the
workflow. The installer sets repository/docs paths, localhost binding, port 4111,
and persistent local database URLs. Existing shared files are preserved on reruns.
It grants the deployment user passwordless sudo only for restarting/stopping
`otus-assistant.service`; it does not grant general sudo privileges. The service
runs as that non-root account and loads dotenv through Node, never shell `source`.

If CI connects as `runner`, the sudoers entry must name `runner`, not `myadmin`.
From a root shell, use `visudo -f /etc/sudoers.d/otus-assistant` and allow only:

```sudoers
runner ALL=(root) NOPASSWD: /usr/bin/systemctl restart otus-assistant.service, /usr/bin/systemctl stop otus-assistant.service
```

Verify `command -v systemctl` matches this path, run `visudo -c`, and check the
policy without restarting anything:

```sh
sudo -u runner sudo -n -l /usr/bin/systemctl restart otus-assistant.service
sudo -u runner sudo -n -l /usr/bin/systemctl stop otus-assistant.service
systemctl show -p User --value otus-assistant.service
```

The service user must also match the deployment user. The deploy script checks
restart/stop permission before installing dependencies or promoting a release.

Then run **Actions → Deploy Docs → Run workflow**, or push a committed docs change
to `main`. The first deployment starts the enabled service; later deployments
restart it. No `nohup`, open SSH terminal, PM2, or manual process start is needed.

```text
/opt/otus-assistant/
  shared/.env           server-only secrets and settings
  shared/mastra.db      conversation memory (unless using remote Turso)
  shared/docs.db        optional semantic index
  shared/mastra.duckdb  observability; working directory is shared/
  incoming/             pipeline upload
  releases/             isolated repository snapshots and Linux dependencies
  current -> releases/<active-release>
```

The release includes the full tracked repository because live file tools need
source files, not just the compiled assistant. Deployment creates a local Git
index from that snapshot; no original `.git` directory or GitHub credential is
uploaded. Node dependencies are installed on the server so native modules match
its platform. Source/configuration/databases stay outside Nginx's public root.
The existing static docs rsync excludes `assistant/ts/`, `.env*`, database files,
dependencies, and bundles, protecting old state from its `--delete` option.

Deployments are serialized. Dependency or archive-validation failures leave the
current release running. After an atomic symlink switch, `/health` and
`/api/agents/otus` must both become ready; failure restores/restarts the previous
release, or stops an unsuccessful first deployment. Shared databases are never
replaced by the deployment script. Release directories are retained for recovery;
monitor disk usage and remove obsolete releases manually after verification.

Operational commands:

```sh
systemctl status otus-assistant.service
journalctl -u otus-assistant.service -f
curl --fail http://127.0.0.1:4111/health
```

The existing Nginx upstream can keep using `127.0.0.1:4111`. Ensure SSE buffering
is disabled. If the proxy is not configured, add this inside the documentation
site's `server` block (then run `nginx -t` before reloading Nginx):

```nginx
location = /api/agents/otus/stream {
    proxy_pass http://127.0.0.1:4111;
    proxy_http_version 1.1;
    proxy_buffering off;
    proxy_cache off;
    proxy_read_timeout 300s;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
}

# Old backend files may still exist in the public tree from earlier releases.
location ^~ /assistant/ts/ { return 404; }
```

Keep the existing site authentication/access restrictions. These scripts do not
change Nginx automatically, publish API keys, or authenticate documentation users.
