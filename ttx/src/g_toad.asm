; ---------------------------------------------------------------- 4 TOAD ROAD
; rows: 5 home, 6-9 road, 10 verge, 11-14 road, 15 start verge
; lane record: row, speed, dir, carlen, period, attr, off, timer
tr_lanes:
        DB 6,9,1,2,7,42h,0,1
        DB 7,7,-1,1,5,46h,0,2
        DB 8,12,1,3,9,45h,0,3
        DB 9,6,-1,1,6,43h,0,4
        DB 11,8,-1,2,8,44h,0,5
        DB 12,10,1,1,4,47h,0,6
        DB 13,6,-1,3,10,42h,0,7
        DB 14,9,1,1,6,46h,0,8
tr_x:   DB 0
tr_y:   DB 0
tr_lvl: DB 0

tr_start:
        ld de,1200h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
        xor a
        ld (tr_lvl),a
        ld ix,tr_lanes
        ld b,8
.l:     push bc
        call tr_drawlane
        ld de,8
        add ix,de
        pop bc
        djnz .l
        call tr_home
        jp tr_hud

tr_home:
        ld a,15
        ld (tr_y),a
        ld a,15
        ld (tr_x),a
tr_frog:
        ld a,(tr_y)
        ld d,a
        ld a,(tr_x)
        ld e,a
        call getcell
        ld a,c
        and 38h                 ; keep paper
        or 46h                  ; yellow ink bright
        ld c,a
        ld a,11h
        jp putcell

tr_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

tr_unfrog:
        ld a,(tr_y)
        ld d,a
        ld a,(tr_x)
        ld e,a
        call getcell
        ld a,32
        jp putcell              ; keep attr

; IX = lane: redraw row
tr_drawlane:
        ld d,(ix+0)
        ld e,0
        ld a,(ix+6)
        ld l,a                  ; k
.c:     ld a,l
        cp (ix+3)
        ld a,32
        jr nc,.sp
        ld a,12h
.sp:    ld c,(ix+5)
        call putcell
        inc l
        ld a,l
        cp (ix+4)
        jr nz,.k
        ld l,0
.k:     inc e
        ld a,e
        cp 32
        jr nz,.c
        ret

tr_tick:
        call joyn
        and 0Fh
        jr z,.lanes
        ld b,a
        push bc
        call tr_unfrog
        pop bc
        ld a,(tr_x)
        bit 0,b
        jr z,.a
        cp 31
        jr z,.a
        inc a
.a:     bit 1,b
        jr z,.b
        or a
        jr z,.b
        dec a
.b:     ld (tr_x),a
        ld a,(tr_y)
        bit 2,b
        jr z,.c
        cp 15
        jr z,.c
        inc a
.c:     bit 3,b
        jr z,.d
        dec a
.d:     ld (tr_y),a
        ld hl,sfx_move
        call sfx
        ld a,(tr_y)
        cp 5
        jr nz,.nh
        ; made it home
        ld a,50
        call g_addsc
        ld hl,tr_lvl
        inc (hl)
        ld hl,sfx_win
        call sfx
        call tr_hud
        call tr_home
        jr .lanes
.nh:    ld a,(tr_y)
        ld d,a
        ld a,(tr_x)
        ld e,a
        call getcell
        cp 12h
        jp z,tr_die
        call tr_frog
.lanes: ld ix,tr_lanes
        ld b,8
.l:     push bc
        dec (ix+7)
        jr nz,.nx
        ld a,(tr_lvl)
        ld b,a
        ld a,(ix+1)
        sub b
        jr c,.mn
        cp 2
        jr nc,.sp
.mn:    ld a,2
.sp:    ld (ix+7),a
        ; shift offset
        ld a,(ix+6)
        sub (ix+2)
        bit 7,a
        jr z,.p1
        add a,(ix+4)
.p1:    cp (ix+4)
        jr c,.p2
        sub (ix+4)
.p2:    ld (ix+6),a
        call tr_drawlane
        ld a,(tr_y)
        cp (ix+0)
        jr nz,.nx
        ld d,a
        ld a,(tr_x)
        ld e,a
        call getcell
        cp 12h
        jr nz,.ok
        pop bc
        jp tr_die
.ok:    call tr_frog
.nx:    ld de,8
        add ix,de
        pop bc
        djnz .l
        ret

tr_die: ld hl,sfx_die
        call sfx
        ld a,(tr_y)
        ld d,a
        ld a,(tr_x)
        ld e,a
        ld a,10h
        ld c,42h
        call putcell
        ld b,30
.w:     halt
        djnz .w
        call getcell
        ld a,32
        call putcell
        ld hl,g_lives
        dec (hl)
        push af
        call tr_hud
        pop af
        jp z,g_over
        jp tr_home
