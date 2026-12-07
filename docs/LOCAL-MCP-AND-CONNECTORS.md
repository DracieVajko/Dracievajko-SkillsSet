# Local MCP Servers and Connectors

How the shared tool set is exposed to every agent on this machine, and how to
sign in to the connectors that need an account.

## What runs locally

The MCP servers are loopback HTTP endpoints. Any harness on this machine can
use them; nothing is exposed to the network.

| Server | Port | Endpoint | Tools |
|---|---:|---|---:|
| Tuya Home | 8792 | `http://127.0.0.1:8792/mcp` | 6 (needs `TUYA_API_KEY`) |
| DS Note | 8793 | `http://127.0.0.1:8793/mcp` | 14 |
| TickTick | 8794 | `http://127.0.0.1:8794/mcp` | 16 |
| Battery Pack Builder | 8795 | `http://127.0.0.1:8795/mcp` | 9 |
| Deal Hunter | 8796 | `http://127.0.0.1:8796/mcp` | 12 |
| Local Energy Hub | 8797 | `http://127.0.0.1:8797/mcp` | 10 |
| FilmCraft | 8798 | `http://127.0.0.1:8798/mcp` | 17 |
| Forma | 8799 | `http://127.0.0.1:8799/mcp` | 4 |

The Local Energy Hub REST API runs on `http://127.0.0.1:8080`.

Startup is handled by the scheduled task **Unsloth MCP HTTP Servers**, which
runs `~/.unsloth/mcp/start-unsloth-mcp.ps1` at sign-in. Settings and credentials
go in `~/.unsloth/mcp/mcp.env` (copy `mcp.env.example`). The stdio servers are
wrapped by `mcp-proxy`, installed in `~/.unsloth/mcp/.venv`.

## Where each harness reads MCP configuration

| Harness | Configuration |
|---|---|
| Unsloth Studio | Its own MCP list (desktop UI, or `POST /api/mcp/servers/` on `127.0.0.1:8888`) |
| OpenCode | `~/.config/opencode/opencode.jsonc` under `mcp.servers` |
| Claude Code | `~/.claude.json` under `mcpServers` |
| Codex | `~/.codex/config.toml` under `[mcp_servers.<name>]` |
| Hermes | `%LOCALAPPDATA%\hermes\config.yaml` under `mcp_servers` |
| VS Code / Copilot | `%APPDATA%\Code\User\mcp.json` under `servers` |
| Cindy | Native plugins under `CindyGlobal\owners\<owner>\cindy-brain\_ns\local`; skills from `~/.agents/skills` |
| ChatGPT | No local MCP configuration; remote connectors only (HTTPS) |

Unsloth Studio and Cindy also read Agent Skills from `~/.agents/skills`, so the
same skill folders are visible in OpenCode, Unsloth and Cindy.

## Signing in to Tuya

Tuya uses one account-wide API key that starts with `sk-`. It is not the older
Access ID / Access Secret pair.

1. Open <https://tuya.ai/developer> for an international account (China
   mainland accounts use <https://tuyasmart.com>) and sign in or register.
2. Create an API key in the developer console. The key starts with `sk-`.
3. The key carries the account's data centre. The two characters after `sk-`
   identify it, so you normally do not choose one. If calls fail with `AUTH`,
   pin the region with `TUYA_REGION` instead of creating a second key.
   Supported values: `cn`, `us-w`, `eu-c`, `in`, `us-e`, `eu-w`, `sg`.
4. Put the key where the client reads it:
   - Cindy plugin: paste it in the plugin settings; Cindy keeps it in its vault.
   - MCP server: `TUYA_API_KEY` in the client environment. For this machine's
     shared HTTP server, put it in `~/.unsloth/mcp/mcp.env`.
5. Restart the Tuya HTTP server (or sign out and back in) and enable the
   `Tuya Home` entry in Unsloth.

What the key can do: read homes, rooms and devices, read device state, change
properties, rename devices. A normal end-user key cannot create rooms, move a
device between rooms or unbind a device; Tuya refuses those calls.

How the server works: it calls Tuya's OpenAPI for the matching data centre
(`openapi.tuyaeu.com` for `eu-c`, `openapi.tuyaus.com` for `us-w`, and so on).
`tuya_status` reports which data centre answers and whether the key is valid;
then `list_homes`, `list_devices`, `get_device` and `set_device` operate on the
account. If `tuya_status` fails, the key or the region is wrong, not the device.

## Signing in to DS Note

The DS Note MCP server reads these environment variables (see
`plugins/ds-note-connector/variants/mcp/README.md`):

| Variable | Meaning |
|---|---|
| `DS_NOTE_HOST` / `DS_NOTE_PORT` | NAS address, default port `5001` |
| `DS_NOTE_URL` | Alternative full URL, e.g. `https://nas.example.com:5001` |
| `DS_NOTE_QUICKCONNECT` | QuickConnect ID when the NAS is not directly reachable |
| `DS_NOTE_ACCOUNT` / `DS_NOTE_PASSWORD` | DSM account (a dedicated Note Station account is recommended) |
| `DS_NOTE_HTTPS` | `true` (default) or `false` |
| `DS_NOTE_INSECURE` | `1` accepts a self-signed certificate |
| `DS_NOTE_OTP` | Two-factor code when the account has no trusted device |

Put them in `~/.unsloth/mcp/mcp.env`, then restart the DS Note HTTP server.

## Signing in to TickTick

TickTick uses OAuth PKCE. Run once:

```powershell
node C:\Users\DracieVajko\Downloads\PC_Commands\AI\plugins\ticktick-connector\bin\ticktick-mcp.mjs login
```

Approve access in the browser. The token is stored in
`~/.config/ticktick-connector/oauth.json`. TickTick issues no refresh token, so
the login lasts until the token expires (about 180 days) and then has to be
repeated.

## Adding another MCP server

1. Run the server on a free loopback port.
2. Add the URL to each harness config listed above.
3. If it must survive a reboot, add it to `~/.unsloth/mcp/start-unsloth-mcp.ps1`.
4. For a stdio-only server, wrap it:
   `mcp-proxy.exe --port <port> -- <command> <args...>`.
