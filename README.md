# Waterfox RPM (Upstream BrowserWorks)

Automated RPM repository packaging the official Linux x86_64 releases from [BrowserWorks/Waterfox](https://github.com/BrowserWorks/Waterfox) for Fedora / `a.OS`.

## Differences from COPR packages

- Uses the official upstream BrowserWorks tarball directly.
- **No `policies.json`** — no forced search engine override (keeps Waterfox's upstream Qwant default) and no *"being managed by your organization"* notice.
- **AutoConfig (`waterfox.cfg`)** disables the built-in self-updater (`app.update.auto` and `app.update.enabled` locked to `false`) so updates are managed cleanly by the OS/RPM image.

## Usage

```bash
curl -fsSL https://grandaurochs.github.io/waterfox-rpm/waterfox.repo -o /etc/yum.repos.d/waterfox.repo
dnf5 install -y waterfox
```
