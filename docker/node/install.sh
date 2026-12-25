#!/bin/sh
set -eu

version=22.24.0
case "$(dpkg --print-architecture)" in
  amd64)
    platform=linux-x64
    checksum=041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463
    ;;
  arm64)
    platform=linux-arm64
    checksum=c43161714546e5d65752727747aa2cec49248b03429bc26d406a8c1b097cee85
    ;;
  *)
    echo 'The Node.js images require amd64 or arm64.' >&2
    exit 1
    ;;
esac

archive=$(mktemp)
trap 'rm -f "$archive"' EXIT
distribution="node-v$version-$platform"
curl -fsSL --retry 3 -o "$archive" "https://nodejs.org/dist/v$version/$distribution.tar.gz"
printf '%s  %s\n' "$checksum" "$archive" | sha256sum -c -
tar -xzf "$archive" -C /usr/local/bin --strip-components=2 "$distribution/bin/node"
