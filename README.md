# Astrism Plugins

Independent marketplace for [Astrism](https://github.com/Zhiyuanzion/Astrism).

Each plugin has its own directory containing `package.hub.json`, editable JS/CSS/assets, logo, and the compiled backend for platforms where it needs one. Astrism downloads the directory's files via the manifest. No plugin ZIP or GitHub Release is required.

- [Windows x86_64 catalog](catalog/windows-x86_64.json)
- Develop plugin directories on `main`. Publish tested updates by fast-forwarding the `release` branch (`git push origin main:release`). Astrism reads only `release`; no tags or GitHub Releases.
- Aureole, Stella, Mirage, Lumen, IRIS, Spark, Galaxia, Group Chat and Trail are bundled core modules of Astrism, not marketplace downloads.
- [Build selected Astrism plugins](https://github.com/Zhiyuanzion/Astrism-Plugins/actions/workflows/publish-packages.yml) to regenerate their runtime files from source.

License: MITNC 1.1.

<!-- marketplace:start -->
## Plugins

| Plugin | Manifest |
| --- | --- |
| [Antigravity](packages/agent-agy/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-agy/package.hub.json) |
| [Claude Code](packages/agent-claude/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-claude/package.hub.json) |
| [Codex](packages/agent-codex/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-codex/package.hub.json) |
| [DSH](packages/agent-dsh/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-dsh/package.hub.json) |
| [Grok Build](packages/agent-grok/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-grok/package.hub.json) |
| [Kimi Code](packages/agent-kimi/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-kimi/package.hub.json) |
| [OMP](packages/agent-omp/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-omp/package.hub.json) |
| [Pi](packages/agent-pi/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-pi/package.hub.json) |
| [Qoder CN](packages/agent-qoder/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/agent-qoder/package.hub.json) |
| [aria2](packages/aria2/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/aria2/package.hub.json) |
| [本地推理](packages/local-llm/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/local-llm/package.hub.json) |
| [Magpie](packages/magpie/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/magpie/package.hub.json) |
| [Polarizer](packages/polarizer/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/release/packages/polarizer/package.hub.json) |
<!-- marketplace:end -->
