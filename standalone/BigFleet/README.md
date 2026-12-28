# Big Fleet 1.0.2

Raises the per-site vehicle cap from 20 to 50 in Dirt Town 0.2.0 for Windows x64, Steam build 27535554 (8bc760ee0dcf). Parked tools, vehicle exemptions and pricing rules stay the same.

Version 1.0.2 fixes an illegal-instruction crash on CPUs without AVX-512.

### Dirt Town Mod Launcher

Open Settings, click Check mods, then download Big Fleet v1.0.2 in the Garage and enable it. If v1.0 reported "Wrong standalone mod folder", just refresh and retry. The failed download did not install anything.

### Manual installation

If you installed 1.0 manually, close the game and move mods/VehicleLimit outside the game before using either method. To keep a custom limit, copy mod_configs/VehicleLimit.ini to mod_configs/BigFleet.ini only if the new file does not already exist. Use one installation method at a time.

1. Close the game. Extract the entire ZIP and run Install.cmd. For a different library, open PowerShell in this folder and run .\Install.ps1 -Game 'E:\SteamLibrary\steamapps\common\Dirt Town' with your actual path.
2. Start the game from Steam. Check mods/modloader.log for "Site limit ready: 50". Select a counted vehicle in the delivery menu and look for a total of 50.
3. Optional setting in Toolbox > Big Fleet is "site limit" (20 through 50). Save and restart the game. Without Toolbox edit mod_configs/BigFleet.ini while the game is closed.

The installer includes Dirt Town Mod Loader 4.1.7 and reuses an identical version.dll. It stops if another loader or standalone Big Crew occupies that file. Avoid other vehicle cap mods. The plugin changes running memory only.

Use a disposable site first. Live delivery, saving and reloading above 20, performance and multiplayer have not been tested. For co-op testing install on the host and all players with matching settings. A stock host can still refuse vehicle 21. Extra machines may reduce frame rate.

Before lowering the cap or uninstalling, send back surplus vehicles to get within the new limit (20 for vanilla) and save. Close the game and move mods/BigFleet outside the game folder. For upgrades keep that backup and run the new installer. Leave mod_configs, shared version.dll and other mods in place.
