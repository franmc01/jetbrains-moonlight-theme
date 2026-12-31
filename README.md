# Moonlight Theme for JetBrains IDEs

[![Version](https://img.shields.io/jetbrains/plugin/v/18943-moonlight-dark-theme)](https://plugins.jetbrains.com/plugin/18943-moonlight-dark-theme)
[![Downloads](https://img.shields.io/jetbrains/plugin/d/18943-moonlight-dark-theme)](https://plugins.jetbrains.com/plugin/18943-moonlight-dark-theme)

A dark theme for JetBrains IDEs with a deep blue background and soft, saturated accents. Based on [Moonlight](https://github.com/atomiks/moonlight-vscode-theme) for VS Code by atomiks.

- Purple keywords, blue functions, green strings
- Interface and editor share one palette
- Terminal, diff, search and version control colors included

## Install

1. Open `Settings | Plugins | Marketplace` and search for **Moonlight Dark Theme**.
2. Click **Install**.
3. Pick the theme in `Settings | Appearance & Behavior | Appearance`.

Versions 1.14 and later require a 2025.3 or newer IDE. Older IDEs keep receiving the last compatible release from the Marketplace.

## Development

```sh
python3 build.py
```

This validates the resources and writes the plugin to `dist/`. Install it with `Settings | Plugins | ⚙ | Install Plugin from Disk`.

| File | Contents |
| --- | --- |
| `src/main/resources/**/*.theme.json` | Interface palette, layered over Islands Dark |
| `src/main/resources/**/*.xml` (scheme) | Editor, terminal and diff colors |
| `src/main/resources/META-INF/plugin.xml` | Version, description and change notes |

## Releasing

1. Update `<version>` and `<change-notes>` in `plugin.xml`, and `CHANGELOG.md`.
2. Merge to `main`. The **Publish to JetBrains Marketplace** workflow uploads the new version and tags the release.
3. The repository needs a `PUBLISH_TOKEN` secret with a JetBrains Marketplace token.

## License

MIT. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
