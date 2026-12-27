---
description: Start the SlopLang playground server on a port (default 8080)
---

Start the SlopLang playground server on port `$ARGUMENTS`. If the port argument is empty, use `8080` instead.

Here are the current listening TCP ports:

!`lsof -nP -iTCP -sTCP:LISTEN`

Before starting anything, check whether a Sloperator playground server is already running (look for an existing `playground/server.py` process or a listener serving the playground). If one is already running, do not start a duplicate; report its port and URL instead.

Otherwise, start the server in the background with:

```bash
uv run playground/server.py <port>
```

Use the requested port (`$ARGUMENTS`, or `8080` when empty) for `<port>`, and keep it on the command line. Then verify it is listening and report the URL to open.
