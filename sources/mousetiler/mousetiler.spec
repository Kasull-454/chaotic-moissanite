# Mouse Tiler, a KWin script, with its default settings changed to the ones
# in use on my laptop (kwinrc, [Script-mousetiler], taken on 2026-12-11).
#
# The settings are below as kwinrc writes them (\n is a new line); %%prep
# puts them in contents/config/main.xml as the defaults, so a user who never
# changed a setting gets these. Settings already saved in a user's kwinrc
# win over them, as always.
# Left out: shortcutShowAllSpan, "Ctrl+Space" with a stray trailing space in
# kwinrc, otherwise the same as the upstream default.
#
# Two shortcuts are also off by default, as on the laptop: Toggle Visibility
# (upstream Meta+Space) and Change Mode (upstream Meta+Ctrl+Space). Shortcuts
# already saved in kglobalshortcutsrc are not touched.

Name:           mousetiler
Version:        7.0.1
Release:        1%{?dist}
Summary:        KWin script to tile windows with the mouse, with Moissanite defaults

License:        GPL-3.0-only
URL:            https://github.com/rxappdev/MouseTiler
Source0:        %{url}/archive/v%{version}/MouseTiler-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3

Requires:       kwin >= 6.0

%description
Mouse Tiler is a KWin script by rxappdev for tiling windows with minimal
effort: while dragging a window, a popup or an overlay shows the layouts to
drop it into, and an auto tiler can place new windows by itself.

This build changes the default settings (popup layouts, auto tiler layouts,
grid columns, tool bar) and turns off two shortcuts, to match the Moissanite
desktop. Enable it in System Settings, Window Management, KWin Scripts.

%prep
%autosetup -n MouseTiler-%{version}

cat > moissanite-defaults.conf <<'EOF'
autoTilerCustom1=1:0,0,100,100\n1:0,0,50,100+2:50,0,50,100\n1:0,0,50,100+2:50,0,50,50+3:50,50,50,50\n1:0,0,50,50+4:0,50,50,50+2:50,0,50,50+3:50,50,50,50
autoTilerCustom2=1:0,0,100,100\n1:0,0,50,100+2:50,0,50,100\n3:0,0,33,100+1:33,0,34,100+2:67,0,33,100\n3:0,0,33,100+1:33,0,34,100+2:67,0,33,50+4:67,50,33,50\n3:0,0,33,50+5:0,50,33,50+1:33,0,34,100+2:67,0,33,50+4:67,50,33,50\n3:0,0,33,50+5:0,50,33,50+1:33,0,34,50+6:33,50,34,50+2:67,0,33,50+4:67,50,33,50
autoTilerCustom3=1:0,0,100,100\n1:0,0,50,100+2:50,0,50,100\n3:0,0,25,100+1:25,0,50,100+2:75,0,25,100\n3:0,0,25,100+1:25,0,50,100+2:75,0,25,50+4:75,50,25,50\n3:0,0,25,50+5:0,50,25,50+1:25,0,50,100+2:75,0,25,50+4:75,50,25,50\n4:0,0,25,50+6:0,50,25,50+1:25,0,25,100+2:50,0,25,100+3:75,0,25,50+5:75,50,25,50\n4:0,0,25,50+7:0,50,25,50+1:25,0,25,100+2:50,0,25,50+6:50,50,25,50+3:75,0,25,50+5:75,50,25,50\n4:0,0,25,50+8:0,50,25,50+1:25,0,25,50+7:25,50,25,50+2:50,0,25,50+6:50,50,25,50+3:75,0,25,50+5:75,50,25,50
autoTilerMode1=1
gridAllColumns=8
popupLayout=0,0,50,100+50,0,50,50+50,50,50,50\n0,0,50,50+0,50,50,50+50,0,50,100\n2x1\n3x1\n2x2\n3x2\n0,0,37,50+37,0,26,50+63,0,37,50 + 0,50,37,50+37,50,26,50+63,50,37,50\n1x1+12,12,76,76+25,25,50,50+37,37,26,26\n0,0,67,100+67,0,33,100\n0,0,33,100+33,0,67,100\n0,0,67,50+67,0,33,50+0,50,67,50+67,50,33,50\n0,0,33,50+33,0,67,50+0,50,33,50+33,50,67,50\n
toolBarItems=TOGGLE_SUGGESTIONS\nTOGGLE_CENTER_IN_TILE\nTOGGLE_SHOW_ALL\nHIDE_TILER\nCLOSE_WINDOW\nTOGGLE_KEEP_ABOVE\nTOGGLE_KEEP_BELOW\nMAXIMIZE\nMINIMIZE_OTHER\nMINIMIZE_OBSTRUCTED
toolBarPosition=0
EOF

%{python3} - <<'EOF'
import re
from xml.sax.saxutils import escape

def unescape(v):
    # KConfig escapes: \n new line, \t tab, \r, \s space, \\ backslash
    out, i = [], 0
    while i < len(v):
        c = v[i]
        if c == "\\" and i + 1 < len(v):
            out.append({"n": "\n", "t": "\t", "r": "\r", "s": " ", "\\": "\\"}.get(v[i + 1], v[i + 1]))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)

path = "src/contents/config/main.xml"
text = open(path, encoding="utf-8").read()
for line in open("moissanite-defaults.conf", encoding="utf-8"):
    line = line.rstrip("\n")
    if not line:
        continue
    key, value = line.split("=", 1)
    pattern = re.compile(r'(<entry name="' + re.escape(key) + r'" type="[^"]*">\s*<default>).*?(</default>)', re.S)
    text, n = pattern.subn(lambda m: m.group(1) + escape(unescape(value)) + m.group(2), text)
    if n != 1:
        raise SystemExit("main.xml: no single entry for " + key)
open(path, "w", encoding="utf-8").write(text)

# read it back: every default is now exactly the laptop's value
import xml.dom.minidom
dom = xml.dom.minidom.parse(path)
defaults = {e.getAttribute("name"): "".join(n.data for n in e.getElementsByTagName("default")[0].childNodes)
            for e in dom.getElementsByTagName("entry")}
for line in open("moissanite-defaults.conf", encoding="utf-8"):
    key, value = line.rstrip("\n").split("=", 1)
    if defaults[key] != unescape(value):
        raise SystemExit("main.xml: wrong default for " + key)

path = "src/contents/ui/main.qml"
qml = open(path, encoding="utf-8").read()
for name, old in (("Toggle Visibility", "Meta+Space"), ("Change Mode", "Meta+Ctrl+Space")):
    pattern = re.compile(r'(name: "Mouse Tiler: ' + re.escape(name) + r'"\n(?:[^\n]*\n){0,2}?\s*sequence: )"' + re.escape(old) + '"')
    qml, n = pattern.subn(r'\1""', qml)
    if n != 1:
        raise SystemExit("main.qml: no single shortcut " + name)
open(path, "w", encoding="utf-8").write(qml)
EOF

%build
# nothing to build

%install
dest=%{buildroot}%{_datadir}/kwin/scripts/mousetiler
install -d "$dest"
cp -a src/. "$dest"/

%check
grep -q '"Id": "mousetiler"' src/metadata.json
# the defaults were checked in %%prep; here, that the installed copy has them
grep -q '<default>TOGGLE_SUGGESTIONS$' %{buildroot}%{_datadir}/kwin/scripts/mousetiler/contents/config/main.xml
test "$(grep -c 'sequence: ""' %{buildroot}%{_datadir}/kwin/scripts/mousetiler/contents/ui/main.qml)" -eq 2

%files
%license LICENSE
%doc README.md AUTOTILERGUIDE.md
%{_datadir}/kwin/scripts/mousetiler/

%changelog
* Fri Dec 11 2026 Kasull-454 - 7.0.1-1
- First package: Mouse Tiler 7.0.1 with the laptop's settings as defaults
