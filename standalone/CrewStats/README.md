# Crew Stats 1.3

Windows x64, Dirt Town Steam build 27535554 (8bc760ee0dcf). Includes Dirt Town Mod Loader 4.1.7.

Close Dirt Town, extract the whole ZIP outside the game folder, and run Install.cmd. It defaults to D:\SteamLibrary\steamapps\common\Dirt Town. For another library run .\Install.ps1 -Game "your Dirt Town folder" from PowerShell. If the matching loader is already installed you can also copy mods\CrewStats into the game's mods directory. A different version.dll, including standalone Big Crew, conflicts with this loader. The installer leaves it in place and stops.

**Updating from an older release** Close the game and rename mods\CrewStats to mods\_CrewStats-backup before installing. Use a unique backup name if needed. The loader keeps saved keys. If your old shortcut is Ctrl+F6, choose **Toolbox > Crew Stats > toggle > F6** and save. Ctrl+F6 is also the loader inspector shortcut. To roll back, move the new folder outside mods and restore the old folder name.

## Toolbox settings

With Toolbox installed, open **Toolbox > Crew Stats** from the main menu. Choose a value and press **Save** on that row. To restore a default, choose **Default** and then **Save**. Toolbox is optional and distributed separately. You can also edit mod_configs\CrewStats.ini with the game closed after the first run.

| Setting | Default | Values |
| --- | --- | --- |
| toggle | F6 | Loader key combination |
| start visible | off | on or off |
| scale percent | 100 | 75 to 150 percent of the game UI scale, limited to fit the screen |
| position | center | left, center or right |
| refresh ms | 500 | 250 to 3000 milliseconds |
| show jitter | on | on or off |
| show route | on | on or off |
| use defaults | off | on or off |
| show lag | on | Show game synchronization lag in milliseconds, separate from ping. |
| show loss | on | Show the percentage of fast updates lost on each link. |
| show backoff | off | Show the game update interval multiplier. Higher values mean less frequent updates. |
| show summary | on | Count the direct and relayed connections your game reports. |
| compact rows | off | Reduce the space between players. |
| hold to show | off | Hold the shortcut to view the roster. Overrides start visible. |
| show slots | on | Include the in-game slot number beside each name. |
| color ping | on | Green below 80 ms, amber below 150 ms and red above. Off uses plain ink. |
| show role | on | Show host and guest labels. |
| show ping | on | Show round-trip time in milliseconds. |

Set **Use defaults** to **on** and save for a centered clipboard at the game UI scale, hidden at startup, with lag, loss, jitter, route, ping, role and slot columns and a 500 ms refresh. Your toggle key stays active. Switch it off to use your saved settings again.

Invalid display values use their defaults. Hide any unwanted columns and turn compact rows on for a smaller panel.

## Reading the panel

Press **F6** on a site to show or hide the list. The clipboard follows the loader paper style and displays the assigned key along its bottom edge. By default the overlay starts hidden and refreshes twice a second. It reads the local game's roster and network statistics without sending packets or modifying the session. It does not raise the player limit.

- The numbers are game slots. Slot 00 is the host. Your row is highlighted.
- Ping is the game's smoothed round-trip time in milliseconds. Jitter shows how much that timing varies. Lower is better for both.
- Lag is the game's synchronization delay. Loss is the reported percentage of missing fast updates. It is specific to this update stream. Backoff is the game's ghost update interval multiplier. A higher multiplier spaces those updates farther apart.
- The summary counts measured direct and relayed links. A player without a reading still appears in the roster. A reported zero loss can also mean there have been no samples yet.
- Route shows the game's relay flag. Local identifies your own machine. A missing reading appears as --, including for yourself or a player without a measured link to you. These are measurements from your game and can differ from the host's readings.
- If a player's name is unavailable, use the slot number. Long names are clipped.

Each player who wants the overlay needs Crew Stats. Link readings depend on the viewing player's connection. Crew Stats uses in-game display names and slot numbers. It does not show account identifiers, coordinates, machine information or personal profiles, and it sends no data to other players.

To disable, close the game and rename mods\CrewStats to mods\_CrewStats. Leave the shared loader and settings in place.

The network layout is specific to this game build. The release was tested with simulated roster data and disposable installs. Live host and guest checks are pending. For a live check, compare names and roles on both sides, watch a guest leave and rejoin, and confirm ping changes and unavailable readings.
