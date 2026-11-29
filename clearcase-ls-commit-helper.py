import re
import subprocess
import sys

#
# This script is used to find certain clearcase versions, which has label specified by sys.argv[1] and has not label sys.argv[2], for instance:
# cleartool find /vobs/umts_fw_dev/units/ -version 'lbtype(OINT_FW_3G_AM_6360_V2_ES2_081_140702_202.427.000) && ! lbtype(OINT_FW_3G_AM_6360_V2_ES2_080_140624_202.426.000)' -print
#

#
# Usage:
# python ~/script/clearcase-ls-commit-helper.py OINT_FW_3G_AM_6360_V2_ES2_081_140702_202.427.000 OINT_FW_3G_AM_6360_V2_ES2_080_140624_202.426.000
#

LABEL_PATTERN = re.compile(r"[A-Za-z0-9_.\-]+")


def main():
    if len(sys.argv) != 3:
        print("Usage: %s <label> <excluded-label>" % sys.argv[0], file=sys.stderr)
        sys.exit(1)

    label, excluded = sys.argv[1], sys.argv[2]
    for item in (label, excluded):
        if not LABEL_PATTERN.fullmatch(item):
            print("Invalid label: %s" % item, file=sys.stderr)
            sys.exit(1)

    # Pass arguments as a list (no shell) to avoid command injection.
    cmd = [
        "cleartool", "find", "/vobs/umts_fw_dev/units/",
        "-version", "lbtype(%s) && ! lbtype(%s)" % (label, excluded),
        "-print",
    ]
    sys.exit(subprocess.run(cmd).returncode)


if __name__ == "__main__":
    main()
