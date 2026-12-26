#!/usr/bin/env python3
"""Name of a build variant's release file, without its extension.

    python tools/release_name.py PICOCALC   ->  PicoMitePicoCalcV8.00.00-tcc-elf-RC10
    python tools/release_name.py            ->  every variant with its name

Upstream names a file <device>V<version>.uf2 (PicoMitePicoCalcV8.00.00RC8.uf2).
The fork keeps the device name and puts its own release in place of the
version: FORK_RELEASE of Version.h without its "PicoMite-".  The device names
are the ones in buildpicomite.bat's target lists, so there is one list to keep.

Python stdlib only.  Exit code 1 for a variant that is not in the lists.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fork_release():
    text = (ROOT / "Version.h").read_text(encoding="utf-8", errors="replace")
    m = re.search(r'^#define\s+FORK_RELEASE\s+"([^"]+)"', text, re.M)
    if not m:
        sys.exit("release_name.py: no #define FORK_RELEASE in Version.h")
    return m.group(1)


def device_names():
    text = (ROOT / "buildpicomite.bat").read_text(encoding="utf-8", errors="replace")
    names = {}
    for line in re.findall(r'^set "targets_rp2\d+=([^"\r\n]*)"', text, re.M):
        for entry in line.split():
            variant, _, device = entry.partition(":")
            if variant and device:
                names[variant.upper()] = device
    if not names:
        sys.exit("release_name.py: no target lists in buildpicomite.bat")
    return names


def suffix():
    release = fork_release()
    prefix = "PicoMite-"
    return release[len(prefix):] if release.startswith(prefix) else release


def main(argv):
    names = device_names()
    tail = suffix()
    if len(argv) < 2:
        for variant, device in names.items():
            print(f"{variant} {device}{tail}")
        return 0
    variant = argv[1].upper()
    if variant not in names:
        print(f"release_name.py: {argv[1]} is not in buildpicomite.bat's target lists", file=sys.stderr)
        return 1
    print(names[variant] + tail)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
