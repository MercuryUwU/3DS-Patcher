@ Luma runs this once in the game's own thread, before the game starts.
@ After that only nextPictureHook runs, inside the game. No library, no threads.
	.section .crt0, "ax"
	.arm
	.global _start, nextPictureHook, systemTick
_start:
	push {r4, lr}
	ldr r0, =0xFFFF8001 @ this process
	mov r1, #1          @ make all of its memory writable (PROCESSOP_SET_MMU_TO_RWX)
	mov r2, #0
	mov r3, #0
	svc 0xB3            @ svcControlProcess
	bl applyPatch
	svc 0x92            @ svcFlushEntireDataCache
	svc 0x94            @ svcInvalidateEntireInstructionCache
	pop {r4, pc}

@ In: r12 = the patch's data. Out: r1 = the next picture number.
@ The patch has saved r0 to r3, r12 and lr.
nextPictureHook:
	push {r12, lr}
	ldr r0, [r12, #8]
	bl nextPicture
	mov r1, r0
	pop {r12, pc}

systemTick:
	svc 0x28            @ svcGetSystemTick, result in r0 and r1
	bx lr

	.pool
