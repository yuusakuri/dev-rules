#!/bin/sh
set -eu

version=10.28.2
checksum=afa99b0b4b3d11c1dad2b472f9318ae2c78673829749ded527f89f09071479a7
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

curl -fsSL --retry 3 -o "$work/pnpm.tgz" "https://registry.npmjs.org/pnpm/-/pnpm-$version.tgz"
printf '%s  %s\n' "$checksum" "$work/pnpm.tgz" | sha256sum -c -
tar -xzf "$work/pnpm.tgz" -C "$work"
PUPPETEER_SKIP_DOWNLOAD=true node "$work/package/bin/pnpm.cjs" \
  --dir "$1" install --frozen-lockfile --store-dir "$work/store"
