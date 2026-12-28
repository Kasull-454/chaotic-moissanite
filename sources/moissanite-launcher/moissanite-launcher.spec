# Snapshot of the main branch: a pushed commit (the repository has no releases)
%global commit      976297f063d94e5b365c73d37db747a2fc73caa1
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20261210

%global plasmoid_id org.moissanite.blackbird.launcher

Name:           blackbird-launcher
Version:        0.1.0
Release:        0.1.%{snapdate}git%{shortcommit}%{?dist}
Summary:        Search-first application launcher for KDE Plasma 6

# BlackBird Launcher and FairyWren App Menu, which it starts from
License:        GPL-3.0-or-later
URL:            https://github.com/Kasull-454/BlackBird-Launcher
Source0:        %{url}/archive/%{commit}/BlackBird-Launcher-%{shortcommit}.tar.gz

BuildArch:      noarch

# for %%check: the tests of the launcher's logic
BuildRequires:  nodejs

# a QML plasmoid: nothing to compile, and the QML imports are not seen by
# the automatic dependencies, so they are listed here by the package that
# ships each module (checked on Fedora 45)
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
# kreadconfig6, for Switch Theme
Requires:       kf6-kconfig
Requires:       qt6-qtdeclarative
# custom commands run in a scope of their own
Requires:       systemd

%description
BlackBird Launcher is a search-first application launcher for KDE Plasma 6,
a fork of FairyWren App Menu. It searches with KRunner in groups
(applications, files and folders, settings, the other runners), and keeps
favorites shared with the other launchers, the most used apps, your folders
and the places from Dolphin, and any number of quick actions with their own
text, icon and command, next to the session controls. All colors come from
the color scheme.

Personal use, mostly written with the help of an AI model.

%prep
%autosetup -n BlackBird-Launcher-%{commit}

%build
# nothing to build

%install
dest=%{buildroot}%{_datadir}/plasma/plasmoids/%{plasmoid_id}
install -d "$dest"
cp -a metadata.json contents "$dest"/

%check
# the folder name must be the plasmoid id, or Plasma does not load it
grep -q '"Id": "%{plasmoid_id}"' metadata.json
node tests/test_logic.js

%files
%license LICENSE
%doc README.md
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/

%changelog
* Thu Dec 10 2026 Kasull-454 - 0.1.0-0.1.20261210git976297f0
- First package: snapshot of the main branch
