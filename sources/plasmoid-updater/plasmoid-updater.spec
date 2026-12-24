# plasmoid-updater, built from source.
#
# Sources:
#   0  the v%%{version} tag from GitHub
#   1  the Rust crates (vendor/), so the build needs no network, made from
#      the same tag with:
#        cargo vendor --locked vendor
#        tar -cJf plasmoid-updater-%%{version}-vendor.tar.xz vendor
#      and published as an asset of this repository's release
#      vendor-plasmoid-updater-%%{version}. Make it again for every new version.

Name:           plasmoid-updater
Version:        0.2.1
Release:        1%{?dist}
Summary:        Command line updater for KDE Plasma 6 widgets from the KDE Store

# plasmoid-updater: GPL-3.0-or-later; the crates linked into it (222 of the
# 330 vendored, December 2026):
License:        GPL-3.0-or-later AND MIT AND Apache-2.0 AND Unicode-3.0 AND MPL-2.0 AND ISC AND BSD-3-Clause AND (MIT OR Apache-2.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (MIT OR Apache-2.0 OR Zlib) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (Unlicense OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)
URL:            https://github.com/uwuclxdy/plasmoid-updater
Source0:        %{url}/archive/v%{version}/plasmoid-updater-%{version}.tar.gz
Source1:        https://github.com/Kasull-454/chaotic-moissanite/releases/download/vendor-plasmoid-updater-%{version}/plasmoid-updater-%{version}-vendor.tar.xz

BuildRequires:  cargo-rpm-macros >= 26
# edition 2024
BuildRequires:  rust >= 1.85
# aws-lc-sys builds its C crypto library
BuildRequires:  gcc
BuildRequires:  cmake

# the commands it runs: kpackagetool6 installs the widgets, bsdtar unpacks
# the downloads, systemctl restarts plasmashell, systemd-inhibit keeps the
# system awake during an update; which and getent find users and programs
Requires:       kf6-kpackage
Requires:       bsdtar
Requires:       systemd
Requires:       which
Requires:       glibc-common
Requires:       plasma-workspace
# only to update widgets installed for all users
Recommends:     sudo

%description
plasmoid-updater checks the KDE Plasma 6 widgets, themes and other KDE Store
content installed for the user (or system-wide) and updates them from the
KDE Store, from the command line: everything at once, or chosen from a list.

%prep
%autosetup -n plasmoid-updater-%{version}
tar -xJf %{SOURCE1}
%cargo_prep -v vendor

%build
%cargo_build
%cargo_vendor_manifest

%install
install -Dpm 0755 target/rpm/plasmoid-updater %{buildroot}%{_bindir}/plasmoid-updater

%check
# the library's and the program's own tests; the ones that need the KDE Store
# or a desktop session are left out, there being no network in the build
%cargo_test -- --workspace --lib --bins

%files
%license LICENSE
%license cargo-vendor.txt
%doc README.md
%{_bindir}/plasmoid-updater

%changelog
* Thu Dec 24 2026 Kasull-454 - 0.2.1-1
- First package: plasmoid-updater 0.2.1, built from source
