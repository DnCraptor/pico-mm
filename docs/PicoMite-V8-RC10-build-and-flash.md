# V8 RC10 — build matrix and Flash layout

**Integration baseline:** fork `0617ac6` (RC9) merged with upstream `0e493d4`.
**Firmware:** 8.00.00RC8 and the 14 upstream commits after it.
**Measurements:** 27 December 2026, 31 named CMake configurations and the separate `M2P2VGA4` build, all built clean from the same source tree.
**Tools:** arm-none-eabi GCC 13.3.1 (xPack, Linux), Pico SDK 2.3.1, TinyUSB efab607b8 with the five patches in `tinyusb-patches/`.

## Build procedure

```bat
build-v8-audit-all.bat
python audit_flash_offsets.py merge-v8/build 16
```

The first builds every variant in `VALID_COMPILE_VARIANTS` and `M2P2VGA4` (`COMPILE=M2P2VGA`, `M2P2_VGA_BITS=4`). The RC10 images were made with the equivalent CMake and Ninja commands on Linux; the changed `.bat` files have not been run on Windows.

Each image is copied to `merge-v8/uf2/<file name>V8.00.00-tcc-elf-RC10.uf2`. The name comes from `tools/release_name.py`: upstream's device name from the target lists of `buildpicomite.bat`, then `FORK_RELEASE` of `Version.h` without its `PicoMite-`. For the next release change `FORK_RELEASE` only.

## Results

Every build passes the four checks of `tools/GetHighestHexAddress.py`: Flash limit, RAM limit, BASIC heap alignment and LittleFS buffer alignment. "Flash spare" is the space between the image and the configured offset. "RAM spare" is what is left after the static data, the reserved C heap and the core 0 stack.

| Build | File name | Link | Image (KiB) | Offset (KiB) | Flash spare (KiB) | RAM spare (bytes) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| HDMI | `PicoMiteHDMI` | PASS | 1427.55 | 1440 | 12.4 | 5400 |
| HDMIBTH | `PicoMiteHDMIBTH` | PASS | 1850.77 | 1872 | 21.2 | 3820 |
| HDMIUSB | `PicoMiteHDMIUSB` | PASS | 1504.88 | 1520 | 15.1 | 4812 |
| HDMIUSBWIFI | `PicoMiteHDMIUSBWEB` | PASS | 1567.26 | 1584 | 16.7 | 9164 |
| HDMIWEB | `PicoMiteHDMIWEB` | PASS | 1899.33 | 1920 | 20.7 | 8152 |
| M1P1HDMI | `PicoMiteM1P1HDMI` | PASS | 932.30 | 960 | 27.7 | 5764 |
| M1P1VGA | `PicoMiteM1P1VGA` | PASS | 932.42 | 960 | 27.6 | 1860 |
| M1P2HDMI | `PicoMiteM1P2HDMI` | PASS | 1372.53 | 1392 | 19.5 | 13800 |
| M1P2VGA | `PicoMiteM1P2VGA` | PASS | 1370.71 | 1392 | 21.3 | 20 |
| M2P1VGA | `PicoMiteM2P1VGA` | PASS | 932.48 | 960 | 27.5 | 1860 |
| M2P2HDMI | `PicoMiteM2P2HDMI` | PASS | 1454.72 | 1472 | 17.3 | 5092 |
| M2P2HDMIUSB | `PicoMiteM2P2HDMIUSB` | PASS | 1504.96 | 1520 | 15.0 | 4812 |
| M2P2VGA | `PicoMiteM2P2VGA` | PASS | 1370.72 | 1392 | 21.3 | 20 |
| M2P2VGA4 | `PicoMiteM2P2VGA4` | PASS | 1376.55 | 1392 | 15.4 | 5496 |
| PC3 | `PicoMitePC3` | PASS | 2127.18 | 2128 | 0.8 | 2752 |
| PICO | `PicoMiteRP2040` | PASS | 1030.46 | 1040 | 9.5 | 4160 |
| PICOBTHRP2350 | `PicoMiteRP2350BTH` | PASS | 1860.08 | 1872 | 11.9 | 4900 |
| PICOBTRP2350 | `PicoMiteRP2350BT` | PASS | 1776.61 | 1792 | 15.4 | 3636 |
| PICOCALC | `PicoMitePicoCalc` | PASS | 1916.23 | 2016 | 99.8 | 2924 |
| PICOMIN | `PicoMiteRP2040MIN` | PASS | 811.63 | 832 | 20.4 | 3680 |
| PICORP2350 | `PicoMiteRP2350` | PASS | 1474.75 | 1488 | 13.2 | 4980 |
| PICOUSB | `PicoMiteRP2040USB` | PASS | 1064.16 | 1088 | 23.8 | 324 |
| PICOUSBRP2350 | `PicoMiteRP2350USB` | PASS | 1572.28 | 1600 | 27.7 | 4888 |
| VGA | `PicoMiteRP2040VGA` | PASS | 948.50 | 960 | 11.5 | 2608 |
| VGARP2350 | `PicoMiteRP2350VGA` | PASS | 1394.20 | 1408 | 13.8 | 4256 |
| VGAUSB | `PicoMiteRP2040VGAUSB` | PASS | 988.91 | 1008 | 19.1 | 2108 |
| VGAUSBRP2350 | `PicoMiteRP2350VGAUSB` | PASS | 1443.26 | 1456 | 12.7 | 4244 |
| WEB | `WebMiteRP2040` | PASS | 1416.05 | 1440 | 24.0 | 392 |
| WEBRP2350 | `WebMiteRP2350` | PASS | 1852.02 | 1872 | 20.0 | 3060 |
| WEBUSBRP2350 | `WebMiteRP2350USB` | PASS | 1960.77 | 1984 | 23.2 | 6524 |
| Z0P1HDMI | `PicoMiteZ0P1HDMI` | PASS | 972.09 | 1024 | 51.9 | 9360 |
| Z0P2HDMI | `PicoMiteZ0P2HDMI` | PASS | 1421.59 | 1456 | 34.4 | 13788 |

## Layout since RC9

No Flash offset, program size, BASIC heap size or `MagicKey` has changed. The command and function tables of all 32 builds were compared with RC9's: no token has moved.

## Thin margins

- **PC3:** 0.8 KiB of Flash is left under its 2128 KiB offset. Its system area may end no higher than 3072 KiB (a static assertion), and one more 16 KiB step would end at 3076 KiB. The next growth has to take 4 KiB from its 228 KiB program size, which resets its options and saved programs.
- **M2P2VGA and M1P2VGA:** 20 bytes of RAM are left (288 in RC9). The next growth will not link. Taking 4 KiB from their 228 KiB BASIC heap would leave 4.1 KiB and change nothing in Flash.
- **PICOUSB and WEB:** 324 and 392 bytes of RAM are left (332 and 712 in RC9).

The other builds have at least 1.8 KiB of RAM and 9.5 KiB of Flash to spare.

## Acceptance scope

Build results only. See the [RC10 release notes](PicoMite-V8.00.00-tcc-elf-RC10.md) for the upgrade steps and what is still to be tested on hardware.
