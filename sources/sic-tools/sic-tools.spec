# Metapackage: no files of its own, it pulls in the SiC tools. When a new
# one is added, add it here and bump Version.

Name:           sic-tools
Version:        5
Release:        1%{?dist}
Summary:        The SiC tools for Fedora: SiC-tty, StratoTanker and Moissanite Tuner

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

Requires:       sic-tty
Requires:       sic-stratotanker
# BlackBird Beauty, dalla versione 0.2.0 (interfaccia kiriGO), si installa come Flatpak
# (dev.moissanite.sicblackbirdbeauty, manifest in flatpak/ del suo repo), non più da qui.
#Requires:       sic-blackbird-beauty
Requires:       moissanite-tuner

%description
A metapackage that installs the SiC tools: SiC-tty (terminal with side tabs,
SSH and distrobox), StratoTanker (application manager for Fedora atomic
desktops) and Moissanite Tuner (browses and runs the system's ujust recipes
and scripts). BlackBird Beauty is installed as a Flatpak instead.
It contains no files; removing it leaves the packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Sat Dec 26 2026 Kasull-454 - 5-1
- Drop sic-blackbird-beauty: from 0.2.0 it is installed as a Flatpak

* Thu Dec 24 2026 Kasull-454 - 4-1
- Add moissanite-tuner

* Fri Dec 11 2026 Kasull-454 - 3-1
- stratotanker is now sic-stratotanker

* Fri Dec 11 2026 Kasull-454 - 2-1
- Add sic-blackbird-beauty

* Thu Dec 10 2026 Kasull-454 - 1-1
- First package: sic-tty, stratotanker
