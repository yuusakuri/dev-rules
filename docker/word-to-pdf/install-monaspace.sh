#!/bin/sh
# Installs the static Monaspace Neon fonts from the official release.
set -eu

version=1.400
sha256=ab66d71be751495f679727332a3345597943bd4d7beebca03f5cde04bf994de7
archive=/tmp/monaspace.zip
fonts=/usr/local/share/fonts/monaspace

curl --fail --silent --show-error --location --output "$archive" \
  "https://github.com/githubnext/monaspace/releases/download/v$version/monaspace-static-v$version.zip"
echo "$sha256  $archive" | sha256sum --check --quiet

mkdir -p "$fonts"
python3 - "$archive" "$fonts" <<'PYTHON'
import pathlib
import sys
import zipfile

names = [f"MonaspaceNeon-{style}.otf" for style in ("Regular", "Bold", "Italic", "BoldItalic")]
with zipfile.ZipFile(sys.argv[1]) as archive:
    for name in names:
        (entry,) = [e for e in archive.namelist() if e.endswith("/" + name)]
        pathlib.Path(sys.argv[2], name).write_bytes(archive.read(entry))
PYTHON
rm "$archive"
chmod 644 "$fonts"/*
fc-cache -f
fc-list : family | grep -qx 'Monaspace Neon'
