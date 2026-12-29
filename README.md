# PicoMite

Firmware source for **MMBasic** running on the Raspberry Pi RP2040 and RP2350 —
the PicoMite, WebMite, PicoMiteVGA, PicoMiteHDMI and PicoCalc variants.

This fork integrates [UKTailwind/PicoMite](https://github.com/UKTailwind/PicoMite)
with native C/TCC/ELF support and Murmulator/PiZero platform extensions.
This product includes software developed by Geoff Graham and Peter Mather.

## Releases

Pre-built `.uf2` binaries for every supported variant are attached to each
release — see **[Releases](https://github.com/DnCraptor/pico-mm/releases)**.
Download the file matching your board and configuration and copy it to the
Pico in BOOTSEL mode. [Builds](#builds) below says which file is for which
board, and [`CHANGELOG.md`](CHANGELOG.md) lists the releases.

The files are named as upstream names them, with the fork's release in place
of the version: `PicoMitePicoCalcV8.00.00-tcc-elf-RC11.uf2`. The firmware
prints the same release under its sign-on line and at the top of
`OPTION LIST`. It is `FORK_RELEASE` in [`Version.h`](Version.h);
`python tools/release_name.py` lists every build with its file name.

## Builds

A release has one `.uf2` for each build. The file is named as upstream names
it, with the fork's release in place of the version:
`<file name>V8.00.00-tcc-elf-RC11.uf2`. "Build" is the name for `-DCOMPILE=`. The `.app`
column says which builds run loadable programs, `PLAY TTS` and `OPEN "LPT1:"`.

### RP2040

| File name starts with | Build | Board | `.app` |
| --- | --- | --- | --- |
| `PicoMiteRP2040` | PICO | Raspberry Pi Pico or another RP2040 board: LCD panel or serial console, PS/2 keyboard |  |
| `PicoMiteRP2040MIN` | PICOMIN | the same, reduced: no structures, no `HELP` |  |
| `PicoMiteRP2040USB` | PICOUSB | the same with USB keyboard, mouse and gamepads; the console is a serial port |  |
| `PicoMiteRP2040VGA` | VGA | RP2040 with VGA and a PS/2 keyboard |  |
| `PicoMiteRP2040VGAUSB` | VGAUSB | RP2040 with VGA and a USB keyboard |  |
| `WebMiteRP2040` | WEB | Raspberry Pi Pico W: WiFi |  |
| `PicoMiteM1P1VGA` | M1P1VGA | Murmulator 1.x with an RP2040: VGA, PS/2 keyboard |  |
| `PicoMiteM1P1HDMI` | M1P1HDMI | Murmulator 1.x with an RP2040: HDMI, PS/2 keyboard |  |
| `PicoMiteM2P1VGA` | M2P1VGA | Murmulator 2 with an RP2040: VGA, PS/2 keyboard |  |
| `PicoMiteZ0P1HDMI` | Z0P1HDMI | Waveshare RP2040-PiZero: HDMI, USB keyboard |  |

### RP2350

| File name starts with | Build | Board | `.app` |
| --- | --- | --- | --- |
| `PicoMiteRP2350` | PICORP2350 | Raspberry Pi Pico 2 or another RP2350 board: LCD panel or serial console, PS/2 keyboard |  |
| `PicoMiteRP2350USB` | PICOUSBRP2350 | the same with USB keyboard, mouse and gamepads; WiFi through a USB Wi-Fi adapter |  |
| `PicoMiteRP2350VGA` | VGARP2350 | RP2350 with VGA and a PS/2 keyboard |  |
| `PicoMiteRP2350VGAUSB` | VGAUSBRP2350 | RP2350 with VGA and a USB keyboard |  |
| `WebMiteRP2350` | WEBRP2350 | Raspberry Pi Pico 2 W: WiFi |  |
| `WebMiteRP2350USB` | WEBUSBRP2350 | RP2350 module with the wireless chip, LCD panel and USB keyboard | with PSRAM |
| `PicoMiteRP2350BT` | PICOBTRP2350 | Raspberry Pi Pico 2 W: the console over Bluetooth |  |
| `PicoMiteRP2350BTH` | PICOBTHRP2350 | Raspberry Pi Pico 2 W: LCD panel, with Bluetooth keyboards, mice and speakers |  |
| `PicoMiteHDMI` | HDMI | RP2350 with HDMI on GP12 to GP19 and a PS/2 keyboard |  |
| `PicoMiteHDMIUSB` | HDMIUSB | the same with a USB keyboard | with PSRAM |
| `PicoMiteHDMIWEB` | HDMIWEB | RP2350 module with the wireless chip, such as a Pico 2 W: HDMI, USB keyboard, WiFi |  |
| `PicoMiteHDMIUSBWEB` | HDMIUSBWIFI | HDMI, USB keyboard and WiFi through a USB Wi-Fi adapter | with PSRAM |
| `PicoMiteHDMIBTH` | HDMIBTH | RP2350 module with the wireless chip: HDMI, with USB and Bluetooth keyboards, mice and speakers |  |
| `PicoMitePC3` | PC3 | PicoComputer 3 | yes |
| `PicoMitePicoCalc` | PICOCALC | PicoCalc with an RP2350B module that has 16 MB of Flash and PSRAM; for another module see *PicoCalc* below | yes |
| `PicoMiteM1P2VGA` | M1P2VGA | Murmulator 1.x with an RP2350: VGA, PS/2 keyboard |  |
| `PicoMiteM1P2HDMI` | M1P2HDMI | Murmulator 1.x with an RP2350: HDMI, PS/2 keyboard |  |
| `PicoMiteM2P2VGA` | M2P2VGA | Murmulator 2 with an RP2350: VGA with 6-bit colour pins, PS/2 keyboard |  |
| `PicoMiteM2P2VGA4` | M2P2VGA4 | the same for the 4-bit colour pins |  |
| `PicoMiteM2P2HDMI` | M2P2HDMI | Murmulator 2 with an RP2350: HDMI, PS/2 keyboard | with PSRAM |
| `PicoMiteM2P2HDMIUSB` | M2P2HDMIUSB | the same with a USB keyboard | with PSRAM |
| `PicoMiteZ0P2HDMI` | Z0P2HDMI | Waveshare RP2350-PiZero: HDMI, USB keyboard |  |

TinyCC (`RUN "file.c"`, `TCC`) is in every RP2350 build. ELF programs and C
CSUBs run on RP2040 and RP2350.

### PicoCalc

The file depends on the module that is in the PicoCalc:

| Module in the PicoCalc | File name starts with |
| --- | --- |
| RP2350B module with 16 MB of Flash and PSRAM: Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W | `PicoMitePicoCalc` |
| Raspberry Pi Pico 2 or Pico 2 W, or another RP2350 module without PSRAM | `PicoMiteRP2350`, or `WebMiteRP2350` for the WiFi of a Pico 2 W |
| Raspberry Pi Pico or Pico W (RP2040) | `PicoMiteRP2040`, or `WebMiteRP2040` for the WiFi of a Pico W |

`PicoMitePicoCalc` sets 436 MHz and the PSRAM on GP47 at every boot and does not check the module, so it is not expected to start on any other module. The other four find the PicoCalc at their first boot and set up its display, keyboard, SD card and sound themselves, at 252 MHz. They have no loadable programs (`.app`).

## Getting the source

Clone the repository (the per-chip build directories are not part of the
download — they are created automatically on the first build):

```
git clone https://github.com/DnCraptor/pico-mm.git
cd pico-mm
```

`git pull` updates an existing clone. A GitHub "Download ZIP" also works for a
one-off, but a clone lets you pull later updates.

## Building

Builds use CMake (NMake Makefiles generator) with the arm-none-eabi GCC
toolchain and the Raspberry Pi Pico SDK.

### Prerequisites

- **Raspberry Pi Pico SDK v2.3.1** — used **unmodified**. The build relocates
  the SDK's GPIO interrupt dispatcher (`gpio_default_irq_handler`) into RAM
  automatically at link time (see below); no edit to the SDK's `gpio.c` is
  required.
- **arm-none-eabi GCC 13.3.1**
- **Python 3** — the RP2350 builds use it to embed the C compiler's headers in
  the firmware; CMake stops if it cannot find it.
- **TinyUSB master at efab607b8 (patched)** — the USB-**host** driver fixes
  (fast USB flash-drive transfers, and reliable enumeration of several devices
  behind a hub) live in a patched TinyUSB tree kept in a **sibling directory**
  `../tinyusb-master` (next to this repo, not inside it) and selected by
  `PICO_TINYUSB_PATH` in [`CMakeLists.txt`](CMakeLists.txt). The Pico SDK's own
  bundled TinyUSB is **not** touched.

  Create the tree once, before the first build:

  ```
  tinyusb-patches/setup-tinyusb.sh      # Linux / macOS / Git Bash
  tinyusb-patches\setup-tinyusb.bat     # Windows
  ```

  This fetches TinyUSB master at efab607b8 into `../tinyusb-master` and applies
  the five patches in [`tinyusb-patches/`](tinyusb-patches). Recreate an existing
  sibling TinyUSB checkout after upgrading to this patch set. See
  [`tinyusb-patches/README.md`](tinyusb-patches/README.md) for what each patch
  does, and the [`docs/usb-host-hardening.html`](docs/usb-host-hardening.html)
  guide for the host-driver fixes in depth.

> **GPIO interrupt latency:** PicoMite's GPIO interrupt callback must run from
> RAM for timing-critical features (IR, COUNT/FREQ, PS2). The SDK's shared
> dispatcher that calls it normally sits in flash. Rather than patch the SDK,
> the build renames that one function's section to `.time_critical.*` in the
> compiled object ([`cmake/relocate_gpio_irq_to_ram.cmake`](cmake/relocate_gpio_irq_to_ram.cmake)),
> which the SDK linker script already copies to RAM. A post-build check
> ([`cmake/assert_gpio_irq_in_ram.cmake`](cmake/assert_gpio_irq_in_ram.cmake))
> fails the build if it ever ends up in flash.

### Build

The helper script [`buildpicomite.bat`](buildpicomite.bat) drives the whole
matrix:

```
buildpicomite.bat            build every variant
buildpicomite.bat rp2040     all RP2040 variants
buildpicomite.bat rp2350     all RP2350 variants
buildpicomite.bat HDMIWEB    a single named variant
```

Each variant is selected with `-DCOMPILE=<variant>`, which forces the matching
`PICO_BOARD`. Built `.uf2` images are collected in the `uf2/` directory.

Valid `<variant>` names:

- **RP2040:** `PICO` &nbsp; `PICOMIN` &nbsp; `PICOUSB` &nbsp; `VGA` &nbsp; `M2P1VGA` &nbsp; `M1P1VGA` &nbsp; `M1P1HDMI` &nbsp; `Z0P1HDMI` &nbsp; `VGAUSB` &nbsp; `WEB`
- **RP2350:** `PICORP2350` &nbsp; `PICOUSBRP2350` &nbsp; `VGARP2350` &nbsp; `VGAUSBRP2350` &nbsp; `WEBRP2350` &nbsp; `PICOBTRP2350` &nbsp; `PICOBTHRP2350` &nbsp; `HDMI` &nbsp; `M2P2HDMI` &nbsp; `M2P2HDMIUSB` &nbsp; `M2P2VGA` &nbsp; `M1P2VGA` &nbsp; `M1P2HDMI` &nbsp; `Z0P2HDMI` &nbsp; `HDMIUSB` &nbsp; `HDMIWEB` &nbsp; `HDMIBTH` &nbsp; `PC3` &nbsp; `PICOCALC` &nbsp; `WEBUSBRP2350` &nbsp; `HDMIUSBWIFI`

(Variant names are case-insensitive on the command line.)

`PICOCALC` is the dedicated RP2350B PicoCalc build for 16 MiB Flash and
PSRAM (Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W), with WiFi, buffered
LCD and APP support. See the [PicoCalc review](docs/PicoCalc_Build_Review.md).
It does not start on other modules: a PicoCalc with a Pico 2 or Pico 2 W takes
`PICORP2350` or `WEBRP2350`, and one with a Pico or Pico W takes `PICO` or
`WEB`. Those four find the PicoCalc at their first boot.

`HDMIUSBWIFI` is HDMI and USB with WiFi through a Pico W or Pico 2 W on the
USB port ([USB Wi-Fi adapter](usbwifi/README.md)). `WEBUSBRP2350` has WiFi, a
USB keyboard and loadable programs without a video output.

`M2P2HDMI`, `M2P2VGA` and `M2P1VGA` set the factory wiring of the
Murmulator 2 boards. Both M2 VGA variants use PicoMiteVGA's 4-bit RGB121
framebuffer and expand scanlines to RGB222 on GP12..17. `M2P2VGA` is 6-bit
output by default; set `-DM2P2_VGA_BITS=4` for direct RGB121 on GP13..16.
`buildpicomite.bat M2P2VGA4` builds that alternate physical pinout.

`M1P1VGA` (RP2040) and `M1P2VGA` (RP2350) are the same RGB222 VGA firmware
with the factory wiring of the Murmulator 1.x: RGB222 on GP6..11, HSYNC GP12,
VSYNC GP13, PS/2 keyboard GP0 (clock) / GP1 (data), SD card GP2 (CLK), GP3
(MOSI), GP4 (MISO), GP5 (CS), PWM audio GP26 / GP27 and, on `M1P2VGA`, PSRAM
CS on GP19 (RP2350A) or GP47 (RP2350B).
See [M2 VGA RGB222 design and pinout](docs/M2_VGA_RGB222.md).

`M1P1HDMI` is the RP2040 PIO-HDMI build for Murmulator 1.x. It supports
MODE 1/2, defaults to 252 MHz, and retains the M1 PS/2, SD and PWM wiring.
See [RP2040 PIO HDMI setup and UAT](docs/HDMI_PIO_stage13.md) for the
I2S/PIO/DMA restrictions and preliminary SRAM budget.

`Z0P1HDMI` is the RP2040-PiZero native USB-host PIO-HDMI build. It uses
the Stage 13.6 cacheless MODE 1 encoder and MODE 2 at 640x480/252 MHz.
See [PiZero RP2040 wiring and UAT](docs/HDMI_PIO_stage14.md).

`M1P2HDMI` (Murmulator 1.x) and `Z0P2HDMI` (Waveshare RP2350-PiZero)
are RP2350 PIO-HDMI builds. Both use 640x480 output with a 252 MHz factory
CPU clock. M1P2HDMI uses PS/2; Z0P2HDMI uses native USB host (keyboard,
mouse and other supported USB devices), not PIO-USB. M1P2HDMI has passed
hardware UAT; initial Z0P2HDMI boot was confirmed with the PS/2 build,
while the USB host revision still needs hardware UAT.
See the [PIO HDMI user guide](docs/HDMI_PIO_User_Manual.md) for clock
settings, I2S setup and PIO/DMA resources, and the
[PiZero wiring and UAT guide](docs/HDMI_PIO_stage12.md) for Z0P2HDMI.

## Documentation

[`CHANGELOG.md`](CHANGELOG.md) lists every release of the fork.
The **PicoMite V8 native C/TCC/ELF RC11** release notes
are in [`docs/PicoMite-V8.00.00-tcc-elf-RC11.md`](docs/PicoMite-V8.00.00-tcc-elf-RC11.md).
The 32-configuration audit is in [RC11 build and Flash layout](docs/PicoMite-V8-RC11-build-and-flash.md).
The [RC10 notes](docs/PicoMite-V8.00.00-tcc-elf-RC10.md) with their
[build audit](docs/PicoMite-V8-RC10-build-and-flash.md), the [RC9 notes](docs/PicoMite-V8.00.00-tcc-elf-RC9.md) with their
[build audit](docs/PicoMite-V8-RC9-build-and-flash.md), the
[RC8 notes](docs/PicoMite-V8.00.00-tcc-elf-RC8.md) with their
[build audit](docs/PicoMite-V8-RC8-build-and-flash.md), and the [RC7 notes](docs/PicoMite-V8.00.00-tcc-elf-RC7.md) and its
[build audit](docs/PicoMite-V8-merge-build-and-flash.md) remain historical records.

The fork's **V7.00.00 native C / TCC / ELF RC6** notes (tag
`PicoMite-V7.00.00-tcc-elf-RC6`) are in
[`docs/PicoMite-V7.00.00-tcc-elf-RC6.md`](docs/PicoMite-V7.00.00-tcc-elf-RC6.md).
The upstream V7.00.00 notes are in
[`docs/V7.00.00_release_notes.md`](docs/V7.00.00_release_notes.md).

User manuals and per-feature guides live in [`docs/`](docs/), including the
main PicoMite user manual and the Advanced Graphics manual (GUI controls).

Native C on the PicoMite (`RUN "file.c"`, the `TCC` command, ELF programs,
C CSUBs, resident services and the `<picomite/...>` API) is covered in
[`docs/PicoMite-native-C-support.md`](docs/PicoMite-native-C-support.md), with
examples and tests in [`C/`](C/).

## TODO

Open items as of RC11.

- [ ] **Hardware acceptance of RC11.** No build of this release has been run on a board.
- [ ] **`M2P2VGA`, `M1P2VGA`: 16 bytes of RAM left**, so the next growth will not link, and the C heap is 2064 bytes where upstream's notes ask for 4096. Taking 4 KiB from the BASIC heap would settle both: [`configuration.h:348`](configuration.h), `HEAP_MEMORY_SIZE (228 * 1024)`.
- [ ] **`PICOUSB`: 320 bytes of RAM left**, a C heap of 2368 bytes: [`CMakeLists.txt:1160`](CMakeLists.txt), `PICO_HEAP_SIZE=0x800`.
- [ ] **`PC3`: 3.5 KiB of Flash left.** The offset cannot rise by 16 KiB: the system area must end below 3072 KiB ([`misc/FileIO.c:751`](misc/FileIO.c)). The next growth has to take 4 KiB from its program size, which resets its options: [`configuration.h:101`](configuration.h).
- [ ] **`PICOCALC` does not check its module.** It sets 436 MHz and the PSRAM on GP47 whatever the module is ([`core/MM_Misc.c:4207`](core/MM_Misc.c), called from [`PicoMite.c:4188`](PicoMite.c)). On an RP2350A or without PSRAM it should say so and stop.
- [ ] **C API documentation: `pm_pio_encode_shiftctrl`.** Its `join_rx` and `join_tx` are named the wrong way round: bit 30 is FJOIN_TX and bit 31 is FJOIN_RX. The bits are as BASIC's `PIO(SHIFTCTRL` sets them; only the names are wrong: [`docs/PicoMite-native-C-support.md:1201`](docs/PicoMite-native-C-support.md), [`core/tcc/include/picomite/pio.h:37`](core/tcc/include/picomite/pio.h).
- [ ] **`OPTION KEYBOARD REPEAT` on the PS/2 builds.** The command exists only for USB and Bluetooth keyboards ([`core/MM_Misc.c:6215`](core/MM_Misc.c)), so a program that uses it stops with an error on a PS/2 build.
- [ ] **`build-v8-merge.bat`, `buildpicomite.bat`.** The release file names (`tools/release_name.py`) have not been tried on Windows.
