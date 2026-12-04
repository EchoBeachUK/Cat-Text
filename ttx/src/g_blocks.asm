; ---------------------------------------------------------------- 10 BLOCK DROP
; well rows 3..20, cols 11..20 (10x18)
BD_GRID EQU GRAM
bd_t:   DB 0
bd_r:   DB 0
bd_y:   DB 0
bd_x:   DB 0
bd_ny:  DB 0
bd_nx:  DB 0
bd_nr:  DB 0
bd_lines: DW 0
bd_cols: DB 68h,70h,58h,60h,50h,48h,78h
        INCLUDE "bd_shapes.inc"

bd_start:
        ld hl,BD_GRID
        ld de,BD_GRID+1
        ld bc,179
        ld (hl),0
        ldir
        ld hl,0
        ld (g_score),hl
        ld (bd_lines),hl
        ld a,30
        ld (g_speed),a
        ld (g_t1),a
        call bd_redraw
        call bd_hud
        jp bd_spawn

bd_hud: ld hl,g_score
        ld de,0619h
        ld c,46h
        call g_num5
        ld hl,bd_lines
        ld de,0A19h
        ld c,45h
        jp g_num5

bd_redraw:
        ld hl,BD_GRID
        ld d,3
.r:     ld e,11
.c:     ld a,(hl)
        or a
        jr nz,.f
        ld a,40h
.f:     ld c,a
        ld a,32
        call putcell
        inc hl
        inc e
        ld a,e
        cp 21
        jr nz,.c
        inc d
        ld a,d
        cp 21
        jr nz,.r
        ret

; HL -> cells of (bd_t, A=rot)
bd_shape:
        ld l,a
        ld a,(bd_t)
        add a,a
        add a,a
        add a,l
        add a,a
        add a,a
        add a,a
        ld l,a
        ld h,0
        ld de,bd_shapes
        add hl,de
        ret

; does piece fit at bd_ny, bd_nx, bd_nr? -> Z if fits
bd_fits:
        ld a,(bd_nr)
        call bd_shape
        ld b,4
.l:     ld a,(bd_ny)
        add a,(hl)
        inc hl
        cp 18
        jr nc,.no
        ld c,a
        ld a,(bd_nx)
        add a,(hl)
        inc hl
        cp 10
        jr nc,.no
        ld e,a
        ; grid index c*10+e
        ld a,c
        add a,a
        add a,a
        add a,c
        add a,a
        add a,e
        push hl
        ld hl,BD_GRID
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        pop hl
        or a
        jr nz,.no
        djnz .l
        xor a
        ret
.no:    or 1
        ret

; draw current piece with attr C (40h erases)
bd_draw:
        push bc
        ld a,(bd_r)
        call bd_shape
        pop bc
        ld b,4
.l:     ld a,(bd_y)
        add a,(hl)
        add a,3
        ld d,a
        inc hl
        ld a,(bd_x)
        add a,(hl)
        add a,11
        ld e,a
        inc hl
        ld a,32
        call putcell
        djnz .l
        ret

bd_col: ld a,(bd_t)
        ld hl,bd_cols
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld c,(hl)
        ret

bd_spawn:
.r:     call rand
        and 7
        cp 7
        jr z,.r
        ld (bd_t),a
        xor a
        ld (bd_r),a
        ld (bd_y),a
        ld (bd_ny),a
        ld (bd_nr),a
        ld a,3
        ld (bd_x),a
        ld (bd_nx),a
        call bd_fits
        jp nz,g_over
        call bd_col
        jp bd_draw

; try move to bd_ny/nx/nr: if fits, erase/draw. Z = moved
bd_try: call bd_fits
        ret nz
        ld c,40h
        call bd_draw
        ld a,(bd_ny)
        ld (bd_y),a
        ld a,(bd_nx)
        ld (bd_x),a
        ld a,(bd_nr)
        ld (bd_r),a
        call bd_col
        call bd_draw
        xor a
        ret

bd_reset_n:
        ld a,(bd_y)
        ld (bd_ny),a
        ld a,(bd_x)
        ld (bd_nx),a
        ld a,(bd_r)
        ld (bd_nr),a
        ret

bd_tick:
        call joyn
        ld b,a
        push bc
        call bd_reset_n
        pop bc
        bit 0,b
        jr z,.a
        ld hl,bd_nx
        inc (hl)
        push bc
        call bd_try
        call bd_reset_n
        pop bc
.a:     bit 1,b
        jr z,.b
        ld hl,bd_nx
        dec (hl)
        push bc
        call bd_try
        call bd_reset_n
        pop bc
.b:     bit 3,b
        jr z,.c
        ld a,(bd_nr)
        inc a
        and 3
        ld (bd_nr),a
        call bd_try
        jr z,.rs
        ; wall kick left / right
        ld hl,bd_nx
        dec (hl)
        call bd_try
        jr z,.rs
        ld hl,bd_nx
        inc (hl)
        inc (hl)
        call bd_try
.rs:    call bd_reset_n
.c:     call joy
        bit 2,a
        jr z,.g
        ld a,(g_t1)
        cp 3
        jr c,.g
        ld a,2
        ld (g_t1),a
.g:     ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        ld hl,bd_ny
        inc (hl)
        call bd_try
        ret z
        ; lock
        call bd_reset_n
        call bd_col
        ld a,(bd_r)
        call bd_shape
        ld b,4
.lk:    ld a,(bd_y)
        add a,(hl)
        ld d,a
        inc hl
        ld a,(bd_x)
        add a,(hl)
        ld e,a
        inc hl
        ld a,d
        add a,a
        add a,a
        add a,d
        add a,a
        add a,e
        push hl
        ld hl,BD_GRID
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld (hl),c
        pop hl
        djnz .lk
        ld hl,sfx_move
        call sfx
        call bd_lines_chk
        jp bd_spawn

bd_lines_chk:
        ld a,17
        ld (bd_ly),a
        xor a
        ld (bd_cleared),a
.y:     ld a,(bd_ly)
        ld c,a
        add a,a
        add a,a
        add a,c
        add a,a
        ld hl,BD_GRID
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld b,10
.x:     ld a,(hl)
        or a
        jr z,.notfull
        inc hl
        djnz .x
        ; full: shift everything above down by one row
        dec hl                  ; last cell of row
        ld d,h
        ld e,l
        ld bc,-10
        add hl,bc               ; last cell of row above
        ld a,(bd_ly)
        or a
        jr z,.top
        ld c,a
        add a,a
        add a,a
        add a,c
        add a,a
        ld c,a
        ld b,0                  ; bytes = ly*10
        lddr
.top:   ld hl,BD_GRID
        ld b,10
.z:     ld (hl),0
        inc hl
        djnz .z
        ld hl,bd_cleared
        inc (hl)
        ld hl,(bd_lines)
        inc hl
        ld (bd_lines),hl
        ld a,10
        call g_addsc
        ld a,(bd_lines)
        and 3
        jr nz,.y
        ld a,(g_speed)
        cp 8
        jr c,.y
        sub 3
        ld (g_speed),a
        jr .y
.notfull:
        ld hl,bd_ly
        dec (hl)
        jp p,.y
        ld a,(bd_cleared)
        or a
        ret z
        ld hl,sfx_win
        call sfx
        call bd_hud
        jp bd_redraw
bd_ly:  DB 0
bd_cleared: DB 0
