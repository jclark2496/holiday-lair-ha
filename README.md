<h1 id="holiday-lair">
  <picture>
    <source media="(max-width: 650px) and (prefers-color-scheme: dark)" srcset="docs/readme/cover-mobile-dark.jpg">
    <source media="(max-width: 650px)" srcset="docs/readme/cover-mobile-light.jpg">
    <source media="(prefers-color-scheme: dark)" srcset="docs/readme/cover-dark.jpg">
    <img src="docs/readme/cover-light.jpg" alt="Holiday Lair: a pine-green phone dashboard for Home Assistant, shown as the home screen with a decorated pine and the Holiday trees sheet">
  </picture>
</h1>

**Holiday Lair is a phone dashboard for Home Assistant, dressed for the holidays.** A decorated pine glows under a winter moon at the top of the home screen, with the house summed up in one line beneath it: “Doors locked, alarm off, 7 lights on.” Tap the Holiday tile to light the trees. Lights, security, climate, music, scenes and cameras each slide up as a sheet with string lights across the top.

It's my everyday dashboard, [Waterline](https://github.com/jclark2496/waterline-ha), in pine green and gold for December. It's rebuilt around a sample home so you can drop in your own devices. Looking for the original cabin dashboard? Holiday Lair 1.0, with the snowy cabin header and Holiday Pine theme, is still available as the [v1.0 release](https://github.com/jclark2496/holiday-lair-ha/tree/v1.0).

| Stage | Runs on | Tested | License |
| --- | --- | --- | --- |
| Live, version 2.0 | Home Assistant 2026.10+ and eight HACS cards | Home Assistant 2026.11.2 with sample devices | MIT |

**[Set it up](#quickstart)** · [Full setup guide](SETUP.md) · [Guide on forkthis](https://forkthis.ai/docs/holiday-lair-home-assistant/)

<a id="whats-on-each-screen"></a>

## What it can do

| Screen | What you can do |
| --- | --- |
| **Home** | A greeting with your first name over the glowing pine. One line sums up the doors, the alarm and how many lights are on, and a card shows the outside and inside temperatures. Six favorites: Cameras, Holiday (how many trees are lit), Alarm, Voice, Doors and Scenes. Below are room tiles with a power button each and a bar showing what's playing. |
| **Holiday trees** | A snowy cabin over a list of every tree, with All trees at the top. Tap one to switch it, or use All trees for the lot. |
| **Lights** | Chill, Sleep and Party. Four room tiles that count their lights ("2 of 3 on"). More lights for bedrooms, halls, offices and dining. **On now** lists every light that's on with a brightness slider. A light you just switched off stays there for five minutes, so a wrong tap is easy to undo. |
| **A room** | A photo of the room, an All switch, and a slider for each light. |
| **Security** | Disarm, arm Home or arm Away. Both locks with their battery level. Every door with when it last opened or closed. Smoke, CO, glass break and water leak sensors in one row, and a list of sensor batteries that are running low. |
| **Climate** | Two thermostats with separate heat-to and cool-to setpoints and mode buttons. Air quality for two rooms. |
| **Music** | Album art, playback controls and volume. Tap speakers to add them to the group or take them out, and hold one to move the music there. Start a playlist on whatever is selected. Search for a song, album or playlist and tap a result to play it. |
| **Scenes** | Moods that show when each was last used, holiday color scenes for each outdoor light, and whole-house buttons. |
| **Cameras** | One large view over nine thumbnails, each with its latest detection ("Person · Now"). Tap a thumbnail to make it the large view. Quick buttons for the porch, driveway, floodlight, patio and front door. |

The tab bar opens Lights, Security, Music and More. Kiosk Mode hides Home Assistant's header, and the button in the top-right corner gets it back. Holiday Lair is dark green whether the phone is in light or dark mode.

## See it

<details>
<summary>See every screen</summary>

| | | |
| --- | --- | --- |
| <img src="docs/screens/home.jpg" width="220" alt="Home screen: greeting for Alex over a decorated pine and moon, status line, temperatures, favorites and rooms"> | <img src="docs/screens/trees.jpg" width="220" alt="Holiday trees sheet: snowy cabin painting over All trees and four tree switches"> | <img src="docs/screens/lights.jpg" width="220" alt="Lights sheet with a string-light banner, scene buttons, room tiles and the On now list"> |
| <img src="docs/screens/lights-living-room.jpg" width="220" alt="Living Room sheet with a holiday-decorated room photo and light sliders"> | <img src="docs/screens/security.jpg" width="220" alt="Security sheet: alarm, locks, doors and safety sensors in green and gold"> | <img src="docs/screens/climate.jpg" width="220" alt="Climate sheet: two thermostats and air quality"> |
| <img src="docs/screens/music.jpg" width="220" alt="Music sheet: album art, controls, speakers and playlists"> | <img src="docs/screens/scenes.jpg" width="220" alt="Scenes sheet: moods and outdoor holiday color scenes"> | <img src="docs/screens/cameras.jpg" width="220" alt="Cameras sheet: a large view over nine thumbnails with detection badges"> |

</details>

The screenshots come from a test instance with sample devices and a made-up user called Alex. All of the artwork is original. The pine, the string lights and the snowy cabin are illustrations made for this project, and the room photos and camera images are AI-generated stand-ins, not a real house.

## Quickstart

<a id="requirements"></a>

### Requirements

- Home Assistant **2026.10 or newer**. Tested on 2026.11.2.
- These frontend cards, installed through [HACS](https://hacs.xyz/):

| Card | Used for | Tested version |
| --- | --- | --- |
| [button-card](https://github.com/custom-cards/button-card) | Nearly every tile, header and list row | 7.0.1 |
| [Bubble Card](https://github.com/Clooos/Bubble-Card) | The pop-up sheets | 3.4.3 |
| [Mushroom](https://github.com/piitaya/lovelace-mushroom) | Light sliders and speaker volume | 5.3.0 |
| [layout-card](https://github.com/thomasloven/lovelace-layout-card) | The phone-width grid | 2.4.7 |
| [card-mod](https://github.com/thomasloven/lovelace-card-mod) | Styling, plus `custom:mod-card` | 4.2.1 |
| [auto-entities](https://github.com/thomasloven/lovelace-auto-entities) | The On now list | 1.16.1 |
| [state-switch](https://github.com/thomasloven/lovelace-state-switch) | Swapping the volume slider per speaker | 1.9.6 |
| [Kiosk Mode](https://github.com/NemesisRE/kiosk-mode) | Hiding the header on phones | 16.0.0 |

Optional: [Music Assistant](https://music-assistant.io/), for playlists, search and moving music between speakers. Without it, play, pause, skip and volume still work.

### Install

1. **Install the eight cards** above in HACS, then refresh the app or browser.
2. **Add the helpers.** Copy [`packages/holiday-lair.yaml`](packages/holiday-lair.yaml) to `/config/packages/` and restart. It adds the two dropdowns the Music and Cameras sheets use, and the three scripts behind the Alarm, Chill and garden-tree buttons.
3. **Copy the artwork.** Put everything in [`www/holiday-lair/`](www/holiday-lair/) in `/config/www/holiday-lair/`. That's the pine, the banner, the cabin and four room photos.
4. **Point it at your devices.** Copy [`entities.yaml`](entities.yaml) to `my-entities.yaml` and write your own entity ID after each colon. List anything you don't have under `remove:`. Then run:
   ```bash
   python3 tools/rename.py my-entities.yaml dashboard.yaml > my-dashboard.yaml
   ```
5. **Create the dashboard.** Go to **Settings → Dashboards → Add dashboard → New dashboard from scratch**, with the URL `holiday-lair`. Open it, then choose **Edit → ⋮ → Raw configuration editor**. Paste `my-dashboard.yaml` and save.

Open `/holiday-lair/home` on your phone. You should see the greeting with your first name over the pine. [SETUP.md](SETUP.md) walks through each step.

## How it’s built

- **One paste.** The whole dashboard is a single `dashboard.yaml` of about 790 KB. Every card carries its own styles, so there's no theme file to install.
- **Sheets, not views.** The thirteen pop-ups (Holiday trees, Lights, each room, Security, Climate, Music, Scenes, Cameras and more) are Bubble Card sheets on the home view, opened by a URL hash such as `#trees`. Closing one puts you back on the home screen.
- **A small helpers package.** `packages/holiday-lair.yaml` adds two dropdowns that remember the selected speaker and camera, and three scripts behind the Alarm, Chill and garden-tree buttons. The greeting and clocks refresh from the Time & Date sensor.
- **A rename step instead of hand edits.** `tools/rename.py` rewrites the sample entity IDs and on-screen labels from your `my-entities.yaml`, and drops every card, row and list entry for a device you list under `remove:`. It always starts from the original file, so you can run it again after an update.
- **Original artwork.** The pine, the string-light banner and the cabin in `www/holiday-lair/` were made for this project. Fonts come from Google Fonts.
- **Two optional blueprints** for a lighting schedule and a sound when the tree turns on, in `blueprints/automation/holiday_lair/`.

## One design decision

**Same devices as the everyday version.** Holiday Lair uses the same sample entity IDs and helpers as Waterline, so in January you paste the everyday dashboard over it and keep your settings. The optional lighting schedule waits on an on/off switch, so turning that off puts it away until next year.

## Make it yours

- **Rename rooms and scenes.** Use the `labels:` section of `my-entities.yaml`.
- **Fewer trees, cameras, doors or speakers.** List the ones you don't have under `remove:` in `my-entities.yaml` and run the rename step again. They disappear from every screen, count and list. [SETUP.md](SETUP.md#fewer-devices-than-the-sample) has the details.
- **Artwork.** Replace any file in `/config/www/holiday-lair/` and keep its name. `hero.jpg` shows behind the greeting with its subject on the right. `banner.jpg` runs across the top of every sheet. `trees.jpg` heads the Holiday trees sheet.
- **Colors and fonts.** The palette is a set of `--hl-*` variables at the top of the greeting card. The headings use Grandstander and the body text uses Hanken Grotesk, both from Google Fonts.
- **After the holidays.** Switch to [Waterline](https://github.com/jclark2496/waterline-ha), which uses the same entity IDs and helpers. Your `my-entities.yaml` works with both, and one helpers package covers both.

<a id="holiday-automations"></a>

### Holiday automations

Two optional blueprints are in [`blueprints/automation/holiday_lair/`](blueprints/automation/holiday_lair/). Copy the folder to `/config/blueprints/automation/holiday_lair/`, reload automations, and create an automation from each:

- **[Holiday lights schedule](blueprints/automation/holiday_lair/holiday_lights_schedule.yaml).** It turns a light or group on at sunset (with an offset) or at a set time, and off when you say. Choose an on/off helper to pause it. Switch the helper off in January and the schedule waits for next year.
- **[Sound when the tree turns on](blueprints/automation/holiday_lair/tree_light_sound.yaml).** Pick the tree light, a speaker, a volume and a short clip from **My media**. No audio is included, so use a clip you own or have permission to use.

## FAQ

**A tile says "Custom element doesn't exist."** One of the eight cards isn't installed or loaded. Check HACS, then clear the Companion app's frontend cache under **Settings → Companion app → Debugging**.

**How do I get Home Assistant's menus back?** Tap the button in the top-right corner of the home screen, or add `?disable_km` to the URL.

**The pine or the banners don't show.** Check that the images are in `/config/www/holiday-lair/`, then open `/local/holiday-lair/hero.jpg` in a browser.

**A light I turned off is still under On now.** That's on purpose, and it drops off after five minutes.

## Credits and license

[MIT License](LICENSE). The artwork in `www/holiday-lair/` is original and covered by the same license. Thanks to the authors of button-card, Bubble Card, Mushroom, layout-card, card-mod, auto-entities, state-switch and Kiosk Mode. Their cards are installed separately and keep their own licenses.

Holiday Lair is a generic holiday theme. It isn't affiliated with or endorsed by Home Assistant, the Open Home Foundation, any card author, or any film, book or brand.

---

<p><img src="docs/readme/fork.svg" width="18" height="18" alt=""> <b>Part of <a href="https://forkthis.ai/">forkthis</a></b> · projects and proofs of concept · <a href="https://forkthis.ai/holiday-lair/">Holiday Lair’s build note</a></p>
