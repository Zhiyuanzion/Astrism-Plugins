# Astrism Plugins

Independent marketplace for [Astrism](https://github.com/Zhiyuanzion/Astrism). Plugins are installed at runtime, not compiled into the desktop application.

## Catalog

- Windows x86_64: [catalog/windows-x86_64.json](catalog/windows-x86_64.json)
- API version: 2

The catalog contains lightweight discovery metadata and a `packageUrl` pointing to an actual published plugin manifest. Each manifest identifies its version, runtime entry points and backend asset checksums. Use versioned release URLs, not `latest`. External agents are optional installs; adding a catalog entry does not install or enable anything automatically.

The initial catalog is populated from the verified [v0.0.4-5a7d437 release assets](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/tag/v0.0.4-5a7d437). Packages may subsequently be published independently; the main application can refresh this index without recompilation.

See the Astrism repository for the Hub Plugin API and package build tooling. License: MITNC 1.1.

## Publishing a core package set

Run the [publish workflow](https://github.com/Zhiyuanzion/Astrism-Plugins/actions/workflows/publish-packages.yml) with an exact Astrism source SHA and version. It builds and publishes the independent Windows packages, offline bundle, default-module bootstrap, checksums, and original plugin icons in this repository. Once the workflow succeeds, publish the matching Astrism desktop tag (version plus SHA suffix). The desktop release consumes the published bootstrap; it does not publish plugin files itself.

An independent optional plugin can publish its own artifacts and update the marketplace catalog without recompiling Astrism.
