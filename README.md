# obsidian-SMP-plugins-

## ObsidianSMP

A Paper plugin that adds the Obsidian armor set: helmet, chestplate, leggings and boots with dark obsidian plating and glowing purple trim.

### Contents

- `src/` - Paper plugin (Java 21, Paper API 1.21.11).
- `resourcepack/` - Resource pack with the inventory textures and item models for the set.
- `tools/generate_textures.py` - Regenerates the four 16x16 inventory icons.
- `tools/generate_worn_textures.py` - Regenerates the worn-armor textures (humanoid and leggings layers).
- `tools/generate_part_models.py` - Regenerates the 3D helmet horns/crest and shoulder crystal models.

### Crafting

Each piece is a shaped recipe. `O` = obsidian, `A` = amethyst shard.

| Piece | Shape |
| --- | --- |
| Helmet | `OOO` / `OAO` |
| Chestplate | `O O` / `OAO` / `OOO` |
| Leggings | `OOO` / `OAO` / `O O` |
| Boots | `OAO` / `O O` |

### Command

`/obsidianarmor <helmet|chestplate|leggings|boots|all> [player]` - requires the `obsidiansmp.give` permission (ops by default).

### Build

Requires Java 21 and Maven.

```
mvn package
```

The jar is written to `target/obsidian-smp-1.0.0.jar`. Copy it into the server's `plugins/` folder.

### Resource pack

Upload or place `resourcepack/` as a resource pack for the server (or zip its contents). The item models are referenced via the `obsidiansmp` namespace, so the pack must be active for the inventory icons to show the obsidian texture.

### How the 3D parts work

Vanilla armor textures are flat, so the helmet horns, crest and shoulder crystals are separate 3D models. While a player wears the Obsidian helmet or chestplate, the plugin spawns an item display entity for each part and moves it with the player every tick. The displays are non-persistent and removed on quit, death, pose change (swimming, gliding, sleeping) and plugin disable. They render at full brightness.

### Known limitations

- The 3D parts are drawn from a reference screenshot, not the original model, so proportions are approximate.
- Part orientation (front/back) and alignment with animated armor have not been tested in game.
- Display entities follow the player with a one-tick delay and are not part of the player model, so they can lag slightly at high speed.
- The flat armor textures do not glow; only the 3D parts are rendered full-bright.
- The jar has not been compiled against the Paper API in the build environment. Targets Paper 1.21.11 (resource pack format 75).
