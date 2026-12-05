%global debug_package %{nil}
%global _build_id_links none
%global pkg_ver %{?pkg_version}%{!?pkg_version:6.7.9}

Name:           waterfox
Version:        %{pkg_ver}
Release:        2%{?dist}
Summary:        Waterfox web browser (upstream BrowserWorks binary repack)

License:        MPL-2.0
URL:            https://www.waterfox.net/
Source0:        https://cdn.waterfox.com/waterfox/releases/%{version}/Linux_x86_64/waterfox-%{version}.tar.bz2
Source1:        waterfox.desktop
Source2:        autoconfig.js
Source3:        waterfox.cfg

ExclusiveArch:  x86_64
AutoReqProv:    no

Requires:       alsa-lib
Requires:       atk
Requires:       cairo
Requires:       cups-libs
Requires:       dbus-glib
Requires:       dbus-libs
Requires:       desktop-file-utils
Requires:       fontconfig
Requires:       freetype
Requires:       gdk-pixbuf2
Requires:       glib2
Requires:       gtk3
Requires:       libX11
Requires:       libX11-xcb
Requires:       libXcomposite
Requires:       libXcursor
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libXi
Requires:       libXrandr
Requires:       libXrender
Requires:       libXt
Requires:       pango

%description
Waterfox web browser packaged directly from official BrowserWorks upstream
Linux x86_64 releases, with AutoConfig used to disable the built-in updater
without enabling enterprise policies.

%prep
%setup -q -n waterfox

%build
# Prebuilt upstream binary; nothing to compile.

%install
install -d %{buildroot}%{_libdir}/waterfox
cp -a ./* %{buildroot}%{_libdir}/waterfox/

# Disable built-in updater via AutoConfig (avoids policies.json banner & search overrides)
install -Dm644 %{SOURCE2} %{buildroot}%{_libdir}/waterfox/defaults/pref/autoconfig.js
install -Dm644 %{SOURCE3} %{buildroot}%{_libdir}/waterfox/waterfox.cfg

# a.fox distribution branding (About dialog indicator; replaces upstream distribution.ini).
# Generated here rather than shipped as a Source file: the build workflow
# copies named sources into SOURCES, so a new Source would not reach rpmbuild.
install -d %{buildroot}%{_libdir}/waterfox/distribution
cat > %{buildroot}%{_libdir}/waterfox/distribution/distribution.ini <<'EOF'
[Global]
id=a.fox
version=1.0
about=Waterfox for a.os.nxt
EOF

# CLI symlink
install -d %{buildroot}%{_bindir}
ln -s %{_libdir}/waterfox/waterfox %{buildroot}%{_bindir}/waterfox

# Desktop entry
install -Dm644 %{SOURCE1} %{buildroot}%{_datadir}/applications/waterfox.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/waterfox.desktop

# Icons
for size in 16 32 48 64 128; do
    install -Dm644 browser/chrome/icons/default/default${size}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/waterfox.png
done

%files
%{_bindir}/waterfox
%{_libdir}/waterfox/
%{_datadir}/applications/waterfox.desktop
%{_datadir}/icons/hicolor/*/apps/waterfox.png

%changelog
* Fri Dec 04 2026 Henrick Stafford <henrick@thebull.app> - %{version}-2
- Brand the About dialog as an a.fox build via distribution.ini (id=a.fox)

* Thu Dec 03 2026 Henrick Stafford <henrick@thebull.app> - %{version}-1
- Initial upstream BrowserWorks binary repack with AutoConfig updater disable
