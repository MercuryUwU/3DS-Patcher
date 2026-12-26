#!/bin/sh -e
# Needs devkitARM and a 3gxtool that writes format 2.
"$DEVKITARM/bin/arm-none-eabi-gcc" -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft -O2 -Wall -Wextra \
	-nostartfiles -T 3gx.ld -Wl,--section-start,.text=0x07000100 start.s apply.c -o land.elf
"${GXTOOL:-3gxtool}" -s land.elf land.plgInfo plugin.3gx
