# Metapackage: no files of its own, it pulls in the SiC tools. When a new
# one is added, add it here and bump Version.

Name:           sic-tools
Version:        1
Release:        1%{?dist}
Summary:        The SiC tools for Fedora: SiC-tty and StratoTanker

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

Requires:       sic-tty
Requires:       stratotanker

%description
A metapackage that installs the SiC tools: SiC-tty (terminal with side tabs,
SSH and distrobox) and StratoTanker (application manager for Fedora atomic
desktops). It contains no files; removing it leaves the packages installed.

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
- First package: sic-tty, stratotanker
