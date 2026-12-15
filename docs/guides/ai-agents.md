---
title: AI agents and MCP
description: Use HikerAPI from Claude, Cursor, Codex and other AI assistants through the official MCP server, and point coding agents at llms.txt and the OpenAPI spec.
---

# AI agents and MCP

There are two ways to put HikerAPI in the hands of an AI assistant: let it call the API through the MCP server, or let it read the documentation and write the integration for you.

## Call the API from an assistant (MCP)

[`hikerapi-mcp`](https://github.com/subzeroid/hikerapi-mcp){ target=_blank rel=noopener } is the official MCP server. It runs on your machine, uses your API key and the same pay-per-request balance. It needs Node.js 20 or newer.

=== "Claude Code"

    ```bash
    claude mcp add hikerapi -e HIKERAPI_KEY=YOUR_TOKEN -- npx -y hikerapi-mcp
    ```

=== "Claude Desktop, Cursor, Windsurf"

    Add the server to the MCP configuration of the client:

    ```json
    {
      "mcpServers": {
        "hikerapi": {
          "command": "npx",
          "args": ["-y", "hikerapi-mcp"],
          "env": { "HIKERAPI_KEY": "YOUR_TOKEN" }
        }
      }
    }
    ```

=== "Codex"

    Add to `~/.codex/config.toml`:

    ```toml
    [mcp_servers.hikerapi]
    command = "npx"
    args = ["-y", "hikerapi-mcp"]

    [mcp_servers.hikerapi.env]
    HIKERAPI_KEY = "YOUR_TOKEN"
    ```

Then ask in plain words, for example "Get the Instagram profile for @nasa".

By default the server offers a short list of read-only tools, one per common task. Set `HIKERAPI_TOOLS=all` to expose every live `GET` endpoint. The [MCP page on hikerapi.com](https://hikerapi.com/mcp){ target=_blank } has the settings for other clients and the full list of options.

!!! note "The variable is called `HIKERAPI_KEY` here"
    The MCP server reads the key from `HIKERAPI_KEY`. The Python and JavaScript SDKs read `HIKERAPI_TOKEN`. The value is the same key.

## Let a coding agent read the docs

| Resource | What it is |
|----------|------------|
| [`llms.txt`](../llms.txt) | Index of this documentation for language models: every page with a one-line description |
| [`llms-full.txt`](../llms-full.txt) | The guides and the reference in one Markdown file, without the long example responses |
| [`openapi.json`](https://api.hikerapi.com/openapi.json){ target=_blank rel=noopener } | The OpenAPI 3.1 spec of the live API: every endpoint, parameter and response schema |
| [hikerapi.com/llms.txt](https://hikerapi.com/llms.txt){ target=_blank } | Index of the product site: pricing, changelog, status, help center |

A prompt that works well:

```text
Read https://api.hikerapi.com/openapi.json and write a Python function that
returns the last 20 posts of an Instagram user by username. Use the
x-access-key header with the key from the HIKERAPI_TOKEN environment variable.
```

Check what the agent wrote against the [pagination](pagination.md) and [request costs](request-costs.md) guides before you run it on a large list: a loop without a page limit can spend the whole balance.
