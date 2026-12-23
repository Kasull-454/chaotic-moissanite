# Snapshot of the master branch: a pushed commit
%global commit      02c64f70a495d18e5c62bea3b4a37badda3d6aca
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20261223
# The material-decoration release the fork is based on
%global basever     26.11.19

Name:           chiyuki-decoration
Version:        %{basever}
Release:        0.7.%{snapdate}git%{shortcommit}%{?dist}
Summary:        KWin window decoration with MyGo buttons, a fork of Material

# GPL-2.0-or-later: the decoration; LGPL-2.0-or-later: the bundled libdbusmenuqt
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Kasull-454/chiyuki-decoration
Source0:        %{url}/archive/%{commit}/chiyuki-decoration-%{shortcommit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(KDecoration3)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6QmlIntegration)
BuildRequires:  cmake(Qt6UiTools)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6ConfigWidgets)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6GuiAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(KF6Service)
BuildRequires:  cmake(KF6WidgetsAddons)
BuildRequires:  cmake(KF6WindowSystem)
# X11 support and the Wayland Alt key monitor (both optional in CMake)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  wayland-devel
BuildRequires:  plasma-wayland-protocols-devel
# for %%check
BuildRequires:  cmake(Qt6Test)
BuildRequires:  dbus-daemon
# the KWin script test runs in Node.js
BuildRequires:  nodejs

Requires:       kwin >= 6.8

# Optional: the "Breeze NG" title bar style reads breezengrc. Breeze NG is
# not packaged in Fedora, so there is nothing to recommend here.

# Ships the same translation catalogs (materialdecoration.mo) and the same
# Material KWin script (used for window restoration), at the same paths
Conflicts:      kwin-material-decoration

%description
MyGOterial is a window decoration for KWin (KDE Plasma 6), a fork of
material-decoration. It keeps the locally integrated menu, menu search and
window position restoration, and changes the buttons to the MyGo window
controls in four sizes (S, M, L, XL), with a 44 px title bar and equal gaps
around Close. The title bar can take the Breeze NG look (Soft, Glass or
Aurora), and the button icons can come from the system icon theme or use
the Chiyuki glyphs of the Maui CSD theme. Material's
tiling features (tiling popup, snapped-window restoration, square corners
for tiled windows) are removed: use a tiling script such as MouseTiler instead.

Personal use, mostly written with the help of an AI model.

%prep
%autosetup -n chiyuki-decoration-%{commit}

%build
# the code builds with -Werror, and newer KF6 (Rawhide) deprecates
# KConfig::sync(): keep deprecation warnings as warnings
export CXXFLAGS="%{build_cxxflags} -Wno-error=deprecated-declarations"
%cmake -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%find_lang materialdecoration

%check
# the decoration tests run offscreen, in a private D-Bus session
export QT_QPA_PLATFORM=offscreen
export XDG_RUNTIME_DIR=$(mktemp -d)
%ctest

%files -f materialdecoration.lang
%license LICENSE
%doc README.md UPSTREAM-README.md WINDOW_RESTORATION.md
%{_qt6_plugindir}/org.kde.kdecoration3/mygoterialdecoration.so
%{_qt6_plugindir}/org.kde.kdecoration3.kcm/mygoterialdecoration_kcm.so
%{_datadir}/applications/mygoterialdecoration_kcm.desktop
%{_metainfodir}/mygoterialdecoration_kcm.json
%dir %{_datadir}/kwin/scripts/material-tiling
%{_datadir}/kwin/scripts/material-tiling/metadata.json
%{_datadir}/kwin/scripts/material-tiling/contents/

%changelog
* Wed Dec 23 2026 Kasull-454 - 26.11.19-0.7.20261223git02c64f70
- Snapshot 02c64f70: close stays red with recoloured theme icons; builds
  with KConfig 6.33 without deprecation warnings

* Fri Dec 11 2026 Kasull-454 - 26.11.19-0.6.20261211git6680f415
- Snapshot 6680f415: Chiyuki (Maui) glyphs as a third button icon style

* Fri Dec 11 2026 Kasull-454 - 26.11.19-0.5.20261211gitf337f713
- Snapshot f337f713: snapped-window restoration and square corners for
  tiled windows removed

* Fri Dec 11 2026 Kasull-454 - 26.11.19-0.4.20261211git45344cdd
- Snapshot 45344cdd: tiling popup removed

* Fri Dec 11 2026 Kasull-454 - 26.11.19-0.3.20261211git013fc6e7
- Snapshot 013fc6e7: optional button icons from the system icon theme

* Thu Dec 10 2026 Kasull-454 - 26.11.19-0.2.20261209gitd682db8c
- Build with -Wno-error=deprecated-declarations: KConfig::sync() is
  deprecated in Rawhide's KF6

* Wed Dec 09 2026 Kasull-454 - 26.11.19-0.1.20261209gitd682db8c
- First package: snapshot of the master branch
