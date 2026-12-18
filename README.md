# StarlinkStats

A set of [Rainmeter](https://www.rainmeter.net/) skins that show live statistics from your Starlink dish on the Windows desktop: download, upload, latency, power consumption and dish status. Each one comes with a 15-minute graph, similar to the one in the Starlink app.

![StarlinkStats modules and the language picker](docs/screenshot.png)

> **Not affiliated with SpaceX or Starlink.** This project reads the dish's local, undocumented API. It is not an official Starlink product.

## Features

- **Five independent modules**: load only the ones you want.
  - **Download**: current throughput and a 15-minute graph.
  - **Upload**: current throughput and a 15-minute graph.
  - **Latency**: PoP ping latency and a 15-minute graph, plus ping drop rate and dish uptime.
  - **Power**: dish power consumption in watts and a 15-minute graph.
  - **Status**: obstructions, signal quality, GPS satellites, Ethernet link speed, last outage (time, duration, cause) and active alerts.
- **Online / unreachable indicator** on every module.
- **Graph scale that adapts** to the peak of the last 15 minutes.
- **23 languages**, switched from the right-click menu.
- **No extra software** besides Rainmeter and Python. The helper script uses only the Python standard library.
- **Runs only while a module is loaded.** The helper script starts by itself when you load a module and stops by itself when you unload the last one.

## Requirements

- Windows 10 or 11
- [Rainmeter](https://www.rainmeter.net/) 4.5 or later
- [Python](https://www.python.org/) 3.8 or later, with `pythonw` on the `PATH` (the default for the python.org installer and the Python install manager)
- Your PC must be able to reach the **dish** at `192.168.100.1`. This is the dish itself, not the Starlink router (which is usually `192.168.1.1`). With the Starlink router this works out of the box: the router forwards the traffic to the dish. If you use your own router with Starlink in bypass mode and the dish isn't reachable, add a static route to `192.168.100.1` through your router's WAN interface.

Tested with Rainmeter 4.5.28, Python 3.14 and a Standard (rev3) dish on firmware 2026.11.

## Installation

### From the .rmskin package

1. Download the latest `StarlinkStats_x.y.rmskin` from the [Releases](../../releases) page.
2. Double-click it and follow the Rainmeter installer.

### Manually

1. Download or clone this repository.
2. Copy the `StarlinkStats` folder into `Documents\Rainmeter\Skins\`.
3. In Rainmeter, click **Refresh all**.

## Usage

1. Open **Manage Rainmeter**.
2. Under **StarlinkStats**, load one or more of `Download`, `Upload`, `Latency`, `Power` and `Status`.
3. Drag the modules wherever you like.

The graphs start empty and fill up over 15 minutes, one point every 3 seconds.

### Changing the language

Right-click any module, choose **Language...**, and click a language in the window that opens. Every module switches at once. The current language is highlighted in green.

Available languages: English, Italiano, Français, Deutsch, Español, Português, Nederlands, Svenska, Polski, Čeština, Română, Ελληνικά, Türkçe, Русский, Українська, العربية, हिन्दी, Bahasa Indonesia, Filipino, Tiếng Việt, 中文 (简体), 日本語, 한국어.

## Configuration

| What | Where |
|---|---|
| Python interpreter (if `pythonw` is not on the `PATH`) | `PythonW` in `@Resources\Measures.inc`. Set it to the full path of `pythonw.exe`. |
| Colors, font, module width, graph size | `[Variables]` in `@Resources\Measures.inc` |
| Text and graph layout | `@Resources\Styles.inc` and `@Resources\Module.inc` |
| Dish address, polling interval, graph timing | Constants at the top of `@Resources\starlink_poller.py` |

If you change the graph width (`GraphW`) or the seconds per point (`UpdateDivider` of `MeterGraph`), change `GRAPH_POINTS` and `GRAPH_STEP` in the poller to match. Otherwise the time labels under the graphs will be wrong.

## How it works

```
Starlink dish ──gRPC-web──▶ starlink_poller.py ──data.txt──▶ Rainmeter modules
192.168.100.1:9201          (pythonw, 1 s)                   (WebParser, 1 s)
```

- **`starlink_poller.py`** polls the dish:
  - `get_status` every second: throughput, latency, obstructions, GPS, signal, alerts.
  - `get_history` every 3 seconds: power consumption, outages.

  It talks to the dish's gRPC-web endpoint, the same one the dish's local web page uses. Protobuf messages are decoded by hand, so no `grpcio` or `protobuf` packages are needed. The results go to `@Resources\data.txt` as one line of `|`-separated fields.
- **The modules** read `data.txt` with a WebParser measure.
- **Starting the poller.** Every module starts the poller when it loads, and restarts it if the data is more than 5 seconds old. Only one instance can run, enforced with a localhost socket lock.
- **Stopping the poller.** Every module writes a heartbeat to `@Resources\heartbeat.ini` every 5 seconds. The poller exits 20 seconds after the last heartbeat, so it stops by itself when you unload all modules.

### Project layout

```
StarlinkStats/
├── Download/Download.ini      ┐
├── Upload/Upload.ini          │ the five modules (only variables
├── Latency/Latency.ini        │ and module-specific meters)
├── Power/Power.ini            │
├── Status/Status.ini          ┘
├── Language/Language.ini      language picker (generated)
└── @Resources/
    ├── starlink_poller.py     talks to the dish, writes data.txt
    ├── translations.py        all translations; generates the files below
    ├── Languages/<code>.inc   strings for the skins (generated, UTF-16)
    ├── ContextMenu.inc        right-click menu and group (generated)
    ├── Measures.inc           shared measures and variables
    ├── Styles.inc             shared styles
    ├── Module.inc             shared layout of the graph modules
    └── Settings.inc           selected language (read by the poller)
```

## Translations

All strings live in **`@Resources\translations.py`**. Edit them there, not in the generated `.inc` files.

**Fixing a translation:**

1. Edit the string in `translations.py`.
2. Run `python translations.py` from the `@Resources` folder. The poller also does this every time it starts.
3. Refresh the skins.

**Adding a language:**

1. Copy an existing entry in `LANGS` and translate every value. `build()` refuses to run if a key is missing.
2. Add the language code to `MENU_ORDER`.
3. Run `python translations.py`.

Translations other than English and Italian have not been reviewed by native speakers yet. Pull requests with corrections are very welcome.

## Building a release

```
python tools/build_rmskin.py 1.0
```

This writes `dist/StarlinkStats_1.0.rmskin`, with the runtime files left out. Before building, set the language of every module back to English, so that the package installs in English. Don't install the package on a PC where `Skins\StarlinkStats` is a link to your working copy, because the installer replaces that folder.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Modules show **Unreachable** | Open `http://192.168.100.1` in a browser. If it doesn't load, the PC can't reach the dish; see *Requirements*. |
| Modules stay on **Connecting...** and values are empty | The poller isn't running. Open a command prompt and run `pythonw --version`. If it isn't found, set `PythonW` in `Measures.inc` to the full path of `pythonw.exe`. To see errors, run `python starlink_poller.py` from the `@Resources` folder. |
| Some values are always 0 or `-` after a Starlink firmware update | The dish's API may have changed field numbers. Please open an issue and include your firmware version. |
| Alert names look wrong | Alert and outage-cause names come from the community-documented dish protobuf and could not all be verified. Please open an issue. |

## Limitations

- **Unofficial API.** The dish API is undocumented and SpaceX can change it with any firmware update.
- **Graphs start empty.** They only cover the time since the modules were loaded. The dish keeps 15 minutes of history, so filling the graphs from it at load time is a possible future improvement.
- **Not covered.** GPS location, the obstruction map and Wi-Fi router statistics are not shown.

## Acknowledgements

- [starlink-grpc-tools](https://github.com/sparky8512/starlink-grpc-tools) and the community that documented the dish's gRPC API.
- [Rainmeter](https://www.rainmeter.net/).

## License

[MIT](LICENSE)
