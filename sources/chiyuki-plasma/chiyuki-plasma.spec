# Metapackage: no files of its own, it pulls in the pieces of the Chiyuki
# desktop for KDE Plasma. When a new one is added, add it here and bump Version.

Name:           chiyuki-plasma
Version:        6
Release:        1%{?dist}
Summary:        The Chiyuki desktop for KDE Plasma 6: decoration, cursors, widgets and extras

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# KWin window decoration (MyGOterial)
Requires:       chiyuki-decoration
# cursor theme
Requires:       layan-cursor-theme
# KWin script to tile windows with the mouse
Requires:       mousetiler
# GNOME-style virtual desktop pager
Requires:       plasma-gnome-pager
# quick-settings popup and application launcher widgets
Requires:       moissanite-hud
Requires:       blackbird-launcher
# task manager widget
Requires:       fancytasksng
# updates the widgets installed from the KDE Store
Requires:       plasmoid-updater

# it replaces the two metapackages it was split into before
Obsoletes:      chiyuki-plasma-themes < 2
Obsoletes:      chiyuki-plasma-extra < 2
# and blackbird-plasma, whose packages are now here and in sic-tools
Obsoletes:      blackbird-plasma < 2

%description
A metapackage that installs the pieces of the Chiyuki desktop for KDE
Plasma 6: the chiyuki-decoration KWin window decoration (MyGOterial), the
Layan cursor theme, the Mouse Tiler KWin script, the Plasma Gnome Pager,
Moissanite HUD, BlackBird Launcher and Fancy Tasks NG widgets, and
plasmoid-updater to keep KDE Store widgets up to date. It contains no files
and changes no settings: choose the decoration and the cursors, enable the
script and add the widgets to a panel yourself. Removing it leaves the
packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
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
