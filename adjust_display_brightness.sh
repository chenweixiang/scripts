#!/bin/bash

# Set the backlight to its maximum brightness. Root permission is required.
# 可以这样设置: 首选项 > 电源管理 > 亮度 > 屏幕亮度 > 100%
#
# Usage: adjust_display_brightness.sh [<backlight-name>]
# Default: the first device found under /sys/class/backlight (e.g. intel_backlight)

if [ "$(id -u)" -ne 0 ]; then
    echo "ERROR: Please run this script as root (e.g. with sudo)!" >&2
    exit 1
fi

if [ -n "$1" ]; then
    dev="/sys/class/backlight/$1"
else
    dev=$(ls -d /sys/class/backlight/* 2>/dev/null | head -n 1)
fi

if [ -z "$dev" ] || [ ! -r "$dev/max_brightness" ] || [ ! -w "$dev/brightness" ]; then
    echo "ERROR: No usable backlight device found under /sys/class/backlight!" >&2
    exit 1
fi

cat "$dev/max_brightness" > "$dev/brightness"
