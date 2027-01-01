# Astrism Plugins

Independent marketplace for [Astrism](https://github.com/Zhiyuanzion/Astrism).

Each plugin has its own directory containing `package.hub.json`, editable JS/CSS/assets, logo, and the compiled backend for platforms where it needs one. Astrism downloads the directory's files via the manifest. No plugin ZIP or GitHub Release is required.

- [Windows x86_64 catalog](catalog/windows-x86_64.json)
- Update the plugin directory and commit it. The app refreshes the catalog at runtime.
- [Build selected Astrism plugins](https://github.com/Zhiyuanzion/Astrism-Plugins/actions/workflows/publish-packages.yml) to regenerate their runtime files from source.

License: MITNC 1.1.

<!-- marketplace:start -->
## Plugins

| Plugin | Manifest |
| --- | --- |
| [Antigravity](packages/agent-agy/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-agy/package.hub.json) |
| [Claude Code](packages/agent-claude/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-claude/package.hub.json) |
| [Codex](packages/agent-codex/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-codex/package.hub.json) |
| [DSH](packages/agent-dsh/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-dsh/package.hub.json) |
| [Kimi Code](packages/agent-kimi/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-kimi/package.hub.json) |
| [Aureole](packages/agent-native/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-native/package.hub.json) |
| [OMP](packages/agent-omp/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-omp/package.hub.json) |
| [Pi](packages/agent-pi/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-pi/package.hub.json) |
| [Qoder CN](packages/agent-qoder/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/agent-qoder/package.hub.json) |
| [aria2](packages/aria2/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/aria2/package.hub.json) |
| [Galaxia 集群](packages/galaxia/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/galaxia/package.hub.json) |
| [Iris 可视化](packages/iris/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/iris/package.hub.json) |
| [本地推理](packages/local-llm/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/local-llm/package.hub.json) |
| [Lumen](packages/lumen/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/lumen/package.hub.json) |
| [Magpie](packages/magpie/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/magpie/package.hub.json) |
| [Mirage 记忆](packages/mirage/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/mirage/package.hub.json) |
| [Polarizer](packages/polarizer/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/polarizer/package.hub.json) |
| [Spark 输入预测](packages/spark/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/spark/package.hub.json) |
| [Stella 助手](packages/stella/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/stella/package.hub.json) |
| [多代理群聊](packages/swarm-rooms/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/swarm-rooms/package.hub.json) |
| [Trail](packages/trail/) | [Manifest](https://raw.githubusercontent.com/Zhiyuanzion/Astrism-Plugins/HEAD/packages/trail/package.hub.json) |
<!-- marketplace:end -->
