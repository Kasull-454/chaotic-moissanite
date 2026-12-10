# Layan cursors, from the 2021-08-01 release (later commits only touch the
# README). The repository ships the cursors already built in dist*/; its
# build.sh uses Inkscape 0.x options (-z -e) that Inkscape 1.x no longer
# has, so they are installed as they are.
%global tag 2021-08-01

Name:           layan-cursor-theme
Version:        2021.08.01
Release:        1%{?dist}
Summary:        Layan X cursor theme, in dark, white and border variants

# the LICENSE file is the GPL 3 text, with no "or later" notice
License:        GPL-3.0-only
URL:            https://github.com/vinceliuice/Layan-cursors
Source0:        %{url}/archive/%{tag}/Layan-cursors-%{tag}.tar.gz

BuildArch:      noarch

%description
An X cursor theme inspired by the Layan GTK theme by vinceliuice and based on
Capitaine Cursors. It comes in three variants: Layan (dark), Layan-white and
Layan-border (white with a dark border).

%prep
%autosetup -n Layan-cursors-%{tag}

%build
# already built (see above)

%install
# the same folder names as the upstream install.sh
for v in "dist Layan-cursors" "dist-white Layan-white-cursors" \
         "dist-border Layan-border-cursors"; do
    set -- $v
    install -d %{buildroot}%{_datadir}/icons/$2
    cp -a $1/. %{buildroot}%{_datadir}/icons/$2/
done

%check
for t in Layan-cursors Layan-white-cursors Layan-border-cursors; do
    test -f %{buildroot}%{_datadir}/icons/$t/index.theme
    test -f %{buildroot}%{_datadir}/icons/$t/cursors/left_ptr
    # no broken aliases
    test -z "$(find %{buildroot}%{_datadir}/icons/$t/cursors -xtype l)"
done

%files
%license LICENSE
%doc README.md
%{_datadir}/icons/Layan-cursors/
%{_datadir}/icons/Layan-white-cursors/
%{_datadir}/icons/Layan-border-cursors/

%changelog
* Thu Dec 10 2026 Kasull-454 - 2021.08.01-1
- First package: the 2021-08-01 release
