# Chiyuki MakeUp: a Go app (MyGo, libchiyuki), GTK 3 loaded at run time
# through purego, so the libraries it needs are listed by hand below.
#
# Sources:
#   0  a snapshot of the main branch (there are no tags yet)
#   1  the Go modules (vendor/), so the build needs no network, made from the
#      same commit with:
#        go mod vendor
#        tar --sort=name --owner=0 --group=0 --numeric-owner \
#            -cJf chiyuki-makeup-%%{shortcommit}-vendor.tar.xz vendor
#      and published as an asset of this repository's release
#      vendor-chiyuki-makeup-%%{shortcommit}. Make it again for every new
#      commit that changes go.mod.
%global commit      7c57e98de869711b08af289797a40b9a221ed801
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20270102
%global debug_package %{nil}
%global goipath     github.com/egoist/mygo

Name:           chiyuki-makeup
# no version in the code yet
Version:        0.0.1
Release:        0.2.%{snapdate}git%{shortcommit}%{?dist}
Summary:        Editor of the common look of the Chiyuki (libchiyuki) apps

# Chiyuki MakeUp, MyGo, libchiyuki: MIT; the Go modules: purego Apache-2.0,
# godbus BSD-2-Clause, golang.org/x/* BSD-3-Clause,
# go-text/typesetting Unlicense OR BSD-3-Clause
License:        MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND (Unlicense OR BSD-3-Clause)
URL:            https://github.com/Kasull-454/chiyuki-makeup
Source0:        %{url}/archive/%{commit}/chiyuki-makeup-%{shortcommit}.tar.gz
Source1:        https://github.com/Kasull-454/chaotic-moissanite/releases/download/vendor-chiyuki-makeup-%{shortcommit}/chiyuki-makeup-%{shortcommit}-vendor.tar.xz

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
# the window buttons and the menu in Plasma's Global Menu, on Wayland (libchiyuki)
Requires:       libwayland-client.so.0()(64bit)
Requires:       hicolor-icon-theme

%description
Chiyuki MakeUp edits the common look of the Chiyuki apps, the Go apps made
with libchiyuki and kiriGO for KDE Plasma 6 (SiC-tty, StratoTanker, Moissanite
Tuner...): style, transparency, button size, icons, window buttons and the
global menu, for every app or for one. It reads and writes
~/.config/chiyukiappsrc, which all of them follow, and the open apps follow
the changes at once.

Personal-use app, Italian only, written mostly by an AI model.

%prep
%autosetup -n chiyuki-makeup-%{commit}
tar -xJf %{SOURCE1}

%build
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
go build -trimpath -buildmode=pie \
    -ldflags "-s -w -B 0x$(head -c20 /dev/urandom | od -An -tx1 | tr -d ' \n') \
      -X '%{goipath}.production=1' \
      -X '%{goipath}.packageName=Chiyuki MakeUp' \
      -X '%{goipath}.packageVersion=%{version}' \
      -X '%{goipath}.packageIdentifier=chiyuki-makeup'" \
    -o %{name} .

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}
# a PNG: Qt SVG (Plasma's menu) does not draw the SVG's mask and filter
install -Dpm 0644 icons/chiyuki-makeup-256.png \
    %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{name}.png
desktop-file-install --dir=%{buildroot}%{_datadir}/applications %{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
go test ./...

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

%changelog
* Sat Jan 02 2027 Kasull-454 - 0.0.1-0.2.20270102git7c57e98d
- Snapshot 7c57e98d: libchiyuki v0.5.11; kde.SetAppID before the first
  window

* Fri Jan 01 2027 Kasull-454 - 0.0.1-0.1.20270101git9db90f4a
- First package: snapshot of the main branch
