# Plugins without a framework

Two games have their own small plugin. Each changes the game once, before it starts, and has no menu or buttons.

- `yokai-watch-1`: 60 FPS, and takes out the test that kept the camera still at 60. Story scenes and movies keep the frame rate that the game chose, because a scene crashed at 60.
- `super-mario-3d-land`: draws a picture between two game steps, so the game looks like 60 at its normal speed. Based on the 3DNewLand patch by AlonBorodAHub (`original.ips`). Do not install `original.ips` itself: it writes past the end of the game's code and has instructions that the 3DS does not know. `gen.py` makes `patch.h` from it, and needs the game's code from your own copy.

Build with `DEVKITARM=... GXTOOL=... sh build.sh` in the folder of the game. The 3gxtool must write format 2. Then copy `plugin.3gx` to `games/`, run `tools/check_plugins.py` and `tools/make_zips.py`, and rebuild the installer.
