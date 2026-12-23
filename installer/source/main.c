// Copies the auto 60 FPS patches from this app to the SD card.
// Files it replaces are moved to BACKUP_DIR first. Nothing is deleted.
#include <3ds.h>
#include <dirent.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <sys/stat.h>
#include <unistd.h>

#define BACKUP_DIR "sdmc:/3ds/usa60-backup"
#define MAX_GAMES 40
#define PATH_LEN 256

typedef struct {
	char id[17];
	char name[32];
	char version[8]; // game update the code was made for, or empty
	bool plugin;     // plugin.3gx, otherwise code.ips
} Game;

static Game games[MAX_GAMES];
static int gameCount;

static bool exists(const char *path)
{
	struct stat st;
	return stat(path, &st) == 0;
}

static bool makeDir(const char *path)
{
	return mkdir(path, 0777) == 0 || errno == EEXIST;
}

static bool loadGames(void)
{
	FILE *f = fopen("romfs:/games.txt", "r");
	if (!f) return false;

	char line[128];
	while (gameCount < MAX_GAMES && fgets(line, sizeof(line), f)) {
		line[strcspn(line, "\r\n")] = 0;
		char *name = strchr(line, '|');
		if (!name) continue;
		*name++ = 0;
		char *version = strchr(name, '|');
		if (!version) continue;
		*version++ = 0;

		Game *g = &games[gameCount++];
		snprintf(g->id, sizeof(g->id), "%s", line);
		snprintf(g->name, sizeof(g->name), "%s", name);
		snprintf(g->version, sizeof(g->version), "%s", version);

		char path[PATH_LEN];
		snprintf(path, sizeof(path), "romfs:/luma/plugins/%s/plugin.3gx", g->id);
		g->plugin = exists(path);
	}
	fclose(f);
	return gameCount > 0;
}

static void *readFile(const char *path, size_t *size)
{
	FILE *f = fopen(path, "rb");
	if (!f) return NULL;
	fseek(f, 0, SEEK_END);
	long len = ftell(f);
	rewind(f);
	void *data = len > 0 ? malloc(len) : NULL;
	if (data && fread(data, 1, len, f) != (size_t)len) {
		free(data);
		data = NULL;
	}
	fclose(f);
	*size = data ? (size_t)len : 0;
	return data;
}

static bool sameAsFile(const char *path, const void *data, size_t size)
{
	size_t otherSize;
	void *other = readFile(path, &otherSize);
	bool same = other && otherSize == size && memcmp(other, data, size) == 0;
	free(other);
	return same;
}

// Moves a file to the backup folder under a name that is not taken yet.
static bool backUp(const char *path, const char *id, const char *name)
{
	char dest[PATH_LEN];
	for (int i = 1; i < 1000; i++) {
		snprintf(dest, sizeof(dest), BACKUP_DIR "/%s-%d-%s", id, i, name);
		if (!exists(dest)) return rename(path, dest) == 0;
	}
	return false;
}

// Luma loads the first .3gx it finds, so any other one must leave the folder.
static bool clearOtherPlugins(const char *dir, const char *id)
{
	// Moving files while reading a folder can skip entries: find one, move it, start over.
	for (;;) {
		DIR *d = opendir(dir);
		if (!d) return true;
		char name[128] = "";
		struct dirent *e;
		while ((e = readdir(d))) {
			const char *ext = strrchr(e->d_name, '.');
			if (ext && strcasecmp(ext, ".3gx") == 0 && strcasecmp(e->d_name, "plugin.3gx") != 0) {
				snprintf(name, sizeof(name), "%s", e->d_name);
				break;
			}
		}
		closedir(d);
		if (!name[0]) return true;

		char path[PATH_LEN];
		snprintf(path, sizeof(path), "%s/%s", dir, name);
		if (!backUp(path, id, name)) return false;
	}
}

// The Super Mario 3D Land patch that this app used to install made the game run
// at double speed. Only that plugin is moved away, and the one that was used to
// save the game's code.
static bool removeOldMarioPlugin(void)
{
	const char *id = "0004000000054000";
	const char *path = "sdmc:/luma/plugins/0004000000054000/plugin.3gx";
	static const char *const ours[] = { "Auto 60 FPS", "Save game code" };
	size_t size;
	char *data = readFile(path, &size);
	bool found = false;
	for (size_t n = 0; n < sizeof(ours) / sizeof(ours[0]); n++) {
		size_t length = strlen(ours[n]);
		for (size_t i = 0; data && !found && i + length <= size && i < 0x400; i++)
			found = memcmp(data + i, ours[n], length) == 0;
	}
	free(data);
	return !found || backUp(path, id, "plugin.3gx");
}

static bool installGame(const Game *g)
{
	const char *file = g->plugin ? "plugin.3gx" : "code.ips";
	char source[PATH_LEN], dir[PATH_LEN], dest[PATH_LEN], temp[PATH_LEN];
	snprintf(source, sizeof(source), "romfs:/luma/%s/%s/%s", g->plugin ? "plugins" : "titles", g->id, file);
	snprintf(dir, sizeof(dir), "sdmc:/luma/%s/%s", g->plugin ? "plugins" : "titles", g->id);
	snprintf(dest, sizeof(dest), "%s/%s", dir, file);
	snprintf(temp, sizeof(temp), "%s/usa60.tmp", dir);

	size_t size;
	void *data = readFile(source, &size);
	if (!data) return false;

	bool ok = makeDir(dir);
	if (ok && g->plugin) {
		ok = clearOtherPlugins(dir, g->id);
		// An old 60 FPS code.ips must not run together with the plugin.
		char ips[PATH_LEN];
		snprintf(ips, sizeof(ips), "sdmc:/luma/titles/%s/code.ips", g->id);
		if (ok && exists(ips)) ok = backUp(ips, g->id, "code.ips");
	}

	if (ok && !sameAsFile(dest, data, size)) {
		FILE *f = fopen(temp, "wb");
		ok = f && fwrite(data, 1, size, f) == size;
		if (f && fclose(f) != 0) ok = false;
		ok = ok && sameAsFile(temp, data, size);
		if (ok && exists(dest)) ok = backUp(dest, g->id, file);
		ok = ok && rename(temp, dest) == 0;
		if (!ok) remove(temp);
	}
	free(data);
	return ok;
}

// Returns 1 if on, 0 if off, -1 if the plugin loader cannot be reached.
static int enablePluginLoader(void)
{
	Handle plg;
	if (R_FAILED(svcConnectToPort(&plg, "plg:ldr"))) return -1;

	u32 *cmd = getThreadCommandBuffer();
	cmd[0] = IPC_MakeHeader(3, 1, 0); // set plugin loader state
	cmd[1] = 1;
	Result res = svcSendSyncRequest(plg);

	int state = 0;
	if (R_SUCCEEDED(res)) {
		cmd = getThreadCommandBuffer();
		cmd[0] = IPC_MakeHeader(2, 0, 0); // is plugin loader enabled
		res = svcSendSyncRequest(plg);
		if (R_SUCCEEDED(res) && R_SUCCEEDED((Result)cmd[1])) state = cmd[2] & 1;
	}
	svcCloseHandle(plg);
	return state;
}

static bool gamePatchingOff(void)
{
	FILE *f = fopen("sdmc:/luma/config.ini", "r");
	if (!f) return false;
	char line[256];
	int value = 1;
	while (fgets(line, sizeof(line), f))
		if (sscanf(line, " enable_game_patching = %d", &value) == 1) break;
	fclose(f);
	return value == 0;
}

// Sets Luma's own "New 3DS CPU" option, which games get when they start. The old
// file is kept in the backup folder. Returns false if nothing could be changed.
static bool setSpeedBoost(bool on)
{
	static const char *key = "app_launch_new_3ds_cpu";
	static char old[0x8000], new[0x8000 + 32];

	FILE *f = fopen("sdmc:/luma/config.ini", "rb");
	if (!f) return false;
	size_t size = fread(old, 1, sizeof(old) - 1, f);
	bool whole = !ferror(f) && size < sizeof(old) - 1;
	fclose(f);
	old[size] = 0;
	if (!whole || strlen(old) + 1 < size) return false; // a zero at the very end is fine

	// Find the line that starts with the key, so comments are left alone.
	char *line = old;
	while (line && strncmp(line, key, strlen(key)) != 0) {
		line = strchr(line, '\n');
		if (line) line++;
	}
	if (!line) return false;
	char *end = line + strcspn(line, "\r\n");

	int length = snprintf(new, sizeof(new), "%.*s%s = %s%s", (int)(line - old), old, key, on ? "clock+l2" : "off", end);
	if (length < 0 || (size_t)length >= sizeof(new)) return false;
	if (strcmp(old, new) == 0) return true;

	// Write the new file next to the old one first, so a failure cannot lose it.
	f = fopen("sdmc:/luma/config.ini.new", "wb");
	if (!f) return false;
	bool ok = fwrite(new, 1, length, f) == (size_t)length;
	ok = fclose(f) == 0 && ok;
	if (!ok) {
		remove("sdmc:/luma/config.ini.new");
		return false;
	}
	remove(BACKUP_DIR "/config.ini");
	if (rename("sdmc:/luma/config.ini", BACKUP_DIR "/config.ini") != 0) return false;
	return rename("sdmc:/luma/config.ini.new", "sdmc:/luma/config.ini") == 0;
}

static void changeSpeedBoost(bool on)
{
	if (setSpeedBoost(on))
		printf("New 3DS speed boost: %s after a restart.\n", on ? "on" : "off");
	else
		printf("\x1b[31mCould not change the New 3DS speed\nboost. Hold Select while turning on the\n3DS and set New 3DS CPU to %s.\x1b[0m\n", on ? "Clock+L2" : "Off");
}

static bool hasTitle(const u64 *list, u32 count, u64 id)
{
	for (u32 i = 0; i < count; i++)
		if (list[i] == id) return true;
	return false;
}

// Lists installed games whose code needs an update that is not installed.
static void reportMissingUpdates(void)
{
	u32 count = 0;
	if (R_FAILED(amInit())) return;
	if (R_SUCCEEDED(AM_GetTitleCount(MEDIATYPE_SD, &count)) && count) {
		u64 *list = malloc(count * sizeof(u64));
		if (list && R_SUCCEEDED(AM_GetTitleList(&count, MEDIATYPE_SD, count, list))) {
			for (int i = 0; i < gameCount; i++) {
				u64 id = strtoull(games[i].id, NULL, 16);
				if (games[i].version[0] && hasTitle(list, count, id) && !hasTitle(list, count, id | 0x0000000E00000000ULL))
					printf("\x1b[33m%s: no update found,\n  the patch needs %s\x1b[0m\n", games[i].name, games[i].version);
			}
		}
		free(list);
	}
	amExit();
}

static void install(void)
{
	if (!makeDir("sdmc:/luma") || !makeDir("sdmc:/luma/plugins") || !makeDir("sdmc:/luma/titles") ||
	    !makeDir("sdmc:/3ds") || !makeDir(BACKUP_DIR)) {
		printf("\x1b[31mCannot write to the SD card.\x1b[0m\n");
		return;
	}

	int done = 0;
	for (int i = 0; i < gameCount; i++) {
		bool ok = installGame(&games[i]);
		done += ok;
		if (!ok) printf("\x1b[31mFailed: %s\x1b[0m\n", games[i].name);
		gfxFlushBuffers();
	}
	if (!removeOldMarioPlugin()) printf("\x1b[31mFailed: remove Super Mario 3D Land\x1b[0m\n");
	printf("%d of %d patches are in place.\n\n", done, gameCount);

	int loader = enablePluginLoader();
	if (loader == 1) printf("Plugin Loader: on\n");
	else if (loader == 0) printf("\x1b[31mPlugin Loader is off. Turn it on in\nRosalina (L + Down + Select).\x1b[0m\n");
	else printf("\x1b[31mCould not reach the Plugin Loader.\nTurn it on in Rosalina (L+Down+Select).\nIf it is not there, update Luma3DS.\x1b[0m\n");

	if (gamePatchingOff())
		printf("\x1b[31mGame patching is off. Hold Select while\nturning on the 3DS and enable it.\x1b[0m\n");

	bool isNew = false;
	APT_CheckNew3DS(&isNew);
	if (isNew) {
		// Luma saves its settings shortly after the Plugin Loader is turned on.
		// That would undo the change, so wait for it.
		svcSleepThread(1000000000LL);
		changeSpeedBoost(true);
	}

	printf("\n");
	reportMissingUpdates();
}

// Luma only reads its settings when the 3DS starts. Until then, opening its menu
// can write the old ones back.
static void restart(void)
{
	Result res = ptmSysmInit();
	if (R_SUCCEEDED(res)) {
		res = PTMSYSM_RebootAsync(0);
		ptmSysmExit();
	}
	if (R_SUCCEEDED(res)) printf("\nRestarting...\n");
	else printf("\n\x1b[31mCould not restart. Hold POWER to turn the\n3DS off, then turn it on again.\x1b[0m\n");
}

int main(void)
{
	gfxInitDefault();
	PrintConsole top;
	consoleInit(GFX_TOP, &top);

	bool isNew = false;
	APT_CheckNew3DS(&isNew);

	printf("USA auto 60 FPS installer\n\n");
	bool ready = R_SUCCEEDED(romfsInit()) && loadGames();
	if (ready) {
		printf("%d game patches in this app.\n\n", gameCount);
		printf("Back up your saves first. The patches\nhave not been tested on every game.\n\n");
		printf("Old patches for these games are moved to\n/3ds/usa60-backup, not deleted.\n\n");
		printf("In a game, L + R + D-pad Down switches\nbetween 60 FPS and normal. Games that\nrun too fast at 60 start at normal.\n\n");
		if (isNew) printf("Installing also turns on the New 3DS\nspeed boost for all games.\nY: turn the boost off\n\n");
		printf("A: install     START: exit\n\n");
	} else {
		printf("This app file is damaged.\nSTART: exit\n");
	}

	bool changed = false; // START then restarts the 3DS instead of closing the app
	while (aptMainLoop()) {
		hidScanInput();
		u32 keys = hidKeysDown();
		if (keys & KEY_START) {
			if (!changed) break;
			restart();
			changed = false; // if it could not restart, START closes the app
		}
		if (ready && (keys & KEY_A)) {
			ready = false;
			install();
			changed = true;
			printf("\nSTART: restart the 3DS\n");
		}
		if (isNew && (keys & KEY_Y)) {
			changeSpeedBoost(false);
			changed = true;
			printf("START: restart the 3DS\n");
		}
		gfxFlushBuffers();
		gfxSwapBuffers();
		gspWaitForVBlank();
	}

	romfsExit();
	gfxExit();
	return 0;
}
