# Moissanite Tuner: a Go app (MyGo), GTK 3 loaded at run time through purego,
# so the libraries it needs are listed by hand below.
#
# Sources:
#   0  a snapshot of the main branch (there are no tags yet)
#   1  the Go modules (vendor/), so the build needs no network, made from the
#      same commit with:
#        cd app && go mod vendor
#        tar --sort=name --owner=0 --group=0 --numeric-owner \
#            -cJf moissanite-tuner-%%{shortcommit}-vendor.tar.xz vendor
#      and published as an asset of this repository's release
#      vendor-moissanite-tuner-%%{shortcommit}. Make it again for every new
#      commit that changes go.mod.
%global commit      65d4c4abfcc0123f92602e60d65ea40aab676025
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20270102
%global debug_package %{nil}
%global goipath     github.com/egoist/mygo

Name:           moissanite-tuner
# mygo.json says 0.0.1
Version:        0.0.1
Release:        0.4.%{snapdate}git%{shortcommit}%{?dist}
Summary:        Browse and run the system's ujust recipes and scripts

# Moissanite Tuner, MyGo, libchiyuki: MIT; the Go modules: purego Apache-2.0,
# yaml.v3 MIT AND Apache-2.0, godbus BSD-2-Clause, golang.org/x/* BSD-3-Clause,
# go-text/typesetting Unlicense OR BSD-3-Clause
License:        MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND (Unlicense OR BSD-3-Clause)
URL:            https://github.com/Kasull-454/Moissanite-Tuner
Source0:        %{url}/archive/%{commit}/Moissanite-Tuner-%{shortcommit}.tar.gz
Source1:        https://github.com/Kasull-454/chaotic-moissanite/releases/download/vendor-moissanite-tuner-%{shortcommit}/moissanite-tuner-%{shortcommit}-vendor.tar.xz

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
# the status scripts run in bash
Requires:       bash
# the scripts open in xdg-terminal-exec's terminal, or else in Konsole
Recommends:     (xdg-terminal-exec or konsole)

%description
Moissanite Tuner gathers the system's ujust recipes and scripts in one place,
read from a configuration in yafti's format (by default
/usr/share/yafti/yafti.yml): browse them by category, search them, run them in
a terminal or switch them on and off. It works with the mouse, the keyboard or
a game controller.

Personal-use app, Italian only, written mostly by an AI model.

%prep
%autosetup -n Moissanite-Tuner-%{commit}
tar -xJf %{SOURCE1} -C app

%build
cd app
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
go build -trimpath -buildmode=pie \
    -ldflags "-s -w -B 0x$(head -c20 /dev/urandom | od -An -tx1 | tr -d ' \n') \
      -X '%{goipath}.production=1' \
      -X '%{goipath}.packageName=Moissanite Tuner' \
      -X '%{goipath}.packageVersion=%{version}' \
      -X '%{goipath}.packageIdentifier=dev.moissanite.tuner'" \
    -o %{name} .

cat > %{name}.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Moissanite Tuner
GenericName=System tweaks and scripts
GenericName[it]=Regolazioni e script del sistema
Comment=Browse and run the system's ujust recipes and scripts
Comment[it]=Regolazioni e script del sistema
Keywords=ujust;yafti;scripts;tweaks;settings;
Keywords[it]=ujust;yafti;script;regolazioni;impostazioni;
Exec=moissanite-tuner
Icon=moissanite-tuner
Terminal=false
Categories=Settings;System;
StartupNotify=true
StartupWMClass=moissanite-tuner
EOF

%install
install -Dpm 0755 app/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm 0644 app/assets/icons/icon.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
desktop-file-install --dir=%{buildroot}%{_datadir}/applications app/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
cd app
export GOFLAGS="-mod=vendor -buildvcs=false"
export GOTOOLCHAIN=local
go test ./...

%files
%license LICENSE
%doc README.md app/sample/
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

%changelog
* Sat Jan 02 2027 Kasull-454 - 0.0.1-0.4.20270102git65d4c4ab
- Snapshot 65d4c4ab: libchiyuki v0.5.11; kiriGO keeps the collapsed
  sidebar in chiyukiappsrc

* Tue Dec 29 2026 Kasull-454 - 0.0.1-0.3.20261229gitadc39445
- Snapshot adc39445: libchiyuki v0.5.7; kde.SetAppID before the first
  window, so [App][moissanite-tuner] in chiyukiappsrc applies from the start

* Mon Dec 28 2026 Kasull-454 - 0.0.1-0.2.20261228gite9db5a13
- Snapshot e9db5a13: kiriGO window with the sidebar logo, libchiyuki v0.5.4;
  the window buttons' size is written with kde.WritePref

* Thu Dec 24 2026 Kasull-454 - 0.0.1-0.1.20261224git554cc264
- First package: snapshot of the main branch
