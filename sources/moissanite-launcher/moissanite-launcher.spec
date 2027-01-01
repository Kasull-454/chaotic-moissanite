# Moissanite Launcher (formerly BlackBird Launcher), from the v%%{version} tag.
# Close to the repository's own packaging/moissanite-launcher.spec, plus the
# QML dependencies and the tests.

%global plasmoid_id org.moissanite.launcher

Name:           moissanite-launcher
Version:        0.3.0
Release:        1%{?dist}
Summary:        Search-first application launcher for KDE Plasma 6

# Moissanite Launcher and FairyWren App Menu, which it starts from
License:        GPL-3.0-or-later
URL:            https://github.com/Kasull-454/Moissanite-Launcher
Source0:        %{url}/archive/v%{version}/Moissanite-Launcher-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(KF6WindowSystem)
# for %%check: the tests of the launcher's logic
BuildRequires:  nodejs

# it was called BlackBird Launcher (blackbird-launcher,
# org.moissanite.blackbird.launcher)
Obsoletes:      blackbird-launcher < 0.3.0
Provides:       blackbird-launcher = %{version}-%{release}

# the QML imports are not seen by the automatic dependencies, so they are
# listed here by the package that ships each module (checked on Fedora 45)
Requires:       libplasma
# Kicker models, session controls, notifications
Requires:       plasma-workspace
Requires:       plasma5support
# the search (KRunner results through Milou)
Requires:       plasma-milou
Requires:       kf6-kirigami
Requires:       kf6-kcmutils
Requires:       kf6-kitemmodels
Requires:       kf6-kiconthemes
# the blur behind the menu (the QML plugin links it)
Requires:       kf6-kwindowsystem%{?_isa}
# kreadconfig6, for Switch Theme
Requires:       kf6-kconfig
Requires:       qt6-qtdeclarative
# custom commands run in a scope of their own
Requires:       systemd

%description
Moissanite Launcher (formerly BlackBird Launcher) is a search-first
application launcher for KDE Plasma 6, a fork of FairyWren App Menu. It
searches with KRunner in groups (applications, files and folders, settings,
the other runners) and takes commands in the search field; it keeps favorites
shared with the other launchers, the most used apps, your folders and the
places from Dolphin, and any number of quick actions with their own text, icon
and command, next to the session controls. The background is translucent and
blurred, through a small QML plugin; all colors come from the color scheme.

Personal use, mostly written with the help of an AI model.

%prep
%autosetup -n Moissanite-Launcher-%{version}

%build
%cmake_kf6
%cmake_build

%install
%cmake_install

%check
# the folder name must be the plasmoid id, or Plasma does not load it
grep -q '"Id": "%{plasmoid_id}"' metadata.json
node tests/test_logic.js

%files
%license LICENSE
%doc README.md
%{_kf6_datadir}/plasma/plasmoids/%{plasmoid_id}/
%dir %{_kf6_qmldir}/org/moissanite
%dir %{_kf6_qmldir}/org/moissanite/launcher
%{_kf6_qmldir}/org/moissanite/launcher/private/

%changelog
* Mon Dec 28 2026 Kasull-454 - 0.3.0-1
- Renamed from blackbird-launcher: Moissanite Launcher 0.3.0, plasmoid id
  org.moissanite.launcher (add it to the panel again)
- Background opacity, commands in the search field, icon animations
- Blur behind the translucent background, through a QML plugin

* Thu Dec 10 2026 Kasull-454 - 0.1.0-0.1.20261210git976297f0
- First package: snapshot of the main branch
