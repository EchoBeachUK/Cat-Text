; ---------------------------------------------------------------- 1 WORMFAX
; field interior rows 4..20, cols 1..30. score at row 2 col 26.
SN_BUF  EQU GRAM                ; 256 entries x (row,col)
sn_head: DB 0
sn_tail: DB 0
sn_dir:  DB 0
sn_next: DB 0
sn_grow: DB 0
sn_r:    DB 0
sn_c:    DB 0
sn_ate:  DB 0

sn_start:
        ld de,0401h
        ld b,17
        ld h,30
        ld c,47h
        call g_clear
        ld hl,0
        ld (g_score),hl
        xor a
        ld (sn_dir),a
        ld (sn_next),a
        ld (sn_tail),a
        ld (sn_grow),a
        ld a,3
        ld (sn_head),a
        ld a,7
        ld (g_speed),a
        ld (g_t1),a
        ; body at row 12 cols 8..11
        ld hl,SN_BUF
        ld de,0C08h
        ld b,4
.b:     ld (hl),d
        inc hl
        ld (hl),e
        inc hl
        ld a,G_SOLID
        ld c,44h
        call putcell
        inc e
        djnz .b
        dec e
        ld a,d
        ld (sn_r),a
        ld a,e
        ld (sn_c),a
        ld a,G_SOLID
        ld c,46h
        call putcell
        call sn_food
        jp sn_showsc

sn_showsc:
        ld hl,g_score
        ld de,021Ah
        ld c,46h
        jp g_num5

sn_food:
.t:     ld b,17
        ld c,31
        call rndr
        add a,4
        ld d,a
        ld b,30
        ld c,31
        call rndr
        inc a
        ld e,a
        call getcell
        cp 32
        jr nz,.t
        ld a,STARCH
        ld c,42h
        jp putcell
STARCH  EQU 17h

sn_tick:
        call joy
        ld b,a
        ld a,(sn_dir)
        xor 1                   ; opposite
        ld c,a
        bit 0,b
        jr z,.n0
        ld a,0
        cp c
        jr z,.n0
        ld (sn_next),a
.n0:    bit 1,b
        jr z,.n1
        ld a,1
        cp c
        jr z,.n1
        ld (sn_next),a
.n1:    bit 2,b
        jr z,.n2
        ld a,2
        cp c
        jr z,.n2
        ld (sn_next),a
.n2:    bit 3,b
        jr z,.n3
        ld a,3
        cp c
        jr z,.n3
        ld (sn_next),a
.n3:    ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        ld a,(sn_next)
        ld (sn_dir),a
        ld a,(sn_r)
        ld d,a
        ld a,(sn_c)
        ld e,a
        ld a,(sn_dir)
        or a
        jr nz,.d1
        inc e
        jr .mv
.d1:    dec a
        jr nz,.d2
        dec e
        jr .mv
.d2:    dec a
        jr nz,.d3
        inc d
        jr .mv
.d3:    dec d
.mv:    xor a
        ld (sn_ate),a
        call getcell
        cp STARCH
        jr nz,.nf
        ld a,1
        ld (sn_ate),a
        ld a,(sn_grow)
        add a,3
        ld (sn_grow),a
        push de
        ld a,10
        call g_addsc
        call sn_showsc
        ld hl,sfx_eat
        call sfx
        ld a,(g_speed)
        cp 3
        jr z,.sp
        ld a,(g_score)
        and 30
        jr nz,.sp
        ld hl,g_speed
        dec (hl)
.sp:    pop de
        jr .ok
.nf:    cp 32
        jr z,.ok
        jp g_over
.ok:    ; old head becomes body
        push de
        ld a,(sn_r)
        ld d,a
        ld a,(sn_c)
        ld e,a
        ld a,G_SOLID
        ld c,44h
        call putcell
        pop de
        ld a,d
        ld (sn_r),a
        ld a,e
        ld (sn_c),a
        ld a,G_SOLID
        ld c,46h
        call putcell
        ; push head
        ld a,(sn_head)
        inc a
        ld (sn_head),a
        call sn_addr
        ld (hl),d
        inc hl
        ld (hl),e
        ld a,(sn_grow)
        or a
        jr z,.tl
        dec a
        ld (sn_grow),a
        jr .fd
.tl:    ld a,(sn_tail)
        call sn_addr
        ld d,(hl)
        inc hl
        ld e,(hl)
        ld a,32
        ld c,47h
        call putcell
        ld hl,sn_tail
        inc (hl)
.fd:    ld a,(sn_ate)
        or a
        ret z
        jp sn_food

sn_addr:                        ; A = index -> HL
        ld l,a
        ld h,0
        add hl,hl
        ld bc,SN_BUF
        add hl,bc
        ret
