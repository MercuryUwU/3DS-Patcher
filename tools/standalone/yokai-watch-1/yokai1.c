// Yo-kai Watch 1 v1.2: 60 pictures per second, with a camera that follows you.
//
// The game moves its walking camera in whole screen refreshes. In areas with walls
// that can block the view it does so only when a picture took an even number of
// them. At 30 a picture takes 2, at 60 it takes 1, so there the camera stood still
// until something put it back, like closing the menu. The camera's own code handles
// 1 correctly, so the test is taken out.
#include <stdint.h>

typedef uint8_t u8;
typedef uint32_t u32;

#define PER_FRAME 0x929 // in the main object: refreshes per picture, 1 is 60

extern void frameHook(void);

void onFrame(u8 *game)
{
	*(volatile u8 *)(game + PER_FRAME) = 1;
}

void applyPatch(void)
{
	volatile u32 *frame = (volatile u32 *)0x00104E38, *camera = (volatile u32 *)0x0043CF98;
	if (frame[0] != 0xE92D40F8 || frame[1] != 0xE1A05000) return; // another version
	if (camera[0] != 0xE3160001 || camera[1] != 0x1A000074) return; // tst r6, #1; bne
	camera[1] = 0xE320F000; // nop
	frame[0] = 0xE51FF004; // ldr pc, [pc, #-4]
	frame[1] = (u32)frameHook;
}
