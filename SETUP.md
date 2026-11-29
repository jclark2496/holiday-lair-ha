# Holiday Lair setup

This takes about 30 minutes, most of it filling in `my-entities.yaml`. You'll need HACS installed, a computer with Python 3 for the rename step, and an admin account on Home Assistant.

Tested on Home Assistant 2026.11.2 with sample devices, using the card versions listed in the [README](README.md#requirements). The same design runs on my own Home Assistant 2026.10.4 with real devices.

## 1. Install the cards

In **HACS → Frontend**, install button-card, Bubble Card, Mushroom, layout-card, card-mod, auto-entities, state-switch and Kiosk Mode. HACS adds each one as a dashboard resource. Then refresh the browser. In the Companion app, go to **Settings → Companion app → Debugging → Reset frontend cache**.

Music Assistant is optional. Without it, play, pause, skip and volume work on your regular speakers. You need it to start playlists, move music from one speaker to another, and search.

The search field on the Music pop-up appears once Music Assistant is installed, and it searches every music provider you've added there. A Spotify result on a Sonos speaker is sent to the speaker itself, which needs Spotify added in the Sonos app. Everything else plays through Music Assistant. Artists are left out of the results because a speaker can't play an artist.

## 2. Add the helpers

1. Copy `packages/holiday-lair.yaml` to `/config/packages/holiday-lair.yaml`.
2. If you don't use packages yet, add this to `configuration.yaml`:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```
3. In the package, change `alarm_control_panel.home_alarm`, `scene.chill` and `light.garden_trees` to your own entities.
4. Restart Home Assistant.

The package adds:

| Helper | Used by |
| --- | --- |
| `input_select.music_room` | The speaker the Music pop-up controls. Its options must match the speaker names in the Music pop-up. |
| `input_select.mobile_camera_feed` | The camera shown in the large view. Its options must match the camera names. |
| `script.alarm_toggle_home` | The Alarm favorite on the home screen. It arms Home when the alarm is off, and disarms it otherwise. |
| `script.chill_mode` | The Chill button on Lights. |
| `script.garden_trees_holiday` | The holiday button for the garden trees on Scenes. |

The greeting and the "Closed · 12m ago" times refresh from `sensor.time_date`. If you don't have it, go to **Settings → Devices & services → Add integration → Time & Date**.

## 3. Copy the artwork

Copy everything in `www/holiday-lair/` to `/config/www/holiday-lair/`. Home Assistant serves it from `/local/holiday-lair/`.

| File | Where it shows |
| --- | --- |
| `hero.jpg` | Behind the greeting on the home screen. Keep the subject on the right, because the left side fades to dark green for the text. |
| `banner.jpg` | Across the top of every sheet |
| `trees.jpg` | At the top of the Holiday trees sheet |
| `living-room.jpg`, `kitchen.jpg`, `family-room.jpg`, `outside.jpg` | At the top of each room's sheet. They're AI-generated stand-ins. Wide photos of your own rooms work best, about 1200 × 440 pixels. |

The pine, the string lights and the cabin are original illustrations made for this project, under the same MIT License. Replace any of them by saving your own image under the same name.

## 4. Point it at your devices

```bash
cp entities.yaml my-entities.yaml
```

Open `my-entities.yaml`. Each line is `sample id: your id`, grouped by screen. Change the right-hand side and leave the left alone. To find an ID, open the device in Home Assistant, tap the gear, and copy the **Entity ID**.

The file has three more sections:

- **`camera_prefixes:`** Camera integrations such as Reolink, UniFi Protect and Frigate name their detection sensors after the camera, for example `binary_sensor.porch_person` and `binary_sensor.porch_vehicle`. Put your camera's prefix (`porch`) next to the sample one, and the badges follow.
- **`labels:`** On-screen text. Rename "Family Room" here and it changes on the home screen, the Lights pop-up and the room's own pop-up.
- **`remove:`** Devices you don't have. See [the next section](#fewer-devices-than-the-sample).

Then build your copy:

```bash
python3 tools/rename.py my-entities.yaml dashboard.yaml > my-dashboard.yaml
```

The tool reports how many IDs it changed. Run it again whenever you edit `my-entities.yaml`. It always starts from the original `dashboard.yaml`.

### Fewer devices than the sample

The sample home has ten cameras, five doors, twelve speakers and forty-odd lights. List the ones you don't have under `remove:`:

```yaml
remove:
  - camera.side_south
  - binary_sensor.patio_door
  - media_player.guest
  - light.family_room_bar
```

Each one is removed from every screen: its tile or row, its place in the room counts, and the lists the pop-ups build from. A camera takes its detection badges with it. Removing needs PyYAML (`pip3 install pyyaml`). Also delete the matching option from `input_select.music_room` or `input_select.mobile_camera_feed` in the package.

To add a device the sample doesn't have, the simplest route is to take over a sample device you've removed. Map its ID to yours, and use `labels:` to rename it.

## 5. Create the dashboard

1. Go to **Settings → Dashboards → Add dashboard → New dashboard from scratch**.
2. Name it Holiday Lair and set the URL to **`holiday-lair`**. To use another URL, replace `/holiday-lair/` in `my-dashboard.yaml` first.
3. Open the dashboard and choose **Edit → ⋮ → Raw configuration editor**.
4. Select everything, paste `my-dashboard.yaml`, and save.

Open `/holiday-lair/home` on your phone. You should see your first name in the greeting. Check that the light count matches the house, then open **Lights → Kitchen** and make sure the sliders show your lights before you try a control.

## 6. Kiosk Mode and the corner button

Kiosk Mode hides Home Assistant's header and sidebar on phones. The button in the top-right corner of the home screen gets you back:

- **Admins** see a small settings page with links to Home Assistant settings, the dashboard list, and standard navigation.
- **Everyone else** goes to the dashboard settings with Kiosk Mode off.
- **Holding the button** always goes to the dashboard settings.

You can also add `?disable_km` to any Holiday Lair URL.

## Troubleshooting

| What you see | What to check |
| --- | --- |
| "Custom element doesn't exist: button-card" (or another card) | The card isn't installed or loaded. Check HACS, then reset the frontend cache. |
| A pop-up doesn't open | Bubble Card isn't loaded, or the URL isn't `holiday-lair`. |
| The greeting says "Good morning" with no name | The Home Assistant user has no display name. Set one under **Settings → People**. |
| A room says "All off" while a light is on | That light's ID wasn't renamed. Search `my-dashboard.yaml` for the sample ID. |
| Camera tiles stay on the camera icon | Check that the camera works in Home Assistant itself. More than six live streams at once can stall a browser, which is why the tiles use snapshots. |
| Fonts look plain | The headings use Google Fonts. If your phone can't reach Google, the system font is used instead, and everything still works. |

## Holiday automations

Two optional blueprints are in `blueprints/automation/holiday_lair/`. Copy the folder to `/config/blueprints/automation/holiday_lair/`, reload automations, and create an automation from each:

- **Holiday lights schedule.** Pick a light or group. It turns on at sunset (with an offset) or at a set time, and off at a set time. Optionally choose an `input_boolean` that must be on. Turn it off after the holidays and the schedule waits for next year.
- **Sound when the tree turns on.** Pick the tree light, a speaker, a volume, and a clip from **My media**. On supported speakers it can play as an announcement. No audio is included: put a clip you own or have permission to use in `/media`.

## Switching back to Waterline in January

Holiday Lair and [Waterline](https://github.com/jclark2496/waterline-ha) use the same sample entity IDs and the same helpers, so keep just one of the two packages. Run your `my-entities.yaml` through Waterline's `dashboard.yaml` and you have the everyday version with the same devices.

## Updating

When a new `dashboard.yaml` comes out, keep your `my-entities.yaml`, run the rename step again, and paste the new `my-dashboard.yaml` over the old one.
