# V8 RC12 — build matrix and Flash layout

**Integration baseline:** fork `23d5a1d` (RC11) merged with upstream `91f6068`.
**Firmware:** 8.00.00RC11 and the one upstream commit after it.
**Measurements:** 31 December 2026 and 1 January 2027 (UTC), 31 named CMake configurations and the separate `M2P2VGA4` build.
**Tools:** arm-none-eabi GCC 13.3.1 (xPack, Linux), Pico SDK 2.3.1, TinyUSB efab607b8 with the five patches in `tinyusb-patches/`.

## Build procedure

```bat
build-v8-audit-all.bat
python audit_flash_offsets.py merge-v8/build 16
```

The first builds every variant in `VALID_COMPILE_VARIANTS` and `M2P2VGA4` (`COMPILE=M2P2VGA`, `M2P2_VGA_BITS=4`). The RC12 images were made with the equivalent CMake and Ninja commands on Linux.

Each image is copied to `merge-v8/uf2/<file name>V8.00.00-tcc-elf-RC12.uf2`. The name comes from `tools/release_name.py`: upstream's device name from the target lists of `buildpicomite.bat`, then `FORK_RELEASE` of `Version.h` without its `PicoMite-`. For the next release change `FORK_RELEASE` only.

## Results

Every build passes the four checks of `tools/GetHighestHexAddress.py`: Flash limit, RAM limit, BASIC heap alignment and LittleFS buffer alignment. "Flash spare" is the space between the image and the configured offset. "RAM spare" is what is left after the static data, the reserved C heap and the core 0 stack.

| Build | File name | Link | Image (KiB) | Offset (KiB) | Flash spare (KiB) | RAM spare (bytes) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| HDMI | `PicoMiteHDMI` | PASS | 1427.69 | 1440 | 12.3 | 5120 |
| HDMIBTH | `PicoMiteHDMIBTH` | PASS | 1846.58 | 1872 | 25.4 | 3280 |
| HDMIUSB | `PicoMiteHDMIUSB` | PASS | 1507.24 | 1520 | 12.8 | 4268 |
| HDMIUSBWIFI | `PicoMiteHDMIUSBWEB` | PASS | 1571.95 | 1584 | 12.0 | 8592 |
| HDMIWEB | `PicoMiteHDMIWEB` | PASS | 1897.68 | 1920 | 22.3 | 7584 |
| M1P1HDMI | `PicoMiteM1P1HDMI` | PASS | 933.61 | 960 | 26.4 | 5740 |
| M1P1VGA | `PicoMiteM1P1VGA` | PASS | 933.73 | 960 | 26.3 | 1840 |
| M1P2HDMI | `PicoMiteM1P2HDMI` | PASS | 1372.38 | 1392 | 19.6 | 13272 |
| M1P2VGA | `PicoMiteM1P2VGA` | PASS | 1370.54 | 1392 | 21.5 | 3588 |
| M2P1VGA | `PicoMiteM2P1VGA` | PASS | 933.80 | 960 | 26.2 | 1840 |
| M2P2HDMI | `PicoMiteM2P2HDMI` | PASS | 1460.93 | 1472 | 11.1 | 4292 |
| M2P2HDMIUSB | `PicoMiteM2P2HDMIUSB` | PASS | 1507.33 | 1520 | 12.7 | 4268 |
| M2P2VGA | `PicoMiteM2P2VGA` | PASS | 1370.55 | 1392 | 21.5 | 3588 |
| M2P2VGA4 | `PicoMiteM2P2VGA4` | PASS | 1376.37 | 1392 | 15.6 | 4964 |
| PC3 | `PicoMitePC3` | PASS | 2131.96 | 2160 | 28.0 | 2180 |
| PICO | `PicoMiteRP2040` | PASS | 1033.21 | 1040 | 6.8 | 4128 |
| PICOBTHRP2350 | `PicoMiteRP2350BTH` | PASS | 1856.48 | 1872 | 15.5 | 4360 |
| PICOBTRP2350 | `PicoMiteRP2350BT` | PASS | 1776.24 | 1792 | 15.8 | 3096 |
| PICOCALC | `PicoMitePicoCalc` | PASS | 1925.02 | 2016 | 91.0 | 2092 |
| PICOMIN | `PicoMiteRP2040MIN` | PASS | 812.34 | 832 | 19.7 | 3356 |
| PICORP2350 | `PicoMiteRP2350` | PASS | 1474.97 | 1488 | 13.0 | 4444 |
| PICOUSB | `PicoMiteRP2040USB` | PASS | 1063.20 | 1088 | 24.8 | 36 |
| PICOUSBRP2350 | `PicoMiteRP2350USB` | PASS | 1571.24 | 1600 | 28.8 | 4320 |
| VGA | `PicoMiteRP2040VGA` | PASS | 950.20 | 960 | 9.8 | 2576 |
| VGARP2350 | `PicoMiteRP2350VGA` | PASS | 1394.13 | 1408 | 13.9 | 3972 |
| VGAUSB | `PicoMiteRP2040VGAUSB` | PASS | 987.00 | 1008 | 21.0 | 1820 |
| VGAUSBRP2350 | `PicoMiteRP2350VGAUSB` | PASS | 1439.36 | 1456 | 16.6 | 3960 |
| WEB | `WebMiteRP2040` | PASS | 1419.91 | 1440 | 20.1 | 80 |
| WEBRP2350 | `WebMiteRP2350` | PASS | 1853.95 | 1872 | 18.0 | 2496 |
| WEBUSBRP2350 | `WebMiteRP2350USB` | PASS | 1965.85 | 1984 | 18.2 | 5692 |
| Z0P1HDMI | `PicoMiteZ0P1HDMI` | PASS | 969.89 | 1024 | 54.1 | 9340 |
| Z0P2HDMI | `PicoMiteZ0P2HDMI` | PASS | 1417.55 | 1456 | 38.5 | 13256 |

## Layout since RC11

| Build | What changed | Why |
| --- | --- | --- |
| PC3 | Flash offset 2128 to 2160 KiB, program size 228 to 220 KiB, new `MagicKey` | the image is 2132.0 KiB with upstream's TrueType fonts; the system area must still end below 3072 KiB (it ends at 3060) |
| M2P2VGA, M1P2VGA | BASIC heap 228 to 224 KiB | RC11 had 16 bytes of RAM left and upstream's RC11 did not link; the Flash layout is unchanged |

PC3's options, Flash slots and program start again at the first boot. Nothing else has moved. The command and function tables of all 32 builds were compared with RC11's: no token has moved, and `Sound` is added after the last command.

## Thin margins

- **PICOUSB and WEB:** 36 and 80 bytes of RAM are left. The next growth will not link; each needs 4 KiB taken from its BASIC heap.
- **PICO:** 6.8 KiB of Flash is left under its 1040 KiB offset. One more 16 KiB step resets its options and, on a 2 MB board, its A: drive.

The other builds have at least 1.8 KiB of RAM and 9.8 KiB of Flash to spare.

## Acceptance scope

Build results only. See the [RC12 release notes](PicoMite-V8.00.00-tcc-elf-RC12.md) for the upgrade steps and what is still to be tested on hardware.
