# Snapshot of the main branch: a pushed commit (the repository has no releases)
%global commit      d879193e40357d17e3daae4aa3c9c343670058b7
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20261230

%global plasmoid_id org.moissanite.hud

Name:           moissanite-hud
Version:        0.1.0
Release:        0.3.%{snapdate}git%{shortcommit}%{?dist}
Summary:        Quick-settings popup for KDE Plasma 6, drawn with the Plasma style

# GPL-3.0-or-later: Moissanite HUD, Laetum Control Center, Kontrol Center, Modern Weather;
# GPL-3.0-only: the Matugen page (KDE Material You Colors) and Battery & Power Graph;
# MIT: KStats, the Tailscale widget, the Meteocons icons
License:        GPL-3.0-or-later AND GPL-3.0-only AND MIT
URL:            https://github.com/Kasull-454/Moissanite-HUD
Source0:        %{url}/archive/%{commit}/Moissanite-HUD-%{shortcommit}.tar.gz

BuildArch:      noarch

# it was called BlackBird HUD (blackbird-hud, org.moissanite.blackbird.hud)
Obsoletes:      blackbird-hud < 0.1.0-0.2
Provides:       blackbird-hud = %{version}-%{release}

# a QML plasmoid: nothing to compile, and the QML imports are not seen by
# the automatic dependencies, so they are listed here by the package that
# ships each module (checked on Fedora 45)
Requires:       libplasma
Requires:       plasma-workspace
Requires:       plasma5support
Requires:       plasma-nm
Requires:       plasma-pa
Requires:       powerdevil
Requires:       libksysguard
Requires:       kf6-kirigami
Requires:       kf6-ksvg
Requires:       kf6-kcmutils
Requires:       kf6-kcoreaddons
Requires:       kf6-kitemmodels
Requires:       kf6-kiconthemes
Requires:       qt6-qtdeclarative
Requires:       qt6-qt5compat
Requires:       qt6-qtpositioning
# the Night Light, Dark Mode and Matugen tiles call these
Requires:       glib2
Requires:       kf6-kconfig

# tiles and pages that hide themselves without their backend
Recommends:     bluedevil
Recommends:     kf6-bluez-qt
Recommends:     kde-connect
Recommends:     plasma-print-manager
Recommends:     power-profiles-daemon
Recommends:     lm_sensors
# the Tailscale tile; the Matugen tile also wants the kde-matugen-colors
# service, which Fedora does not package
Suggests:       tailscale

%description
Moissanite HUD (formerly BlackBird HUD) is a quick-settings popup for KDE Plasma 6, drawn entirely with
the active Plasma style. It is the popup-only fork of SiC Control Center,
built on Laetum Control Center: Wi-Fi, Bluetooth, sound, brightness, Night
Light, VPN, hotspot, KDE Connect, clipboard and power profile tiles in four
widths, any number of custom tiles running your own commands, a notifications
tab, a performance tab (KStats), a weather banner (Modern Weather), a
Tailscale tile and the settings of KDE Matugen Colors.

Personal use, mostly written with the help of an AI model.

%prep
%autosetup -n Moissanite-HUD-%{commit}

%build
# nothing to build

%install
dest=%{buildroot}%{_datadir}/plasma/plasmoids/%{plasmoid_id}
install -d "$dest"
cp -a metadata.json contents "$dest"/
# the licenses of the bundled parts go to %%{_licensedir} (see %%files),
# not twice
find "$dest" -name 'LICENSE*' ! -path '*/meteocons/*' -delete

%check
# the folder name must be the plasmoid id, or Plasma does not load it
grep -q '"Id": "%{plasmoid_id}"' metadata.json

%files
%license LICENSE
%license contents/ui/LICENSE.tailscale contents/ui/kstats/LICENSE.kstats
%license contents/ui/matugen/LICENSE.matugen contents/ui/powergraph/LICENSE.powergraph
%license contents/ui/weather/LICENSE.weather
# the Meteocons one stays next to the icons: its name (LICENSE) is taken
%doc README.md
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/

%changelog
* Wed Dec 30 2026 Kasull-454 - 0.1.0-0.3.20261230gitd879193e
- Clipboard is a tab between Notifications and Performance, no longer a tile
- Kabochon tile: switches Kabochon and Plasma mode, › opens its settings

* Sun Dec 27 2026 Kasull-454 - 0.1.0-0.2.20261227gitb1c201c2
- Renamed from blackbird-hud: Moissanite HUD, plasmoid id org.moissanite.hud
  (add it to the panel again; its own settings go to moissanite-hudrc)
- Hidden Notifications and Clipboard widgets inside the HUD, so both can be
  turned off in the system tray; clipboard indicator on the panel button

* Thu Dec 10 2026 Kasull-454 - 0.1.0-0.1.20261210git5208e901
- First package: snapshot of the main branch
