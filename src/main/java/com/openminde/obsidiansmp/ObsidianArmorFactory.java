package com.openminde.obsidiansmp;

import java.util.List;

import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.NamespacedKey;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.inventory.meta.components.EquippableComponent;
import org.bukkit.persistence.PersistentDataContainer;
import org.bukkit.persistence.PersistentDataType;

/** Builds Obsidian armor items and recognises them later by a persistent data marker. */
public final class ObsidianArmorFactory {

    /** Namespace of the resource pack that ships the obsidian item models. */
    public static final String MODEL_NAMESPACE = "obsidiansmp";

    /** Id of the equipment asset (assets/obsidiansmp/equipment/obsidian.json). */
    private static final String WORN_MODEL_ID = "obsidian";

    private static final TextColor OBSIDIAN_PURPLE = TextColor.color(0xB66BFF);
    private static final TextColor MUTED_PURPLE = TextColor.color(0x8A6BAA);

    private static final NamespacedKey PIECE_KEY = new NamespacedKey(MODEL_NAMESPACE, "obsidian_armor_piece");

    public ItemStack create(ObsidianArmorPiece piece) {
        ItemStack stack = new ItemStack(piece.baseMaterial());
        ItemMeta meta = stack.getItemMeta();

        meta.displayName(Component.text(piece.displayName(), OBSIDIAN_PURPLE)
                .decoration(TextDecoration.ITALIC, false));
        meta.lore(List.of(
                Component.text("Part of the Obsidian Armor Set", MUTED_PURPLE)
                        .decoration(TextDecoration.ITALIC, false)));
        meta.setItemModel(new NamespacedKey(MODEL_NAMESPACE, piece.modelId()));

        // Points the worn-armor renderer at equipment/obsidian.json in the resource pack.
        EquippableComponent equippable = meta.getEquippable();
        equippable.setSlot(piece.slot());
        equippable.setModel(new NamespacedKey(MODEL_NAMESPACE, WORN_MODEL_ID));
        meta.setEquippable(equippable);
        meta.getPersistentDataContainer().set(PIECE_KEY, PersistentDataType.STRING, piece.name());

        stack.setItemMeta(meta);
        return stack;
    }

    /** Returns the piece this stack was created as, or null if it is not Obsidian armor. */
    public ObsidianArmorPiece pieceOf(ItemStack stack) {
        if (stack == null || !stack.hasItemMeta()) {
            return null;
        }
        PersistentDataContainer container = stack.getItemMeta().getPersistentDataContainer();
        String stored = container.get(PIECE_KEY, PersistentDataType.STRING);
        return stored == null ? null : ObsidianArmorPiece.fromArgument(stored);
    }
}
