# PicoMite V8.00.00 native C/TCC/ELF RC10 — release notes

**Firmware:** 8.00.00RC8 (upstream MMBasic, `MM.VER` 8.000058) with the 14 upstream commits that follow it.
**Release tag:** `PicoMite-V8.00.00-tcc-elf-RC10`.
**Integration:** fork `0617ac6` (RC9) merged with upstream `0e493d4` of 26 December 2026.
**Status:** release candidate; all 32 configurations build and pass the Flash, RAM and alignment checks. **Nothing in this candidate has been run on hardware yet.**

## Which file for which board

The files are named as upstream names them, with this release in place of the version: `PicoMitePicoCalcV8.00.00-tcc-elf-RC10.uf2`. Every file name below ends in `V8.00.00-tcc-elf-RC10.uf2`. The middle column is the build's name in `-DCOMPILE=` and in the build notes.

### RP2040

| File name starts with | Build | Board |
| --- | --- | --- |
| `PicoMiteRP2040` | PICO | Raspberry Pi Pico or another RP2040 board: LCD panel or serial console, PS/2 keyboard |
| `PicoMiteRP2040MIN` | PICOMIN | the same, reduced: no structures, no `HELP` |
| `PicoMiteRP2040USB` | PICOUSB | the same with USB keyboard, mouse and gamepads; the console is a serial port |
| `PicoMiteRP2040VGA` | VGA | RP2040 with VGA and a PS/2 keyboard |
| `PicoMiteRP2040VGAUSB` | VGAUSB | RP2040 with VGA and a USB keyboard |
| `WebMiteRP2040` | WEB | Raspberry Pi Pico W |
| `PicoMiteM1P1VGA` | M1P1VGA | Murmulator 1.x with an RP2040: VGA, PS/2 keyboard |
| `PicoMiteM1P1HDMI` | M1P1HDMI | Murmulator 1.x with an RP2040: HDMI, PS/2 keyboard |
| `PicoMiteM2P1VGA` | M2P1VGA | Murmulator 2 with an RP2040: VGA, PS/2 keyboard |
| `PicoMiteZ0P1HDMI` | Z0P1HDMI | Waveshare RP2040-PiZero: HDMI, USB keyboard |

### RP2350

| File name starts with | Build | Board |
| --- | --- | --- |
| `PicoMiteRP2350` | PICORP2350 | Raspberry Pi Pico 2 or another RP2350 board: LCD panel or serial console, PS/2 keyboard; also a PicoCalc with a Pico 2. **No loadable programs (`.app`).** |
| `PicoMiteRP2350USB` | PICOUSBRP2350 | the same with USB keyboard, mouse and gamepads; WiFi through a USB Wi-Fi adapter |
| `PicoMiteRP2350VGA` | VGARP2350 | RP2350 with VGA and a PS/2 keyboard |
| `PicoMiteRP2350VGAUSB` | VGAUSBRP2350 | RP2350 with VGA and a USB keyboard |
| `WebMiteRP2350` | WEBRP2350 | Raspberry Pi Pico 2 W |
| `WebMiteRP2350USB` | WEBUSBRP2350 | RP2350 module with the wireless chip, LCD panel and USB keyboard; `.app` with PSRAM |
| `PicoMiteRP2350BT` | PICOBTRP2350 | Raspberry Pi Pico 2 W: the console over Bluetooth |
| `PicoMiteRP2350BTH` | PICOBTHRP2350 | Raspberry Pi Pico 2 W: LCD panel, with Bluetooth keyboards, mice and speakers |
| `PicoMiteHDMI` | HDMI | RP2350 with HDMI on GP12 to GP19 and a PS/2 keyboard |
| `PicoMiteHDMIUSB` | HDMIUSB | the same with a USB keyboard; `.app` with PSRAM |
| `PicoMiteHDMIWEB` | HDMIWEB | RP2350 module with the wireless chip, such as a Pico 2 W: HDMI, USB keyboard, WiFi |
| `PicoMiteHDMIUSBWEB` | HDMIUSBWIFI | HDMI, USB keyboard and WiFi through a USB Wi-Fi adapter; `.app` with PSRAM |
| `PicoMiteHDMIBTH` | HDMIBTH | RP2350 module with the wireless chip: HDMI, with USB and Bluetooth keyboards, mice and speakers |
| `PicoMitePC3` | PC3 | PicoComputer 3; `.app` |
| `PicoMitePicoCalc` | PICOCALC | **PicoCalc** with an RP2350B module that has 16 MB of Flash and PSRAM (Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W); `.app`. For another module see *PicoCalc* below |
| `PicoMiteM1P2VGA` | M1P2VGA | Murmulator 1.x with an RP2350: VGA, PS/2 keyboard |
| `PicoMiteM1P2HDMI` | M1P2HDMI | Murmulator 1.x with an RP2350: HDMI, PS/2 keyboard |
| `PicoMiteM2P2VGA` | M2P2VGA | Murmulator 2 with an RP2350: VGA with 6-bit colour pins, PS/2 keyboard |
| `PicoMiteM2P2VGA4` | M2P2VGA4 | the same for the 4-bit colour pins |
| `PicoMiteM2P2HDMI` | M2P2HDMI | Murmulator 2 with an RP2350: HDMI, PS/2 keyboard; `.app` with PSRAM |
| `PicoMiteM2P2HDMIUSB` | M2P2HDMIUSB | the same with a USB keyboard; `.app` with PSRAM |
| `PicoMiteZ0P2HDMI` | Z0P2HDMI | Waveshare RP2350-PiZero: HDMI, USB keyboard |

### PicoCalc

The file depends on the module that is in the PicoCalc:

| Module in the PicoCalc | File name starts with |
| --- | --- |
| RP2350B module with 16 MB of Flash and PSRAM: Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W | `PicoMitePicoCalc` |
| Raspberry Pi Pico 2 or Pico 2 W, or another RP2350 module without PSRAM | `PicoMiteRP2350`, or `WebMiteRP2350` for the WiFi of a Pico 2 W |
| Raspberry Pi Pico or Pico W (RP2040) | `PicoMiteRP2040`, or `WebMiteRP2040` for the WiFi of a Pico W |

`PicoMitePicoCalc` sets 436 MHz and the PSRAM on GP47 at every boot and does not check the module. It is not expected to start on any other module: one user reported a black screen. The other four find the PicoCalc at their first boot and set up its display, keyboard, SD card and sound themselves, at 252 MHz. They have no loadable programs (`.app`). Only `PicoMiteRP2350` has been reported working in a PicoCalc so far; the other three have not been tried with this fork.

TinyCC (`RUN "file.c"`, `TCC`) is in every RP2350 build. ELF programs and C CSUBs run on RP2040 and RP2350.

## Which release is on the board

The sign-on and the first lines of `OPTION LIST` now name this release:

```
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC8
Release PicoMite-V8.00.00-tcc-elf-RC10
```

The first line is upstream's and gives the MMBasic version this release is built on, as `MM.VER` does. The second is the fork's release. Please quote both in a report.

## Highlights since RC9

**This fork**

- The release name is in the firmware (sign-on, `OPTION LIST`) and in the file names, which now follow upstream's.
- The table above.

**From upstream 8.00.00RC8** (details in the [upstream V8 release notes](V8.00.00_release_notes.md), *Since release candidate 7*)

- The boot no longer waits for the WiFi: the prompt comes at once and the network is joined in the background.
- `FM` asks before it replaces a file, and comes back to the file it was on.
- `HELP` finds its file on the SD card (`B:/PicoMite/help.txt`) when A: has none.
- `FIELD$` splits words when a space is among its delimiters.
- Pictures are drawn faster on SPI panels without a buffer.
- `WEB SCAN` lists every access point; USB Wi-Fi adapter firmware 0.6, in [`usbwifi/release`](../usbwifi/release).
- Fixed: `XMODEM SEND` and `ZMODEM SEND` with little memory free, very long lines overrunning memory in `LIST` and `EDIT`, `SPI(` with the port not open, `OPTION CYW43 PINS` with the PC3 firmware.

**From upstream after its RC8** (*Since release candidate 8*; not in an upstream release yet)

- `PLAY TTS`: text to speech in six languages on the builds with loadable programs. It needs PSRAM and the `tts` folder of upstream's programs zip.
- PS/2 mouse: a damaged packet is dropped and glitches on the clock line are ignored.
- PicoCalc: the audio PWM runs at twice the sample rate, which its filter removes better.
- A Colour Maximite 2 program or module is refused by name.
- The firmware's own messages stay off a loadable program's screen.

The fork's TinyCC, ELF, C CSUB, resident C services, C API and Murmulator / PiZero builds are kept.

## Before you update

**From RC9 nothing resets.** No Flash layout has changed, and the command and function tables of all 32 builds are the same as RC9's, so options, saved programs, libraries and A: are kept.

**From RC8 or earlier**, six builds reset and two need their saved programs loaded again: see the [RC9 notes](PicoMite-V8.00.00-tcc-elf-RC9.md). Back up A:, the options, saved programs and libraries first.

**WiFi builds:** a program that restarts the board when it has no IP address must now wait instead, for example with `DO WHILE MM.INFO(TCPIP STATUS) <> 3 : PAUSE 1000 : LOOP`.

**USB Wi-Fi adapter:** load firmware 0.6 on an adapter you already have.

## Fork-specific limits

- Loadable programs (`.app`) and `PLAY TTS` are in `PicoMitePC3`, `PicoMitePicoCalc`, `PicoMiteHDMIUSB`, `PicoMiteHDMIUSBWEB`, `WebMiteRP2350USB`, `PicoMiteM2P2HDMI` and `PicoMiteM2P2HDMIUSB` only.
- `OPTION SDCARD SDIO` is not in `PicoMitePicoCalc`, the PIO HDMI builds (M1P2HDMI, Z0P2HDMI) or `PicoMiteM2P2VGA` / `PicoMiteM1P2VGA`.
- The 472 and 496 MHz settings for 640x480 are not in the PIO HDMI builds (252, 378 or 504 MHz) or `PicoMiteM2P2VGA` / `PicoMiteM1P2VGA` (378 MHz).
- `OPTION KEYBOARD REPEAT` is for USB and Bluetooth keyboards. On a PS/2 build it stops a program with an error; a PS/2 keyboard's repeat is set by the fourth and fifth arguments of `OPTION KEYBOARD` at the prompt.
- `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` have 20 bytes of RAM to spare, and `PicoMitePC3` 0.8 KiB of Flash; see the [build notes](PicoMite-V8-RC10-build-and-flash.md).

## Building from source

- `FORK_RELEASE` in `Version.h` names the release. `build-v8-merge.bat` and `buildpicomite.bat` name their output files from it (`tools/release_name.py`); delete older `PicoMite-<build>.uf2` files from the output folder.
- `../tinyusb-master` is unchanged since RC9.

## Verification

Builds, linker-map audits and the token comparison with RC9 only. Hardware acceptance is pending for every build.

## Documentation

- [RC10 build matrix and Flash layout](PicoMite-V8-RC10-build-and-flash.md)
- [Native C / TCC / ELF user guide](PicoMite-native-C-support.md)
- [PIO HDMI guide](HDMI_PIO_User_Manual.md)
- [USB Wi-Fi adapter](../usbwifi/README.md)
- [RC9 historical release notes](PicoMite-V8.00.00-tcc-elf-RC9.md)

This product includes software developed by Geoff Graham and Peter Mather. MMBasic remains subject to its original licence and copyright notices; see [`LICENSE`](../LICENSE).
