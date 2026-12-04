; ---------------------------------------------------------------- 12 CHOPPER CAVE
; area rows 5..20, cols 8..29. chopper at col 8.
ch_y:   DB 0
ch_top: DB 0
ch_gap: DB 0
ch_vt:  DB 0
ch_n:   DB 0

ch_start:
        ld de,0B00h
        ld b,2
        ld h,8
        ld c,44h
        ld a,G_SOLID
        call fillrect
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
ch_restart:
        ld de,0508h
        ld b,16
        ld h,22
        ld c,47h
        call g_clear
        ld a,3
        ld (ch_top),a
        ld a,10
        ld (ch_gap),a
        ld a,4
        ld (g_speed),a
        ld a,20
        ld (g_t1),a
        ld a,12
        ld (ch_y),a
        ; pre-fill cave columns
        ld b,22
.f:     push bc
        call ch_scrollcol
        pop bc
        djnz .f
        call ch_draw
        jp ch_hud

ch_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

ch_draw:
        ld a,(ch_y)
        ld d,a
        ld e,8
        ld a,1Ch
        ld c,46h
        jp putcell

; scroll area left and generate new column at col 29
ch_scrollcol:
        ld a,5
        ld (vs_row0),a
        ld a,16
        ld (vs_rows),a
        ld a,8
        ld (vs_col0),a
        ld a,22
        ld (vs_w),a
        call hscroll
        ; random walk of the cave
        call rand
        and 3
        jr z,.up
        dec a
        jr nz,.gp
        ld a,(ch_top)
        cp 1
        jr z,.gp
        dec a
        ld (ch_top),a
        jr .gp
.up:    ld a,(ch_top)
        ld b,a
        ld a,(ch_gap)
        add a,b
        cp 15
        jr nc,.gp
        ld hl,ch_top
        inc (hl)
.gp:    ld hl,ch_n
        inc (hl)
        ld a,(hl)
        and 31
        jr nz,.draw
        ld a,(ch_gap)
        cp 6
        jr z,.draw
        dec a
        ld (ch_gap),a
.draw:  ld a,(ch_top)
        ld b,a
        ld a,(ch_gap)
        add a,b
        ld c,a                  ; bottom start
        ; pillar?
        ld a,(ch_n)
        and 15
        ld (ch_pil),a
        ld d,5
        ld e,29
        ld l,0                  ; row index
.r:     ld a,l
        cp b
        jr c,.rock
        cp c
        jr nc,.rock
        ld a,(ch_pil)
        or a
        jr nz,.sp
        ld a,b
        add a,3
        cp l
        jr nz,.sp
.rock:  ld a,G_SOLID
        push bc
        ld c,44h
        call putcell
        pop bc
        jr .nx
.sp:    ld a,32
        push bc
        ld c,47h
        call putcell
        pop bc
.nx:    inc d
        inc l
        ld a,l
        cp 16
        jr nz,.r
        ret
ch_pil: DB 0

ch_tick:
        ld hl,ch_vt
        inc (hl)
        ld a,(hl)
        cp 5
        jr c,.sc
        ld (hl),0
        call joy
        ld b,a
        ld a,(ch_y)
        ld d,a
        ld e,8
        ld a,32
        ld c,47h
        call putcell
        bit 4,b
        jr z,.dn
        dec d
        jr .mv
.dn:    inc d
.mv:    ld a,d
        ld (ch_y),a
        call getcell
        cp 32
        jr nz,ch_crash
        call ch_draw
.sc:    ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        call ch_scrollcol
        ld a,1
        call g_addsc
        call ch_hud
        ld a,(ch_y)
        ld d,a
        ld e,8
        call getcell
        cp 32
        jr nz,ch_crash
        ld a,(ch_n)
        and 7
        jr nz,.nf
        ld hl,sfx_flap
        call sfx
.nf:    jp ch_draw

ch_crash:
        ld a,(ch_y)
        ld d,a
        ld e,8
        ld a,10h
        ld c,42h
        call putcell
        ld hl,sfx_crash
        call sfx
        ld b,40
.w:     halt
        djnz .w
        ld hl,g_lives
        dec (hl)
        push af
        call ch_hud
        pop af
        jp z,g_over
        jp ch_restart
