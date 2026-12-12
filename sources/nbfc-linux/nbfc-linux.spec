# nbfc-linux, from upstream's own spec:
#   https://github.com/nbfc-linux/nbfc-linux/blob/main/pkgbuilds/rpm/nbfc-linux.spec
# (commit 9e7b45b9, May 2025), kept as close to it as possible. Changes, each
# marked "chaotic-moissanite:" below: Version 0.3.17 -> 0.5.6, the build
# dependencies it was missing on Fedora 45, and a %%changelog.
#
# originally taken from https://copr-dist-git.fedorainfracloud.org/cgit/trixieua/nbfc-linux/nbfc-linux.git/tree/
%define _disable_source_fetch 0
%global toolchain clang
%global debug_package %{nil}

Name:           nbfc-linux
# chaotic-moissanite: upstream's spec still says 0.3.17
Version:        0.5.6
Release:        1%{?dist}
Summary:        NoteBook FanControl

License:        GPL-3.0
URL:            https://github.com/nbfc-linux/nbfc-linux
Source0:        https://github.com/nbfc-linux/nbfc-linux/archive/refs/tags/%{version}.tar.gz

BuildRequires:  clang autoconf
# chaotic-moissanite: libtoolize and automake are run in %%build, configure
# needs libcurl and libcrypto, and since 0.5 the service also links Lua and
# libxml2 (found with pkg-config)
BuildRequires:  libtool automake
BuildRequires:  libcurl-devel openssl-devel
BuildRequires:  pkgconfig(lua) pkgconfig(libxml-2.0)
Requires:  libcurl

%description
NoteBook FanControl

%prep
%autosetup

%build
libtoolize --force
aclocal
autoheader || true
automake --force-missing --add-missing || true
autoconf
./configure --prefix=/usr --sysconfdir=/etc
%make_build


%install
%make_install
mkdir -p %{buildroot}/usr/bin/
cp -r %{buildroot}/bin/* %{buildroot}/usr/bin/
rm -rf %{buildroot}/usr/local
rm -rf %{buildroot}/bin

%post
%systemd_post nbfc_service.service

%preun
%systemd_preun nbfc_service.service

%postun
%systemd_postun nbfc_service.service

%files
%{_bindir}/*
%{_datadir}/*
/etc/nbfc/
%{_usr}/lib/systemd/system/nbfc_service.service
# chaotic-moissanite: installed by 0.5.x, not listed upstream
%{_usr}/lib/nbfc/
%{_usr}/lib/systemd/system/nbfc-sleep-hook.service

%changelog
* Sat Dec 12 2026 Kasull-454 - 0.5.6-1
- Upstream's spec, at 0.5.6, with the missing build dependencies
