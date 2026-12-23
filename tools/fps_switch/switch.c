// Added to the end of each plugin by build.py. The plugin calls run() once per
// frame instead of its own Apply60 function.
//
// L + R + D-pad Down switches between 60 FPS and the game's normal frame rate.
// Games that run too fast at 60 start at normal.
#include <stdint.h>

typedef uint32_t u32;

typedef struct {
	u32 address;
	u32 size;          // 1, 2 or 4 bytes
	u32 value;         // what the game uses at its normal frame rate
	u32 checkAddress;  // 0, or only write while this word holds checkValue
	u32 checkValue;
} Write;

// These are placed or filled in by build.py.
extern int IsKeysPressed(u32 keys);
extern int IsValidAddress(u32 address);
extern void Apply60(void);
extern const Write normalWrites[];
extern const u32 normalWriteCount;
extern const Write fastWrites[]; // extra 60 FPS writes that Apply60 does not do
extern const u32 fastWriteCount;
extern const u32 startNormal;     // 1 if the game starts at its normal frame rate
extern const u32 cutsceneAddress; // 0, or a word that is 0 during cutscenes

#define COMBO ((1u << 9) | (1u << 8) | (1u << 7)) // L + R + D-pad Down

static u32 switched = 0; // how often the buttons were pressed

static void writeAll(const Write *w, u32 count)
{
	for (; count; count--, w++) {
		if (!IsValidAddress(w->address)) continue;
		if (w->checkAddress && (!IsValidAddress(w->checkAddress) || *(volatile u32 *)w->checkAddress != w->checkValue)) continue;
		if (w->size == 1) *(volatile uint8_t *)w->address = w->value;
		else if (w->size == 2) *(volatile uint16_t *)w->address = w->value;
		else *(volatile u32 *)w->address = w->value;
	}
}

__attribute__((section(".text.first"))) void run(void)
{
	if (IsKeysPressed(COMBO)) switched++;
	u32 useNormal = (switched ^ startNormal) & 1;
	if (useNormal && !switched) return; // the game has not been changed yet

	int cutscene = cutsceneAddress && IsValidAddress(cutsceneAddress) && *(volatile u32 *)cutsceneAddress == 0;
	if (useNormal || cutscene) {
		writeAll(normalWrites, normalWriteCount);
	} else {
		Apply60();
		writeAll(fastWrites, fastWriteCount);
	}
}
