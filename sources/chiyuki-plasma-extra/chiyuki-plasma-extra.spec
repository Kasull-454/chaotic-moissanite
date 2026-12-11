# Metapackage: no files of its own, it pulls in the extras of the Chiyuki
# desktop for KDE Plasma. When a new one is added, add it here and bump Version.

Name:           chiyuki-plasma-extra
Version:        1
Release:        1%{?dist}
Summary:        Extras for the Chiyuki KDE Plasma 6 desktop

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# KWin script to tile windows with the mouse
Requires:       mousetiler

%description
A metapackage that installs the extras of the Chiyuki desktop for KDE
Plasma 6: for now, the Mouse Tiler KWin script. It contains no files and
changes no settings: enable the script in System Settings. Removing it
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
* Fri Dec 11 2026 Kasull-454 - 1-1
- First package: mousetiler
