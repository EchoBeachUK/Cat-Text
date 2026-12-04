; ---------------------------------------------------------------- 2 BAT & BRICK
; walls: row 3 top, cols 0/31. interior rows 4..21 cols 1..30. bricks rows 5..9. bat row 20.
BK_BAT  EQU 83h
bk_bx:  DB 0                    ; bat left col
bk_y:   DB 0
bk_x:   DB 0
bk_dy:  DB 0
bk_dx:  DB 0
bk_left: DB 0
bk_bt:  DB 0
bk_lvl: DB 0
bk_cols: DB 42h,43h,46h,44h,45h

bk_start:
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
        xor a
        ld (bk_lvl),a
        ld a,5
        ld (g_speed),a
bk_level:
        ld de,0401h
        ld b,18
        ld h,30
        ld c,47h
        call g_clear
        ; bricks
        ld hl,bk_cols
        ld d,5
.r:     ld e,1
        ld c,(hl)
.c:     ld a,16h
        call putcell
        inc e
        ld a,e
        cp 31
        jr nz,.c
        inc hl
        inc d
        ld a,d
        cp 10
        jr nz,.r
        ld a,150
        ld (bk_left),a
bk_serve:
        ld a,13
        ld (bk_bx),a
        call bk_drawbat
        ld a,19
        ld (bk_y),a
        ld a,15
        ld (bk_x),a
        ld a,0FFh
        ld (bk_dy),a
        ld a,1
        ld (bk_dx),a
        ld a,50
        ld (g_t1),a             ; pause before serve
        call bk_ball
        jp bk_hud

bk_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

bk_ball:
        ld a,(bk_y)
        ld d,a
        ld a,(bk_x)
        ld e,a
        ld a,0Bh
        ld c,47h
        jp putcell
bk_unball:
        ld a,(bk_y)
        ld d,a
        ld a,(bk_x)
        ld e,a
        ld a,32
        ld c,47h
        jp putcell

bk_drawbat:                     ; clear row 20 cols 1..30 then draw bat
        ld de,1401h
        ld b,1
        ld h,30
        ld c,47h
        call g_clear
        ld a,(bk_bx)
        ld e,a
        ld d,20
        ld b,5
.b:     ld a,BK_BAT
        ld c,45h
        call putcell
        inc e
        djnz .b
        ret

bk_tick:
        ; bat
        ld hl,bk_bt
        inc (hl)
        ld a,(hl)
        and 1
        jr nz,.nb
        call joy
        ld b,a
        ld a,(bk_bx)
        bit 0,b
        jr z,.nr
        cp 26
        jr z,.nr
        inc a
.nr:    bit 1,b
        jr z,.nl
        cp 1
        jr z,.nl
        dec a
.nl:    ld hl,bk_bx
        cp (hl)
        jr z,.nb
        ld (hl),a
        call bk_drawbat
.nb:    ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        call bk_unball
        ; horizontal
        ld a,(bk_y)
        ld d,a
        ld a,(bk_dx)
        ld b,a
        ld a,(bk_x)
        add a,b
        ld e,a
        call getcell
        cp 32
        jr z,.hx
        call bk_hitcell
        ld a,(bk_dx)
        neg
        ld (bk_dx),a
        ld a,(bk_x)
        ld e,a
.hx:    ; vertical
        ld a,(bk_dy)
        ld b,a
        ld a,(bk_y)
        add a,b
        ld d,a
        call getcell
        cp 32
        jr z,.vy
        cp BK_BAT
        jr nz,.vb
        ; bat: direction by position
        ld a,(bk_bx)
        add a,2
        cp e
        jr z,.mid
        jr c,.rt
        ld a,0FFh
        ld (bk_dx),a
        jr .mid
.rt:    ld a,1
        ld (bk_dx),a
.mid:   ld a,0FFh
        ld (bk_dy),a
        push de
        ld hl,sfx_hit
        call sfx
        pop de
        ld a,(bk_y)
        ld d,a
        jr .vy
.vb:    call bk_hitcell
        ld a,(bk_dy)
        neg
        ld (bk_dy),a
        ld a,(bk_y)
        ld d,a
.vy:    ld a,d
        ld (bk_y),a
        ld a,e
        ld (bk_x),a
        ld a,d
        cp 21
        jr z,.lost
        call bk_ball
        ld a,(bk_left)
        or a
        ret nz
        ld hl,sfx_win
        call sfx
        ld a,(g_speed)
        cp 3
        jr z,.l
        dec a
        ld (g_speed),a
.l:     jp bk_level
.lost:  ld hl,sfx_die
        call sfx
        ld hl,g_lives
        dec (hl)
        jr z,.go
        call bk_serve
        ret
.go:    call bk_hud
        jp g_over

; A = char at D,E: if brick, remove and score
bk_hitcell:
        cp 16h
        ret nz
        push de
        ld a,32
        ld c,47h
        call putcell
        ld hl,bk_left
        dec (hl)
        ld a,5
        call g_addsc
        call bk_hud
        ld hl,sfx_move
        call sfx
        pop de
        ret
