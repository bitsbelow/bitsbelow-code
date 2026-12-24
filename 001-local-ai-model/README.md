# Run a free AI on your own laptop (Ollama)

Commands from the BitsBelow video **"This Free AI Runs Entirely on Your Laptop"**: https://youtu.be/wELzocbRqgk

Checked in December 2026. Model sizes and commands can change, so see the [Ollama docs](https://docs.ollama.com) if something looks different.

## Install

Linux / macOS:
```
curl -fsSL https://ollama.com/install.sh | sh
```

Windows (PowerShell):
```
irm https://ollama.com/install.ps1 | iex
```
…or download the installer: https://ollama.com/download

## First chat

```
ollama run gemma3
```
Type `/bye` to leave.

## Manage your models

| What | Command |
|---|---|
| List downloaded models | `ollama ls` |
| Show running models | `ollama ps` |
| Download without chatting | `ollama pull gemma3` |
| Stop a running model | `ollama stop gemma3` |
| Delete a model | `ollama rm gemma3` |

## Use it from your code

While Ollama is running, it listens on your own computer. Local requests need no API key.

- Ollama API: `http://localhost:11434/api`
- OpenAI-compatible address (supports part of OpenAI's API): `http://localhost:11434/v1`

Ask a question with `curl`:
```
curl http://localhost:11434/api/generate -d '{"model": "gemma3", "prompt": "Why is the sky blue?", "stream": false}'
```
The answer is in the `response` field of the reply.

The same through the OpenAI-compatible address:
```
curl http://localhost:11434/v1/chat/completions -H "Content-Type: application/json" -d '{"model": "gemma3", "messages": [{"role": "user", "content": "Why is the sky blue?"}]}'
```

For a full Python example, see [002-ai-morning-briefing](../002-ai-morning-briefing).

## Check the licence

Ollama itself is open source (MIT), but every model has its own licence. Gemma, for example, comes with the [Gemma Terms of Use](https://ai.google.dev/gemma/terms).

## Sources

- Ollama: https://github.com/ollama/ollama
- CLI reference: https://docs.ollama.com/cli
- API: https://docs.ollama.com/api
- OpenAI compatibility: https://docs.ollama.com/api/openai-compatibility
