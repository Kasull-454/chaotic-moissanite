# Chaotic-Moissanite

RPM packages for Fedora from the Moissanite project: my KDE Plasma apps (BlackBird Beauty,
SiC-tty, StratoTanker…) and some builds of third-party software, sometimes optimized for performance.

> [!WARNING]
> **Personal use.** I build these packages for my own PC. Much of the code and the specs is
> written with the help of an AI model (*AI slop*). There is no warranty and no support, and
> packages may change or disappear without notice. Use them at your own risk.

## Install

```bash
sudo dnf copr enable kasull/chaotic-moissanite
sudo dnf install ...
```

Atomic systems (Silverblue, Kinoite, Bazzite…): download the `.repo` file from the
[COPR page](https://copr.fedorainfracloud.org/coprs/kasull/chaotic-moissanite/) into
`/etc/yum.repos.d/` and use `rpm-ostree install`.

## Packages

| Package | What it is | Spec | Fedora |
| :--- | :--- | :--- | :--- |
| `chiyuki-kde-meta` | Metapackage: the Chiyuki look, the Chiyuki window decoration, the Chiyuki Eyeliner KWin effect (`chiyuki-decoration-borders`) and Chiyuki MakeUp | [spec](sources/chiyuki-kde-meta/chiyuki-kde-meta.spec) | 45+ |
| `desktop-ng-full` | Metapackage: installs the packages of the [morzilla/desktop-ng](https://copr.fedorainfracloud.org/coprs/morzilla/desktop-ng/) COPR (needs that repository enabled) | [spec](sources/desktop-ng-full/desktop-ng-full.spec) | 45+ |
| `moissanite-cachy-meta` | Metapackage: CachyOS sched_ext schedulers, scx tools and manager, ananicy-cpp and its CachyOS rules, from the [bieszczaders/kernel-cachyos-addons](https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-addons/) COPR (needs that repository enabled) | [spec](sources/moissanite-cachy-meta/moissanite-cachy-meta.spec) | 45+ |
| `moissanite-kde-meta` | Metapackage: Moissanite HUD, Moissanite Launcher, Fancy Tasks NG, Plasma Gnome Pager, plasmoid-updater, Mouse Tiler, the Layan cursors, Moissanite Tuner and the SiC tools (formerly `chiyuki-plasma`) | [spec](sources/moissanite-kde-meta/moissanite-kde-meta.spec) | 45+ |
| `sic-tools` | Metapackage: installs SiC-tty, StratoTanker and Moissanite Tuner (BlackBird Beauty is now a Flatpak) | [spec](sources/sic-tools/sic-tools.spec) | 45+ |
| | | | |
| `chiyuki-decoration` | KWin window decoration with MyGo buttons, a fork of Material without its tiling features (shown as *MyGOterial*; conflicts with `kwin-material-decoration`) | [spec](sources/chiyuki-decoration/chiyuki-decoration.spec) | 45+ |
| `chiyuki-decoration-borders` | KWin effect Chiyuki Eyeliner: rounded corners, focus ring, border and shadow drawn as part of each window (Kabochon's window look on its own; rebuilt for each KWin release; formerly `chiyuki-eyeliner`) | [spec](sources/chiyuki-decoration-borders/chiyuki-decoration-borders.spec) | 45+ |
| `chiyuki-makeup` | Chiyuki MakeUp: editor of the common look (style, transparency, icons, window buttons, menu) of the libchiyuki apps (Italian only) | [spec](sources/chiyuki-makeup/chiyuki-makeup.spec) | 45+ |
| `fancytasksng` | Fancy Tasks NG task manager widget by Vitaliy Elin, with my laptop's settings as defaults | [spec](sources/fancytasksng/fancytasksng.spec) | 45+ |
| `floorp` | Firefox-based browser, the official Floorp build repackaged (updater off) | [spec](sources/floorp/floorp.spec) | 45+ |
| `layan-cursor-theme` | Layan cursor theme by vinceliuice: dark, white and border variants | [spec](sources/layan-cursor-theme/layan-cursor-theme.spec) | 45+ |
| `moissanite-hud` | Quick-settings popup plasmoid for Plasma 6, drawn with the Plasma style (fork of Laetum Control Center; formerly `blackbird-hud`) | [spec](sources/moissanite-hud/moissanite-hud.spec) | 45+ |
| `moissanite-launcher` | Search-first application launcher plasmoid for Plasma 6, with a blurred translucent background (fork of FairyWren App Menu; formerly `blackbird-launcher`) | [spec](sources/moissanite-launcher/moissanite-launcher.spec) | 45+ |
| `moissanite-tuner` | Browse and run the system's `ujust` recipes and scripts, also with a controller (Italian only) | [spec](sources/moissanite-tuner/moissanite-tuner.spec) | 45+ |
| `mousetiler` | Mouse Tiler KWin script by rxappdev, with my laptop's settings as defaults | [spec](sources/mousetiler/mousetiler.spec) | 45+ |
| `nbfc-linux` | NoteBook FanControl, laptop fan control service; upstream's own [spec](https://github.com/nbfc-linux/nbfc-linux/blob/main/pkgbuilds/rpm/nbfc-linux.spec), updated to the current release | [spec](sources/nbfc-linux/nbfc-linux.spec) | 45+ |
| `plasma-gnome-pager` | Plasma Gnome Pager by Kenan Salar (GNOME-style desktop dots), with my laptop's settings as defaults | [spec](sources/plasma-gnome-pager/plasma-gnome-pager.spec) | 45+ |
| `plasmoid-updater` | Command line updater for KDE Store widgets by uwuclxdy, built from source (Rust, crates vendored) | [spec](sources/plasmoid-updater/plasmoid-updater.spec) | 45+ |
| `sic-blackbird-beauty` | Combines parts of icon themes into a new one, light and dark (Italian only) | [spec](sources/sic-blackbird-beauty/sic-blackbird-beauty.spec) | 45+ |
| `sic-stratotanker` | App manager for KDE Plasma on Fedora atomic desktops, in Go and kiriGO (v2; v1 was a fork of bauh) | [spec](sources/sic-stratotanker/sic-stratotanker.spec) | 45+ |
| `sic-tty` | Terminal with side tabs, SSH and distrobox | [spec](sources/sic-tty/sic-tty.spec) | 45+ |

The Go apps build offline: each release of their repository carries a `-vendor` tarball with the
Go modules, which the spec downloads as a source.

## Credits

Most third-party specs are collected and adapted from their authors' work; see
[ATTRIBUTION.md](ATTRIBUTION.md). The licenses of the packaged software are their own.
