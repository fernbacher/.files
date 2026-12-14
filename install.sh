#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
data=${XDG_DATA_HOME:-$HOME/.local/share}
config=${XDG_CONFIG_HOME:-$HOME/.config}
state=${XDG_STATE_HOME:-$HOME/.local/state}/fern
[[ $EUID != 0 ]] || { echo "Run as your desktop user."; exit 1; }
usage() {
  echo 'Usage: bash install.sh [--terminal] [--dolphin] [--gtk4] [--flatpak] [--helium] [--session] [--check]'
  echo '       bash install.sh --flatpak-only [--check]  # GTK and Flatpak integration only'
  echo '       bash install.sh --icons [--check] | --undo'
  echo 'Default: install desktop themes and icons. Select them in System Settings.'
}
terminal=0 dolphin=0 icons=0 check=0 gtk4=0 sandbox=0 only=0 helium=0 session=0
for arg in "$@"; do
  case $arg in
    --terminal) terminal=1 ;;
    --session) session=1 ;;
    --helium) helium=1 ;;
    --gtk4) gtk4=1 ;;
    --flatpak) sandbox=1; gtk4=1 ;;
    --flatpak-only) sandbox=1; gtk4=1; only=1 ;;
    --dolphin) dolphin=1 ;;
    --icons) icons=1 ;;
    --check) check=1 ;;
    --undo|install) [[ $# == 1 ]] || { usage; exit 2; } ;;
    --help|-h) usage; exit 0 ;;
    *) usage; exit 2 ;;
  esac
done
if (( session && (icons || only) )); then usage; exit 2; fi
if (( icons && (terminal || dolphin || gtk4 || helium) )); then usage; exit 2; fi
if (( only && (terminal || dolphin || helium) )); then usage; exit 2; fi
for path in "$HOME" "$data" "$config" "$state"; do
  [[ $path == /* && $path != / ]] || { echo 'Use absolute home and XDG paths.' >&2; exit 1; }
done
restore() {
  local id path
  [[ -f $backup/manifest ]] || { echo 'Missing backup manifest.' >&2; exit 1; }
  while IFS= read -r -d '' id && IFS= read -r -d '' path; do
    if [[ -f $backup/global.id && $id == "$(<"$backup/global.id")" ]] &&
       ! cmp -s "$backup/global.installed" "$path"; then
      # Another tool edited permissions after installation. Keep its changes.
      if [[ -f $path && ! -L $path ]]; then
        cp -p "$path" "$backup/removed-$id"
        while read -r version; do
          sed -i -E "/^filesystems=/s|([=;])xdg-config/gtk-${version}[.]0:ro;|\\1|" "$path"
        done < "$backup/added"
      fi
      continue
    fi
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
  for item in look-and-feel/org.fern.desktop layout-templates/org.fern.panel; do
    need "plasma/$item/metadata.json"
    mkdir -p "$stage/${item%/*}"
    cp -a "plasma/$item" "$stage/$item.package"
  done
  contents=$stage/look-and-feel/org.fern.desktop.package/contents
  need "$contents/splash/Splash.qml"
  need "$contents/splash/pewter.png"
  need "$contents/defaults"
  need "$stage/layout-templates/org.fern.panel.package/contents/layout.js"
  shopt -s nullglob
  styles=("$HOME"/.local/lib/qt6/plugins/styles/*blossom*.so /usr/lib*/qt6/plugins/styles/*blossom*.so /usr/lib/*/qt6/plugins/styles/*blossom*.so)
  decorations=(/usr/lib*/qt6/plugins/org.kde.kdecoration*/org.kde.klassy.so /usr/lib/*/qt6/plugins/org.kde.kdecoration*/org.kde.klassy.so)
  shopt -u nullglob
  if (( ! ${#styles[@]} )); then sed -i 's/widgetStyle=BlossomUI/widgetStyle=Breeze/' "$contents/defaults"; fi
  if (( ! ${#decorations[@]} )); then sed -i 's/org.kde.klassy/org.kde.breeze/;s/theme=Klassy/theme=Breeze/' "$contents/defaults"; fi
fi
if (( session )); then
  command -v kwriteconfig6 >/dev/null || { echo 'Session settings require kwriteconfig6.'; exit 1; }
  wallpaper=/usr/share/backgrounds/aerynos/MonocrhomeFern.jpg
  for rc in ksplashrc kscreenlockerrc; do
    [[ ! -L $config/$rc ]] || { echo "Linked configuration: $rc"; exit 1; }
    if [[ -f $config/$rc ]]; then cp -p "$config/$rc" "$stage/$rc"; fi
  done
  kwriteconfig6 --file "$stage/ksplashrc" --group KSplash --key Theme org.fern.desktop
  if [[ -r $wallpaper ]]; then
    kwriteconfig6 --file "$stage/kscreenlockerrc" --group Greeter --key WallpaperPlugin org.kde.image
    kwriteconfig6 --file "$stage/kscreenlockerrc" --group Greeter --group Wallpaper --group org.kde.image --group General --key Image "file://$wallpaper"
  else
    echo 'aerynOS wallpaper unavailable; keeping your lock background.'
  fi
fi
if (( terminal )); then
  for file in 'konsole/Aeryn Charcoal.profile' konsole/AerynCharcoal.colorscheme fastfetch/config.jsonc fastfetch/fern.txt fern.bash; do need "$file"; done
  for app in konsole fastfetch; do
    command -v "$app" >/dev/null || echo "Optional: install $app to use the terminal setup."
  done
fi
if (( dolphin )); then need extras/dolphinui.rc; fi
if (( helium )); then
  need helium/manifest.json
  theme=$data/fern/helium
  if ! command -v helium >/dev/null; then
    echo 'Skipping browser theme: native Helium is not installed.'
    helium=0
  elif cmp -s helium/manifest.json "$theme/manifest.json"; then
    echo 'Fern for Helium already installed.'
    helium=0
  elif ! command -v pgrep >/dev/null || pgrep -u "$UID" -x helium >/dev/null; then
    echo 'Quit Helium completely before installing with --helium (requires pgrep).' >&2
    exit 1
  fi
fi
if (( gtk4 )); then
  need extras/fern-gtk4.css
  sheet=$config/gtk-4.0/gtk.css
  if [[ -L $sheet ]]; then echo "Add the Fern import manually to your linked $sheet." >&2; exit 1; fi
  : > "$stage/gtk.css"
  if [[ -f $sheet ]]; then cat "$sheet" > "$stage/gtk.css"; fi
  if ! grep -Fq "@import 'fern-gtk4.css';" "$stage/gtk.css"; then
    printf "\n@import 'fern-gtk4.css';\n" >> "$stage/gtk.css"
  fi
fi
if (( sandbox )); then
  command -v flatpak >/dev/null || { echo 'Flatpak not found. Use --gtk4 instead.' >&2; exit 1; }
  need extras/fern-gtk3.css
  sheet3=$config/gtk-3.0/gtk.css
  [[ ! -L $sheet3 ]] || { echo "Linked stylesheet: $sheet3" >&2; exit 1; }
  : > "$stage/gtk3.css"
  if [[ -f $sheet3 ]]; then cat "$sheet3" > "$stage/gtk3.css"; fi
  if ! grep -Fq "@import 'fern-gtk3.css';" "$stage/gtk3.css"; then
    printf "\n@import 'fern-gtk3.css';\n" >> "$stage/gtk3.css"
  fi
  global=${FLATPAK_USER_DIR:-$data/flatpak}/overrides/global
  [[ $global == /* && ! -L $global ]] || { echo 'Expected a regular Flatpak override path.' >&2; exit 1; }
  staged=$stage/flatpak/overrides/global
  mkdir -p "$stage/flatpak/overrides"
  if [[ -f $global ]]; then cp -p "$global" "$staged"; fi
  : > "$stage/added"
  for version in 3 4; do
    share=xdg-config/gtk-$version.0
    if [[ -f $staged ]] && grep -Eq "^filesystems=(.*;)?!?${share}(:[^;]*)?(;|$)" "$staged"; then
      echo "Keeping existing Flatpak policy for $share."
      continue
    fi
    FLATPAK_USER_DIR="$stage/flatpak" flatpak override --user --filesystem="$share:ro"
    echo "$version" >> "$stage/added"
  done
  echo 'Flatpaks get read-only access to GTK 3/4 config folders, including bookmarks.'
fi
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
if (( ! only )); then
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
if [[ ! -d $data/icons/Bibata-Blossom-Black ]]; then sed -i '/^cursorTheme=/d' "$contents/defaults"; fi
for item in look-and-feel/org.fern.desktop layout-templates/org.fern.panel; do
  put "$stage/$item.package" "$data/plasma/$item"
done
if (( session )); then
  put "$stage/ksplashrc" "$config/ksplashrc"
  if [[ -r $wallpaper ]]; then put "$stage/kscreenlockerrc" "$config/kscreenlockerrc"; fi
fi
fi
if (( gtk4 )); then
  put extras/fern-gtk4.css "$config/gtk-4.0/fern-gtk4.css"
  put "$stage/gtk.css" "$sheet"
fi
if (( sandbox )); then
  put extras/fern-gtk3.css "$config/gtk-3.0/fern-gtk3.css"
  put "$stage/gtk3.css" "$sheet3"
  if [[ -s $stage/added ]]; then
    cp "$stage/added" "$backup/added"
    cp "$staged" "$backup/global.installed"
    put "$staged" "$global"
    echo "$id" > "$backup/global.id"
  fi
fi
if (( dolphin )); then put extras/dolphinui.rc "$data/kxmlgui5/dolphin/dolphinui.rc"; fi
if (( terminal )); then
  for item in 'konsole/Aeryn Charcoal.profile' konsole/AerynCharcoal.colorscheme; do put "$item" "$data/$item"; done
  put fastfetch/config.jsonc "$config/fastfetch/config.jsonc"
  put fastfetch/fern.txt "$HOME/.config/fastfetch/fern.txt"
  put fern.bash "$config/fern/fern.bash"
fi
if (( helium )); then
  put helium/manifest.json "$theme/manifest.json"
fi
trap - ERR INT TERM
if (( helium )); then
  echo 'Starting Helium once to apply Fern.'
  nohup helium --load-extension="$theme" </dev/null >"$backup/helium.log" 2>&1 &
fi
if (( ! only )); then echo 'System Settings → Colors & Themes → Global Theme → Fern.'; fi
echo 'See README.md for the panel and terminal. To restore files: bash install.sh --undo'
