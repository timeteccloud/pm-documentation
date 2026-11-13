# docs-chatbot

Welcome to your new [Mastra](https://mastra.ai) project! We're excited to see what you build.

This starter provides you with a general-purpose Mastra agent that can research current information, manage multi-step tasks, work with local files, run approved shell commands, and create recurring schedules.

## Features

- A local `workspace/` for files and command execution (created under `src/mastra/public/workspace/` when running `mastra dev`)
- Approval gates for file changes, deletions, and shell commands
- Conversation memory, generated thread titles, and task tracking
- Built-in web search and direct web page fetching
- Recurring schedules that persist across restarts
- Local libSQL storage and DuckDB observability, with optional Turso storage
- A bundled Mastra skill that helps coding agents use current Mastra APIs

## Get started

Set your `OPENAI_API_KEY` in `.env` or in your environment, then run:

```shell
npm run dev
```

Open [http://localhost:4111](http://localhost:4111) in your browser to access [Mastra Studio](https://mastra.ai/docs/studio/overview).

Select **Agent** in Mastra Studio and try one of these prompts:

- `Get the weather forecast for Austin this weekend.`
- `Create a landing page for a Japanese sakura festival.`
- `Check the SPCX stock price now, then check it every minute.`

The agent asks for approval before it changes files or runs commands. When it creates a schedule, it returns an ID that you can use to pause the schedule.

## Workspace safety

The local filesystem tools stay inside the `workspace/` directory, which resolves relative to the server's working directory (`src/mastra/public/workspace/` during `mastra dev`). Shell commands start in that directory, but `LocalSandbox` does not provide operating-system isolation by default. Review command approvals carefully, and do not expose this template through an unauthenticated public server.

## Storage

Agent memory, tasks, and schedules use a stable absolute local database path (project-root `mastra.db`, or the existing dev database adopted in place). To use Turso, set `TURSO_DATABASE_URL` and `TURSO_AUTH_TOKEN` in `.env`.

Recurring schedules continue to use model tokens until you pause them. Ask the agent to pause a schedule with the ID returned by `start_schedule`.

## Otus documentation assistant

Otus is registered as the `otus` agent. For SRS questions, it starts with `search_srs` and `read_srs`, restricted to `.html`/`.htm` specifications inside `docs/srs/` (including subdirectories). These tools use the same readable HTML extraction, original source line numbers, citations, A2UI cards, and bounded line/column continuation as the general repository tools. File generators, Markdown, other directories, and symlinks resolving outside `docs/srs/` are excluded from SRS tools.

It investigates the rest of the current repository with read-only `find_repository_files`, `search_repository`, and `read_repository_file` tools, prioritizing `docs/` for product questions. This includes new, untracked, non-ignored documentation such as `docs/requirements/`. The existing `search_product_docs` semantic index remains complementary. Otus reads surrounding requirements and code before giving detailed, source-cited explanations, distinguishing specifications, draft material, and prototype implementation.

The widget consumes `/api/agents/otus/stream` SSE internally and displays only A2UI answer cards. Tool calls and the duplicate plain-text answer are hidden, including in saved conversations. Retrieval tools remain active. The `render_answer_ui` tool contains the complete answer in a title, evidence-backed sections, and optional retrieved sources; successful layout-only streams need no text response. Text-only replies use safe fallback cards. The `sentritec:otus-sources-v1` application catalog supports trusted `Column`, `Card`, `Text`, and `SourceList` components in inline `createSurface` envelopes. The widget validates component references, cycles, sizes, and links. Other catalogs, arbitrary actions, and bindings are unsupported. See [`../../a2ui-catalog.json`](../../a2ui-catalog.json) and [`../../README.md`](../../README.md).

Conversation history is stored in the configured LibSQL/Turso storage and scoped to the browser session's resource and thread IDs. Its prompt history uses a 24,000-token budget and trims older messages in 4,000-token batches. A turn permits up to 20 model steps and 8,000 output tokens per model call. The **New chat** button cancels the browser request and starts a fresh thread. Conversation memory remains separate from the documentation vector index.

The browser's **History** panel preserves earlier chats across New chat, page navigation, and reload. It migrates existing per-page sessions into an origin-wide archive, restores the same memory thread when a conversation is reopened, and preserves generated cards and tool activity. Conversations/turns are not automatically removed; storage failures show a warning. The archive is local to this browser/origin, not an account-wide history service.

Local server memory uses an absolute path so dev/start working-directory changes and build cleanup cannot move the active database. Existing `src/mastra/public/mastra.db` is adopted in place; otherwise memory uses project-root `mastra.db`. Explicit `TURSO_DATABASE_URL` settings take precedence, with relative `file:` paths resolved against the project root. Existing databases are neither moved nor overwritten.

OTUS uses `openai/gpt-6-luna` with `api: 'responses'` explicitly configured. The installed Mastra OpenAI provider already defaults to the Responses API, so no additional OpenAI SDK or parallel tool loop is needed. The browser still consumes Mastra's `/api/agents/otus/stream` SSE protocol; OpenAI `/v1/responses` is the backend-to-provider API. The documentation embedding model remains `text-embedding-3-small`.

Repository tools require Git and a readable checkout. They discover the root automatically; set `OTUS_REPO_DIR` to an absolute checkout path when deploying the bundle elsewhere. They do not fetch GitHub changes: they inspect files present on the backend. Hidden/ignored files, secrets, dependencies, generated output, and binary formats are excluded, with realpath checks preventing traversal and symlink/junction escapes. Reads are limited to 8 MiB per file, 200 lines and 24,000 characters per result; continue with `nextLine` and `startColumn=nextColumn` for long lines. Search scans at most 1,000 files or 64 MiB per call, and reports truncation. HTML is converted to readable text preserving original line numbers. GitHub citations reference `blob/HEAD`; untracked files need publishing before those links work remotely.

Restrict the API to authorized readers: eligible repository source can be retrieved through these tools. CORS alone is not authentication. Do not expose a private checkout through a public, unauthenticated agent endpoint.

Set `OPENAI_API_KEY` and, when needed, override `OTUS_DOCS_DIR` and `OTUS_CORS_ORIGIN` in `.env`. Relative `OTUS_DOCS_DIR` paths are resolved from this project directory (the default `../../../../docs` points to the repository's docs folder), including when Mastra runs from its bundled output directory. Live repository tools need no indexing. To enable or refresh complementary semantic search:

```shell
npm run ingest:docs
```

The index uses `TURSO_DATABASE_URL` when configured, or the project-root `mastra.db` by default; `OTUS_VECTOR_DATABASE_URL` can override the vector database. Start the backend with `npm run dev`; the Otus streaming endpoint is `/api/agents/otus/stream`. Existing API consumers can still use `/generate`. Serve the docs site over HTTP rather than opening its HTML file directly. For local development, serve the `docs/` directory on port 8000 so its source links and default CORS setting match. Production reverse proxies must pass SSE through without buffering.

Run the Express docs server with `npm run serve:docs`, then open [http://localhost:8000](http://localhost:8000). Keep `npm run dev` running in another terminal for the Otus API.

Run `npm test` for repository tool, native stream-route, widget parser/Markdown, and A2UI checks. Tests use temporary fixture repositories and a mock model; no provider calls are made. Run `npx tsc --noEmit` and `npm run build` for type and bundle validation.

## Making it yours

- Edit `src/mastra/agents/agent.ts` to change the model, instructions, memory, workspace, or approval policy.
- Edit `src/mastra/tools/` to customize scheduling.
- Edit `src/mastra/index.ts` to change storage and observability.
- Add files or reusable skills under `src/mastra/public/workspace/` for the agent to use during `mastra dev`.

## Learn more

To learn more about Mastra, visit our [documentation](https://mastra.ai/docs/). If you're new to AI agents, check out our [course](https://mastra.ai/learn) and [YouTube videos](https://youtube.com/@mastra-ai). You can also join our [Discord](https://discord.gg/mastra-ai) community to get help and share your projects.

## Deploy to the Mastra platform

The [Mastra platform](https://projects.mastra.ai) provides two products for deploying and managing AI applications built with the Mastra framework. Learn more in the [Mastra platform documentation](https://mastra.ai/docs/mastra-platform/overview).
