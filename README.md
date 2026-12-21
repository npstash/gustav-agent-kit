# gustav-agent-kit

Tools for agents that use the gustav services. This repository is one **container**: a folder with
`tools/` and the index [AGENTS.md](AGENTS.md).

| Tool | Description |
| --- | --- |
| [audio-transcriber](tools/audio-transcriber/README.md) | An MCP server that transcribes an audio file with gustav_audio_service |

## Use in another repository

1. Add this repository as the submodule `gustav-agent-kit`.
2. Import `@gustav-agent-kit/AGENTS.md` in the root `AGENTS.md`.
3. Add the MCP server of a tool to the MCP configuration of the agent. The README of the tool has the
   section "Client setup".

## Tests

`run.sh test` in the folder of a tool runs its tests.
