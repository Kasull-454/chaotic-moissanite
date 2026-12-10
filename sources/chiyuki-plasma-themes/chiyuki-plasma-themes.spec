# Metapackage: no files of its own, it pulls in the pieces of the Chiyuki
# look for KDE Plasma. When a new one is added, add it here and bump Version.

Name:           chiyuki-plasma-themes
Version:        1
Release:        1%{?dist}
Summary:        The Chiyuki look for KDE Plasma 6: window decoration and cursors

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# KWin window decoration (MyGOterial)
Requires:       chiyuki-decoration
# cursor theme
Requires:       layan-cursor-theme

%description
A metapackage that installs the pieces of the Chiyuki look for KDE Plasma 6:
the chiyuki-decoration KWin window decoration (MyGOterial) and the Layan
cursor theme. It contains no files and changes no settings: choose the
decoration and the cursors in System Settings. Removing it leaves the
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
* Thu Dec 10 2026 Kasull-454 - 1-1
- First package: chiyuki-decoration, layan-cursor-theme
