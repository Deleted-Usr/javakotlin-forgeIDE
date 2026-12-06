package com.willclay.forgeide.services.settings.theme;

import com.formdev.flatlaf.FlatDarkLaf;

/// The Godot editor's default dark look (the neutral grey "Modern" style that
/// Godot 4.6+ ships with). FlatLaf loads the matching GodotDarkLaf.properties
/// resource alongside its standard dark defaults.
public final class GodotDarkLaf extends FlatDarkLaf
{
    @Override
    public String getName() { return "Godot Dark"; }

    @Override
    public String getDescription() { return "Neutral grey surfaces with Godot's blue accent"; }
}
