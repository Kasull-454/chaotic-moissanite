# Metapackage: no files of its own, it pulls in the Chiyuki look for KDE
# Plasma: the window decoration and the KWin effects. The rest of Moissanite's
# KDE pieces are in moissanite-kde-meta. When a new one is added (next:
# chiyuki-expose), add it here and bump Version.

Name:           chiyuki-kde-meta
# 1.0.3 sorts below the old plain numbers (1, 2, 3): the epoch keeps it newer
Epoch:          1
Version:        1.0.3
Release:        1%{?dist}
Summary:        The Chiyuki look for KDE Plasma 6: window decoration, effects and apps' look

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/Kasull-454/chaotic-moissanite

BuildArch:      noarch

# KWin window decoration (MyGOterial)
Requires:       chiyuki-decoration
# KWin effect: rounded corners, focus ring, border and shadow
Requires:       chiyuki-decoration-borders
# editor of the common look of the libchiyuki apps
Requires:       chiyuki-makeup

%description
A metapackage that installs the Chiyuki look for KDE Plasma 6: the
chiyuki-decoration KWin window decoration (MyGOterial), the Chiyuki Eyeliner
KWin effect (chiyuki-decoration-borders) and Chiyuki MakeUp, the editor of the
common look of the libchiyuki apps. It contains no files and changes no
settings: choose the decoration and enable the effect yourself. Removing it
leaves the packages installed.

%prep
# nothing to unpack

%build
# nothing to build

%install
# nothing to install

%files
# none: a metapackage

%changelog
* Fri Jan 01 2027 Kasull-454 - 1:1.0.3-1
- Version numbers as 1.0.x from now on (epoch 1 over the old 1, 2, 3)

* Fri Jan 01 2027 Kasull-454 - 3-1
- Add chiyuki-makeup

* Fri Jan 01 2027 Kasull-454 - 2-1
- chiyuki-eyeliner is now chiyuki-decoration-borders

* Fri Jan 01 2027 Kasull-454 - 1-1
- First package: chiyuki-decoration, chiyuki-eyeliner
