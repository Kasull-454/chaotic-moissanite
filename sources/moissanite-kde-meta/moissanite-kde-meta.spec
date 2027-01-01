# Metapackage: no files of its own, it pulls in Moissanite's KDE Plasma pieces
# that are not part of Chiyuki (those are in chiyuki-kde-meta): the widgets,
# Moissanite Tuner and the SiC tools. When a new one is added, add it here and
# bump Version.

Name:           moissanite-kde-meta
Version:        8
Release:        1%{?dist}
Summary:        Moissanite's KDE Plasma 6 widgets, extras and tools

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# quick-settings popup and application launcher widgets
Requires:       moissanite-hud
Requires:       moissanite-launcher
# task manager widget
Requires:       fancytasksng
# GNOME-style virtual desktop pager
Requires:       plasma-gnome-pager
# updates the widgets installed from the KDE Store
Requires:       plasmoid-updater
# KWin script to tile windows with the mouse
Requires:       mousetiler
# cursor theme
Requires:       layan-cursor-theme
# the system's ujust recipes and scripts
Requires:       moissanite-tuner
# SiC-tty, StratoTanker
Requires:       sic-tools

# it was called chiyuki-plasma; chiyuki-decoration is now in chiyuki-kde-meta
Obsoletes:      chiyuki-plasma < 8
Provides:       chiyuki-plasma = %{version}-%{release}
# it replaces the two metapackages it was split into before
Obsoletes:      chiyuki-plasma-themes < 2
Obsoletes:      chiyuki-plasma-extra < 2
# and blackbird-plasma, whose packages are now here and in sic-tools
Obsoletes:      blackbird-plasma < 2

%description
A metapackage that installs Moissanite's KDE Plasma 6 pieces that are not part
of Chiyuki: the Moissanite HUD, Moissanite Launcher, Fancy Tasks NG and Plasma
Gnome Pager widgets, plasmoid-updater to keep KDE Store widgets up to date,
the Mouse Tiler KWin script, the Layan cursor theme, Moissanite Tuner and the
SiC tools. The Chiyuki look (window decoration and effects) is in
chiyuki-kde-meta. It contains no files and changes no settings. Removing it
leaves the packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Fri Jan 01 2027 Kasull-454 - 8-1
- Renamed from chiyuki-plasma: the pieces not part of Chiyuki
- chiyuki-decoration moves to chiyuki-kde-meta
- Add moissanite-tuner and sic-tools

* Mon Dec 28 2026 Kasull-454 - 7-1
- blackbird-launcher is now moissanite-launcher

* Sun Dec 27 2026 Kasull-454 - 6-1
- blackbird-hud is now moissanite-hud

* Thu Dec 24 2026 Kasull-454 - 5-1
- Add plasmoid-updater

* Fri Dec 11 2026 Kasull-454 - 4-1
- Add fancytasksng

* Fri Dec 11 2026 Kasull-454 - 3-1
- Add blackbird-hud and blackbird-launcher; replaces blackbird-plasma

* Fri Dec 11 2026 Kasull-454 - 2-1
- Add plasma-gnome-pager

* Fri Dec 11 2026 Kasull-454 - 1-1
- First package: chiyuki-decoration, layan-cursor-theme, mousetiler; replaces
  chiyuki-plasma-themes and chiyuki-plasma-extra
