#!/usr/bin/env bash
# Run some presentations of all five topics at the same time, each topic in a process of its own.
# Usage: all_topics.sh 3,4,6 [more options of batch.py]      the numbers are those of batch.py
cd ~/slide-run/scripts
numbers=$1; shift
for topic in volcanoes bread jazz saving sleep; do
  python3 batch.py $topic --only $numbers "$@" > ~/slide-run/$topic-$numbers.log 2>&1 &
done
wait
echo "All have ended."
