<div align="center">

# ForeverGM Panel

**Scout a location. Build an encounter. Give your players a story to tell.**

![ForeverGM Panel – A Game Master summons a dragon above a world map](assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 **English** · [Deutsch](docs/readme/README.de.md) · [Русский](docs/readme/README.ru.md) · [Français](docs/readme/README.fr.md) · [Español](docs/readme/README.es.md)<br>
[Italiano](docs/readme/README.it.md) · [Português (Brasil)](docs/readme/README.pt-BR.md) · [한국어](docs/readme/README.ko.md) · [简体中文](docs/readme/README.zh-CN.md) · [繁體中文](docs/readme/README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 GM pages** · **12 localizations**

[**Download Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Download Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki) · [Install](#installation) · [Build an encounter](#build-an-encounter) · [Player support](#player-support) · [Server management](#server-management) · [Command reference](#command-reference) · [Changelog](ForeverGMPanel/CHANGELOG.txt)

</div>

Imagine your players arriving at a familiar crossroads. Tonight there's a barricade across the road, a guard shouting a warning and a dragon waiting on the other side.

With **ForeverGM Panel**, you can scout the crossroads, preview the barricade at full size and bring the guard to life from one in-game window. When a player needs help halfway through the event, their character, equipment and spells are just a few clicks away.

The panel gives Game Masters on **ForeverCore** a visual way to work with server commands. Search by name, inspect 3D models and hover over controls to see the commands behind them.

## Choose your build

| Build | What's inside |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | The version bundled with the ForeverCore launcher package. Includes all 11 pages, the 3D browsers, profession tools and world events. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | The latest build on this branch. Adds clearer confirmation cues, server-reported bot population settings and a fix for running commands while dead or in ghost form. |

> [!IMPORTANT]
> **Your server controls GM permissions.** The addon sends the same commands you could type yourself. You need a compatible ForeverCore server and an account authorized for the actions you want to perform. The Bots page uses PlayerbotV2.

## Installation

1. Close WoW and download **Stable** or **Dev** above.
2. Extract the ZIP. Open the repository folder and copy the **inner** `ForeverGMPanel` folder into `_forever_/Interface/AddOns/`. Replace your previous copy if you're updating.
3. Check that the file is at `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`.
4. Start the game, enable **ForeverGM Panel** in the AddOns list and type **`/fgm`** or click the minimap button.

**First time here?** Try `/fgm objects` and search for a familiar prop. Drag the model to rotate it and use the mouse wheel to zoom. You can explore the browser before placing anything in the world.

## Build an encounter

### 🗺️ Find the perfect spot

Open **Teleport** to search the server's saved locations or jump to a capital or Forever zone. Once you've found a good approach to the encounter, face the direction your players will arrive from and choose **Save Here**.

Your personal bookmark remembers the map, coordinates **and facing**. Call it *Crossroads Entrance* and you can return to the same viewpoint after every change. The bookmark stays local to you. You can also send a player to a saved server location, even while they're offline.

### 🏗️ See your build at full size

A barricade might look perfect in the model viewer and still block the entire road. **Objects** lets you check the fit before saving it.

1. Find an object by name, open your favorites or browse nearby objects.
2. Stand where you want the prop and select **Try in the World (30 s)**.
3. Confirm the preview and walk around it. The temporary copy disappears after 30 seconds.
4. When the placement looks right, place a saved copy. Use **Move Here** and the rotation controls to fine-tune the scene.

You can also activate an object, list its spawns or delete a placed copy. Check the selected spawn before editing a busy area.

### 🐉 Cast your characters

Open **Creatures**, search for a guard and inspect the live 3D model. Keep recurring characters in your favorites. If you want to see an NPC in its usual surroundings, **Go There** looks for a matching creature on your current map and falls back to a saved spawn.

| For this moment | Use this control |
| --- | --- |
| Rehearse the encounter | **Spawn for Now** creates a temporary creature at your position. |
| Keep a permanent gatekeeper | **Spawn Here (saved)** creates a persistent spawn. Check the model in the confirmation window first. |
| Warn approaching players | Target the guard and use **Say** or **Yell** to deliver a line in character. |
| Play a part yourself | **Morph** changes your appearance using a display ID. **Demorph** restores your usual look. |

### 🎪 Bring a festival to town

Open **Events** and select **Show Active Events** to see what's already running. Search by name or use the festival shortcuts for **Darkmoon Faire**, **Fishing Extravaganza** and seasonal celebrations.

Inspect the event details before starting or stopping it. Both actions ask for confirmation. After a change, use **Show Active Events** again to refresh the list from the server.

**An idea for your first event:** bookmark a fishing spot, preview a few props along the shore and give a temporary NPC the opening announcement. Then check the Fishing Extravaganza details and decide when to start it.

## Player support

### 🛡️ GM Tools and Players

A player reports that they're stuck. Open **GM Tools** for quick actions such as unstuck, dismount, revive and repair. Switch to **Players** to inspect your selected character in 3D before making changes.

- **Work behind the scenes.** Control GM mode, visibility, flight and your chat badge. Adjust movement speed and character size with sliders.
- **Investigate a character issue.** List active auras, inspect the target and use the available level, gold and character controls.
- **Handle moderation.** Set a duration and record a reason when issuing a mute or ban.

In **Dev**, **Kill**, **Remove Auras**, **Reset Cooldowns** and **Respawn** have their own **Use with care** section. A small **!** marks buttons that currently ask for confirmation.

### 🗡️ Items · Find a reward that fits

Search the server by item name and narrow the results by quality or type. Browse armor, weapons and mounts, then try armor and weapons on your own character in the live preview.

Keep event prizes in **Favorites** and check recently given items when another winner steps forward. Give an item to yourself, your target or a named character, send it by mail or look up who already owns it.

### 📖 Spells, talents and professions

Search the server's spell list or browse a class spellbook. Select a spell, check the recipient and confirm to teach it to yourself or your target. Talent search is included. Learning a spell leaves talent point allocation unchanged.

**Testing a crafting recipe?** Open **Spells & Talents → Professions** and select yourself, a player or a bot. You can recreate a specific skill level without leveling a new crafter from scratch.

| Control | Result |
| --- | --- |
| **Learn Profession** | Start at Apprentice with skill 1. |
| **Set Level** | Choose a skill from 1 to 300. Required ranks are learned first. |
| **Max (300)** | Learn every rank through Artisan and reach skill 300. |
| **Max Out + All Recipes** | Add every recipe the server knows for that profession. Unavailable for gathering professions and Fishing. |
| **Remove Profession** | Remove the profession, its skill and all learned recipes for that profession. |

The panel asks for confirmation and checks the target again before sending a profession command.

## Server management

### 📣 Server · Coordinate maintenance

Check server information and tickets, send an announcement and schedule a delayed restart or shutdown. If the group needs another minute to finish the encounter, **Cancel Restart / Shutdown** stops the countdown. Reload controls are available on the same page.

### 🤖 Bots · Manage the PlayerbotV2 population

Review reports and control world population. The fleet controls let you log all bots in or out, summon them or set their levels together. Check the scope before using these actions on a populated realm.

In **Dev**, opening **Bots** queries the server for its current **World Population** setting. Choose **Config** to hand control back to the server's configuration files.

### ⌨️ Console · Keep your most useful commands

Run a command directly, revisit your history or save a frequently used command for the next session. If you find yourself repeating the same checks before every event, keep them in **Saved Commands**.

## What's new in Dev?

| Version | Why it matters |
| --- | --- |
| **1.3.2** | **Revive works while you're a ghost.** When WoW blocks ordinary speech after death, the panel sends commands through a whisper to yourself. Thanks to Karrz for the report and fix. |
| **1.3.1** | Server-reported bot population, the **Config** button, clearer confirmation markers and a dedicated **Use with care** section. World event controls are now grouped on **Events**. |
| **1.3.0 · Stable** | Introduced the **Events** page with festival shortcuts, active event discovery and confirmed start and stop actions. |

[Read the full changelog](ForeverGMPanel/CHANGELOG.txt)

## Command reference

Jump straight to any page by adding its name to `/fgm`.

| World building | Player support | Administration |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Shortcut | Action |
| --- | --- |
| `/fgm` or `/forevergm` | Toggle the panel |
| `/fgm settings` | Open settings, also available by right-clicking the minimap button |
| `/fgm reset` | Reset the window position and show the panel |
| `/fgm minimap` | Show or hide the minimap button |
| `/fgm lang de` | Switch to German. Substitute any code below. |
| `/fgm help` | Print command help |

**Prefer a keybind?** Create a macro containing `/run ForeverGMPanel_Toggle()`, place it on an action bar and bind that slot to a key.

<details>
<summary><strong>Languages and in-game settings</strong></summary>

Choose **Options → AddOns → ForeverGM Panel** or use `/fgm lang` with one of these codes.

| Language | Code | Language | Code |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>Why didn't a command run?</strong></summary>

- **A search looks empty.** Searches query your server. Give the results a moment to arrive.
- **A command appeared in chat during combat.** Check the command and press Enter to send it.
- **A command was refused.** Hover over the control to identify the command and check your account permissions with the server administrator.
- **Buttons stopped responding after death.** The fix for dead characters and ghosts is included in Dev 1.3.2.

</details>

<details>
<summary><strong>Branches and archived versions</strong></summary>

The panel is developed in the PlayerbotV2 server module. New versions are copied into this repository.

- `ForeverGMPanel-dev` tracks the latest development build.
- `ForeverGMPanel-stable` tracks the version bundled with the launcher.
- `ForeverGMPanel-beta/<version>` preserves individual builds, starting with 1.3.0. Earlier changes are documented in the changelog.

</details>

## Guides and community

[English guide](ForeverGMPanel/README-EN.txt) · [Deutsche Anleitung](ForeverGMPanel/README-DE.txt) · [Join the Discord](https://discord.gg/QJBM6tR3E4)

Built by **Tempritscher (OxideGer)** for the WoW Forever community.

## Copyright and license

Copyright (C) 2026 Tempritscher (OxideGer)

Licensed under the [GNU General Public License, version 2](LICENSE). You may use, change and share this add-on. If you share it, changed or not:

- keep the copyright notices and the license,
- say clearly what you changed,
- make the complete source code available under the same license.

Passing this code off as your own or putting it into a closed-source project is not allowed.
