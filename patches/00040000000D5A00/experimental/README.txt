Mario & Luigi: Dream Team USA 00040000000D5A00 - 60 FPS EXPERIMENTAL
Status: NO verified limiter address. Requested many times on GBAtemp, never found; game runs 20-30fps, hard.
Paper Jam (same AlphaDream engine) template: heap limiter structs value 01010101, cheat sets byte+1=00 at several offsets (see ../0004000000132700/cheats.txt). Dream Team likely similar struct, different addresses - cannot copy Paper Jam addresses.
To MAKE it: need Mercury's own code.bin (v1.0/v1.1?) or CTRPF memory dump/search for 01010101 limiter pattern near frame code, then hardware test. Risk: double-speed battles, crash, save corruption - back up, spare save, Clock+L2, test overworld vs battle separately (Paper Jam keeps battles 30).
Template placeholders only.
