# Crew Stats 1.1

Windows x64, Dirt Town Steam build 27535554 (8bc760ee0dcf). Includes Dirt Town Mod Loader 4.1.7.

Close Dirt Town, extract the whole ZIP outside the game folder, and run Install.cmd. It defaults to D:\SteamLibrary\steamapps\common\Dirt Town. For another library run .\Install.ps1 -Game "your Dirt Town folder" from PowerShell. If the matching loader is already installed you can also copy mods\CrewStats into the game's mods directory. A different version.dll, including standalone Big Crew, conflicts with this loader. The installer leaves it in place and stops.

**Updating from 1.0** Close the game and rename mods\CrewStats to mods\_CrewStats-1.0 before installing. Use a unique backup name if needed. The loader keeps your existing hotkey and adds missing defaults. To roll back, move the new folder outside mods and restore the old folder name.

## Toolbox settings

With Toolbox installed, open **Toolbox > Crew Stats** from the main menu. Enter a value and choose **Save** on that row. To restore a default, choose **Default** and then **Save**. Toolbox is optional and distributed separately. You can also edit mod_configs\CrewStats.ini with the game closed after the first run.

| Setting | Default | Values |
| --- | --- | --- |
| toggle | Ctrl+F6 | Loader key combination |
| start visible | off | on or off |
| scale percent | 100 | 75 to 150, limited to fit the screen |
| position | center | left, center or right |
| refresh ms | 500 | 250 to 3000 milliseconds |
| show jitter | on | on or off |
| show route | on | on or off |

Invalid display values use their defaults. Turn both extra columns off for a compact roster.

## Reading the panel

Press **Ctrl+F6** on a site to show or hide the list. By default the overlay starts hidden and refreshes twice a second. It reads the local game's roster and network statistics without sending packets or modifying the session. It does not raise the player limit.

- The numbers are game slots. Slot 00 is the host. Your row is highlighted.
- Ping is the game's smoothed round-trip time in milliseconds. Jitter shows how much that timing varies. Lower is better for both.
- Route shows the game's relay flag. Local identifies your own machine. A missing reading appears as --, including for yourself or a player without a measured link to you. These are measurements from your game and can differ from the host's readings.
- If a player's name is unavailable, use the slot number. Long names are clipped.

To disable, close the game and rename mods\CrewStats to mods\_CrewStats. Leave the shared loader and settings in place.

The network layout is specific to this game build. The release was tested with simulated roster data and disposable installs. Live host and guest checks are pending. For a live check, compare names and roles on both sides, watch a guest leave and rejoin, and confirm ping changes and unavailable readings.
