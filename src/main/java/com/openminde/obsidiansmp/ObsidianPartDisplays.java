package com.openminde.obsidiansmp;

import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;
import java.util.UUID;

import org.bukkit.Location;
import org.bukkit.NamespacedKey;
import org.bukkit.Material;
import org.bukkit.entity.Display;
import org.bukkit.entity.ItemDisplay;
import org.bukkit.entity.Player;
import org.bukkit.entity.Pose;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.plugin.Plugin;
import org.bukkit.scheduler.BukkitRunnable;

/**
 * Renders the 3D parts that vanilla armor textures cannot draw: the helmet horns and crest, and
 * the shoulder crystals. Each is an {@link ItemDisplay} pinned to the wearer every tick.
 *
 * <p>A part exists only while its armor piece is worn. Displays are non-persistent, so they never
 * survive a restart.
 */
public final class ObsidianPartDisplays implements Listener {

    private static final String HEAD_MODEL = "part_head";
    private static final String CHEST_MODEL = "part_chest";

    /** Distance from the feet to the centre of the head / torso, in blocks. */
    private static final double HEAD_CENTER_STANDING = 1.75;
    private static final double HEAD_CENTER_SNEAKING = 1.45;
    private static final double CHEST_CENTER_STANDING = 1.125;
    private static final double CHEST_CENTER_SNEAKING = 0.95;

    private static final Display.Brightness FULL_BRIGHT = new Display.Brightness(15, 15);

    private final Plugin plugin;
    private final ObsidianArmorFactory factory;
    private final Map<UUID, ItemDisplay> heads = new HashMap<>();
    private final Map<UUID, ItemDisplay> chests = new HashMap<>();

    public ObsidianPartDisplays(Plugin plugin, ObsidianArmorFactory factory) {
        this.plugin = plugin;
        this.factory = factory;
    }

    public void start() {
        new BukkitRunnable() {
            @Override
            public void run() {
                tick();
            }
        }.runTaskTimer(plugin, 1L, 1L);
    }

    public void removeAll() {
        heads.values().forEach(ItemDisplay::remove);
        chests.values().forEach(ItemDisplay::remove);
        heads.clear();
        chests.clear();
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        discard(heads, event.getPlayer().getUniqueId());
        discard(chests, event.getPlayer().getUniqueId());
    }

    private void tick() {
        for (Player player : plugin.getServer().getOnlinePlayers()) {
            boolean visible = isUpright(player);

            boolean wearsHelmet = visible
                    && factory.pieceOf(player.getInventory().getHelmet()) == ObsidianArmorPiece.HELMET;
            boolean wearsChestplate = visible
                    && factory.pieceOf(player.getInventory().getChestplate()) == ObsidianArmorPiece.CHESTPLATE;

            double headY = player.isSneaking() ? HEAD_CENTER_SNEAKING : HEAD_CENTER_STANDING;
            double chestY = player.isSneaking() ? CHEST_CENTER_SNEAKING : CHEST_CENTER_STANDING;

            Location headLocation = player.getLocation().add(0, headY, 0);
            Location chestLocation = player.getLocation().add(0, chestY, 0);
            chestLocation.setYaw(player.getBodyYaw());
            chestLocation.setPitch(0f);

            update(heads, player, wearsHelmet, HEAD_MODEL, headLocation);
            update(chests, player, wearsChestplate, CHEST_MODEL, chestLocation);
        }
        purgeInvalid(heads);
        purgeInvalid(chests);
    }

    /** Parts are hidden while the pose would put them in the wrong place (swimming, gliding, sleeping). */
    private static boolean isUpright(Player player) {
        if (player.isDead() || player.isInvisible()) {
            return false;
        }
        Pose pose = player.getPose();
        return pose == Pose.STANDING || pose == Pose.SNEAKING;
    }

    private void update(Map<UUID, ItemDisplay> displays, Player player, boolean wanted, String modelId,
            Location target) {
        UUID id = player.getUniqueId();
        ItemDisplay display = displays.get(id);

        if (!wanted) {
            discard(displays, id);
            return;
        }
        if (display == null || !display.isValid() || !display.getWorld().equals(target.getWorld())) {
            discard(displays, id);
            display = spawn(target, modelId);
            displays.put(id, display);
            return;
        }
        display.teleport(target);
    }

    private ItemDisplay spawn(Location location, String modelId) {
        return location.getWorld().spawn(location, ItemDisplay.class, display -> {
            display.setItemStack(modelStack(modelId));
            display.setItemDisplayTransform(ItemDisplay.ItemDisplayTransform.NONE);
            display.setBrightness(FULL_BRIGHT);
            display.setTeleportDuration(1);
            display.setPersistent(false);
            display.setInvulnerable(true);
        });
    }

    private static ItemStack modelStack(String modelId) {
        ItemStack stack = new ItemStack(Material.PAPER);
        ItemMeta meta = stack.getItemMeta();
        meta.setItemModel(new NamespacedKey(ObsidianArmorFactory.MODEL_NAMESPACE, modelId));
        stack.setItemMeta(meta);
        return stack;
    }

    private static void discard(Map<UUID, ItemDisplay> displays, UUID id) {
        ItemDisplay display = displays.remove(id);
        if (display != null) {
            display.remove();
        }
    }

    private static void purgeInvalid(Map<UUID, ItemDisplay> displays) {
        Iterator<Map.Entry<UUID, ItemDisplay>> it = displays.entrySet().iterator();
        while (it.hasNext()) {
            if (!it.next().getValue().isValid()) {
                it.remove();
            }
        }
    }
}
