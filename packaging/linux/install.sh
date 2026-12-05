#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.local/opt/ps2-store"
mkdir -p "$DEST" "$HOME/.local/share/applications" "$HOME/.local/share/icons/hicolor/256x256/apps"
cp -a "$HERE"/. "$DEST"/
cp "$DEST/ps2-store.png" "$HOME/.local/share/icons/hicolor/256x256/apps/ps2-store.png"
sed "s|^Exec=.*|Exec=\"$DEST/OmegaPs2Store\"|" "$DEST/ps2-store.desktop" > "$HOME/.local/share/applications/com.example.ps2_store.desktop"
# Retire apenas o atalho criado pelo instalador anterior, sem apagar dados.
OLD="$HOME/.local/share/applications/ps2-store.desktop"
if [[ -f "$OLD" ]] && grep -Fxq "Exec=$DEST/ps2_store" "$OLD" && grep -Fxq 'Icon=ps2-store' "$OLD"; then
  rm -- "$OLD"
fi
echo "OmegaPs2Store instalado no menu de aplicativos."
