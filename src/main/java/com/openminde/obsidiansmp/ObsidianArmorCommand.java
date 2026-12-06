package com.openminde.obsidiansmp;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.Map;

import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.command.Command;
import org.bukkit.command.CommandExecutor;
import org.bukkit.command.CommandSender;
import org.bukkit.command.TabCompleter;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;

/**
 * {@code /obsidianarmor <helmet|chestplate|leggings|boots|all> [player]}.
 */
public final class ObsidianArmorCommand implements CommandExecutor, TabCompleter {

    private static final String ALL = "all";

    private final ObsidianArmorFactory factory;

    public ObsidianArmorCommand(ObsidianArmorFactory factory) {
        this.factory = factory;
    }

    @Override
    public boolean onCommand(CommandSender sender, Command command, String label, String[] args) {
        if (args.length < 1 || args.length > 2) {
            return false;
        }

        List<ObsidianArmorPiece> pieces = resolvePieces(args[0]);
        if (pieces == null) {
            sender.sendMessage("Unknown piece '" + args[0] + "'. Use helmet, chestplate, leggings, boots or all.");
            return true;
        }

        Player target = resolveTarget(sender, args);
        if (target == null) {
            return true;
        }

        for (ObsidianArmorPiece piece : pieces) {
            giveItem(target, factory.create(piece));
        }

        sender.sendMessage("Gave " + pieces.size() + " Obsidian armor piece(s) to " + target.getName() + ".");
        if (!target.equals(sender)) {
            target.sendMessage("You received Obsidian armor.");
        }
        return true;
    }

    @Override
    public List<String> onTabComplete(CommandSender sender, Command command, String alias, String[] args) {
        if (args.length == 1) {
            List<String> options = new ArrayList<>();
            for (ObsidianArmorPiece piece : ObsidianArmorPiece.values()) {
                options.add(piece.name().toLowerCase(Locale.ROOT));
            }
            options.add(ALL);
            return filter(options, args[0]);
        }
        if (args.length == 2) {
            List<String> names = new ArrayList<>();
            Bukkit.getOnlinePlayers().forEach(p -> names.add(p.getName()));
            return filter(names, args[1]);
        }
        return List.of();
    }

    private List<ObsidianArmorPiece> resolvePieces(String argument) {
        if (ALL.equalsIgnoreCase(argument)) {
            return Arrays.asList(ObsidianArmorPiece.values());
        }
        ObsidianArmorPiece piece = ObsidianArmorPiece.fromArgument(argument);
        return piece == null ? null : List.of(piece);
    }

    /** The named player, or the sender when no player argument is given. Null if not found. */
    private Player resolveTarget(CommandSender sender, String[] args) {
        if (args.length == 2) {
            return Bukkit.getPlayerExact(args[1]);
        }
        if (sender instanceof Player player) {
            return player;
        }
        return null;
    }

    private void giveItem(Player player, ItemStack stack) {
        Map<Integer, ItemStack> leftover = player.getInventory().addItem(stack);
        if (leftover.isEmpty()) {
            return;
        }
        Location drop = player.getLocation();
        leftover.values().forEach(item -> player.getWorld().dropItemNaturally(drop, item));
    }

    private static List<String> filter(List<String> options, String prefix) {
        String lower = prefix.toLowerCase(Locale.ROOT);
        return options.stream().filter(option -> option.startsWith(lower)).toList();
    }
}
