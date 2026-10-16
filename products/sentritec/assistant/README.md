# Otus — Docs AI Assistant

**Otus** is the in-document assistant. The name is the genus of scops owls
(Greek *otos*, "eared owl") — the ear tufts on the mark are the namesake.
Answers come from the real Otus agent in `ts/docs-chatbot`, a Mastra server
that searches the indexed docs and cites the section it used.

## Files

| File | What it is |
| --- | --- |
| `assistant_widget.py` | The whole widget — markup, CSS and JS — as one `ASSISTANT` string. The single source of truth. |
| `inject_assistant.py` | Adds the widget to the docs pages that have no generator (the hub shell and the standalone pages). |
| `ts/docs-chatbot/` | The agent: a Mastra server on `gpt-4o-mini` with a docs-search tool over an indexed copy of `docs/`. |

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

Edit `assistant_widget.py`, then republish both halves:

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
- **Session** turns are kept per page in `localStorage`: under 10 minutes the
  chat resumes as-is, 10 minutes to 12 hours it asks to continue or start new,
  past 12 hours it starts fresh. `otus.pause()` and
  `otus.state()` in the console fake the elapsed time for a demo.
- **Maximize** docks the panel as a full-height right rail and shifts the
  document left so the two never overlap. Below 900px the rail overlays
  instead.
- **Esc** closes. Closing always clears the docked page shift, so the document
  can never be left pushed aside with no panel visible.
- Hidden in `@media print`, so it never appears in a PDF.

## Connecting to the agent

The widget posts each question to `<base>/api/agents/otus/generate` and
renders the Markdown reply. `<base>` is:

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
npm run ingest:docs         # index the docs; re-run after the docs change
npm run dev                 # agent on http://localhost:4111
npm run serve:docs          # docs on http://localhost:8000
```

`OTUS_CORS_ORIGIN` in `.env` lists the origins allowed to call the agent; it
defaults to `http://localhost:8000`. Add any other origin the docs are opened
from.
