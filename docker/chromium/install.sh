#!/bin/sh
set -eu

# Ubuntu's chromium-browser package installs a snap. Use the pinned Chrome for Testing build.
version=159.0.8154.59
case "$(dpkg --print-architecture)" in
  amd64)
    platform=linux64
    checksum=90a50ae501264dcba9ebacf3986475a8ca4fc42c455d06e431da85bea4cca423
    ;;
  arm64)
    platform=linux-arm64
    checksum=fe56e982b4c76a71884a0ebc624ad8c0e47a8b64675bca90e588036adfac3fe9
    ;;
  *)
    echo 'Chrome for Testing requires amd64 or arm64.' >&2
    exit 1
    ;;
esac

apt-get update
apt-get install --no-install-recommends -y \
  fonts-liberation fonts-noto-cjk libasound2t64 libatk-bridge2.0-0t64 libatk1.0-0t64 \
  libatspi2.0-0t64 libcairo2 libcups2t64 libdbus-1-3 libdrm2 libgbm1 libglib2.0-0t64 \
  libgtk-3-0t64 libnspr4 libnss3 libpango-1.0-0 libx11-6 libxcb1 libxcomposite1 \
  libxdamage1 libxext6 libxfixes3 libxkbcommon0 libxrandr2 unzip
rm -rf /var/lib/apt/lists/*

archive=$(mktemp)
trap 'rm -f "$archive"' EXIT
curl -fsSL --retry 3 -o "$archive" \
  "https://storage.googleapis.com/chrome-for-testing-public/$version/$platform/chrome-$platform.zip"
printf '%s  %s\n' "$checksum" "$archive" | sha256sum -c -
unzip -q "$archive" -d /opt
mv "/opt/chrome-$platform" /opt/chromium
