# Astrism Plugins

Independent marketplace for [Astrism](https://github.com/Zhiyuanzion/Astrism). Plugins are installed at runtime, not compiled into the desktop application.

## Catalog

- Windows x86_64: [catalog/windows-x86_64.json](catalog/windows-x86_64.json)
- API version: 2

The catalog contains lightweight discovery metadata and a `packageUrl` pointing to an actual published plugin manifest. Each manifest identifies its version, runtime entry points and backend asset checksums. Use versioned release URLs, not `latest`. External agents are optional installs; adding a catalog entry does not install or enable anything automatically.

The initial catalog will be populated from the verified 0.0.4 release assets. Packages may subsequently be published independently; the main application can refresh this index without recompilation.

See the Astrism repository for the Hub Plugin API and package build tooling. License: MITNC 1.1.
