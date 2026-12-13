# Fern

Warm charcoal, pewter and a little taupe. My aerynOS desktop on KDE Plasma 6.

![Fern desktop](screenshots/desktop.jpg)

![Konsole and Fastfetch](screenshots/terminal.png)

| Dolphin | Plasma colors |
|---|---|
| ![Dolphin](screenshots/files.png) | ![Colors](screenshots/colors.png) |

![Floating panel](screenshots/panel.png)

## Install

Download the ZIP, extract it and open a terminal in the folder. Run as your normal user with Bash and GNU tar.

```bash
bash install.sh --terminal
```

Leave off `--terminal` to skip Konsole and Fastfetch. The script installs files in your home directory and backs up matching files. It leaves theme selection to you.

In **System Settings → Colors & Themes**, choose:

| Setting | Theme |
|---|---|
| Colors | Aeryn Fern Charcoal |
| Plasma Style | Aeryn Blossom |
| Icons | BlossomUI |
| GTK application style | AerynBlossom |
| Cursors | Bibata Blossom Black (skipped unless Bibata Modern Classic is already installed) |

Reopen System Settings if the themes aren't listed. The screenshots use the **BlossomUI Qt 6 application style** and **Klassy** window decorations, installed separately. Breeze also works. The files target Plasma 6; package names and theme menus vary by distro.

## Desktop

On aerynOS, select `/usr/share/backgrounds/aerynos/MonocrhomeFern.jpg` as the wallpaper. Set a floating bottom panel to **46 px** with adaptive opacity. Right-click the launcher, open its settings and pick `~/.local/share/fern/pewter.png` as the icon.

For the optional Dolphin toolbar, close Dolphin and save a copy of your existing `~/.local/share/kxmlgui5/dolphin/dolphinui.rc` before copying `extras/dolphinui.rc` there.

## Terminal

Install Konsole and Fastfetch. In Konsole → Settings → Manage Profiles, set **Aeryn Charcoal** as default. Hide the menu and toolbars, or launch `konsole --hide-menubar --hide-toolbars`.

For the two-line Bash prompt and automatic Fastfetch, add this line once at the end of `~/.bashrc`:

```bash
source "${XDG_CONFIG_HOME:-$HOME/.config}/fern/fern.bash"
```

Open a new Konsole window at least 72 columns wide.

## Undo

Select your previous themes and profile, remove the Bash line and restore any manual panel or Dolphin changes. Run `bash install.sh --undo` once per install, newest first. Backups live in `~/.local/state/fern/` by default.

## Credits

[aerynOS](https://aerynos.com/) for the wallpaper and logo. The wallpaper is part of the distro. [BlossomOS](https://blossomos.org/) for BlossomUI, [Bibata](https://github.com/ful1e5/Bibata_Cursor) for the cursor base, [Klassy](https://github.com/paulmcauley/klassy) for the decorations and KDE for Breeze.

The Plasma and GTK colors are modified, and icon aliases were adjusted for KDE. `assets.tar.gz` preserves the theme symlinks. See [Blossom credits](Blossom.md), [GPL v2](COPYING) and `extras/gtk-source.zip` for upstream GTK Sass and its LGPL license. Original names and marks belong to their owners.
