package com.openminde.obsidiansmp;

import java.util.Locale;

import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.inventory.ShapedRecipe;
import org.bukkit.plugin.Plugin;

/** Registers the crafting recipe for each Obsidian armor piece. */
public final class ObsidianArmorRecipes {

    private static final char OBSIDIAN_INGREDIENT = 'O';
    private static final char AMETHYST_INGREDIENT = 'A';

    private ObsidianArmorRecipes() {
    }

    public static void register(Plugin plugin, ObsidianArmorFactory factory) {
        for (ObsidianArmorPiece piece : ObsidianArmorPiece.values()) {
            NamespacedKey key = new NamespacedKey(plugin, "obsidian_" + piece.name().toLowerCase(Locale.ROOT));

            // Re-registering on /reload would otherwise log a duplicate-key warning.
            Bukkit.removeRecipe(key);

            ShapedRecipe recipe = new ShapedRecipe(key, factory.create(piece));
            recipe.shape(piece.recipeShape());
            recipe.setIngredient(OBSIDIAN_INGREDIENT, Material.OBSIDIAN);
            recipe.setIngredient(AMETHYST_INGREDIENT, Material.AMETHYST_SHARD);
            Bukkit.addRecipe(recipe);
        }
    }
}
