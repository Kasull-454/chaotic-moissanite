# Metapackage: no files of its own, it pulls in the pieces of the Chiyuki
# desktop for KDE Plasma. When a new one is added, add it here and bump Version.

Name:           chiyuki-plasma
Version:        1
Release:        1%{?dist}
Summary:        The Chiyuki desktop for KDE Plasma 6: decoration, cursors and extras

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# KWin window decoration (MyGOterial)
Requires:       chiyuki-decoration
# cursor theme
Requires:       layan-cursor-theme
# KWin script to tile windows with the mouse
Requires:       mousetiler

# it replaces the two metapackages it was split into before
Obsoletes:      chiyuki-plasma-themes < 2
Obsoletes:      chiyuki-plasma-extra < 2

%description
A metapackage that installs the pieces of the Chiyuki desktop for KDE
Plasma 6: the chiyuki-decoration KWin window decoration (MyGOterial), the
Layan cursor theme and the Mouse Tiler KWin script. It contains no files and
changes no settings: choose the decoration and the cursors, and enable the
script, in System Settings. Removing it leaves the packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Fri Dec 11 2026 Kasull-454 - 1-1
- First package: chiyuki-decoration, layan-cursor-theme, mousetiler; replaces
  chiyuki-plasma-themes and chiyuki-plasma-extra
