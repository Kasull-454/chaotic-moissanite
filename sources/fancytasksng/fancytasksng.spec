# Fancy Tasks NG, with its default settings changed to the ones in use on my
# laptop (plasma-org.kde.plasma.desktop-appletsrc, [General], taken on
# 2026-12-11). %%prep writes them in contents/config/main.xml, then runs
# upstream's tools/sync_defaults.py, which copies main.xml's defaults into
# ConfigPage.qml (the settings dialog compares against those). Settings a
# user already saved win over them, as always.
#
# Pinned launchers, in order (an app that is not installed shows no launcher
# until it is):
#   preferred://filemanager
#   applications:one.ablaze.floorp.desktop
#   applications:com.rustdesk.RustDesk.desktop
#   applications:org.kde.kwrite.desktop
#   applications:claude-desktop.desktop
#   applications:com.collaboraoffice.Office.desktop
#   applications:org.mozilla.thunderbird.desktop
#   applications:sic-tty.desktop
#   applications:stratotanker.desktop

%global plasmoid_id io.github.daydve.fancytasksng

Name:           fancytasksng
Version:        2.3.0
Release:        1%{?dist}
Summary:        Task manager widget for KDE Plasma 6, with Moissanite defaults

# metadata.json and the code: GPL-3.0-or-later; the tools: GPL-2.0-or-later
# (not shipped). Forked from Plasma's task manager.
License:        GPL-3.0-or-later
URL:            https://github.com/DayDve/FancyTasksNG
Source0:        %{url}/archive/v%{version}/FancyTasksNG-%{version}.tar.gz

BuildArch:      noarch

# msgfmt, for the translations
BuildRequires:  gettext
BuildRequires:  python3

# a QML plasmoid: the QML imports are not seen by the automatic dependencies,
# so they are listed here by the package that ships each module (Fedora 45)
Requires:       libplasma
# task manager models, MPRIS, workspace D-Bus, triangle mouse filter
Requires:       plasma-workspace
Requires:       plasma5support
# per-window volume
Requires:       plasma-pa
# window thumbnails on Wayland
Requires:       kpipewire
Requires:       kf6-kirigami
Requires:       kf6-ksvg
Requires:       kf6-kitemmodels
Requires:       kf6-kdeclarative
Requires:       qt6-qtdeclarative
# the helper scripts: desktop actions, and the Unity launcher API bridge
# (badges and progress)
Requires:       python3
Requires:       python3-dbus
Requires:       python3-gobject-base

%description
Fancy Tasks NG by Vitaliy Elin is a task manager widget for KDE Plasma 6, a
fork of Fancy Tasks and of Plasma's own task manager: icons with text, badges
and progress, media controls in the tooltips, window thumbnails and many
options for indicators and layout.

This build changes some default settings to match the Moissanite desktop:
its pinned launchers, sorting by window position, windows from all desktops,
dash indicators, no colorized buttons and icons clipped to their shape.

%prep
%autosetup -n FancyTasksNG-%{version}

cat > moissanite-defaults.conf <<'EOF'
launchers=preferred://filemanager,applications:one.ablaze.floorp.desktop,applications:com.rustdesk.RustDesk.desktop,applications:org.kde.kwrite.desktop,applications:claude-desktop.desktop,applications:com.collaboraoffice.Office.desktop,applications:org.mozilla.thunderbird.desktop,applications:sic-tty.desktop,applications:stratotanker.desktop
sortingStrategy=5
showOnlyCurrentDesktop=false
indicatorStyle=1
buttonColorizeDominant=false
clipIconToShape=true
EOF

%{python3} - <<'EOF'
import re
from xml.sax.saxutils import escape

path = "package/contents/config/main.xml"
text = open(path, encoding="utf-8").read()
for line in open("moissanite-defaults.conf", encoding="utf-8"):
    key, value = line.rstrip("\n").split("=", 1)
    # upstream's formatter may split the tag: "<default\n    >value</default>"
    pattern = re.compile(r'(<entry name="' + re.escape(key) + r'" type="[^"]*">(?:(?!</entry>).)*?<default\s*>)[^<]*(</default>)', re.S)
    text, n = pattern.subn(lambda m: m.group(1) + escape(value) + m.group(2), text)
    if n != 1:
        raise SystemExit("main.xml: no single entry for " + key)
open(path, "w", encoding="utf-8").write(text)
EOF

# the settings dialog's copy of the defaults, from main.xml
%{python3} tools/sync_defaults.py

%build
# the translations, as upstream's tools/compile_messages.sh
for po in tools/translate/languages/*.po; do
    lang=$(basename "$po" .po)
    install -d package/contents/locale/$lang/LC_MESSAGES
    msgfmt -o package/contents/locale/$lang/LC_MESSAGES/plasma_applet_%{plasmoid_id}.mo "$po"
done

%install
dest=%{buildroot}%{_datadir}/plasma/plasmoids/%{plasmoid_id}
install -d "$dest"
cp -a package/. "$dest"/
%find_lang plasma_applet_%{plasmoid_id} --with-kde
# %%find_lang lists the .mo files, not their folders inside the plasmoid
for d in "$dest"/contents/locale/*/; do
    lang=$(basename "$d")
    echo "%%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/locale/$lang"
    echo "%%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/locale/$lang/LC_MESSAGES"
done >> plasma_applet_%{plasmoid_id}.lang

%check
dest=%{buildroot}%{_datadir}/plasma/plasmoids/%{plasmoid_id}
grep -q '"Id": "%{plasmoid_id}"' "$dest"/metadata.json
# ConfigPage.qml agrees with main.xml
%{python3} tools/sync_defaults.py --check
# and the installed main.xml has the laptop's values
%{python3} - "$dest" <<'EOF'
import sys, xml.dom.minidom
dom = xml.dom.minidom.parse(sys.argv[1] + "/contents/config/main.xml")
defaults = {e.getAttribute("name"): "".join(n.data for n in e.getElementsByTagName("default")[0].childNodes)
            for e in dom.getElementsByTagName("entry") if e.getElementsByTagName("default")}
for line in open("moissanite-defaults.conf", encoding="utf-8"):
    key, value = line.rstrip("\n").split("=", 1)
    assert defaults[key] == value, key
EOF

%files -f plasma_applet_%{plasmoid_id}.lang
%license LICENSE
%doc README.md CHANGELOG.md FAQ.md
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/metadata.json
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/icon.svg
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/config/
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/ui/
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/locale

%changelog
* Fri Dec 11 2026 Kasull-454 - 2.3.0-1
- First package: Fancy Tasks NG 2.3.0 with the laptop's settings as defaults
