# Visual Studio MCP Backend (starter)

This is a starter MCP server for your private Visual Studio Reference Creator.

## Included tools
- `create_product_sheet_prompt`
- `create_character_sheet_prompt`
- `create_background_sheet_prompt`

These tools create prompt text only. They do not generate images, inspect image uploads,
or automatically transfer browser photos into ChatGPT. Attach reference photos directly
in the ChatGPT conversation when you use the returned prompt.

## Run locally (developer setup)
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

The MCP server uses Streamable HTTP. For local testing, use an MCP Inspector compatible
with Streamable HTTP and the local endpoint printed by the server.

## Before any ChatGPT connection
- ChatGPT custom MCP connections currently require an eligible Business or Enterprise/Edu
  workspace and are configured on ChatGPT web, not the mobile app.
- A remote deployment needs a stable HTTPS MCP endpoint, normally ending in `/mcp`.
- Add authentication and access controls before exposing this server publicly. This
  starter intentionally does not implement authentication and must not be deployed
  as a public, unauthenticated service.
- Keep server logs free of private prompts and uploaded personal content.

## Current limitation
The standalone HTML website and this backend are not yet connected to each other.
The backend tools accept text fields; browser photo upload remains local to the webpage.
A later integration step is needed to connect the website's form to these MCP tools.
