# V8 RC11 — build matrix and Flash layout

**Integration baseline:** fork `ab34a22` (RC10) merged with upstream `9b0f1ba`.
**Firmware:** 8.00.00RC9 and the 10 upstream commits after it.
**Measurements:** 29 December 2026, 31 named CMake configurations and the separate `M2P2VGA4` build, all built clean from the same source tree.
**Tools:** arm-none-eabi GCC 13.3.1 (xPack, Linux), Pico SDK 2.3.1, TinyUSB efab607b8 with the five patches in `tinyusb-patches/`.

## Build procedure

```bat
build-v8-audit-all.bat
python audit_flash_offsets.py merge-v8/build 16
```

The first builds every variant in `VALID_COMPILE_VARIANTS` and `M2P2VGA4` (`COMPILE=M2P2VGA`, `M2P2_VGA_BITS=4`). The RC11 images were made with the equivalent CMake and Ninja commands on Linux.

Each image is copied to `merge-v8/uf2/<file name>V8.00.00-tcc-elf-RC11.uf2`. The name comes from `tools/release_name.py`: upstream's device name from the target lists of `buildpicomite.bat`, then `FORK_RELEASE` of `Version.h` without its `PicoMite-`. For the next release change `FORK_RELEASE` only.

## Results

Every build passes the four checks of `tools/GetHighestHexAddress.py`: Flash limit, RAM limit, BASIC heap alignment and LittleFS buffer alignment. "Flash spare" is the space between the image and the configured offset. "RAM spare" is what is left after the static data, the reserved C heap and the core 0 stack.

| Build | File name | Link | Image (KiB) | Offset (KiB) | Flash spare (KiB) | RAM spare (bytes) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| HDMI | `PicoMiteHDMI` | PASS | 1427.56 | 1440 | 12.4 | 5396 |
| HDMIBTH | `PicoMiteHDMIBTH` | PASS | 1847.11 | 1872 | 24.9 | 3560 |
| HDMIUSB | `PicoMiteHDMIUSB` | PASS | 1502.16 | 1520 | 17.8 | 4704 |
| HDMIUSBWIFI | `PicoMiteHDMIUSBWEB` | PASS | 1564.56 | 1584 | 19.4 | 9056 |
| HDMIWEB | `PicoMiteHDMIWEB` | PASS | 1895.71 | 1920 | 24.3 | 8148 |
| M1P1HDMI | `PicoMiteM1P1HDMI` | PASS | 932.29 | 960 | 27.7 | 5760 |
| M1P1VGA | `PicoMiteM1P1VGA` | PASS | 932.40 | 960 | 27.6 | 1856 |
| M1P2HDMI | `PicoMiteM1P2HDMI` | PASS | 1372.57 | 1392 | 19.4 | 13796 |
| M1P2VGA | `PicoMiteM1P2VGA` | PASS | 1370.73 | 1392 | 21.3 | 16 |
| M2P1VGA | `PicoMiteM2P1VGA` | PASS | 932.46 | 960 | 27.5 | 1856 |
| M2P2HDMI | `PicoMiteM2P2HDMI` | PASS | 1455.64 | 1472 | 16.4 | 4728 |
| M2P2HDMIUSB | `PicoMiteM2P2HDMIUSB` | PASS | 1502.24 | 1520 | 17.8 | 4704 |
| M2P2VGA | `PicoMiteM2P2VGA` | PASS | 1370.73 | 1392 | 21.3 | 16 |
| M2P2VGA4 | `PicoMiteM2P2VGA4` | PASS | 1376.56 | 1392 | 15.4 | 5236 |
| PC3 | `PicoMitePC3` | PASS | 2124.47 | 2128 | 3.5 | 2644 |
| PICO | `PicoMiteRP2040` | PASS | 1030.48 | 1040 | 9.5 | 4156 |
| PICOBTHRP2350 | `PicoMiteRP2350BTH` | PASS | 1856.43 | 1872 | 15.6 | 4640 |
| PICOBTRP2350 | `PicoMiteRP2350BT` | PASS | 1776.58 | 1792 | 15.4 | 3632 |
| PICOCALC | `PicoMitePicoCalc` | PASS | 1917.12 | 2016 | 98.9 | 2812 |
| PICOMIN | `PicoMiteRP2040MIN` | PASS | 811.57 | 832 | 20.4 | 3676 |
| PICORP2350 | `PicoMiteRP2350` | PASS | 1474.73 | 1488 | 13.3 | 4976 |
| PICOUSB | `PicoMiteRP2040USB` | PASS | 1060.60 | 1088 | 27.4 | 320 |
| PICOUSBRP2350 | `PicoMiteRP2350USB` | PASS | 1568.64 | 1600 | 31.4 | 4628 |
| VGA | `PicoMiteRP2040VGA` | PASS | 948.48 | 960 | 11.5 | 2604 |
| VGARP2350 | `PicoMiteRP2350VGA` | PASS | 1394.20 | 1408 | 13.8 | 4252 |
| VGAUSB | `PicoMiteRP2040VGAUSB` | PASS | 985.30 | 1008 | 22.7 | 1848 |
| VGAUSBRP2350 | `PicoMiteRP2350VGAUSB` | PASS | 1439.59 | 1456 | 16.4 | 4240 |
| WEB | `WebMiteRP2040` | PASS | 1416.06 | 1440 | 23.9 | 388 |
| WEBRP2350 | `WebMiteRP2350` | PASS | 1851.98 | 1872 | 20.0 | 3056 |
| WEBUSBRP2350 | `WebMiteRP2350USB` | PASS | 1958.01 | 1984 | 26.0 | 6156 |
| Z0P1HDMI | `PicoMiteZ0P1HDMI` | PASS | 968.56 | 1024 | 55.4 | 9356 |
| Z0P2HDMI | `PicoMiteZ0P2HDMI` | PASS | 1417.95 | 1456 | 38.1 | 13528 |

## Layout since RC10

No Flash offset, program size, BASIC heap size or `MagicKey` has changed. The command and function tables of all 32 builds were compared with RC10's: no token has moved.

## Thin margins

- **M2P2VGA and M1P2VGA:** 16 bytes of RAM are left (20 in RC10). The next growth will not link. Taking 4 KiB from their 228 KiB BASIC heap would leave 4.1 KiB and change nothing in Flash.
- **PICOUSB and WEB:** 320 and 388 bytes of RAM are left.
- **PC3:** 3.5 KiB of Flash is left under its 2128 KiB offset (0.8 in RC10). Its system area may end no higher than 3072 KiB (a static assertion), so the offset cannot be raised by 16 KiB without taking 4 KiB from its 228 KiB program size.

The other builds have at least 1.8 KiB of RAM and 9.5 KiB of Flash to spare.

## Acceptance scope

Build results only. See the [RC11 release notes](PicoMite-V8.00.00-tcc-elf-RC11.md) for the upgrade steps and what is still to be tested on hardware.
