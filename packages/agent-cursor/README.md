# Cursor adapter (candidate)

Uses the [official ACP Registry distribution](https://github.com/agentclientprotocol/registry/blob/main/cursor/agent.json), not a proxy. The plugin is optional; the CLI and the user's existing Cursor login are supplied by the official registry connection or an explicit local CLI path.

Verified on Windows x86_64 with the official 2026.12.29-c9d2c23 launcher: ACP v1 initialize returns loadSession, session.list, HTTP/SSE MCP and image prompts. session/new in an isolated unsigned-in profile returns "Authentication required" and advertises cursor_login. No prompt or model usage was sent.

Model IDs and effort options must come from the authenticated ACP session. No guessed models, defaults, or fixed effort list are included. The candidate requires the main application's generic registry catalog/on-demand config option interface. It is not listed in the marketplace catalog until installation and authenticated model-selection behavior can be verified. No headless turn, cross-CLI dispatch, or fast toggle is claimed before its protocol is verified.


Build with cargo build --locked --release in this package. The standalone Windows executable and a locally assembled V2 manifest were tested with Astrism's actual plugin Store: install, backend startup, inherited model, configured official launcher, and removal succeeded. The binary itself is not yet published.
