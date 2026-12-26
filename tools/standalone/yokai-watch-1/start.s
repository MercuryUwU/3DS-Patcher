@ Luma runs this once in the game's own thread, before the game starts.
@ After that only the hook runs, inside the game. No library, no threads.
	.section .crt0, "ax"
	.arm
	.global _start, frameHook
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

@ Start of the game's function that waits for the screen after every frame.
frameHook:
	push {r0-r3, r12, lr}
	bl onFrame
	pop {r0-r3, r12, lr}
	push {r3-r7, lr}    @ the two instructions that the hook replaced
	mov r5, r0
	ldr pc, =0x104E40
	.pool
