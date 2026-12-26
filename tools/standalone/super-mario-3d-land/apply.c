// Puts the frame rate patch into the game before it starts.
#include <stdint.h>
#include <string.h>

typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u32 address, count, hash, first; } Edit;
#include "patch.h"

#define COUNT(a) (sizeof(a) / sizeof(*(a)))

// The patch's own data, which it expects at DATA_ADDRESS.
u32 patchData[DATA_SIZE / 4] __attribute__((aligned(4096)));

u32 nextPictureHook(void); // start.s
u64 systemTick(void);

#define FRAME 4481136u    // ticks between two screen refreshes

static u64 due; // when the game has to move on again

// Called before every picture with the number of the one before. The game moves on
// in pictures with an even number, and an odd one shows the half way in between.
// Returns the next number. The game never moves on before it is time, whatever
// else happens. If the console is too slow for 60 pictures per second, the
// picture in between is left out, so the game keeps its normal speed.
u32 nextPicture(u32 number)
{
	const u64 now = systemTick();
	if (now + FRAME / 2 < due && due < now + 4 * (u64)FRAME) return (number + 1) | 1;
	due += 2 * FRAME; // 30 times per second on average, never more
	if (due < now + FRAME) due = now + FRAME;
	if (due > now + 5 * FRAME / 2) due = now + 5 * FRAME / 2;
	return (number + 2) & ~1u;
}

static u32 hash(const u32 *code, u32 count)
{
	u32 h = 0x811C9DC5;
	for (; count; count--) h = (h ^ *code++) * 0x01000193;
	return h;
}

// Changes nothing and returns 0 if the game is not the version the patch is for.
int applyPatch(void)
{
	for (u32 i = 0; i < COUNT(edits); i++)
		if (hash((const u32 *)edits[i].address, edits[i].count) != edits[i].hash) return 0;

	memset(patchData, 0, sizeof patchData);
	memcpy(patchData, firstData, sizeof firstData);
	for (u32 i = 0; i < COUNT(edits); i++)
		memcpy((void *)edits[i].address, words + edits[i].first, edits[i].count * 4);

	patchData[NEXT_PICTURE / 4] = (u32)nextPictureHook;

	const Edit *code = edits;
	for (u32 i = 1; i < COUNT(edits); i++)
		if (edits[i].count > code->count) code = &edits[i];
	for (u32 i = 0; i < COUNT(moved); i++)
		((u32 *)code->address)[moved[i] - code->first] = words[moved[i]] - DATA_ADDRESS + (u32)patchData;
	return 1;
}
