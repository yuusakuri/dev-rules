#!/bin/sh
# Docker's default security profile blocks the browser sandbox.
exec /opt/chromium/chrome --no-sandbox "$@"
