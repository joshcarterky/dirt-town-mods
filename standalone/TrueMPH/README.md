# True MPH 1.2.3

True MPH follows the machine you control, including trucks, dozers, excavators, loaders, graders, rollers and custom vehicles. It uses the position supplied by the loader, so no vehicle list is needed. It resets when switching vehicles and hides on foot.

Dirt Town for Windows x64, Steam build 27535554. Includes Dirt Town Mod Loader 4.1.7. Toolbox is optional and installed separately.

## Install or update

**Pitstop** users can close the game and update True MPH in the Garage. For a manual installation, follow the steps below.

1. Close Dirt Town and extract the entire ZIP outside the game folder.
2. If upgrading from an earlier version, move the old mods\TrueMPH folder outside the game directory as a backup. Keep mod_configs and the matching loader in place.
3. Run Install.cmd for D:\SteamLibrary\steamapps\common\Dirt Town. For another library run .\Install.ps1 -Game "your Dirt Town folder" in PowerShell. The installer stops if a different version.dll is present or the mod is already installed.

## Reading the HUD

Drive a machine and change ranges. **MAX** on the left follows the selected range. **CURRENT** on the right shows measured ground speed in green. For example, a range marked 5.5 m/s shows 12.3 / 0.0 MPH while stopped. Both numbers use the same units and decimal setting.

MAX converts the detected lower-left speed field (m/s, MPH or km/h). It assumes this field shows the range limit. Custom displays that show other data may give a different result. Very narrow panels keep their original text and use a separate badge. If the mod cannot read that field, a separate badge shows -- for MAX and still shows current speed. The display is local to your game. Other players do not need this plugin to see their own stock HUD.

## Toolbox settings

Open **Toolbox** in the main menu, select **True MPH**, enter a value and click **Save** for each setting. Use **Default** then **Save** to restore an option. Without Toolbox, edit mod_configs\TrueMPH.ini with the game closed or use the defaults.

| Setting | Default | Values |
| --- | --- | --- |
| display | auto | auto replaces the lower-left speed field when detected and otherwise draws a badge. badge leaves the original reading visible and adds a separate dual readout. off keeps only the stock HUD. |
| units | MPH | MPH, km/h or m/s |
| decimal places | 1 | 0, 1 or 2 |

Invalid entries use the default for that setting. The mod checks settings twice a second while driving. It measures horizontal distance over roughly 0.15 seconds of frame time. Reverse speed is positive. Vertical movement is ignored. The reading starts at zero and may lag a stop or sudden turn slightly.

To roll back, close Dirt Town, move mods\TrueMPH out of the game folder and restore your backup. Leave the shared loader and other mods in place.

Simulated HUD and settings tests passed. Live alignment, calibration and multiplayer remain unverified.
