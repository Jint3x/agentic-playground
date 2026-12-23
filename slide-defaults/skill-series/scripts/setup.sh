#!/usr/bin/env bash
# Get a machine ready for builders that have the PowerPoint skill. Starts no model.
# It sets up the first series' tools, puts the changed files over them, and builds the image with the skill.
set -euo pipefail
here=/path/to/project/slide-defaults/skill-series/scripts
bash /path/to/project/slide-defaults/scripts/setup.sh volcanoes
cp -r "$here/changed/." ~/slide-run/
cp -r "$here/skill-image" ~/slide-run/
cd ~/slide-run/skill-image
cp "$SSL_CERT_FILE" outer-ca.crt
docker build --network host --build-arg HTTPS_PROXY="$HTTPS_PROXY" -t experiment-skill:1 .
cd ../scripts
python3 check_skill.py
