# a.fox — Waterfox RPM for a.OS

An opinionated configuration and automated RPM packaging of [BrowserWorks/Waterfox](https://github.com/BrowserWorks/Waterfox) (official Linux x86_64 releases), built specifically for **`a.OS`** — an immutable, atomic Linux distribution based on **Fedora Kinoite**.

## Opinionated Defaults & Differences from COPR

- **Official upstream binaries**: Packages the official BrowserWorks Linux x86_64 tarball directly.
- **No `policies.json`**: Avoids enterprise policy overrides — no forced search engine change (preserves Waterfox's upstream Qwant default) and no *"being managed by your organization"* banner.
- **AutoConfig (`files/waterfox.cfg`)**: Locks `app.update.auto` and `app.update.enabled` to `false` so browser updates are delivered cleanly through immutable OS image builds / RPM updates rather than the built-in self-updater.

## Usage

```bash
curl -fsSL https://grandaurochs.github.io/a.fox/waterfox.repo -o /etc/yum.repos.d/waterfox.repo
dnf5 install -y waterfox
```
