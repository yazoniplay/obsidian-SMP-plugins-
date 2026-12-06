package com.openminde.obsidiansmp;

import org.bukkit.command.PluginCommand;
import org.bukkit.plugin.java.JavaPlugin;

public final class ObsidianSMPPlugin extends JavaPlugin {

    @Override
    public void onEnable() {
        ObsidianArmorFactory factory = new ObsidianArmorFactory();

        PluginCommand command = getCommand("obsidianarmor");
        if (command == null) {
            getLogger().severe("Command 'obsidianarmor' is missing from plugin.yml; disabling.");
            getServer().getPluginManager().disablePlugin(this);
            return;
        }
        ObsidianArmorCommand executor = new ObsidianArmorCommand(factory);
        command.setExecutor(executor);
        command.setTabCompleter(executor);

        ObsidianArmorRecipes.register(this, factory);

        getLogger().info("Obsidian armor set enabled.");
    }
}
