#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
data=${XDG_DATA_HOME:-$HOME/.local/share}
config=${XDG_CONFIG_HOME:-$HOME/.config}
state=${XDG_STATE_HOME:-$HOME/.local/state}/fern
[[ $EUID != 0 ]] || { echo "Run as your desktop user."; exit 1; }
case ${1:-install} in
  install|--terminal|--undo) ;;
  *) echo 'Usage: bash install.sh [--terminal|--undo]'; exit 2 ;;
esac
mkdir -p "$state"
if [[ ${1:-} == --undo ]]; then
  [[ -s $state/current ]] || { echo 'No installation to undo.'; exit 1; }
  backup=$(<"$state/current")
  while IFS= read -r -d '' id && IFS= read -r -d '' path; do
    [[ -e $path || -L $path ]] && mv -- "$path" "$backup/removed-$id"
    if [[ -e $backup/$id || -L $backup/$id ]]; then
      mv -- "$backup/$id" "$path"
    fi
  done < "$backup/manifest"
  if [[ -f $backup/previous ]]; then
    mv "$backup/previous" "$state/current"
  else
    rm "$state/current"
  fi
  echo "Restored files. Removed copies: $backup"
  exit
fi

stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
tar -xzf assets.tar.gz -C "$stage"
backup=$(mktemp -d "$state/install.XXXXXXXX")
touch "$backup/manifest"
if [[ -f $state/current ]]; then cp "$state/current" "$backup/previous"; fi
printf '%s\n' "$backup" > "$state/current"
echo "Backup: $backup"
id=0
put() {
  local src=$1 dest=$2
  mkdir -p -- "$(dirname -- "$dest")"
  ((++id))
  if [[ -e $dest || -L $dest ]]; then mv -- "$dest" "$backup/$id"; fi
  printf '%s\0%s\0' "$id" "$dest" >> "$backup/manifest"
  cp -a -- "$src" "$dest"
}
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
if [[ ${1:-} == --terminal ]]; then
  for item in konsole/*; do put "$item" "$data/$item"; done
  put fastfetch/config.jsonc "$config/fastfetch/config.jsonc"
  put fastfetch/fern.txt "$HOME/.config/fastfetch/fern.txt"
  put fern.bash "$config/fern/fern.bash"
fi
echo 'Files installed. See README.md to select the themes.'
