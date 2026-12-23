// The code of the plugins that build.py makes for games without a published
// 60 FPS code. The plugin calls run() once before the game starts and then once
// per frame, instead of its own Apply60 function.
//
// It changes a few instructions of the game. It first checks that the game's
// code around them is the code that the patch was made for. After a game update
// that code may have moved, so it is then searched for. If it is not found
// exactly once, the plugin changes nothing.
//
// L + R + D-pad Down switches between 60 FPS and the game's normal frame rate.
// Games that run too fast at 60 start at normal.
#include <stdint.h>

typedef uint32_t u32;

typedef struct {
	u32 address; // of the first instruction to check
	u32 words;   // how many instructions to check
	u32 sum;     // sum() and hash() of them
	u32 hash;
	u32 canMove; // 0 if the new instructions only work at this address
} Place;

typedef struct {
	u32 place; // index in places[]
	u32 word;  // which instruction of that place
	u32 value; // the new instruction
} Edit;

// These are placed or filled in by build.py.
extern int IsKeysPressed(u32 keys);
extern int IsValidAddress(u32 address);
extern int PatchGame(u32 address, u32 value, void *original);
extern const Place places[];
extern const u32 placeCount;
extern const Edit edits[];
extern const u32 editCount;
extern const u32 startNormal; // 1 if the game starts at its normal frame rate
extern u32 found[];  // where each place is
extern u32 normal[]; // the instruction that each edit replaces

#define COMBO ((1u << 9) | (1u << 8) | (1u << 7)) // L + R + D-pad Down
#define GAME 0x00100000u     // where the code of every game starts
#define GAME_MAX 0x02000000u

enum { NOT_CHECKED, UNKNOWN_GAME, READY };
static u32 state = NOT_CHECKED;
static u32 useNormal = 0;
static u32 patched = 0;

// Leaves out the part of an instruction that changes when code moves.
static u32 plain(u32 word)
{
	if ((word & 0x0E000000) == 0x0A000000) return word & 0xFF000000; // b, bl
	if ((word & 0x0F3F0000) == 0x051F0000) return word & 0xFFFFF000; // ldr from a constant
	return word;
}

static u32 hash(const u32 *code, u32 words)
{
	u32 h = 0x811C9DC5;
	for (; words; words--) h = (h ^ plain(*code++)) * 0x01000193;
	return h;
}

static u32 sum(const u32 *code, u32 words)
{
	u32 s = 0;
	for (; words; words--) s += plain(*code++);
	return s;
}

static u32 locate(const Place *p, const u32 *start, const u32 *end)
{
	const u32 *code = (const u32 *)p->address;
	if (code >= start && code + p->words <= end && hash(code, p->words) == p->hash) return p->address;
	if (!p->canMove) return 0;

	u32 at = 0;
	u32 s = sum(start, p->words);
	for (code = start; code + p->words < end; code++) {
		if (s == p->sum && hash(code, p->words) == p->hash) {
			if (at) return 0;
			at = (u32)code;
		}
		s += plain(code[p->words]) - plain(code[0]);
	}
	return at;
}

__attribute__((section(".text.first"))) void run(void)
{
	if (state == NOT_CHECKED) {
		const u32 *start = (const u32 *)GAME;
		const u32 *end = start;
		while (end < start + GAME_MAX / 4 && IsValidAddress((u32)end)) end += 0x1000 / 4;
		state = READY;
		for (u32 i = 0; i < placeCount; i++) {
			found[i] = locate(&places[i], start, end);
			if (!found[i]) state = UNKNOWN_GAME;
		}
		useNormal = startNormal;
		if (state == READY)
			for (u32 i = 0; i < editCount; i++) normal[i] = ((const u32 *)found[edits[i].place])[edits[i].word];
	}
	if (state != READY) return;

	if (IsKeysPressed(COMBO)) useNormal ^= 1;
	if (patched != useNormal) return;
	for (u32 i = 0; i < editCount; i++)
		PatchGame(found[edits[i].place] + 4 * edits[i].word, useNormal ? normal[i] : edits[i].value, 0);
	patched = !useNormal;
}
