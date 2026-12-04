; ---------------------------------------------------------------- 13 RALLY RACER
; area rows 4..19, cols 8..23. scrolls down. player row 19.
ra_l:   DB 0
ra_w:   DB 0
ra_px:  DB 0
ra_mt:  DB 0
ra_n:   DB 0
ra_ecol: DB 42h,43h,45h,47h

ra_start:
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
ra_restart:
        ld a,3
        ld (ra_l),a
        ld a,10
        ld (ra_w),a
        xor a
        ld (ra_n),a
        ld a,4
        ld (g_speed),a
        ld a,30
        ld (g_t1),a
        ld b,16
.f:     push bc
        call ra_scroll
        pop bc
        djnz .f
        ; find the road on row 19
        ld d,19
        ld e,8
.s1:    call getcell
        cp 32
        jr z,.s2
        inc e
        ld a,e
        cp 23
        jr nz,.s1
.s2:    ld b,e
.s3:    inc e
        ld a,e
        cp 24
        jr z,.s4
        call getcell
        cp 32
        jr z,.s3
.s4:    dec e
        ld a,e
        add a,b
        srl a
        ld (ra_px),a
        call ra_draw
        jp ra_hud

ra_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

ra_draw:
        ld d,19
        ld a,(ra_px)
        ld e,a
        ld a,0Fh
        ld c,46h
        jp putcell

ra_scroll:
        ld a,4
        ld (vs_row0),a
        ld a,16
        ld (vs_rows),a
        ld a,8
        ld (vs_col0),a
        ld a,16
        ld (vs_w),a
        ld a,1
        ld (vs_dir),a
        call vscroll
        ; road drift
        call rand
        and 3
        jr z,.l
        dec a
        jr nz,.n
        ld a,(ra_w)
        ld b,a
        ld a,(ra_l)
        add a,b
        cp 16
        jr nc,.n
        ld hl,ra_l
        inc (hl)
        jr .n
.l:     ld a,(ra_l)
        or a
        jr z,.n
        dec a
        ld (ra_l),a
.n:     ld hl,ra_n
        inc (hl)
        ld a,(hl)
        and 63
        jr nz,.row
        ld a,(ra_w)
        cp 6
        jr z,.row
        dec a
        ld (ra_w),a
        ld a,(ra_l)
        ld b,a
        ld a,(ra_w)
        add a,b
        cp 17
        jr c,.row
        ld hl,ra_l
        dec (hl)
.row:   ; draw top row
        ld d,4
        ld e,8
        ld a,(ra_l)
        ld b,a
        ld a,(ra_w)
        add a,b
        ld c,a
        ld l,0
.c:     ld a,l
        cp b
        jr c,.g
        cp c
        jr nc,.g
        ld a,32
        push bc
        ld c,47h
        call putcell
        pop bc
        jr .nx
.g:     ld a,0D9h
        push bc
        ld c,66h
        call putcell
        pop bc
.nx:    inc e
        inc l
        ld a,l
        cp 16
        jr nz,.c
        ; enemy car?
        ld a,(ra_n)
        and 3
        ret nz
        call rand
        and 1
        ret nz
        ld a,(ra_w)
        ld b,a
        ld c,15
        call rndr
        ld b,a
        ld a,(ra_l)
        add a,b
        add a,8
        ld e,a
        ld d,4
        call rand
        and 3
        ld hl,ra_ecol
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld c,(hl)
        ld a,0Fh
        jp putcell

ra_tick:
        ld hl,ra_mt
        inc (hl)
        ld a,(hl)
        and 1
        jr nz,.sc
        call joy
        ld b,a
        ld a,(ra_px)
        ld c,a
        bit 0,b
        jr z,.r
        cp 23
        jr z,.r
        inc a
.r:     bit 1,b
        jr z,.l
        cp 8
        jr z,.l
        dec a
.l:     cp c
        jr z,.sc
        ld (ra_px),a
        ld d,19
        ld e,c
        ld a,32
        ld c,47h
        call putcell
        ld d,19
        ld a,(ra_px)
        ld e,a
        call getcell
        cp 32
        jr nz,ra_crash
        call ra_draw
.sc:    ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        call ra_scroll
        ld a,1
        call g_addsc
        ld a,(g_score)
        and 127
        jr nz,.ns
        ld a,(g_speed)
        cp 2
        jr z,.ns
        dec a
        ld (g_speed),a
.ns:    call ra_hud
        ld d,19
        ld a,(ra_px)
        ld e,a
        call getcell
        cp 32
        jr nz,ra_crash
        jp ra_draw

ra_crash:
        ld hl,sfx_crash
        call sfx
        ld d,19
        ld a,(ra_px)
        ld e,a
        ld a,10h
        ld c,42h
        call putcell
        ld b,40
.w:     halt
        djnz .w
        ld hl,g_lives
        dec (hl)
        push af
        call ra_hud
        pop af
        jp z,g_over
        jp ra_restart
