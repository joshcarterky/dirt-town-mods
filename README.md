# Dirt Town Mods

Official mod updates for [Dirt Town Mod Launcher](https://github.com/joshcarterky/dirt-town-mod-launcher). Windows x64, Steam build 27535554 and Dirt Town Mod Loader 4.1.7.

Starting with launcher 1.4.3, open **Settings → Check mods** and approve the download. Select mods in the Garage. Earlier launchers only use their built-in copies. The ZIP is an update for the launcher. Keep it out of the Steam folder.

| Mod | Purpose |
| --- | --- |
| Toolbox | In-game settings menu with adjustable size, button position and help text |
| Blade Scale (PushHUD) | Equipment loads, blade pile estimates and Toolbox HUD controls |
| Long View | Adjustable vehicle chase camera zoom from 125% to 300% |
| Big Bang | Experimental dynamite limit from 3 to 25 with Toolbox |
| 8-player mod (big-crew) | Host limits from 4 to 8 players through Toolbox |

### Big Bang 2.0

Requires launcher 1.4.13 or later. Big Bang 2.0 uses a native DLL for solo and host play on build 27535554. It replaces the old rock.toml edit and keeps existing profiles. Enable Big Bang in Garage. In Toolbox, choose 3 to 25 charges (default 10), save and restart Dirt Town. Guests keep normal limits. Check Logs > Mod loader for the active limit. Multiplayer synchronization is experimental. Test on a spare site.

### Toolbox 1.5.1

This update fixes an illegal-instruction crash on CPUs without AVX-512.

Every editable setting now has a dropdown. Pick a value and click **Save** on that row. Choose **Custom...** where available for exact offsets, sizes, refresh intervals or key bindings. **Undo** discards your unsaved edit. Existing settings stay in place until you save a change.

Update Toolbox in the launcher to get dropdowns for all five pack mods and the separately installed Crew Stats and True MPH mods. This release includes the 1.4.1 startup crash fix.

Enable **Toolbox** in the Garage. On the main menu, click **TOOLBOX** between **MODS** and **QUIT**, then select **Toolbox** in the mod list. Choose a value and press **Save** on that row. Changes apply immediately. To restore a setting, click **Default** and then **Save**.

- **Button position** defaults to **Menu row**. The old Top right setting now uses this row automatically. Choose **Upper right** to return to that floating position. Other saved positions stay in place.
- **Menu size** adjusts the window from 80% to 150% of its normal size, limited by screen space. It starts at 100%.
- **Show descriptions** controls help text under all mod settings. It starts on.
- **Floating button size** adjusts floating buttons from 80% to 150%. In the menu row, Toolbox uses the game’s own button height and spacing.
- **Open shortcut** opens Toolbox on the main menu. Choose F6, F9, Ctrl+F6, Ctrl+F9 or Alt+T. It starts off to avoid conflicts. The button always remains available.

### 8-player mod 1.2.0

Enable **8-player mod** and **Toolbox** in the Garage. Start Dirt Town, open **Toolbox → 8-player mod** and save each change. Restart Dirt Town with both mods enabled before hosting.

- **Host limit** sets the total number of players, including the host, from 4 to 8. The default is 8. A lower hosting limit leaves your guest capacity at eight.
- **Detailed log** includes individual changes in Game.log under %LOCALAPPDATA%\8-player mod. Turn it off to keep the summary and errors.

Launching without the loader uses the defaults. Keep the same mod pack on every computer. The launcher group code identifies the build and DLL, so confirm the host limit separately.

### Blade Scale 1.5

**LOAD** and **VOL** show estimated weight and volume for a recognized bed, bucket or mounted container, including supported directly towed trailers. The reading updates while stopped or reversing. **EMPTY** means a verified empty container. **NO LOAD DATA** means the meter could not read a container.

The HUD starts on for seated equipment. It reads one container at a time, prioritizing the onboard container. Separate rocks and cargo outside the container are excluded. Custom equipment and additional trailers may have no reading.

**PUSH** and **PILE** estimate the weight and volume of newly raised terrain connected to the blade. Approach from clear ground. The estimate refreshes ten times per second and can shrink as the pile spills. Reversing clears it. With show last enabled, **LAST** holds the previous reading for up to three seconds when stopped.

**NO PILE DATA** means ground was cut without a measurable mound. Zero means no pile was detected. Loose particles, detached rocks, pre-existing piles and the actual blade angle may be missed. **EST** means unknown layers used 1.6 t/m³. Live calibration is pending.

Enable **Blade Scale** and **Toolbox** in Garage. Open **Toolbox → Blade Scale** on the game's main menu. Choose a value and click **Save** for each field. The HUD reads changes during play. Existing key bindings and offsets carry over.

| Setting | Values |
| --- | --- |
| mass unit | `tonnes` (default) or `US tons` (short tons) |
| volume unit | `m3` (default) or `yd3` |
| start visible, show material, show last | `on` (default) or `off` for each |
| position | `auto` above the instruments, `top left`, `top right`, `bottom left` or `bottom right` |
| scale percent | 50–200, default 100 |
| horizontal offset, vertical offset | Pixels, positive moves right or down |
| hud percent | Fallback instrument size, 50–300, default 150 |

**Ctrl+F7** toggles the meter. **Ctrl+F8** refreshes cargo or resets the terrain baseline for a blade. Reset blades on clear ground.

### Long View 1.1

Enable **Long View** and **Toolbox** in the Garage. On the game’s main menu, open **Toolbox → Long View**, choose **maximum zoom percent** and click **Save**. Use 125 to 300 in steps of 5. For example, choose 200 for twice the normal camera distance. Other steps round down. Invalid entries use the 300% default.

Scroll in third-person vehicle view or open Camera distance to apply the new limit. Cab view is unchanged. Long View also runs without Toolbox.

Back up saves before trying experimental mods. Use matching versions with friends. These native plugins are unsigned. The launcher checks the GitHub release digest and trusts this repository.

## Standalone mods

[Big Fleet 1.0.2](https://github.com/joshcarterky/dirt-town-mods/releases/tag/big-fleet-v1.0.2) raises the site vehicle limit from 20 to 50. Download **Big-Fleet-1.0.2.zip** separately. Set the limit in Toolbox and restart the game. Live gameplay and multiplayer are unverified. See the [installation guide](standalone/BigFleet/README.md).

[Crew Stats 1.3](https://github.com/joshcarterky/dirt-town-mods/releases/tag/crew-stats-v1.3) adds lag, fast update loss and a connection summary to the roster. Download **Crew-Stats-1.3.zip** separately. Press **F6** on a site. Upgrading from Ctrl+F6? Set **Toolbox > Crew Stats > toggle** to **F6** and save. See the [install and upgrade guide](standalone/CrewStats/README.md).

[True MPH 1.2.3](https://github.com/joshcarterky/dirt-town-mods/releases/tag/true-mph-v1.2.3) shows green ground speed for the vehicle you drive and the range maximum when available. Download **True-MPH-1.2.3.zip** separately from the launcher pack. Open **Toolbox → True MPH** to set the display mode, units and decimal places. See the [install and upgrade guide](standalone/TrueMPH/README.md).

## Publish an update

1. Replace the changed files under **mods** and bump the version in the corresponding mod.toml. Keep the existing names, paths, loader API, game build and 8-player protocol. Test locally. Never add game files, settings, logs or saves.
2. Commit the changes and push main. Use Python 3.11+ and GitHub CLI signed in with release access. From this directory run the following with a higher pack version and your own notes.

    python publish.py 1.0.1 "Describe the changes"

The script packages the committed files, checks the layout and publishes a new stable GitHub release. Every pack includes all five mods. To roll back, restore the known-good files and publish a higher version. New mod slots, loader changes or game compatibility changes require launcher work.

See [licenses](LICENSE.txt).
