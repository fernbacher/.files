#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
data=${XDG_DATA_HOME:-$HOME/.local/share}
config=${XDG_CONFIG_HOME:-$HOME/.config}
state=${XDG_STATE_HOME:-$HOME/.local/state}/fern
[[ $EUID != 0 ]] || { echo "Run as your desktop user."; exit 1; }
usage() {
  echo 'Usage: bash install.sh [--terminal] [--dolphin] [--check]'
  echo '       bash install.sh --icons [--check] | --undo'
  echo 'Default: install desktop themes and icons. Select them in System Settings.'
}
terminal=0 dolphin=0 icons=0 check=0
for arg in "$@"; do
  case $arg in
    --terminal) terminal=1 ;;
    --dolphin) dolphin=1 ;;
    --icons) icons=1 ;;
    --check) check=1 ;;
    --undo|install) [[ $# == 1 ]] || { usage; exit 2; } ;;
    --help|-h) usage; exit 0 ;;
    *) usage; exit 2 ;;
  esac
done
if (( icons && (terminal || dolphin) )); then usage; exit 2; fi
for path in "$HOME" "$data" "$config" "$state"; do
  [[ $path == /* && $path != / ]] || { echo 'Use absolute home and XDG paths.' >&2; exit 1; }
done
restore() {
  local id path
  [[ -f $backup/manifest ]] || { echo 'Missing backup manifest.' >&2; exit 1; }
  while IFS= read -r -d '' id && IFS= read -r -d '' path; do
    if [[ -e $backup/removed-$id || -L $backup/removed-$id ]]; then
      [[ -e $backup/$id || -L $backup/$id ]] || continue
    elif [[ -e $path || -L $path ]]; then
      mv -- "$path" "$backup/removed-$id"
    fi
    if [[ -e $backup/$id || -L $backup/$id ]]; then
      mkdir -p -- "$(dirname -- "$path")"
      mv -T -- "$backup/$id" "$path"
    fi
  done < "$backup/manifest"
  if [[ -f $backup/previous ]]; then
    mv "$backup/previous" "$state/current"
  else
    rm -f "$state/current"
  fi
  echo "Restored files. Removed copies: $backup"
}
if [[ ${1:-} == --undo ]]; then
  [[ -s $state/current ]] || { echo 'No installation to undo.'; exit 1; }
  backup=$(<"$state/current")
  restore
  exit
fi

stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
need() {
  [[ -s $1 ]] || { echo "Missing $1. Extract the complete repository ZIP first." >&2; exit 1; }
}
need fern-icons.tar.gz
mkdir -p "$stage/icons"
tar -xzf fern-icons.tar.gz -C "$stage/icons"
need "$stage/icons/Fern/index.theme"
need "$stage/icons/Fern/Actions/fern-peek.svg"
if (( ! icons )); then
  need assets.tar.gz
  tar -xzf assets.tar.gz -C "$stage"
  for file in plasma/desktoptheme/aeryn-blossom/metadata.json icons/BlossomUI/index.theme themes/AerynBlossom/index.theme icons/Bibata-Blossom-Black/index.theme; do
    need "$stage/$file"
  done
  need color-schemes/AerynFernCharcoal.colors
  need extras/pewter.png
fi
if (( terminal )); then
  for file in 'konsole/Aeryn Charcoal.profile' konsole/AerynCharcoal.colorscheme fastfetch/config.jsonc fastfetch/fern.txt fern.bash; do need "$file"; done
  for app in konsole fastfetch; do
    command -v "$app" >/dev/null || echo "Optional: install $app to use the terminal setup."
  done
fi
if (( dolphin )); then need extras/dolphinui.rc; fi
if (( check )); then echo 'Package check passed. Nothing installed.'; exit 0; fi
mkdir -p "$state"
backup=$(mktemp -d "$state/install.XXXXXXXX")
touch "$backup/manifest"
if [[ -f $state/current ]]; then cp "$state/current" "$backup/previous"; fi
printf '%s\n' "$backup" > "$state/current"
echo "Backup: $backup"
rollback() {
  trap - ERR INT TERM
  echo 'Install interrupted. Restoring previous files.' >&2
  restore
  exit 1
}
set -E
trap rollback ERR INT TERM
id=0
put() {
  local src=$1 dest=$2
  mkdir -p -- "$(dirname -- "$dest")"
  ((++id))
  if [[ -e $dest || -L $dest ]]; then mv -- "$dest" "$backup/$id"; fi
  printf '%s\0%s\0' "$id" "$dest" >> "$backup/manifest"
  cp -a -- "$src" "$dest"
}
put "$stage/icons/Fern" "$data/icons/Fern"
if (( icons )); then echo 'Select Fern in System Settings → Icons.'; exit 0; fi
for item in plasma/desktoptheme/aeryn-blossom icons/BlossomUI themes/AerynBlossom; do
  put "$stage/$item" "$data/$item"
done
cursor=$stage/icons/Bibata-Blossom-Black
for base in "$data/icons" "$HOME/.icons" /usr/local/share/icons /usr/share/icons; do
  src=$base/Bibata-Modern-Classic/cursors
  [[ -f $src/fd_double_arrow && -f $src/bd_double_arrow &&
     -f $src/sb_h_double_arrow && -f $src/sb_v_double_arrow ]] || continue
  for link in "$cursor"/cursors/*; do
    ln -sfn "$src/$(basename "$(readlink "$link")")" "$link"
  done
  put "$cursor" "$data/icons/Bibata-Blossom-Black"
  break
done
put color-schemes/AerynFernCharcoal.colors "$data/color-schemes/AerynFernCharcoal.colors"
put extras/pewter.png "$data/fern/pewter.png"
if (( dolphin )); then put extras/dolphinui.rc "$data/kxmlgui5/dolphin/dolphinui.rc"; fi
if (( terminal )); then
  for item in 'konsole/Aeryn Charcoal.profile' konsole/AerynCharcoal.colorscheme; do put "$item" "$data/$item"; done
  put fastfetch/config.jsonc "$config/fastfetch/config.jsonc"
  put fastfetch/fern.txt "$HOME/.config/fastfetch/fern.txt"
  put fern.bash "$config/fern/fern.bash"
fi
trap - ERR INT TERM
echo 'Open System Settings → Colors & Themes. Choose Aeryn Fern Charcoal, Aeryn Blossom and Fern.'
echo 'See README.md for the panel and terminal. To restore files: bash install.sh --undo'
