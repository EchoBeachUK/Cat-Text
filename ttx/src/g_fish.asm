; ---------------------------------------------------------------- 14 FISH SUPPER
; area rows 4..20, cols 1..30. cat at row 20. up to 4 falling objects.
fs_x:   DB 0
fs_mt:  DB 0
fs_spawn: DB 0
fs_obj: DS 12                   ; per object: row (0 = free), col, type (0 fish, 1 mine)

fs_start:
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
        ld de,0401h
        ld b,17
        ld h,30
        ld c,47h
        call g_clear
        ld hl,fs_obj
        ld b,12
.c:     ld (hl),0
        inc hl
        djnz .c
        ld a,15
        ld (fs_x),a
        ld a,8
        ld (g_speed),a
        ld (g_t1),a
        ld a,20
        ld (fs_spawn),a
        call fs_draw
        jp fs_hud

fs_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

fs_draw:
        ld d,20
        ld a,(fs_x)
        ld e,a
        ld a,1Dh
        ld c,46h
        jp putcell

fs_tick:
        ld hl,fs_mt
        inc (hl)
        ld a,(hl)
        and 1
        jr nz,.nm
        call joy
        ld b,a
        ld a,(fs_x)
        ld c,a
        bit 0,b
        jr z,.r
        cp 30
        jr z,.r
        inc a
.r:     bit 1,b
        jr z,.l
        cp 1
        jr z,.l
        dec a
.l:     cp c
        jr z,.nm
        ld (fs_x),a
        ld d,20
        ld e,c
        ld a,32
        ld c,47h
        call putcell
        call fs_draw
.nm:    ; spawn
        ld hl,fs_spawn
        dec (hl)
        jr nz,.fall
        ld a,(g_speed)
        add a,a
        add a,a
        ld (hl),a
        ld ix,fs_obj
        ld b,4
.f:     ld a,(ix+0)
        or a
        jr z,.new
        inc ix
        inc ix
        inc ix
        djnz .f
        jr .fall
.new:   ld (ix+0),4
        push ix
        ld b,30
        ld c,31
        call rndr
        pop ix
        inc a
        ld (ix+1),a
        call rand
        and 3
        cp 3
        ld a,0
        jr nz,.ty
        inc a
.ty:    ld (ix+2),a
.fall:  ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        ld ix,fs_obj
        ld b,4
.o:     push bc
        ld a,(ix+0)
        or a
        jr z,.on
        ; erase
        ld d,a
        ld e,(ix+1)
        ld a,32
        ld c,47h
        call putcell
        inc d
        ld (ix+0),d
        ld a,d
        cp 20
        jr nz,.dr
        ; at cat row: caught?
        ld a,(fs_x)
        cp e
        jr nz,.dr
        ld (ix+0),0
        ld a,(ix+2)
        or a
        jr nz,.bomb
        ld a,1
        call g_addsc
        ld hl,sfx_eat
        call sfx
        ld a,(g_score)
        and 7
        jr nz,.cs
        ld a,(g_speed)
        cp 3
        jr z,.cs
        dec a
        ld (g_speed),a
.cs:    call fs_hud
        call fs_draw
        jr .on
.bomb:  ld hl,sfx_boom
        call sfx
        call fs_lose
        jr .on
.dr:    cp 21
        jr nz,.dd
        ld (ix+0),0
        ld a,(ix+2)
        or a
        jr nz,.on
        ld hl,sfx_die
        call sfx
        call fs_lose
        jr .on
.dd:    ld a,(ix+2)
        or a
        ld a,1Eh
        ld c,45h
        jr z,.pf
        ld a,1Bh
        ld c,42h
.pf:    call putcell
.on:    inc ix
        inc ix
        inc ix
        pop bc
        ld a,(gstate)
        cp 1
        ret nz
        dec b
        jp nz,.o
        call fs_draw
        ret

fs_lose:
        ld hl,g_lives
        dec (hl)
        push af
        call fs_hud
        pop af
        ret nz
        jp g_over
