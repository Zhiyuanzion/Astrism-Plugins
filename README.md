# Astrism Plugins

Independent marketplace for [Astrism](https://github.com/Zhiyuanzion/Astrism). Plugins are installed at runtime, not compiled into the desktop application.

## Catalog

- Windows x86_64: [catalog/windows-x86_64.json](catalog/windows-x86_64.json)
- API version: 2

The catalog contains lightweight discovery metadata and a `packageUrl` pointing to one complete installable ZIP. Each ZIP includes its V2 manifest and its declared backend (if needed). Use versioned release URLs, not `latest`. External agents are optional installs; adding a catalog entry does not install or enable anything automatically.

Install from Astrism's marketplace, or download a single ZIP and import it into Astrism. Packages may subsequently be published independently; the main application can refresh this index without recompilation.

See the Astrism repository for the Hub Plugin API and package build tooling. License: MITNC 1.1.

## Publishing a core package set

Run the [publish workflow](https://github.com/Zhiyuanzion/Astrism-Plugins/actions/workflows/publish-packages.yml) with an exact Astrism source SHA and version. It builds and publishes the independent Windows ZIP packages, default-module bootstrap, checksums, and per-plugin logos in this repository. The catalog pins the published default-module bootstrap and its SHA-256. Astrism desktop releases consume that package set independently of the desktop version; they do not publish plugin files themselves.

An independent optional plugin can publish its own artifacts and update the marketplace catalog without recompiling Astrism.

<!-- marketplace:start -->
## Plugins

| Plugin | Download |
| --- | --- |
| [Antigravity](packages/agent-agy/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-agy-windows-x86_64.zip) |
| [Claude Code](packages/agent-claude/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-claude-windows-x86_64.zip) |
| [Codex](packages/agent-codex/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-codex-windows-x86_64.zip) |
| [DSH](packages/agent-dsh/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-dsh-windows-x86_64.zip) |
| [Kimi Code](packages/agent-kimi/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-kimi-windows-x86_64.zip) |
| [Aureole](packages/agent-native/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-native-windows-x86_64.zip) |
| [OMP](packages/agent-omp/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-omp-windows-x86_64.zip) |
| [Pi](packages/agent-pi/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/agent-pi-windows-x86_64.zip) |
| [aria2](packages/aria2/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/aria2-windows-x86_64.zip) |
| [Galaxia 集群](packages/galaxia/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/galaxia-windows-x86_64.zip) |
| [Iris 可视化](packages/iris/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/iris-windows-x86_64.zip) |
| [本地推理](packages/local-llm/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/local-llm-windows-x86_64.zip) |
| [Lumen](packages/lumen/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/lumen-windows-x86_64.zip) |
| [Magpie](packages/magpie/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/magpie-windows-x86_64.zip) |
| [Mirage 记忆](packages/mirage/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/mirage-windows-x86_64.zip) |
| [Polarizer](packages/polarizer/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/polarizer-windows-x86_64.zip) |
| [Spark 输入预测](packages/spark/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/spark-windows-x86_64.zip) |
| [Stella 助手](packages/stella/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/stella-windows-x86_64.zip) |
| [多代理群聊](packages/swarm-rooms/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/swarm-rooms-windows-x86_64.zip) |
| [Trail](packages/trail/) | [ZIP](https://github.com/Zhiyuanzion/Astrism-Plugins/releases/download/v0.0.4-972805c/trail-windows-x86_64.zip) |
<!-- marketplace:end -->
