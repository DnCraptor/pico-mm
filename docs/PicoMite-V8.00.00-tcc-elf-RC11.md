# PicoMite V8.00.00 native C/TCC/ELF RC11

*The Russian text follows the English one.*

Release candidate 11 of the PicoMite MMBasic fork with native C (TinyCC, ELF programs, C CSUBs) and the Murmulator and PiZero builds. It is built on upstream MMBasic 8.00.00RC9 (`MM.VER` 8.000059) and the 10 upstream commits that follow it. All 32 firmware files build and pass the Flash, RAM and alignment checks. **None of them has been run on hardware yet.**

Upstream numbers its release candidates differently: this fork's RC9 was built on upstream's RC7, RC10 on upstream's RC8, and RC11 on upstream's RC9.

## New since RC10

**This fork**

- `PIO WRITE` and the C API's PIO write can be stopped with Ctrl-C when nothing takes the word, and a PIO TX interrupt or C event is also raised when the FIFO has emptied. These are upstream's two fixes, made in the fork's shared PIO code.
- These notes say which file a PicoCalc takes, by the module in it.

**From upstream 8.00.00RC9** (details in the [upstream V8 release notes](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/V8.00.00_release_notes.md), *Since release candidate 8*; `PLAY TTS` and the rest of that list were already in RC10)

- Commands that wrote past the end of a string or an array: `EVAL`, `MID$() =`, `LMID() =`, `AES128 DECRYPT`, `MATH V_PRINT`.
- `SORT`, `LONGSTRING SETBYTE`, `LGETBYTE` and `LINPUT` with `OPTION BASE 1`; a `FUNCTION AS FLOAT` as an array index; a SUB called without brackets at the prompt.
- `BOX`, `RBOX`, `CIRCLE` and `TRIANGLE` with arrays; `FRAME`; `TURTLE`; `MATH SENSORFUSION`; `GIT PULL`.
- PS/2 mouse: a byte missed whole no longer puts the following packets out of step.
- PIO: `PUSH` and `PULL` wait as the datasheet says, and faults in the assembler are fixed.

**From upstream after its RC9** (not in an upstream release yet)

- `OPEN "LPT1:"`: a network printer that a program writes to as to a file, on the builds with loadable programs. It needs upstream's `printer.app`.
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

**From RC8 or earlier**, six builds reset and two need their saved programs loaded again: see the [RC9 notes](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-V8.00.00-tcc-elf-RC9.md). Back up A:, the options, saved programs and libraries first.

## Which file to take

The files are named as upstream names them, with this release in place of the version: `PicoMitePicoCalcV8.00.00-tcc-elf-RC11.uf2`. Every file name below ends in `V8.00.00-tcc-elf-RC11.uf2`. "Build" is the name in `-DCOMPILE=` and in the build notes. The `.app` column says which builds run loadable programs, `PLAY TTS` and `OPEN "LPT1:"`.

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

TinyCC (`RUN "file.c"`, `TCC`) is in every RP2350 build. ELF programs and C CSUBs run on RP2040 and RP2350.

### PicoCalc

The file depends on the module that is in the PicoCalc:

| Module in the PicoCalc | File name starts with |
| --- | --- |
| RP2350B module with 16 MB of Flash and PSRAM: Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W | `PicoMitePicoCalc` |
| Raspberry Pi Pico 2 or Pico 2 W, or another RP2350 module without PSRAM | `PicoMiteRP2350`, or `WebMiteRP2350` for the WiFi of a Pico 2 W |
| Raspberry Pi Pico or Pico W (RP2040) | `PicoMiteRP2040`, or `WebMiteRP2040` for the WiFi of a Pico W |

`PicoMitePicoCalc` sets 436 MHz and the PSRAM on GP47 at every boot and does not check the module, so it is not expected to start on any other module. The other four find the PicoCalc at their first boot and set up its display, keyboard, SD card and sound themselves, at 252 MHz. They have no loadable programs (`.app`).

### Which release is on the board

The sign-on and the first lines of `OPTION LIST` name the release:

```
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC9
Release PicoMite-V8.00.00-tcc-elf-RC11
```

The first line is upstream's and gives the MMBasic version this release is built on, as `MM.VER` does. The second is the fork's release.

## Not in this release

Every build configuration of the repository is in the release: no variant was left out. What is missing, and why:

- **`.bin` files and upstream's programs.** Only `.uf2` firmware is built here. The loadable programs and the folders for `PLAY TTS`, SQL and the printer come from [upstream's release](https://github.com/UKTailwind/PicoMite/releases/tag/PicoMite-V8.00.00RC9) or its repository.
- **`OPTION SDCARD SDIO`** is not in `PicoMitePicoCalc` (its card is fixed), in the PIO HDMI builds `PicoMiteM1P2HDMI` and `PicoMiteZ0P2HDMI` (their video uses the DMA channels it needs) or in `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` (the card's data pins are not on consecutive GPIOs).
- **640x480 at 472 and 496 MHz** is not in the PIO HDMI builds `PicoMiteM1P2HDMI` and `PicoMiteZ0P2HDMI` (252, 378 or 504 MHz) or in `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` (378 MHz): their video has clocks of its own.
- **`OPTION KEYBOARD REPEAT`** is for USB and Bluetooth keyboards. On a PS/2 build it stops a program with an error; a PS/2 keyboard's repeat is set by the fourth and fifth arguments of `OPTION KEYBOARD` at the prompt.
- **The USB Wi-Fi adapter's firmware** (version 0.6) is not attached: it is in [`usbwifi/release`](https://github.com/DnCraptor/pico-mm/tree/PicoMite-V8.00.00-tcc-elf-RC11/usbwifi/release).

## What to put in a report

Problems are reported in [this fork's thread on The Back Shed forum](https://www.thebackshed.com/forum/ViewTopic.php?TID=19209). Please give:

- the full name of the file you flashed;
- the two sign-on lines, or the first two lines of `OPTION LIST`;
- the board, its chip (RP2040, RP2350A or RP2350B) and, for a PicoCalc, the module in it;
- the Flash size and whether there is PSRAM;
- the display (VGA, HDMI or the LCD panel's type), the keyboard (PS/2, USB or Bluetooth) and the audio output;
- the rest of `OPTION LIST`;
- the program or command, and what happens: the message as it is printed, or what the screen shows.

## Source and documentation

Tag `PicoMite-V8.00.00-tcc-elf-RC11` on `main`: fork `ab34a22` (RC10) merged with upstream `9b0f1ba` of 29 December 2026.

- [Changelog](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/CHANGELOG.md) and [README](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/README.md), with the builds and the open items
- [RC11 build matrix and Flash layout](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-V8-RC11-build-and-flash.md)
- [Native C / TCC / ELF user guide](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-native-C-support.md)
- [PIO HDMI guide](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/HDMI_PIO_User_Manual.md)
- [USB Wi-Fi adapter](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/usbwifi/README.md)

This product includes software developed by Geoff Graham and Peter Mather. MMBasic remains subject to its original licence and copyright notices; see [`LICENSE`](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/LICENSE).

<!-- RU -->

# PicoMite V8.00.00 native C/TCC/ELF RC11 (по-русски)

Одиннадцатый релиз-кандидат форка PicoMite MMBasic с нативным C (TinyCC, программы ELF, C CSUB) и сборками для Murmulator и PiZero. Он собран на MMBasic 8.00.00RC9 из апстрима (`MM.VER` 8.000059) и десяти коммитах после него. Все 32 прошивки собираются и проходят проверки flash, RAM и выравнивания. **На железе ни одна из них пока не запускалась.**

В апстриме своя нумерация релиз-кандидатов: RC9 этого форка собран на RC7 апстрима, RC10 на его RC8, а RC11 на его RC9.

## Что нового после RC10

**В форке**

- `PIO WRITE` и запись в PIO из C API можно прервать по Ctrl-C, если слово никто не забирает. Прерывание PIO TX и событие в C API срабатывают и тогда, когда FIFO опустел. Это два исправления апстрима, перенесённые в общий код PIO форка.
- В этих заметках сказано, какой файл нужен для PicoCalc с каким модулем.

**Из апстрима 8.00.00RC9** (подробности в [заметках апстрима к V8](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/V8.00.00_release_notes.md), раздел *Since release candidate 8*; `PLAY TTS` и остальное из того списка уже было в RC10)

- Команды, которые писали за конец строки или массива: `EVAL`, `MID$() =`, `LMID() =`, `AES128 DECRYPT`, `MATH V_PRINT`.
- `SORT`, `LONGSTRING SETBYTE`, `LGETBYTE` и `LINPUT` при `OPTION BASE 1`; `FUNCTION AS FLOAT` как индекс массива; вызов SUB без скобок в командной строке.
- `BOX`, `RBOX`, `CIRCLE` и `TRIANGLE` с массивами; `FRAME`; `TURTLE`; `MATH SENSORFUSION`; `GIT PULL`.
- Мышь PS/2: целиком пропущенный байт больше не сбивает следующие пакеты.
- PIO: `PUSH` и `PULL` ждут, как описано в даташите; исправлены ошибки ассемблера.

**Из апстрима после его RC9** (в релизы апстрима ещё не вошло)

- `OPEN "LPT1:"`: сетевой принтер, в который программа пишет как в файл. Есть в сборках с загружаемыми программами, нужен `printer.app` из апстрима.
- Редактор: экран больше не сдвигается после End на длинной строке.

## Что работает иначе

- **`PUSH` и `PULL` в программе PIO** ждут, если не указан `NOBLOCK`. Программе, которая рассчитывала, что они не ждут, нужны `PUSH NOBLOCK` или `PULL NOBLOCK`.
- **`TURTLE ARCLEFT` и `ARCRIGHT`** были перепутаны: рисунок с ними теперь получается зеркальным по сравнению с прежним.
- **`MID$(` и `LMID(` слева от `=` без длины** останавливаются на конце строки.
- **Отрицательный сдвиг** (`<<` или `>>` на число меньше 0) даёт ошибку «Negative shift».
- **`BOX` и `RBOX` с массивами и без заливки** рисуют контуры, а радиус углов у `RBOX` равен 10, если не задан.
- **`STR$` от числа начиная с 2^63** выдаёт запись с экспонентой.
- **`EVAL`** не принимает текст длиннее 253 символов.
- **Мышь PS/2** опрашивается 100 раз в секунду.

## Перед обновлением

**С RC10 и RC9 ничего не сбрасывается.** Раскладка flash не менялась, а таблицы команд и функций всех 32 сборок совпадают с RC10, так что опции, сохранённые программы, библиотеки и диск A: остаются.

**С RC8 и более ранних** шесть сборок сбрасываются, а в двух нужно заново загрузить сохранённые программы: см. [заметки к RC9](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-V8.00.00-tcc-elf-RC9.md). Сначала сохраните диск A:, опции, программы и библиотеки.

## Какой файл брать

Файлы названы как в апстриме, только вместо версии стоит этот релиз: `PicoMitePicoCalcV8.00.00-tcc-elf-RC11.uf2`. Все имена ниже заканчиваются на `V8.00.00-tcc-elf-RC11.uf2`. «Сборка» — это имя для `-DCOMPILE=` и в заметках о сборке. Столбец `.app` показывает, где работают загружаемые программы, `PLAY TTS` и `OPEN "LPT1:"`.

### RP2040

| Имя файла начинается с | Сборка | Плата | `.app` |
| --- | --- | --- | --- |
| `PicoMiteRP2040` | PICO | Raspberry Pi Pico или другая плата на RP2040: LCD-панель или консоль по последовательному порту, клавиатура PS/2 |  |
| `PicoMiteRP2040MIN` | PICOMIN | то же, урезанная: без структур и без `HELP` |  |
| `PicoMiteRP2040USB` | PICOUSB | то же с USB-клавиатурой, мышью и геймпадами; консоль на последовательном порту |  |
| `PicoMiteRP2040VGA` | VGA | RP2040 с VGA и клавиатурой PS/2 |  |
| `PicoMiteRP2040VGAUSB` | VGAUSB | RP2040 с VGA и USB-клавиатурой |  |
| `WebMiteRP2040` | WEB | Raspberry Pi Pico W: WiFi |  |
| `PicoMiteM1P1VGA` | M1P1VGA | Murmulator 1.x с RP2040: VGA, клавиатура PS/2 |  |
| `PicoMiteM1P1HDMI` | M1P1HDMI | Murmulator 1.x с RP2040: HDMI, клавиатура PS/2 |  |
| `PicoMiteM2P1VGA` | M2P1VGA | Murmulator 2 с RP2040: VGA, клавиатура PS/2 |  |
| `PicoMiteZ0P1HDMI` | Z0P1HDMI | Waveshare RP2040-PiZero: HDMI, USB-клавиатура |  |

### RP2350

| Имя файла начинается с | Сборка | Плата | `.app` |
| --- | --- | --- | --- |
| `PicoMiteRP2350` | PICORP2350 | Raspberry Pi Pico 2 или другая плата на RP2350: LCD-панель или консоль по последовательному порту, клавиатура PS/2 |  |
| `PicoMiteRP2350USB` | PICOUSBRP2350 | то же с USB-клавиатурой, мышью и геймпадами; WiFi через USB-адаптер |  |
| `PicoMiteRP2350VGA` | VGARP2350 | RP2350 с VGA и клавиатурой PS/2 |  |
| `PicoMiteRP2350VGAUSB` | VGAUSBRP2350 | RP2350 с VGA и USB-клавиатурой |  |
| `WebMiteRP2350` | WEBRP2350 | Raspberry Pi Pico 2 W: WiFi |  |
| `WebMiteRP2350USB` | WEBUSBRP2350 | модуль RP2350 с радиочипом, LCD-панель и USB-клавиатура | с PSRAM |
| `PicoMiteRP2350BT` | PICOBTRP2350 | Raspberry Pi Pico 2 W: консоль по Bluetooth |  |
| `PicoMiteRP2350BTH` | PICOBTHRP2350 | Raspberry Pi Pico 2 W: LCD-панель, клавиатуры, мыши и колонки по Bluetooth |  |
| `PicoMiteHDMI` | HDMI | RP2350 с HDMI на GP12–GP19 и клавиатурой PS/2 |  |
| `PicoMiteHDMIUSB` | HDMIUSB | то же с USB-клавиатурой | с PSRAM |
| `PicoMiteHDMIWEB` | HDMIWEB | модуль RP2350 с радиочипом, например Pico 2 W: HDMI, USB-клавиатура, WiFi |  |
| `PicoMiteHDMIUSBWEB` | HDMIUSBWIFI | HDMI, USB-клавиатура и WiFi через USB-адаптер | с PSRAM |
| `PicoMiteHDMIBTH` | HDMIBTH | модуль RP2350 с радиочипом: HDMI, клавиатуры, мыши и колонки по USB и Bluetooth |  |
| `PicoMitePC3` | PC3 | PicoComputer 3 | да |
| `PicoMitePicoCalc` | PICOCALC | PicoCalc с модулем RP2350B, у которого 16 МБ flash и PSRAM; для другого модуля см. раздел «PicoCalc» ниже | да |
| `PicoMiteM1P2VGA` | M1P2VGA | Murmulator 1.x с RP2350: VGA, клавиатура PS/2 |  |
| `PicoMiteM1P2HDMI` | M1P2HDMI | Murmulator 1.x с RP2350: HDMI, клавиатура PS/2 |  |
| `PicoMiteM2P2VGA` | M2P2VGA | Murmulator 2 с RP2350: VGA с 6-битным выходом цвета, клавиатура PS/2 |  |
| `PicoMiteM2P2VGA4` | M2P2VGA4 | то же для 4-битного выхода цвета |  |
| `PicoMiteM2P2HDMI` | M2P2HDMI | Murmulator 2 с RP2350: HDMI, клавиатура PS/2 | с PSRAM |
| `PicoMiteM2P2HDMIUSB` | M2P2HDMIUSB | то же с USB-клавиатурой | с PSRAM |
| `PicoMiteZ0P2HDMI` | Z0P2HDMI | Waveshare RP2350-PiZero: HDMI, USB-клавиатура |  |

TinyCC (`RUN "file.c"`, `TCC`) есть во всех сборках для RP2350. Программы ELF и C CSUB работают на RP2040 и RP2350.

### PicoCalc

Файл зависит от модуля, который стоит в PicoCalc:

| Модуль в PicoCalc | Имя файла начинается с |
| --- | --- |
| Модуль RP2350B с 16 МБ flash и PSRAM: Pimoroni Pico Plus 2 W, Waveshare RP2350B-Plus-W | `PicoMitePicoCalc` |
| Raspberry Pi Pico 2 или Pico 2 W, либо другой модуль RP2350 без PSRAM | `PicoMiteRP2350`, или `WebMiteRP2350`, если нужен WiFi на Pico 2 W |
| Raspberry Pi Pico или Pico W (RP2040) | `PicoMiteRP2040`, или `WebMiteRP2040`, если нужен WiFi на Pico W |

`PicoMitePicoCalc` при каждой загрузке ставит 436 МГц и PSRAM на GP47 и не проверяет модуль, поэтому на другом модуле она, скорее всего, не запустится. Остальные четыре сборки сами определяют PicoCalc при первой загрузке и настраивают его экран, клавиатуру, SD-карту и звук, на 252 МГц. Загружаемых программ (`.app`) в них нет.

### Какой релиз стоит на плате

Заставка и первые строки `OPTION LIST` называют релиз:

```
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC9
Release PicoMite-V8.00.00-tcc-elf-RC11
```

Первая строка идёт от апстрима и показывает версию MMBasic, на которой собран релиз, как и `MM.VER`. Вторая — релиз форка.

## Чего нет в релизе

В релиз вошли все конфигурации сборки из репозитория, ни один вариант не пропущен. Чего нет и почему:

- **Файлы `.bin` и программы апстрима.** Здесь собираются только прошивки `.uf2`. Загружаемые программы и папки для `PLAY TTS`, SQL и принтера берите из [релиза апстрима](https://github.com/UKTailwind/PicoMite/releases/tag/PicoMite-V8.00.00RC9) или из его репозитория.
- **`OPTION SDCARD SDIO`** нет в `PicoMitePicoCalc` (карта там подключена жёстко), в сборках с PIO HDMI `PicoMiteM1P2HDMI` и `PicoMiteZ0P2HDMI` (видео занимает нужные ей каналы DMA) и в `PicoMiteM2P2VGA` и `PicoMiteM1P2VGA` (линии данных карты стоят не на соседних GPIO).
- **640x480 на 472 и 496 МГц** нет в сборках с PIO HDMI `PicoMiteM1P2HDMI` и `PicoMiteZ0P2HDMI` (252, 378 или 504 МГц) и в `PicoMiteM2P2VGA` и `PicoMiteM1P2VGA` (378 МГц): у их видео свои частоты.
- **`OPTION KEYBOARD REPEAT`** работает с клавиатурами USB и Bluetooth. В сборке с PS/2 программа на ней останавливается с ошибкой; автоповтор клавиатуры PS/2 задаётся четвёртым и пятым аргументами `OPTION KEYBOARD` в командной строке.
- **Прошивка USB-адаптера WiFi** (версия 0.6) к релизу не приложена: она лежит в [`usbwifi/release`](https://github.com/DnCraptor/pico-mm/tree/PicoMite-V8.00.00-tcc-elf-RC11/usbwifi/release).

## Что указать в отзыве

О проблемах пишите в [тему форка на форуме The Back Shed](https://www.thebackshed.com/forum/ViewTopic.php?TID=19209). Укажите:

- полное имя файла, который прошили;
- две строки заставки или первые две строки `OPTION LIST`;
- плату, чип (RP2040, RP2350A или RP2350B), а для PicoCalc ещё и модуль;
- объём flash и наличие PSRAM;
- экран (VGA, HDMI или тип LCD-панели), клавиатуру (PS/2, USB или Bluetooth) и вывод звука;
- остальной вывод `OPTION LIST`;
- программу или команду и что происходит: сообщение как оно напечатано или что видно на экране.

## Исходники и документация

Тэг `PicoMite-V8.00.00-tcc-elf-RC11` на `main`: форк `ab34a22` (RC10), слитый с апстримом `9b0f1ba` от 29 декабря 2026 года.

- [Чейндж-лог](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/CHANGELOG.md) и [README](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/README.md) со списком сборок и открытыми вопросами
- [Матрица сборок RC11 и раскладка flash](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-V8-RC11-build-and-flash.md)
- [Руководство по нативному C, TCC и ELF](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/PicoMite-native-C-support.md)
- [Руководство по PIO HDMI](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/docs/HDMI_PIO_User_Manual.md)
- [USB-адаптер WiFi](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/usbwifi/README.md)

В продукт входит программное обеспечение, разработанное Джеффом Грэмом (Geoff Graham) и Питером Мэзером (Peter Mather). На MMBasic действуют его исходная лицензия и уведомления об авторских правах; см. [`LICENSE`](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC11/LICENSE).
