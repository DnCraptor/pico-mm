# PicoMite V8.00.00 native C/TCC/ELF RC12

*The Russian text follows the English one.*

Release candidate 12 of the PicoMite MMBasic fork with native C (TinyCC, ELF programs, C CSUBs) and the Murmulator and PiZero builds. It is built on upstream MMBasic 8.00.00RC11 (`MM.VER` 8.000061) and the one upstream commit that follows it. All 32 firmware files build and pass the Flash, RAM and alignment checks. **None of them has been run on hardware yet.**

Upstream numbers its release candidates differently: this fork's RC11 was built on upstream's RC9, and RC12 is built on upstream's RC11.

## New since RC11

**This fork**

- **`SOUND freq [, duration [, interrupt]]`**, the classic Maximite statement, is back in every build. It is `PLAY TONE freq, freq [, duration [, interrupt]]`: `SOUND 1000, 80` plays 1000 Hz for 80 ms.
- PIO DMA in the fork's shared PIO code, for BASIC and the C API: a transfer is stopped the way upstream now stops it (its two channels disabled first), and `PIO DMA RX` and `TX` without an interrupt no longer keep the interrupt of the transfer before.
- `PicoMitePC3` has a new Flash layout, and `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` have 4 KB less BASIC heap (224 KB): see *Before you update*.

**From upstream 8.00.00RC10 and RC11** (details in the [upstream V8 release notes](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/V8.00.00_release_notes.md), *Since release candidate 9*)

- **TrueType fonts** on the builds with loadable programs: `LOAD FONT file$` loads a `.ttf` file, and `TEXT`, `FONT`, `PRINT` and the GUI controls write with it.
- **Expressions:** each argument is worked out once, and a FUNCTION in an argument no longer spoils the statement it is in. A long list of faults that spoilt memory or restarted the board is corrected.
- **`SAVE CONTEXT` and `LOAD CONTEXT`**, `CONTINUE`, `FOR` loops left without their `NEXT`, `DIM ... LENGTH`, arrays named like a command.
- **WiFi:** a network that is lost is joined again by itself; the web server, TFTP and telnet have many corrections. The USB Wi-Fi adapter's firmware is 0.8.
- **`OPEN "LPT1:"`** has more options; a loadable program can save the screen to a file.
- **`STEPPER`:** G92, G28, and the planner after `CLEAR`, `POSITION`, `AXIS` and `RESET`.
- **PIO DMA and `ADC RUN`** are stopped safely, and the first words of a transfer are right.
- Threads, the editor, `CIRCLE`, `BOX` and `RBOX`, XMODEM, the SD card on SPI.

## What behaves differently

- **`SOUND` is a command.** A SUB or a label of a program that is called `SOUND` has to be renamed.
- **`EXIT FOR`, `EXIT DO`, `CONTINUE FOR` and `CONTINUE DO` in a SUB or FUNCTION** work only on a loop in that same SUB or FUNCTION.
- **`ERASE`, `REDIM`, `SAVE CONTEXT CLEAR` and `LOAD CONTEXT` are errors inside a FUNCTION**, and `ERASE`, `REDIM` and `CLEAR` are refused for a variable that something still uses.
- **An element given for an array parameter** is the start of a smaller array.
- **`DIM s AS STRING LENGTH 10`** gives a string of 10 characters; a longer text is "String too long".
- **`DATA% = 5`, `FLAGS% = 5`, `CASE% = 5` and `RUN$ = "x"`** are variables now.
- **`LOAD CONTEXT`** brings back only the program's own variables, and **`CONTINUE`** gives "Cannot continue" after anything that has cleared the variables or changed the program.
- **Dates that do not exist** give "Invalid date".
- **Circles drawn from arrays** are one pixel larger in radius, and a box one pixel wide or high draws its line.
- **`STEPPER`:** G92 does what it does elsewhere, and `STEPPER RESET` drops the moves that are waiting.
- **A web request that the program does not answer in time** gives a warning and no longer ends the program. A telnet client that connects while another is there closes the older one.

## Before you update

**`PicoMitePC3` resets at its first boot.** Its firmware no longer fitted, so its saved area starts 32 KB higher (2160 KB) and its program memory is 8 KB smaller (220 KB). The options return to their defaults, and the Flash slots, saved variables and program memory are cleared. The A: drive is kept on a board with 16 MB of Flash. Save what you need first: `OPTION LIST`, or `OPTION DISK SAVE` to the SD card.

**The other 31 builds keep everything** coming from RC11, RC10 or RC9: no other Flash layout has changed, and no command or function token has moved (`SOUND` is added after the last one).

**From RC8 or earlier**, see the [RC9 notes](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-V8.00.00-tcc-elf-RC9.md) as well.

## Which file to take

The files are named as upstream names them, with this release in place of the version: `PicoMitePicoCalcV8.00.00-tcc-elf-RC12.uf2`. Every file name below ends in `V8.00.00-tcc-elf-RC12.uf2`. "Build" is the name in `-DCOMPILE=` and in the build notes. The `.app` column says which builds run loadable programs, TrueType fonts, `PLAY TTS` and `OPEN "LPT1:"`.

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
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC11
Release PicoMite-V8.00.00-tcc-elf-RC12
```

The first line is upstream's and gives the MMBasic version this release is built on, as `MM.VER` does. The second is the fork's release.

## Not in this release

Every build configuration of the repository is in the release: no variant was left out. What is missing, and why:

- **`.bin` files and upstream's programs.** Only `.uf2` firmware is built here. The loadable programs, the TrueType fonts and the folders for `PLAY TTS`, SQL and the printer come from [upstream's releases](https://github.com/UKTailwind/PicoMite/releases) or its repository.
- **`OPTION SDCARD SDIO`** is not in `PicoMitePicoCalc` (its card is fixed), in the PIO HDMI builds `PicoMiteM1P2HDMI` and `PicoMiteZ0P2HDMI` (their video uses the DMA channels it needs) or in `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` (the card's data pins are not on consecutive GPIOs).
- **640x480 at 472 and 496 MHz** is not in the PIO HDMI builds `PicoMiteM1P2HDMI` and `PicoMiteZ0P2HDMI` (252, 378 or 504 MHz) or in `PicoMiteM2P2VGA` and `PicoMiteM1P2VGA` (378 MHz): their video has clocks of its own.
- **`OPTION KEYBOARD REPEAT`** is for USB and Bluetooth keyboards. On a PS/2 build it stops a program with an error; a PS/2 keyboard's repeat is set by the fourth and fifth arguments of `OPTION KEYBOARD` at the prompt.
- **The USB Wi-Fi adapter's firmware** (version 0.8) is not attached: it is in [`usbwifi/release`](https://github.com/DnCraptor/pico-mm/tree/PicoMite-V8.00.00-tcc-elf-RC12/usbwifi/release).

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

Tag `PicoMite-V8.00.00-tcc-elf-RC12` on `main`: fork `23d5a1d` (RC11) merged with upstream `91f6068` of 31 December 2026.

- [Changelog](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/CHANGELOG.md) and [README](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/README.md), with the builds and the open items
- [RC12 build matrix and Flash layout](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-V8-RC12-build-and-flash.md)
- [Native C / TCC / ELF user guide](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-native-C-support.md)
- [PIO HDMI guide](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/HDMI_PIO_User_Manual.md)
- [USB Wi-Fi adapter](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/usbwifi/README.md)

This product includes software developed by Geoff Graham and Peter Mather. MMBasic remains subject to its original licence and copyright notices; see [`LICENSE`](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/LICENSE).

<!-- RU -->

# PicoMite V8.00.00 native C/TCC/ELF RC12 (по-русски)

Двенадцатый релиз-кандидат форка PicoMite MMBasic с нативным C (TinyCC, программы ELF, C CSUB) и сборками для Murmulator и PiZero. Он собран на MMBasic 8.00.00RC11 из апстрима (`MM.VER` 8.000061) и одном коммите после него. Все 32 прошивки собираются и проходят проверки flash, RAM и выравнивания. **На железе ни одна из них пока не запускалась.**

В апстриме своя нумерация релиз-кандидатов: RC11 этого форка собран на RC9 апстрима, а RC12 на его RC11.

## Что нового после RC11

**В форке**

- **`SOUND freq [, duration [, interrupt]]`**, классический оператор Maximite, вернулся во все сборки. Это `PLAY TONE freq, freq [, duration [, interrupt]]`: `SOUND 1000, 80` играет 1000 Гц в течение 80 мс.
- PIO DMA в общем коде PIO форка, для BASIC и C API: передача останавливается так, как теперь в апстриме (сначала отключаются оба канала), а `PIO DMA RX` и `TX` без прерывания больше не оставляют прерывание от прошлой передачи.
- У `PicoMitePC3` новая раскладка flash, а у `PicoMiteM2P2VGA` и `PicoMiteM1P2VGA` куча BASIC на 4 КБ меньше (224 КБ): см. «Перед обновлением».

**Из апстрима 8.00.00RC10 и RC11** (подробности в [заметках апстрима к V8](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/V8.00.00_release_notes.md), раздел *Since release candidate 9*)

- **Шрифты TrueType** в сборках с загружаемыми программами: `LOAD FONT file$` загружает файл `.ttf`, им пишут `TEXT`, `FONT`, `PRINT` и элементы GUI.
- **Выражения:** каждый аргумент вычисляется один раз, а FUNCTION в аргументе больше не портит оператор, в котором стоит. Исправлен длинный список ошибок, которые портили память или перезагружали плату.
- **`SAVE CONTEXT` и `LOAD CONTEXT`**, `CONTINUE`, циклы `FOR`, оставленные без `NEXT`, `DIM ... LENGTH`, массивы с именем команды.
- **WiFi:** потерянная сеть подключается заново сама; много исправлений в веб-сервере, TFTP и telnet. Прошивка USB-адаптера WiFi теперь 0.8.
- **`OPEN "LPT1:"`** получил новые опции; загружаемая программа может сохранить экран в файл.
- **`STEPPER`:** G92, G28 и планировщик после `CLEAR`, `POSITION`, `AXIS` и `RESET`.
- **PIO DMA и `ADC RUN`** останавливаются безопасно, первые слова передачи теперь верные.
- Потоки, редактор, `CIRCLE`, `BOX` и `RBOX`, XMODEM, SD-карта на SPI.

## Что работает иначе

- **`SOUND` теперь команда.** SUB или метку программы с именем `SOUND` нужно переименовать.
- **`EXIT FOR`, `EXIT DO`, `CONTINUE FOR` и `CONTINUE DO` в SUB или FUNCTION** действуют только на цикл в той же SUB или FUNCTION.
- **`ERASE`, `REDIM`, `SAVE CONTEXT CLEAR` и `LOAD CONTEXT` внутри FUNCTION дают ошибку**, а `ERASE`, `REDIM` и `CLEAR` не принимаются для переменной, которая ещё чем-то используется.
- **Элемент, переданный в параметр-массив,** становится началом меньшего массива.
- **`DIM s AS STRING LENGTH 10`** даёт строку на 10 символов; более длинный текст вызывает «String too long».
- **`DATA% = 5`, `FLAGS% = 5`, `CASE% = 5` и `RUN$ = "x"`** теперь переменные.
- **`LOAD CONTEXT`** возвращает только собственные переменные программы, а **`CONTINUE`** отвечает «Cannot continue» после всего, что очистило переменные или изменило программу.
- **Несуществующие даты** дают «Invalid date».
- **Окружности из массивов** стали на пиксель больше по радиусу, а прямоугольник шириной или высотой в один пиксель рисует свою линию.
- **`STEPPER`:** G92 работает как в других системах, а `STEPPER RESET` отбрасывает ожидающие перемещения.
- **Веб-запрос, на который программа не ответила вовремя,** даёт предупреждение и больше не завершает программу. Новый клиент telnet закрывает соединение прежнего.

## Перед обновлением

**`PicoMitePC3` сбрасывается при первой загрузке.** Прошивка перестала помещаться, поэтому сохраняемая область начинается на 32 КБ выше (2160 КБ), а память программы стала на 8 КБ меньше (220 КБ). Опции возвращаются к заводским, ячейки flash, сохранённые переменные и память программы очищаются. Диск A: на плате с 16 МБ flash остаётся. Сначала сохраните нужное: `OPTION LIST` или `OPTION DISK SAVE` на SD-карту.

**Остальные 31 сборка сохраняют всё** при переходе с RC11, RC10 и RC9: другие раскладки flash не менялись, и ни один токен команды или функции не сдвинулся (`SOUND` добавлен после последнего).

**С RC8 и более ранних** смотрите ещё [заметки к RC9](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-V8.00.00-tcc-elf-RC9.md).

## Какой файл брать

Файлы названы как в апстриме, только вместо версии стоит этот релиз: `PicoMitePicoCalcV8.00.00-tcc-elf-RC12.uf2`. Все имена ниже заканчиваются на `V8.00.00-tcc-elf-RC12.uf2`. «Сборка» — это имя для `-DCOMPILE=` и в заметках о сборке. Столбец `.app` показывает, где работают загружаемые программы, шрифты TrueType, `PLAY TTS` и `OPEN "LPT1:"`.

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
PicoMitePicoCalc MMBasic RP2350B V8.00.00RC11
Release PicoMite-V8.00.00-tcc-elf-RC12
```

Первая строка идёт от апстрима и показывает версию MMBasic, на которой собран релиз, как и `MM.VER`. Вторая — релиз форка.

## Чего нет в релизе

В релиз вошли все конфигурации сборки из репозитория, ни один вариант не пропущен. Чего нет и почему:

- **Файлы `.bin` и программы апстрима.** Здесь собираются только прошивки `.uf2`. Загружаемые программы, шрифты TrueType и папки для `PLAY TTS`, SQL и принтера берите из [релизов апстрима](https://github.com/UKTailwind/PicoMite/releases) или из его репозитория.
- **`OPTION SDCARD SDIO`** нет в `PicoMitePicoCalc` (карта там подключена жёстко), в сборках с PIO HDMI `PicoMiteM1P2HDMI` и `PicoMiteZ0P2HDMI` (видео занимает нужные ей каналы DMA) и в `PicoMiteM2P2VGA` и `PicoMiteM1P2VGA` (линии данных карты стоят не на соседних GPIO).
- **640x480 на 472 и 496 МГц** нет в сборках с PIO HDMI `PicoMiteM1P2HDMI` и `PicoMiteZ0P2HDMI` (252, 378 или 504 МГц) и в `PicoMiteM2P2VGA` и `PicoMiteM1P2VGA` (378 МГц): у их видео свои частоты.
- **`OPTION KEYBOARD REPEAT`** работает с клавиатурами USB и Bluetooth. В сборке с PS/2 программа на ней останавливается с ошибкой; автоповтор клавиатуры PS/2 задаётся четвёртым и пятым аргументами `OPTION KEYBOARD` в командной строке.
- **Прошивка USB-адаптера WiFi** (версия 0.8) к релизу не приложена: она лежит в [`usbwifi/release`](https://github.com/DnCraptor/pico-mm/tree/PicoMite-V8.00.00-tcc-elf-RC12/usbwifi/release).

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

Тэг `PicoMite-V8.00.00-tcc-elf-RC12` на `main`: форк `23d5a1d` (RC11), слитый с апстримом `91f6068` от 31 декабря 2026 года.

- [Чейндж-лог](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/CHANGELOG.md) и [README](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/README.md) со списком сборок и открытыми вопросами
- [Матрица сборок RC12 и раскладка flash](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-V8-RC12-build-and-flash.md)
- [Руководство по нативному C, TCC и ELF](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/PicoMite-native-C-support.md)
- [Руководство по PIO HDMI](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/docs/HDMI_PIO_User_Manual.md)
- [USB-адаптер WiFi](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/usbwifi/README.md)

В продукт входит программное обеспечение, разработанное Джеффом Грэмом (Geoff Graham) и Питером Мэзером (Peter Mather). На MMBasic действуют его исходная лицензия и уведомления об авторских правах; см. [`LICENSE`](https://github.com/DnCraptor/pico-mm/blob/PicoMite-V8.00.00-tcc-elf-RC12/LICENSE).
