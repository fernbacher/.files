# Fern

Warm charcoal, pewter and a little taupe. My aerynOS desktop on KDE Plasma 6.

![Fern desktop](screenshots/desktop.jpg)

![Floating panel with the thin Peek at Desktop line](screenshots/panel.png)

## Steam (optional)

![Fern Fluent — Steam Library, sidebar and window controls](screenshots/steam.png)

[Download Fern Fluent](FernFluent.zip) — warm charcoal, a vertical sidebar and KDE-style window controls.

1. Install [Millennium](https://docs.steambrew.app/users/getting-started/installation) and exit Steam.
2. Extract the ZIP into `~/.local/share/Steam/millennium/themes/` on native Linux. You should have `FernFluent/skin.json` directly inside `themes/`.
3. Start Steam, select **Fern Fluent** in Millennium’s theme settings and reload when prompted. Enable theme scripts for the extra sidebar shortcuts and review meters.

Tested on Steam desktop for Linux. Steam updates can change the layout. To uninstall, switch to the default theme and remove the `FernFluent` folder.

| Dolphin | Plasma colors |
|---|---|
| ![Dolphin](screenshots/files.png) | ![Colors](screenshots/colors.png) |

![Konsole and Fastfetch](screenshots/terminal.png)

## Install

Built on aerynOS with KDE Plasma 6. Requires Bash, GNU coreutils, GNU tar and gzip. No sudo.

Choose **Code → Download ZIP**, extract it and open a terminal next to `install.sh`. Close Dolphin before installing its toolbar.

```bash
bash install.sh --terminal --dolphin
```

This installs the desktop themes, icons, Dolphin toolbar, Konsole profile and Fastfetch files for your user. Existing files at those paths are backed up. Your panel layout and shell startup files are yours to configure.

| Other options | Command |
|---|---|
| Desktop themes and icons only | `bash install.sh` |
| Fern icons only | `bash install.sh --icons` |
| Check the full package without installing | `bash install.sh --terminal --dolphin --check` |

You can use `--terminal` and `--dolphin` independently. To update, run the same command from a fresh download. Restart open apps or sign out and back in if Plasma still shows old icons.

## Apply

In **System Settings → Colors & Themes**, choose:

| Setting | Theme |
|---|---|
| Colors | Aeryn Fern Charcoal |
| Plasma Style | Aeryn Blossom |
| Icons | Fern (BlossomUI fallback) |
| GTK application style | AerynBlossom |
| Cursors | Bibata Blossom Black (skipped unless Bibata Modern Classic is already installed) |

The screenshots use the [BlossomUI Qt 6 application style](https://dev.blossomos.org/blossom/os/desktop-theme) and [Klassy](https://github.com/paulmcauley/klassy) window decorations, installed separately. Breeze also works. Package names and theme menus vary by distro.

## Fern icons

![A selection of Fern folders, applications, file types and toolbar icons](screenshots/icons.png)

Pewter folders, muted app colors and fine toolbar outlines. To install just the icons, open **System Settings → Icons → Install from File** and select `fern-icons.tar.gz`. Choose Fern. It falls back to BlossomUI and Breeze for missing artwork.

To edit the artwork, change `fern-icons.py` and run `python3 fern-icons.py Fern` in a directory without an existing `Fern` folder. Repack with `tar -czf fern-icons.tar.gz Fern`.

## Desktop

For the thin line at the right edge, configure **Peek at Desktop** and choose the `fern-peek` icon from the Fern theme.

On aerynOS, select `/usr/share/backgrounds/aerynos/MonocrhomeFern.jpg` as the wallpaper. Set a floating bottom panel to **46 px** with adaptive opacity. Right-click the launcher, open its settings and pick `~/.local/share/fern/pewter.png` as the icon.

## Terminal

Install Konsole and Fastfetch. In Konsole → Settings → Manage Profiles, set **Aeryn Charcoal** as default. Hide the menu and toolbars, or launch `konsole --hide-menubar --hide-toolbars`.

For the two-line Bash prompt and automatic Fastfetch, add this line once at the end of `~/.bashrc`:

```bash
[[ -r ${XDG_CONFIG_HOME:-$HOME/.config}/fern/fern.bash ]] && source "${XDG_CONFIG_HOME:-$HOME/.config}/fern/fern.bash"
```

Open a new Konsole window at least 72 columns wide.

## Undo

Select your previous themes and profile, remove the Bash line and restore any manual panel changes. From the extracted folder run:

```bash
bash install.sh --undo
```

Each run undoes one install, newest first. Previous files and removed copies are kept in `~/.local/state/fern/` by default.

## Credits

[aerynOS](https://aerynos.com/) for the wallpaper and logo. The wallpaper is part of the distro. [BlossomOS](https://blossomos.org/) for BlossomUI, [Bibata](https://github.com/ful1e5/Bibata_Cursor) for the cursor base, [Klassy](https://github.com/paulmcauley/klassy) for the decorations and KDE for Breeze.

The Plasma and GTK colors are modified, and icon aliases were adjusted for KDE. `assets.tar.gz` preserves the theme symlinks. See [Blossom credits](Blossom.md), [GPL v2](COPYING) and `extras/gtk-source.zip` for upstream GTK Sass and its LGPL license. Original names and marks belong to their owners.
