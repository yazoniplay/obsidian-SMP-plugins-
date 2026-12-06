package com.openminde.obsidiansmp;

import org.bukkit.Material;
import org.bukkit.inventory.EquipmentSlot;

/**
 * The four pieces of the Obsidian armor set.
 *
 * <p>Each piece uses a vanilla netherite armor item as its base, so durability, protection and
 * equip behaviour match netherite. The item model key points at a resource pack model that
 * supplies the obsidian/purple texture.
 */
public enum ObsidianArmorPiece {

    HELMET("Obsidian Helmet", Material.NETHERITE_HELMET, EquipmentSlot.HEAD, "obsidian_helmet",
            "OOO", "OAO"),

    CHESTPLATE("Obsidian Chestplate", Material.NETHERITE_CHESTPLATE, EquipmentSlot.CHEST,
            "obsidian_chestplate", "O O", "OAO", "OOO"),

    LEGGINGS("Obsidian Leggings", Material.NETHERITE_LEGGINGS, EquipmentSlot.LEGS,
            "obsidian_leggings", "OOO", "OAO", "O O"),

    BOOTS("Obsidian Boots", Material.NETHERITE_BOOTS, EquipmentSlot.FEET, "obsidian_boots",
            "OAO", "O O");

    private final String displayName;
    private final Material baseMaterial;
    private final EquipmentSlot slot;
    private final String modelId;
    private final String[] recipeShape;

    ObsidianArmorPiece(String displayName, Material baseMaterial, EquipmentSlot slot, String modelId,
            String... recipeShape) {
        this.displayName = displayName;
        this.baseMaterial = baseMaterial;
        this.slot = slot;
        this.modelId = modelId;
        this.recipeShape = recipeShape;
    }

    public EquipmentSlot slot() {
        return slot;
    }

    public String displayName() {
        return displayName;
    }

    public Material baseMaterial() {
        return baseMaterial;
    }

    public String modelId() {
        return modelId;
    }

    /** Crafting grid rows. {@code O} = obsidian, {@code A} = amethyst shard, space = empty. */
    public String[] recipeShape() {
        return recipeShape.clone();
    }

    /** Parses a command argument such as {@code helmet}. Returns null when unknown. */
    public static ObsidianArmorPiece fromArgument(String argument) {
        for (ObsidianArmorPiece piece : values()) {
            if (piece.name().equalsIgnoreCase(argument)) {
                return piece;
            }
        }
        return null;
    }
}
