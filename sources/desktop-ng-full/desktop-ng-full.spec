# Metapackage: no files of its own, it pulls in the packages of another COPR,
# morzilla/desktop-ng (https://copr.fedorainfracloud.org/coprs/morzilla/desktop-ng/).
#
# That repository must be enabled where this is installed (in the image
# recipe, before this package): the names below are looked up at install
# time, and COPR does not check them when it builds this.
#
# The six packages are listed one by one instead of requiring morzilla's own
# "desktop-ng" metapackage, which also brings its look chooser window and
# PyQt6. When desktop-ng gets a new package, add it here and bump Version.
# Those packages are built for x86_64 only (Fedora 44 and 45, December 2026).

Name:           desktop-ng-full
Version:        1
Release:        1%{?dist}
Summary:        The NG desktop packages from morzilla/desktop-ng

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# Breeze widget style and window decoration (Soft, Glass, Aurora Glass)
Requires:       breeze-ng
# KDE's file dialog in Dolphin NG's style
Requires:       dialog-ng
# the Dolphin fork
Requires:       dolphin-ng
# outline icon theme
Requires:       neoline-icons
# journal of changes in the home folders
Requires:       ng-fsevents
# recent files and folders for KDE file views
Requires:       ng-recent

%description
A metapackage that installs the packages of morzilla's desktop-ng COPR:
Breeze NG, Dialog NG, Dolphin NG, the Neoline icons, ng-fsevents and
ng-recent. Unlike that COPR's own desktop-ng metapackage, it leaves out the
look chooser window. It contains no files and changes no settings; the
morzilla/desktop-ng repository must be enabled. Removing it leaves the
packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Fri Dec 11 2026 Kasull-454 - 1-1
- First package: breeze-ng, dialog-ng, dolphin-ng, neoline-icons,
  ng-fsevents, ng-recent
