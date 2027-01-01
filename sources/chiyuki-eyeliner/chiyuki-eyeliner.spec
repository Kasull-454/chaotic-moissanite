# Snapshot of the main branch: a pushed commit (the repository has no releases)
%global commit      7a0a43f668600eda26575fe2d948a99f854bf523
%global shortcommit %{sub %{commit} 1 8}
%global snapdate    20270101

# The effect reads private KWin fields through header offsets, so it loads
# only into the KWin it was built against (common/KwinVersion.h): require
# exactly that version. Rebuild the package after every KWin update.
%global kwin_version %(rpm -q --qf '%%{VERSION}' kwin-devel 2>/dev/null | grep -E '^[0-9.]+$' || echo 0)

Name:           chiyuki-eyeliner
Version:        1.0
Release:        0.1.%{snapdate}git%{shortcommit}%{?dist}
Summary:        KWin effect: rounded corners, focus ring, border and shadow

License:        GPL-3.0-or-later
URL:            https://github.com/Kasull-454/chiyuki-eyeliner
Source0:        %{url}/archive/%{commit}/chiyuki-eyeliner-%{shortcommit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  kwin-devel >= 6.6
BuildRequires:  kf6-kconfig-devel
BuildRequires:  kf6-kcoreaddons-devel
BuildRequires:  libepoxy-devel
BuildRequires:  libxcb-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  wayland-devel
BuildRequires:  libdrm-devel

Requires:       kwin%{?_isa} = %{kwin_version}
# its settings page is in chiyuki-decoration's
Recommends:     chiyuki-decoration

%description
Chiyuki Eyeliner is a KWin effect for KDE Plasma 6 that draws rounded
corners, a focus ring, a border and a shadow as part of each window, so they
follow its animations (opening, closing, moving, maximizing). It is the
window look of Kabochon, the scrolling-tiling script, as an effect of its
own: it needs nothing else of Kabochon, and stands aside when Kabochon's own
copy is loaded. Turn it on in System Settings > Window Management > Desktop
Effects.

Personal use, mostly written with the help of an AI model.

%prep
%autosetup -n chiyuki-eyeliner-%{commit}

%build
%cmake -DKDE_INSTALL_QTPLUGINDIR=%{_qt6_plugindir}
%cmake_build

%install
%cmake_install

%check
# built for the KWin it requires
test "%{kwin_version}" != 0
grep -rqF --include=build.ninja --include=flags.make \
    'KABOCHON_KWIN_BUILT=\"%{kwin_version}\"' %{__cmake_builddir}

%files
%license LICENSE
%doc README.md
%{_qt6_plugindir}/kwin/effects/plugins/chiyuki_eyeliner.so
%{_datadir}/kwin/shaders/chiyuki_eyeliner_*

%changelog
* Fri Jan 01 2027 Kasull-454 - 1.0-0.1.20270101git7a0a43f6
- First package: snapshot of the main branch
