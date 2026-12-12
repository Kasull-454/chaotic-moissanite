# Metapackage: no files of its own, it pulls in CachyOS's scheduler and
# process tuning tools from another COPR, bieszczaders/kernel-cachyos-addons
# (https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-addons/).
#
# That repository must be enabled where this is installed (in the image
# recipe, before this package): the names below are looked up at install
# time, and COPR does not check them when it builds this. When a package is
# added or removed, change it here and bump Version.

Name:           moissanite-cachy-meta
Version:        1
Release:        1%{?dist}
Summary:        CachyOS sched_ext schedulers and ananicy-cpp for Moissanite

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# sched_ext schedulers (scx_lavd, scx_bpfland, scx_rusty...)
Requires:       scx-scheds
# scx_loader and the tools to switch schedulers
Requires:       scx-tools
# graphical scheduler manager
Requires:       scx-manager
# process priority daemon
Requires:       ananicy-cpp
# CachyOS's rules for it
Requires:       cachyos-ananicy-rules

%description
A metapackage that installs CachyOS's sched_ext schedulers with their tools
and manager, and ananicy-cpp with CachyOS's rules, from the
bieszczaders/kernel-cachyos-addons COPR. It contains no files and changes no
settings: the services still have to be enabled. The schedulers need a
kernel with sched_ext. The repository must be enabled; removing this leaves
the packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Sat Dec 12 2026 Kasull-454 - 1-1
- First package: scx-scheds, scx-tools, scx-manager, ananicy-cpp,
  cachyos-ananicy-rules
