// Added to the end of the Puzzle & Dragons Z + Mario plugin by build.py. The
// plugin calls run() once per frame instead of its own Apply60 function.
//
// Dungeons keep their normal speed at 60 FPS, but the overworld runs too fast.
// So 60 is only on in dungeons. The addresses are those of the published code
// in patches/0004000000137700/cheats.txt.
//
// L + R + D-pad Down switches between this and the game's normal frame rate.
#include <stdint.h>

typedef uint32_t u32;

// These are placed by build.py.
extern int IsKeysPressed(u32 keys);
extern int IsValidAddress(u32 address);
extern int PatchGame(u32 address, u32 value, void *original);

#define COMBO ((1u << 9) | (1u << 8) | (1u << 7)) // L + R + D-pad Down
#define WAIT_1 0x0011434Cu     // cmp r0, #2: wait for two screen refreshes
#define WAIT_2 0x00114378u
#define CMP_R0 0xE3500000u
#define FRAME_RATE 0x0039C614u // 30 or 60
#define COUNTER 0x003472D8u    // the published code clears it when it switches
#define OVERWORLD 0x0811B728u  // both are 0 in dungeons
#define NO_DUNGEON 0x0811B868u

static u32 word(u32 address)
{
	return IsValidAddress(address) ? *(volatile u32 *)address : ~0u;
}

static int isWait(u32 address)
{
	u32 now = word(address);
	return now == (CMP_R0 | 1) || now == (CMP_R0 | 2);
}

__attribute__((section(".text.first"))) void run(void)
{
	static u32 off = 0;
	static u32 refreshes = 2; // per frame, 2 is what the game starts with

	if (IsKeysPressed(COMBO)) off ^= 1;
	// Another version of the game: change nothing.
	if (!isWait(WAIT_1) || !isWait(WAIT_2) || !IsValidAddress(FRAME_RATE) || !IsValidAddress(COUNTER)) return;

	u32 wanted = !off && word(OVERWORLD) == 0 && word(NO_DUNGEON) == 0 ? 1 : 2;
	if (wanted == refreshes) return;
	refreshes = wanted;
	PatchGame(WAIT_1, CMP_R0 | wanted, 0);
	PatchGame(WAIT_2, CMP_R0 | wanted, 0);
	*(volatile uint8_t *)FRAME_RATE = wanted == 1 ? 60 : 30;
	*(volatile u32 *)COUNTER = 0;
}
