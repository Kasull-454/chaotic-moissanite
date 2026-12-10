# Metapackage: no files of its own, it pulls in the BlackBird pieces for
# KDE Plasma. When a new BlackBird package is added, add it here and bump
# Version.

Name:           blackbird-plasma
Version:        1
Release:        1%{?dist}
Summary:        The BlackBird additions for KDE Plasma 6

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

Requires:       sic-blackbird-beauty
Requires:       blackbird-hud
Requires:       blackbird-launcher

%description
A metapackage that installs the BlackBird additions for KDE Plasma 6:
BlackBird Beauty (icon theme combiner), BlackBird HUD (quick-settings popup)
and BlackBird Launcher (search-first application launcher). It contains no
files; removing it leaves the packages installed.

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
- First package: sic-blackbird-beauty, blackbird-hud, blackbird-launcher
