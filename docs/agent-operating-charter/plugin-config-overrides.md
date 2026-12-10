# Plugin Config Overrides

This inventory lists active settings in public L4D2 SourceMod configs whose values differ from their
recorded defaults. Each section identifies the config and its owning package, base layer, profile or instance.
Maintain the registry by hand in the same change as the configuration override. Use one linked section per
config, list changes in the order they appear in the file, and remove entries when a setting returns to its default.

Read defaults from generated SourceMod comments or verified inline annotations such as `// def 0`.

## [packages/autoreload/common / sm_autoreload.cfg](../../servers/l4d2/packages/autoreload/common/left4dead2/cfg/sourcemod/sm_autoreload.cfg)

| Setting                   | Default | Value |
|---------------------------|---------|-------|
| `sm_autoreload_track_new` | `"0"`   | `"1"` |
