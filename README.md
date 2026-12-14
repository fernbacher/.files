# Fern

My aerynOS desktop on KDE Plasma 6. Warm charcoal, pewter folders and a little sage in the terminal.

![Dolphin and Konsole on the aerynOS fern wallpaper](screenshots/workspace.jpg)

[Clean desktop](screenshots/desktop.jpg) · [Icons](#fern-icons) · [Panel](#desktop) · [Terminal](#terminal) · [Helium](#helium) · [Steam](#steam) · [Undo](#undo)

## Install

Choose **Code → Download ZIP**, extract it and open a terminal next to `install.sh`. Run as your desktop user. Requires Bash, GNU coreutils, GNU tar, gzip, grep and sed.

```bash
bash install.sh --check
bash install.sh
```

The installer adds the themes and panel template. Select **System Settings → Colors & Themes → Global Theme → Fern**. Add the panel separately if you want it.

For the setup pictured above, close Dolphin and run this **instead of** the second command:

```bash
bash install.sh --terminal --dolphin --gtk4 --session
```

Select the [Konsole profile](#terminal) and [wallpaper](#desktop) afterwards. Add `--helium` for the browser or replace `--gtk4` with `--flatpak` for sandboxed apps. Read the sharing details below first.

| Other options | Command |
|---|---|
| Fern icons only | `bash install.sh --icons` |
| Add GTK and Flatpak support to an existing setup | `bash install.sh --flatpak-only` |
| Check the full package without installing | `bash install.sh --terminal --dolphin --flatpak --helium --session --check` |

`--session` selects the Fern splash and, on aerynOS, the fern lock wallpaper. Requires `kwriteconfig6`. Omit it to keep both current settings. Undo restores the saved splash and lock configuration files, including any lock preferences from the time of installation.

### GTK and Flatpak

`--gtk4` adds Fern's dark colors and window controls to GTK 4 and libadwaita. It imports `fern-gtk4.css` from `~/.config/gtk-4.0/gtk.css`. Choose dark mode and reopen your apps. If Plasma rewrites `gtk.css`, add `@import 'fern-gtk4.css';` again. Sandboxed apps may use their own style.

`--flatpak` requires Flatpak and includes `--gtk4`. It adds a GTK 3 palette and shares `~/.config/gtk-3.0` and `~/.config/gtk-4.0` **read-only with all current and future Flatpaks**, including non-GTK apps. This includes GTK bookmarks and settings. Use `--gtk4` instead to skip sharing.

Restart apps after installation. Shared folders take precedence over app-local GTK files without deleting them. Existing explicit permissions for these folders are preserved. App permissions, bundled themes and custom widgets can affect the result. If Plasma resets GTK 3 colors, restore `@import 'fern-gtk3.css';` in `~/.config/gtk-3.0/gtk.css`. Run `bash install.sh --undo` to undo the most recent install.

![GTK 3, GTK 4 and libadwaita previews](screenshots/gtk.png)

You can use `--terminal` and `--dolphin` independently. To update, run the same command from a fresh download. Restart open apps or sign out and back in if Plasma still shows old icons.

## Apply

The [global theme](plasma/look-and-feel/org.fern.desktop) includes a splash and uses Breeze when the installer can't find BlossomUI or Klassy in standard plugin locations. To keep your existing splash, omit `--session` and select individual components instead.

| Global Theme | Colors |
|---|---|
| ![Fern in the Global Theme picker](screenshots/global-theme.png) | ![Aeryn Fern Charcoal](screenshots/colors.png) |

Individual settings:

| Setting | Theme |
|---|---|
| Colors | Aeryn Fern Charcoal |
| Plasma Style | Aeryn Blossom |
| Icons | Fern (BlossomUI fallback) |
| GTK application style | AerynBlossom |
| Cursors | Bibata Blossom Black (skipped unless Bibata Modern Classic is already installed) |

The screenshots use the [BlossomUI Qt 6 application style](https://dev.blossomos.org/blossom/os/desktop-theme) and [Klassy](https://github.com/paulmcauley/klassy) window decorations, installed separately. Breeze also works. Package names and theme menus vary by distro.

## Fern icons

466 SVG names across 196 distinct designs, including all 72 System Settings icon names on the tested aerynOS installation.

![Fern System Settings icons](screenshots/settings-icons.png)

![A selection of Fern folders, applications, file types and toolbar icons](screenshots/icons.png)

Pewter folders, muted app colors and fine toolbar outlines. To install just the icons, open **System Settings → Icons → Install from File** and select `fern-icons.tar.gz`. Choose Fern. It falls back to BlossomUI and Breeze for missing artwork.

To edit the artwork, change `fern-icons.py` and run `python3 fern-icons.py Fern` in a directory without an existing `Fern` folder. Repack with `tar -czf fern-icons.tar.gz Fern`.

## Desktop

![Floating panel with the thin Peek at Desktop line](screenshots/panel.png)

[Dolphin at full size](screenshots/files.png) · [Splash preview](plasma/look-and-feel/org.fern.desktop/contents/previews/splash.png)

For the thin line at the right edge, configure **Peek at Desktop** and choose the `fern-peek` icon from the Fern theme.

In desktop edit mode, choose **Add Panel → Fern Panel** once. This adds a new 48 px floating panel, using the bottom edge if free. Move it in edit mode or remove it there to undo. The [panel script](plasma/layout-templates/org.fern.panel/contents/layout.js) includes [noKara](https://github.com/n3thshan/nokara) when installed. To keep your own panel, set the launcher icon to `~/.local/share/fern/pewter.png`.

On aerynOS, select `/usr/share/backgrounds/aerynos/MonocrhomeFern.jpg` as the wallpaper. For **Plasma Login**, open `kcmshell6 kcm_plasmalogin`, choose **Configure Appearance** and select that same system image. **Apply Plasma Settings** lets you review which desktop settings to copy. Authorize the system-wide change there. Use the same page to revert it; the user installer doesn't manage the greeter.

## Terminal

![Konsole and Fastfetch](screenshots/terminal.png)

Install Konsole and Fastfetch. In Konsole → Settings → Manage Profiles, set **Aeryn Charcoal** as default. Hide the menu and toolbars, or launch `konsole --hide-menubar --hide-toolbars`.

For the two-line Bash prompt and automatic Fastfetch, add this line once at the end of `~/.bashrc`:

```bash
[[ -r ${XDG_CONFIG_HOME:-$HOME/.config}/fern/fern.bash ]] && source "${XDG_CONFIG_HOME:-$HOME/.config}/fern/fern.bash"
```

Open a new Konsole window at least 72 columns wide.

## Helium

![Fern for Helium — new tab](screenshots/helium.png)

Quit Helium before using `--helium`. The installer starts native Helium once to load the [color theme](helium/manifest.json). Tested with Helium 0.23.1.1 on Linux. To switch back, choose Qt under **Settings → Appearance**.

## Steam

![Fern Fluent — Steam Library, sidebar and window controls](screenshots/steam.png)

The [Fern Fluent source](FernFluent/) and [Steam installer](FernFluent/install.sh) are separate from the desktop setup.

Install [Millennium](https://docs.steambrew.app/users/getting-started/installation) for native Linux Steam, start Steam once, then exit it. From the repository root run:

```bash
bash FernFluent/install.sh
```

The script copies local theme files into `~/.local/share/Steam/millennium/themes/FernFluent` and backs up any previous version. Use `--check` to preview the destination or set `STEAM_ROOT` for a custom Steam path.

Start Steam, select **Fern Fluent** in Millennium’s theme settings and reload when prompted. Enable theme scripts for extra sidebar shortcuts and review meters.

Steam updates can change the layout. To uninstall, switch to the default theme and remove the `FernFluent` folder.

## Undo

Select your previous themes and profile, remove the Bash line and restore any manual panel changes. From the extracted folder run:

```bash
bash install.sh --undo
```

Each run undoes one install, newest first. Previous files and removed copies are kept in `~/.local/state/fern/` by default.

## Credits

[aerynOS](https://aerynos.com/) for the wallpaper and logo. The wallpaper is part of the distro. [BlossomOS](https://blossomos.org/) for BlossomUI, [Bibata](https://github.com/ful1e5/Bibata_Cursor) for the cursor base, [Klassy](https://github.com/paulmcauley/klassy) for the decorations and KDE for Breeze.

The Plasma and GTK colors are modified, and icon aliases were adjusted for KDE. `assets.tar.gz` preserves the theme symlinks. See [Blossom credits](Blossom.md), [GPL v2](COPYING) and `extras/gtk-source.zip` for upstream GTK Sass and its LGPL license. Original names and marks belong to their owners.
