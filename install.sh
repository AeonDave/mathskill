#!/usr/bin/env bash
# Install Mathskill from any working directory.
set -eu

root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
case "${OSTYPE:-}" in
    msys*|cygwin*) candidates=("$root/.venv/Scripts/python.exe" python python3 py) ;;
    *)             candidates=("$root/.venv/bin/python3" python3 python) ;;
esac
for candidate in "${candidates[@]}"; do
    command -v "$candidate" >/dev/null 2>&1 || continue
    if [[ "$candidate" == py ]]; then
        interpreter=("$candidate" -3)
    else
        interpreter=("$candidate")
    fi
    if "${interpreter[@]}" -c 'import sys; sys.exit(sys.version_info < (3, 10))' >/dev/null 2>&1; then
        exec "${interpreter[@]}" "$root/script/install_skills.py" "$@"
    fi
done
printf '%s\n' 'Install Python 3.10+ or activate a compatible virtual environment.' >&2
exit 1
