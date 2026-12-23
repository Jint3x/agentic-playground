#!/usr/bin/env bash
# Get a machine ready. Starts no model. About three minutes, most of it for the container image.
set -euo pipefail
target=~/slide-run
mkdir -p "$target/tools"
cp -r /path/to/project/agent-sandbox /path/to/project/experiment-kit /path/to/project/slide-defaults/scripts "$target/"
cp /path/to/project/experiments/tools/{meter,publish,leakcheck}.py "$target/tools/"
python3 -c "import pptx, PIL" 2>/dev/null || python3 -m pip install -q --break-system-packages python-pptx==1.0.2 pillow
cd "$target/scripts"
python3 batch.py "${1:-volcanoes}" --check-only
