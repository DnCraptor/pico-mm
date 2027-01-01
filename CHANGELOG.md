# Changelog

Releases of this fork, newest first. Each entry is taken from that release's notes; the notes have the details.
The name of a release is its git tag. Upstream's MMBasic version is given with each one, as upstream numbers its
own release candidates differently.

## [PicoMite-V8.00.00-tcc-elf-RC12](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-tcc-elf-RC12) — 31 December 2026

Upstream MMBasic 8.00.00RC11 and the one commit after it (`91f6068`). [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC12.md), [build audit](docs/PicoMite-V8-RC12-build-and-flash.md).

- `SOUND freq [, duration [, interrupt]]`, the classic statement, is back in every build as `PLAY TONE freq, freq [, ...]`.
- From upstream: TrueType fonts on the builds with loadable programs, the corrections of expressions, contexts, loops and `DIM`, WiFi that joins a lost network again, web server, TFTP and telnet fixes, `STEPPER`, PIO DMA.
- PIO DMA in the fork's shared PIO code is stopped as upstream stops it, and a transfer without an interrupt no longer keeps the one before's.
- `PC3`: Flash offset 2128 to 2160 KiB and program size 228 to 220 KiB, so its options and saved programs reset. `M2P2VGA` and `M1P2VGA`: BASIC heap 228 to 224 KiB.
- No token has moved since RC11. 32 files.

## [PicoMite-V8.00.00-TCC-ELF-RC11](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-TCC-ELF-RC11) — 29 December 2026

Upstream MMBasic 8.00.00RC9 and the 10 commits after it (`9b0f1ba`). [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC11.md), [build audit](docs/PicoMite-V8-RC11-build-and-flash.md).

- From upstream: fixes of commands that wrote past the end of a string or an array, `OPTION BASE 1` faults, `TURTLE`, `BOX` and the other shapes with arrays, the PS/2 mouse, `GIT PULL`; PIO `PUSH` and `PULL` wait unless `NOBLOCK` is given; `OPEN "LPT1:"`; an editor fix.
- Upstream's two PIO fixes made in the fork's shared PIO code, for BASIC and the C API: a PIO write stops on Ctrl-C, and a TX event counts an emptied FIFO.
- The notes say which file a PicoCalc takes, by the module in it.
- No Flash layout or token has changed since RC10. 32 files.
- The tag has `TCC-ELF` in capitals. The firmware's sign-on and the file names have the release as `PicoMite-V8.00.00-tcc-elf-RC11`.

## [PicoMite-V8.00.00-tcc-elf-RC10](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-tcc-elf-RC10) — 26 December 2026

Upstream MMBasic 8.00.00RC8 and the 14 commits after it (`0e493d4`). [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC10.md), [build audit](docs/PicoMite-V8-RC10-build-and-flash.md).

- The release name is in the firmware (sign-on, `OPTION LIST`) and in the file names, which follow upstream's: `PicoMitePicoCalcV8.00.00-tcc-elf-RC10.uf2`.
- A table of which file is for which board.
- From upstream: a boot that does not wait for the WiFi, `FM` asks before it replaces a file, `HELP` from the SD card, `FIELD$` with spaces, faster pictures on SPI panels, `PLAY TTS`, PS/2 mouse fixes.
- No Flash layout or token has changed since RC9. 32 files.

## [PicoMite-V8.00.00-tcc-elf-RC9](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-tcc-elf-RC9) — 23 December 2026

Upstream MMBasic 8.00.00RC7 (`798ba96`). [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC9.md), [build audit](docs/PicoMite-V8-RC9-build-and-flash.md).

- New builds `HDMIUSBWIFI` (WiFi through a Pico W on the USB port) and `WEBUSBRP2350`; `PICOUSBRP2350` has WiFi through the same adapter.
- From upstream: `OPTION SDCARD SDIO`, `GIT`, `WEB TFTP GET` and `PUT`, the clock in UTC with `OPTION TIMEZONE`, CPU clocks up to 472 and 496 MHz; `YMODEM` removed.
- Flash offsets moved for `PICOUSBRP2350`, `PICOUSB`, `HDMIBTH`, `HDMIUSB`, `M2P2HDMIUSB` and `M2P2HDMI`: their options and saved programs reset. `PICOCALC` and `PICOUSBRP2350` need saved programs loaded again.
- `OPTION SDCARD SDIO` and the 472 and 496 MHz settings are left out of the PIO HDMI builds and of `M2P2VGA` / `M1P2VGA`.
- `LICENSE` added; the firmware links on Linux. 32 files.

## [PicoMite-V8.00.00-tcc-elf-RC8](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-tcc-elf-RC8) — 4 December 2026

Upstream MMBasic 8.00.00b6 (`7c78e5e`). [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC8.md), [build audit](docs/PicoMite-V8-RC8-build-and-flash.md).

- New `PICOCALC` firmware for a PicoCalc with an RP2350B module, 16 MiB of Flash and PSRAM.
- Four PIO HDMI builds join the release: `M1P1HDMI`, `Z0P1HDMI`, `M1P2HDMI`, `Z0P2HDMI`.
- The program loader supports buffered LCD output and held-key reports for PS/2 and PicoCalc keyboards.
- 30 files.

## [PicoMite-V8.00.00-tcc-elf-RC7](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V8.00.00-tcc-elf-RC7) — 2 December 2026

Upstream MMBasic 8.00.00b5. [Notes](docs/PicoMite-V8.00.00-tcc-elf-RC7.md), [build audit](docs/PicoMite-V8-merge-build-and-flash.md).

- The first release on upstream's V8: BASIC threads and the loadable `.app`, USER and SQL infrastructure on the builds that select them, with the fork's native C kept.
- 24 files.

## [PicoMite-V7.00.00-tcc-elf-RC6](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.00.00-tcc-elf-RC6) — 19 November 2026

Upstream MMBasic V7.00.00 and its USB-host fix after it (`1751e3c`). [Notes](docs/PicoMite-V7.00.00-tcc-elf-RC6.md).

- From upstream: WebMite TCP, UDP and TLS fixes, serial port fixes, USB hub recovery with the new `hub.patch` for TinyUSB, `PAUSE` range, `TURTLE ARC`, mmb2csub.
- 24 files.

## [PicoMite-V7.0.00b9-tcc-elf-RC5](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.0.00b9-tcc-elf-RC5) — 13 November 2026

Upstream V7.00.00RC9.

- New RGB222 VGA firmware for the Murmulator boards on the `vga_nextgen` driver: `M1P1VGA`, `M1P2VGA`, `M2P1VGA`, `M2P2VGA`, and `M2P2VGA4` for the 4-bit output.
- 23 files.

## [PicoMite-V7.0.00b8-tcc-elf-RC4](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.0.00b8-tcc-elf-RC4) — 7 November 2026

- File Manager: 2 KB less stack in screen redraws, against crashes and hangs on RP2350.
- A console font selected by a resident program is restored after a program or library is loaded.
- `pm_adc_read()`, `pm_adc_read_raw()`, `pm_ctrlval_set_number()`, `pm_pio_available()` and `pm_pio_idle()` can be called from CSUBs.

## [PicoMite-V7.0.00b8-tcc-elf-RC3](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.0.00b8-tcc-elf-RC3) — 5 November 2026

- A C API for remapping keyboard input (PS/2 and USB), and KeyRus, a resident English and Russian remapper with a Cyrillic font.
- C syntax colouring in `EDIT` for `.c` and `.h` files.
- `pm_set_console_font()`.

## [PicoMite-V7.0.00b8-tcc-elf-RC2](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.0.00b8-tcc-elf-RC2) — 4 November 2026

- `FM` runs BASIC programs, C sources and ELF objects; `EDIT "file"` with F2 saves and runs the file.
- More ARM EABI helper routines exported for externally compiled ELF objects.
- `HDMIUSB`: the Flash offset moved from 1424 to 1440 KiB.

## [PicoMite-V7.0.00b8-tcc-elf-RC1](https://github.com/DnCraptor/pico-mm/releases/tag/PicoMite-V7.0.00b8-tcc-elf-RC1) — 2 November 2026

- TinyCC 0.9.27 in the RP2350 firmware: `RUN "file.c"` and the `TCC` command.
- An ELF loader on RP2040 and RP2350 for programs compiled on a PC.
- C CSUBs, resident services and the PicoMite C API.
