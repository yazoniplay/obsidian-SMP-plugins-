# obsidian-SMP-plugins-

## ObsidianSMP

A Paper plugin that adds the Obsidian armor set: helmet, chestplate, leggings and boots with dark obsidian plating and glowing purple trim.

### Contents

- `src/` - Paper plugin (Java 21, Paper API 1.21.4).
- `resourcepack/` - Resource pack with the inventory textures and item models for the set.
- `tools/generate_textures.py` - Regenerates the four 16x16 textures in `resourcepack/`.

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

### Known limitations

- Worn-armor textures on the player are not replaced. Vanilla netherite worn textures are used. Changing those requires an equipment asset, which is not included yet.
- Armor stats (protection, toughness, durability) are the vanilla netherite values.
- Textures are an approximation of the reference art, not a pixel-exact copy.
