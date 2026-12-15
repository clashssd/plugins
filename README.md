# Uni-Hub Plugins

Demo plugins for [Uni-Hub](https://github.com/clashssd/uni-hub). Each top-level directory is one plugin, matching the `repo_path` value in [uni-hub-catalog/catalog.json](https://github.com/clashssd/uni-hub-catalog/blob/main/catalog.json).

## Layout

```
plugins/
├── js-weather-widget/       # Weather Widget (JS, widget)
│   ├── manifest.json
│   ├── src/server.js
│   └── ui/index.html
└── python-system-info/      # System Info (Python, utility)
    ├── manifest.json
    ├── src/server.py
    └── ui/index.html
```

## How Uni-Hub installs a plugin

1. The app reads `catalog.json` from [`clashssd/uni-hub-catalog`](https://github.com/clashssd/uni-hub-catalog).
2. For a plugin entry with `github_url: https://github.com/clashssd/plugins` and `repo_path: js-weather-widget`, it downloads
   `https://github.com/clashssd/plugins/archive/refs/heads/main.zip`,
   extracts it, and looks for `js-weather-widget/manifest.json` inside.
3. The plugin is installed into the local plugin manager.

## Adding a new plugin

1. Create a top-level directory named exactly after its `repo_path`.
2. Include a `manifest.json` (see [schema below](#manifest-schema)).
3. Open a PR here, then open a matching PR in [uni-hub-catalog](https://github.com/clashssd/uni-hub-catalog) adding the entry to `catalog.json`.

## Manifest schema

| Field | Type | Notes |
|---|---|---|
| `id` | string | Unique kebab-case identifier, matches the directory name |
| `name` | string | Display name |
| `version` | semver | e.g. `1.0.0` |
| `platform` | string[] | subset of `windows`, `linux`, `macos` |
| `type` | string | `widget` or `utility` |
| `runtime` | string | `js`, `python`, etc. |
| `entry` | string | Path to the entry file relative to the plugin dir |
| `ui` | string | Path to the HTML UI file (or `""` for headless) |
| `deps` | string[] | Runtime dependencies, e.g. `["node >= 16"]` |
