# Plasma Gnome Pager, with its default settings changed to the ones in use on
# my laptop (plasma-org.kde.plasma.desktop-appletsrc, taken on 2026-12-11):
#
#   [Appearance] dotSize=15  pillWidthFactor=3  singleLine=true
#
# %%prep writes them in contents/config/main.xml (what Plasma reads) and in
# logic.mjs's DEFAULTS (the QML's fallback), which upstream keeps equal.
# Settings a user already saved win over them, as always. The other keys in
# that applet's config (indicatorStyle, numBox*, pillsDotSize...) are not
# Plasma Gnome Pager's: they are left over from a pager the applet replaced.
#
# Upstream's QML tests are not run: they check the upstream defaults by value,
# and need a Qt test runner with Plasma; %%check checks the new defaults.

%global plasmoid_id com.github.kenansalar.plasma-gnome-pager

Name:           plasma-gnome-pager
Version:        1.8.3
Release:        1%{?dist}
Summary:        GNOME-style virtual desktop pager for KDE Plasma 6, with Moissanite defaults

License:        GPL-3.0-or-later
URL:            https://github.com/KenanSalar/plasma-gnome-pager
Source0:        %{url}/archive/v%{version}/plasma-gnome-pager-%{version}.tar.gz

BuildArch:      noarch

# msgfmt, for the translations
BuildRequires:  gettext
BuildRequires:  python3

# a QML plasmoid: the QML imports are not seen by the automatic dependencies,
# so they are listed here by the package that ships each module (Fedora 45)
Requires:       libplasma
# task manager models, workspace D-Bus
Requires:       plasma-workspace
Requires:       kf6-kirigami
Requires:       kf6-kcmutils
# KQuickControls (the color buttons in the settings)
Requires:       kf6-kdeclarative
Requires:       qt6-qtdeclarative

%description
Plasma Gnome Pager by Kenan Salar is a virtual desktop switcher for KDE
Plasma 6 in the style of GNOME: one dot per desktop, with a pill on the
current one. It shows which desktops have windows, switches with a click or
the scroll wheel, and can add, remove and rename desktops.

This build changes three default settings to match the Moissanite desktop:
bigger dots (15 px), a shorter pill (3 dots wide) and a single line.

%prep
%autosetup -n plasma-gnome-pager-%{version}

%{python3} - <<'EOF'
import re

# entry name, new default in main.xml, old and new value in logic.mjs
changes = (
    ("dotSize", "15", "0", "15"),
    ("pillWidthFactor", "3", "4.5", "3"),
    ("singleLine", "true", "false", "true"),
)

path = "package/contents/config/main.xml"
text = open(path, encoding="utf-8").read()
for key, value, _, _ in changes:
    pattern = re.compile(r'(<entry name="' + key + r'" type="[^"]*">\s*<default>)[^<]*(</default>)')
    text, n = pattern.subn(lambda m: m.group(1) + value + m.group(2), text)
    if n != 1:
        raise SystemExit("main.xml: no single entry for " + key)
open(path, "w", encoding="utf-8").write(text)

path = "package/contents/ui/logic.mjs"
text = open(path, encoding="utf-8").read()
for key, _, old, new in changes:
    pattern = re.compile(r"(\n    " + key + r": )" + re.escape(old) + ",")
    text, n = pattern.subn(lambda m: m.group(1) + new + ",", text)
    if n != 1:
        raise SystemExit("logic.mjs: no single default for " + key)
open(path, "w", encoding="utf-8").write(text)
EOF

%build
# the translations, as upstream's "make i18n"
for po in po/*.po; do
    lang=$(basename "$po" .po)
    install -d package/contents/locale/$lang/LC_MESSAGES
    msgfmt --check -o package/contents/locale/$lang/LC_MESSAGES/plasma_applet_%{plasmoid_id}.mo "$po"
done

%install
dest=%{buildroot}%{_datadir}/plasma/plasmoids/%{plasmoid_id}
install -d "$dest"
cp -a package/metadata.json package/contents "$dest"/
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
# the installed copy has the new defaults, in both places
%{python3} - "$dest" <<'EOF'
import re, sys, xml.dom.minidom
dest = sys.argv[1]
dom = xml.dom.minidom.parse(dest + "/contents/config/main.xml")
defaults = {e.getAttribute("name"): "".join(n.data for n in e.getElementsByTagName("default")[0].childNodes)
            for e in dom.getElementsByTagName("entry")}
logic = open(dest + "/contents/ui/logic.mjs", encoding="utf-8").read()
for key, value in (("dotSize", "15"), ("pillWidthFactor", "3"), ("singleLine", "true")):
    assert defaults[key] == value, key
    assert re.search(r"\n    " + key + ": " + re.escape(value) + ",", logic), key
EOF

%files -f plasma_applet_%{plasmoid_id}.lang
%license LICENSE
%doc README.md CHANGELOG.md
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/metadata.json
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/config/
%{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/ui/
%dir %{_datadir}/plasma/plasmoids/%{plasmoid_id}/contents/locale

%changelog
* Fri Dec 11 2026 Kasull-454 - 1.8.3-1
- First package: Plasma Gnome Pager 1.8.3 with the laptop's settings as defaults
