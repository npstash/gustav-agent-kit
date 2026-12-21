#!/usr/bin/env bash
# Launcher of the MCP server audio-transcriber on stdio. Makes or updates the runtime in .venv/.
#   run.sh test [pytest args]   install the test dependencies and run the tests
#   run.sh install              make or update the runtime only
#   run.sh [args]               start the server, e.g. "run.sh --url URL"
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# The stamp is written last. A different Python, different requirements or an interrupted install makes a new runtime.
stamp="$(python3 --version; cat "$dir/requirements.txt")"
if [[ "$(cat "$dir/.venv/stamp.txt" 2>/dev/null)" != "$stamp" ]]; then
    python3 -m venv --clear "$dir/.venv"
    "$dir/.venv/bin/python" -m pip install --quiet -r "$dir/requirements.txt"
    printf '%s\n' "$stamp" > "$dir/.venv/stamp.txt"
fi
# The bytecode caches of each Python of the runtime go into .local_assets/ (rule tests-and-ci).
"$dir/.venv/bin/python" -c 'import pathlib, sys, sysconfig; pathlib.Path(sysconfig.get_paths()["purelib"], "local-assets-pycache.pth").write_text(f"import sys; sys.pycache_prefix = {sys.argv[1]!r}\n")' "$dir/.local_assets/pycache"
if [[ "${1:-}" == "install" ]]; then
    exit 0
fi
if [[ "${1:-}" == "test" ]]; then
    shift
    "$dir/.venv/bin/python" -m pip install --quiet -r "$dir/requirements-dev.txt"
    exec "$dir/.venv/bin/python" -m pytest "$dir/tests" "$@"
fi
exec "$dir/.venv/bin/python" "$dir/src/server.py" "$@"
