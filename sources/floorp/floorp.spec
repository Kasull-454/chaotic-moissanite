# Floorp, repackaged from the official Linux builds.
#
# Building from source is a whole Firefox build plus Floorp's own toolchain
# (Floorp-Runtime, Deno...): too heavy for COPR. This spec takes the release
# tarballs from GitHub, checks their SHA-256 against the release's hashes.txt
# and installs them under %%{_libdir}/floorp, with the built-in updater
# turned off (updates come from dnf).
#
# To update: change Version and the two SHA-256 below, taken from
#   %%{url}/releases/download/v%%{version}/hashes.txt

%global sha256_x86_64  b1410d7612e472402e5718f04ae4e4ac6e8b667528d5f00e54bd096b51b595d8
%global sha256_aarch64 aa8bc8e643669694a7a21e0005ebc017493106a89e4974c20a55376f521f6fe6

%global appdir %{_libdir}/%{name}

# prebuilt and already stripped: no debuginfo, no strip, no build-id links
%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none
# the bundled libraries are private to Floorp: offer none of them to the
# system, and do not require the ones it ships itself (NSS, NSPR, libxul...)
%global __provides_exclude_from ^%{appdir}/.*$
%global __requires_exclude ^lib(xul|mozgtk|mozsandbox|mozsqlite3|mozwayland|mozavcodec|mozavutil|lgpllibs|gkcodecs|ipcclientcerts|clearkey|nspr4|plc4|plds4|nss3|nssutil3|smime3|softokn3|freeblpriv3|ssl3)\\.so.*$

Name:           floorp
Version:        12.21.5
Release:        1%{?dist}
Summary:        Firefox-based web browser with vertical tabs, workspaces and a sidebar

# Floorp and Firefox: MPL-2.0; the bundled third-party code is listed in
# about:license
License:        MPL-2.0
URL:            https://github.com/Floorp-Projects/Floorp
# both arches in the SRPM, so it builds wherever COPR unpacks it
Source0:        %{url}/releases/download/v%{version}/floorp-linux-x86_64.tar.xz
Source1:        %{url}/releases/download/v%{version}/floorp-linux-aarch64.tar.xz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils

Requires:       hicolor-icon-theme
# opened with dlopen: audio, video decoding, hardware decoding
Recommends:     pulseaudio-libs
Recommends:     libva
Recommends:     (ffmpeg-libs or libavcodec-freeworld)
# H.264 for WebRTC, as in Fedora's Firefox
Recommends:     mozilla-openh264

%description
Floorp is a web browser based on Firefox, made in Japan by the Floorp
Projects. It adds vertical tabs, workspaces, a panel sidebar for web pages
and extensions, split view, a customizable toolbar and many interface
options, while keeping Firefox's engine and extension support.

This package repackages the official Linux build; its built-in updater is
turned off and updates come through the package manager.

%prep
%ifarch x86_64
tarball=%{SOURCE0}
sha=%{sha256_x86_64}
%endif
%ifarch aarch64
tarball=%{SOURCE1}
sha=%{sha256_aarch64}
%endif
echo "$sha  $tarball" | sha256sum -c -
%setup -q -c -T
tar -xJf "$tarball"

%build
# nothing to build

%install
install -d %{buildroot}%{appdir}
cp -a floorp/. %{buildroot}%{appdir}/

# updates come from dnf
rm -f %{buildroot}%{appdir}/updater \
      %{buildroot}%{appdir}/updater.ini \
      %{buildroot}%{appdir}/update-settings.ini \
      %{buildroot}%{appdir}/icons/updater.png
install -d %{buildroot}%{appdir}/distribution
cat > %{buildroot}%{appdir}/distribution/policies.json <<'EOF'
{
  "policies": {
    "DisableAppUpdate": true
  }
}
EOF

install -d %{buildroot}%{_bindir}
ln -s ../%{_lib}/%{name}/floorp %{buildroot}%{_bindir}/floorp

for png in %{buildroot}%{appdir}/browser/chrome/icons/default/default*.png; do
    size=$(basename "$png" .png | sed 's/^default//')
    install -Dpm 0644 "$png" \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/floorp.png
done

cat > floorp.desktop <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=Floorp
GenericName=Web Browser
Comment=Browse the Web
Exec=floorp %u
Icon=floorp
Terminal=false
StartupNotify=true
StartupWMClass=floorp
Categories=Network;WebBrowser;
MimeType=text/html;text/xml;application/xhtml+xml;application/xml;application/rss+xml;application/rdf+xml;application/pdf;image/gif;image/jpeg;image/png;image/webp;image/svg+xml;x-scheme-handler/http;x-scheme-handler/https;
Keywords=Internet;WWW;Browser;Web;Explorer;Floorp;
Actions=new-window;new-private-window;profile-manager;

[Desktop Action new-window]
Name=Open a New Window
Exec=floorp --new-window %u

[Desktop Action new-private-window]
Name=Open a New Private Window
Exec=floorp --private-window %u

[Desktop Action profile-manager]
Name=Open the Profile Manager
Exec=floorp --ProfileManager
EOF
desktop-file-install --dir=%{buildroot}%{_datadir}/applications floorp.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/floorp.desktop
# the icons made it, and the launcher points at a real file
ls %{buildroot}%{_datadir}/icons/hicolor/*/apps/floorp.png
test -x %{buildroot}%{appdir}/floorp

%files
%{_bindir}/floorp
%{appdir}/
%{_datadir}/applications/floorp.desktop
%{_datadir}/icons/hicolor/*/apps/floorp.png

%changelog
* Wed Dec 09 2026 Kasull-454 - 12.21.5-1
- First package: the official build of Floorp 12.21.5
