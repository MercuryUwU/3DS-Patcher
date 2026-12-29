// Yo-kai Watch 1 v1.2: 60 pictures per second, with a camera that follows you.
//
// The game moves its walking camera in whole screen refreshes. In areas with walls
// that can block the view it does so only when a picture took an even number of
// them. At 30 a picture takes 2, at 60 it takes 1, so there the camera stood still
// until something put it back, like closing the menu. The camera's own code handles
// 1 correctly, so the test is taken out.
//
// Story scenes and movies keep the frame rate that the game chose for them. Their
// scripts set it themselves, and a scene crashed on a 3DS when it was forced to 60.
#include <stdint.h>

typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;

// In the main object
#define PER_FRAME     0x929  // refreshes per picture: 1 is 60, 2 is 30
#define SCREENS       0x23D8 // list of the screens that are running, like walking or a menu
#define SCREEN_COUNT  0x23E0
#define SCREEN_ORDERS 0x2414 // screens waiting to be opened or closed
#define MOVIE_COUNT   0x2700

#define EVENT_SCREEN  0x005B3D90 // what an object of the class ywCLoopEvent starts with
#define AFTER_SCENE   15         // pictures before 60 comes back

extern void frameHook(void);

static u8 wanted = 2; // what the game asked for
static u8 written;    // what is there since the last picture
static u8 wait;

static int inScene(const u8 *game)
{
	if (*(const u16 *)(game + MOVIE_COUNT)) return 1;
	const u32 count = *(const u16 *)(game + SCREEN_COUNT);
	u32 **const *screens = *(u32 **const *const *)(game + SCREENS);
	for (u32 i = 0; i < count; i++)
		if (screens[i] && screens[i][2] && *(const u32 *)screens[i][2] == EVENT_SCREEN) return 1;
	return 0;
}

// Called at the end of every picture, before the game waits for the screen.
void onFrame(u8 *game)
{
	volatile u8 *perFrame = game + PER_FRAME;
	if (*perFrame != written) wanted = *perFrame;

	if (inScene(game)) wait = AFTER_SCENE;
	else if (wait) wait--;

	// A scene starts in the picture after its order, so slow down for that one too.
	const int slow = wait || *(const u16 *)(game + SCREEN_ORDERS);
	*perFrame = written = slow ? wanted : 1;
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
