# PicoMite V8.00.00 native C/TCC/ELF RC11 — release notes

**Firmware:** 8.00.00RC9 (upstream MMBasic, `MM.VER` 8.000059) with the 10 upstream commits that follow it.
**Release tag:** `PicoMite-V8.00.00-tcc-elf-RC11`.
**Integration:** fork `ab34a22` (RC10) merged with upstream `9b0f1ba` of 29 December 2026.
**Status:** release candidate; all 32 configurations build and pass the Flash, RAM and alignment checks. **Nothing in this candidate has been run on hardware yet.**

Upstream's own release candidates have a different numbering: this fork's RC9 was built on upstream's RC7, RC10 on upstream's RC8, and this RC11 on upstream's RC9.

## Which file for which board

The files are named as upstream names them, with this release in place of the version: `PicoMitePicoCalcV8.00.00-tcc-elf-RC11.uf2`. Every file name below ends in `V8.00.00-tcc-elf-RC11.uf2`. The middle column is the build's name in `-DCOMPILE=` and in the build notes.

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

The sign-on and the first lines of `OPTION LIST` name this release:

```
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC9
Release PicoMite-V8.00.00-tcc-elf-RC11
```

The first line is upstream's and gives the MMBasic version this release is built on, as `MM.VER` does. The second is the fork's release. Please quote both in a report.

## Highlights since RC10

**This fork**

- The table of PicoCalc modules above.
- `PIO WRITE` and the C API's PIO write can be stopped with Ctrl-C when nothing takes the word, and a PIO TX interrupt or C event is also raised when the FIFO has emptied. These are upstream's two fixes, made in the fork's shared PIO code.

**From upstream 8.00.00RC9** (details in the [upstream V8 release notes](V8.00.00_release_notes.md), *Since release candidate 8*; `PLAY TTS` and the rest of that list were already in RC10)

- Commands that wrote past the end of a string or an array: `EVAL`, `MID$() =`, `LMID() =`, `AES128 DECRYPT`, `MATH V_PRINT`.
- `SORT`, `LONGSTRING SETBYTE`, `LGETBYTE` and `LINPUT` with `OPTION BASE 1`; a `FUNCTION AS FLOAT` as an array index; a SUB called without brackets at the prompt.
- `BOX`, `RBOX`, `CIRCLE` and `TRIANGLE` with arrays; `FRAME`; `TURTLE`; `MATH SENSORFUSION`; `GIT PULL`.
- PS/2 mouse: a byte missed whole no longer puts the following packets out of step.
- PIO: `PUSH` and `PULL` wait as the datasheet says, and faults in the assembler are fixed.

**From upstream after its RC9** (not in an upstream release yet)

- `OPEN "LPT1:"`: a network printer that a program writes to as to a file, on the builds with loadable programs. It needs `printer.app` from upstream's programs zip.
- Editor: the screen is no longer drawn shifted after End on a long line.

## What behaves differently

- **`PUSH` and `PULL` in a PIO program** wait unless `NOBLOCK` is given. A program that counted on their not waiting needs `PUSH NOBLOCK` or `PULL NOBLOCK`.
- **`TURTLE ARCLEFT` and `ARCRIGHT`** were the wrong way round: a drawing made with them comes out mirrored compared with before.
- **`MID$(` and `LMID(` on the left of `=` with no length** stop at the end of the string.
- **A negative shift** (`<<` or `>>` by less than 0) is the error "Negative shift".
- **`BOX` and `RBOX` with arrays and no fill** draw outlines, and `RBOX`'s corners have a radius of 10 unless one is given.
- **`STR$` of a number from 2^63 up** has an exponent.
- **`EVAL`** refuses a text of more than 253 characters.
- **A PS/2 mouse** reports 100 times a second.

## Before you update

**From RC10 or RC9 nothing resets.** No Flash layout has changed, and the command and function tables of all 32 builds are the same as RC10's, so options, saved programs, libraries and A: are kept.

**From RC8 or earlier**, six builds reset and two need their saved programs loaded again: see the [RC9 notes](PicoMite-V8.00.00-tcc-elf-RC9.md). Back up A:, the options, saved programs and libraries first.

## Fork-specific limits

- Loadable programs (`.app`), `PLAY TTS` and `OPEN "LPT1:"` are in `PicoMitePC3`, `PicoMitePicoCalc`, `PicoMiteHDMIUSB`, `PicoMiteHDMIUSBWEB`, `WebMiteRP2350USB`, `PicoMiteM2P2HDMI` and `PicoMiteM2P2HDMIUSB` only.
- `OPTION SDCARD SDIO` is not in `PicoMitePicoCalc`, the PIO HDMI builds (M1P2HDMI, Z0P2HDMI) or `PicoMiteM2P2VGA` / `PicoMiteM1P2VGA`.
- The 472 and 496 MHz settings for 640x480 are not in the PIO HDMI builds (252, 378 or 504 MHz) or `PicoMiteM2P2VGA` / `PicoMiteM1P2VGA` (378 MHz).
- `OPTION KEYBOARD REPEAT` is for USB and Bluetooth keyboards. On a PS/2 build it stops a program with an error; a PS/2 keyboard's repeat is set by the fourth and fifth arguments of `OPTION KEYBOARD` at the prompt.
- `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` have 16 bytes of RAM to spare; see the [build notes](PicoMite-V8-RC11-build-and-flash.md).

## Building from source

- `FORK_RELEASE` in `Version.h` names the release. `build-v8-merge.bat` and `buildpicomite.bat` name their output files from it (`tools/release_name.py`).
- `../tinyusb-master` is unchanged since RC9.

## Verification

Builds, linker-map audits and the token comparison with RC10 only. Hardware acceptance is pending for every build.

## Documentation

- [RC11 build matrix and Flash layout](PicoMite-V8-RC11-build-and-flash.md)
- [Native C / TCC / ELF user guide](PicoMite-native-C-support.md)
- [PIO HDMI guide](HDMI_PIO_User_Manual.md)
- [USB Wi-Fi adapter](../usbwifi/README.md)
- [RC10 historical release notes](PicoMite-V8.00.00-tcc-elf-RC10.md)

This product includes software developed by Geoff Graham and Peter Mather. MMBasic remains subject to its original licence and copyright notices; see [`LICENSE`](../LICENSE).
