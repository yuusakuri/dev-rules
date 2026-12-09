#!/bin/sh
set -eu

docker_dir=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
exec docker compose -f "$docker_dir/compose.yaml" run --rm --no-deps -T \
  --user "$(id -u):$(id -g)" --volume "$PWD:/data" markdown-to-docx "$@"
