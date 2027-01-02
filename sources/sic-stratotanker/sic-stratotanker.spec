# StratoTanker v2: a Go app in kiriGO (libchiyuki over MyGo), GTK 3 loaded at
# run time through purego, so the libraries it needs are listed by hand below.
# Version 1 (the bauh fork in Python) is in the repository's v1 branch; its
# last package was 0.10.7-0.2.20261209git4e957345.
#
# Sources:
#   0  a snapshot of the main branch (there are no tags yet); a pushed commit
#   1  the Go modules (vendor/), so the build needs no network, made from the
#      same commit with:
#        go mod vendor
#        tar --sort=name --owner=0 --group=0 --numeric-owner \
#            -cJf sic-stratotanker-%%{shortcommit}-vendor.tar.xz vendor
#      and published as an asset of this repository's release
#      vendor-sic-stratotanker-%%{shortcommit}. Make it again for every new
#      commit that changes go.mod.
%global commit      bc1c647e13fe65f239c75898ea190bb746e74daa
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20270102
%global debug_package %{nil}
%global goipath     github.com/egoist/mygo

Name:           sic-stratotanker
Version:        2.0.0
Release:        0.5.%{snapdate}git%{shortcommit}%{?dist}
Summary:        Application manager for KDE Plasma on Fedora atomic desktops

# StratoTanker v2 (with the code of glazepkg in internal/glaze): GPL-3.0;
# MyGo, libchiyuki: MIT; the Go modules: purego Apache-2.0, godbus
# BSD-2-Clause, golang.org/x/* BSD-3-Clause, go-text/typesetting Unlicense OR
# BSD-3-Clause
License:        GPL-3.0-only AND MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND (Unlicense OR BSD-3-Clause)
URL:            https://github.com/Kasull-454/sic-stratotanker
Source0:        %{url}/archive/%{commit}/sic-stratotanker-%{shortcommit}.tar.gz
Source1:        https://github.com/Kasull-454/chaotic-moissanite/releases/download/vendor-sic-stratotanker-%{shortcommit}/sic-stratotanker-%{shortcommit}-vendor.tar.xz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  golang >= 1.27.3
BuildRequires:  desktop-file-utils

# opened with dlopen, which the automatic dependencies do not see
# (both arches are 64-bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libcairo.so.2()(64bit)
Requires:       libharfbuzz.so.0()(64bit)
Requires:       libfontconfig.so.1()(64bit)
Requires:       libepoxy.so.0()(64bit)
Requires:       libEGL.so.1()(64bit)
# the window buttons, the menu in Plasma's Global Menu and the blur, on
# Wayland (libchiyuki)
Requires:       libwayland-client.so.0()(64bit)
Requires:       hicolor-icon-theme

# the tools of the package formats
Recommends:     flatpak
Recommends:     polkit
Suggests:       distrobox

# the package was called stratotanker before; the program still is
Provides:       stratotanker = %{version}-%{release}
Obsoletes:      stratotanker < 0.10.7-0.2

%description
StratoTanker is an application manager for KDE Plasma on Fedora atomic
desktops, with a window in kiriGO that follows Plasma's colours, style, icons
and window buttons. It shows what is installed and what can be updated, browses
Flathub, and installs, updates and removes Flatpak applications, rpm-ostree
layered packages, Homebrew packages, Cargo programs, KDE Store content and
ScramJet recipes, showing every command before it runs.

Version 2, rewritten in Go and still in progress: the system image update
(ujust update), AppImages and installing or removing from the KDE Store only
show their commands for now. Personal-use app, Italian only, written mostly by
an AI model.

%prep
%autosetup -n sic-stratotanker-%{commit}
tar -xJf %{SOURCE1}

%build
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
export GOWORK=off
go build -trimpath -buildmode=pie \
    -ldflags "-s -w -B 0x$(head -c20 /dev/urandom | od -An -tx1 | tr -d ' \n') \
      -X '%{goipath}.production=1' \
      -X '%{goipath}.packageName=StratoTanker' \
      -X '%{goipath}.packageVersion=%{version}' \
      -X '%{goipath}.packageIdentifier=stratotanker'" \
    -o stratotanker ./cmd/stratotanker

%install
install -Dpm 0755 stratotanker %{buildroot}%{_bindir}/stratotanker
install -Dpm 0644 data/stratotanker.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/stratotanker.svg
desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    data/stratotanker.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/stratotanker.desktop
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
export GOWORK=off
go test ./...

%files
%license LICENSE
%doc README.md docs/
%{_bindir}/stratotanker
%{_datadir}/applications/stratotanker.desktop
%{_datadir}/icons/hicolor/scalable/apps/stratotanker.svg

%changelog
* Sat Jan 02 2027 Kasull-454 - 2.0.0-0.5.20270102gitbc1c647e
- Snapshot bc1c647e: libchiyuki v0.5.11; one Aspetto section in the
  settings, kiriGO's, with the sidebar row after its own

* Tue Dec 29 2026 Kasull-454 - 2.0.0-0.4.20261229git69187f94
- Snapshot 69187f94: libchiyuki v0.5.7; kde.SetAppID before the first
  window, so [App][stratotanker] in chiyukiappsrc applies from the start

* Mon Dec 28 2026 Kasull-454 - 2.0.0-0.3.20261228git9fa27b1c
- Snapshot 9fa27b1c: libchiyuki v0.5.4

* Sat Dec 26 2026 Kasull-454 - 2.0.0-0.2.20261226gita9b0e27b
- Snapshot a9b0e27b: libchiyuki v0.5.0; the system image (ujust update) is
  always the first update

* Sat Dec 26 2026 Kasull-454 - 2.0.0-0.1.20261226git4c4b84ac
- StratoTanker v2: rewritten in Go, window in kiriGO (libchiyuki v0.4.0);
  no more bauh, bauh-tray, bauh-cli and stratotanker-tray, nor the
  conflict with bauh

* Fri Dec 11 2026 Kasull-454 - 0.10.7-0.2.20261209git4e957345
- Rename the package to sic-stratotanker (the program stays stratotanker),
  as the repository is now Kasull-454/sic-stratotanker

* Wed Dec 09 2026 Omar - 0.10.7-0.1.20261209git4e957345
- First package: snapshot of the main branch
