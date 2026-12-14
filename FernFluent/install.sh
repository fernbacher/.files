#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
[[ $EUID != 0 ]] || { echo 'Run as your Steam user.' >&2; exit 1; }
if (( $# > 1 )); then echo 'Usage: bash install.sh [--check]' >&2; exit 2; fi
case ${1:-} in
  ''|--check) ;;
  *) echo 'Usage: bash install.sh [--check]' >&2; exit 2 ;;
esac
steam=${STEAM_ROOT:-"$HOME/.local/share/Steam"}
if [[ -z ${STEAM_ROOT:-} && ! -d $steam/millennium && -d $HOME/.steam/steam/millennium ]]; then
  steam=$HOME/.steam/steam
fi
[[ $steam == /* && -d $steam/millennium ]] || {
  echo 'Install Millennium and start Steam once, or set STEAM_ROOT to your absolute Steam path.' >&2
  exit 1
}
themes=$steam/millennium/themes
dest=$themes/FernFluent
for file in skin.json rail.js pages.js rail.css options/*.css; do
  [[ -s $file ]] || { echo "Missing $file" >&2; exit 1; }
done
while IFS= read -r file; do
  [[ -s $file ]] || { echo "Missing $file referenced by skin.json" >&2; exit 1; }
done < <(grep -oE '"(options/)?[[:alnum:]_.-]+\.(css|js)"' skin.json | tr -d '"')
if [[ -d $dest && $dest -ef . ]]; then echo 'Already in the Steam themes folder.'; exit 0; fi
echo "Destination: $dest"
if [[ ${1:-} == --check ]]; then exit 0; fi
mkdir -p -- "$themes"
stage=$(mktemp -d "$themes/.fern.XXXXXXXX")
backup=
cleanup() {
  if [[ -n $backup && ! -e $dest && ! -L $dest ]] &&
     [[ -e $backup/FernFluent || -L $backup/FernFluent ]]; then
    mv -T -- "$backup/FernFluent" "$dest"
  fi
  rm -rf -- "$stage"
}
trap cleanup EXIT
trap 'exit 1' INT TERM
mkdir "$stage/FernFluent"
cp -R -- skin.json ./*.css ./*.js options "$stage/FernFluent/"
if [[ -e $dest || -L $dest ]]; then
  backup=$(mktemp -d "$steam/millennium/fern-backup.XXXXXXXX")
  mv -T -- "$dest" "$backup/FernFluent"
  echo "Previous theme: $backup/FernFluent"
fi
mv -T -- "$stage/FernFluent" "$dest"
echo 'Start Steam and choose Fern Fluent in Millennium.'
