; ---------------------------------------------------------------- 5 SNOWLINE SLALOM
; area rows 7..21, cols 8..23 (white snow). skier at row 7.
SL_SNOW EQU 78h                 ; bright white paper, black ink
sl_x:   DB 0
sl_t:   DB 0
sl_row: DB 0                    ; rows generated (for gates)
sl_gap: DB 0

sl_start:
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
        ld de,0708h
        ld b,15
        ld h,16
        ld c,SL_SNOW
        call g_clear
        ld a,15
        ld (sl_x),a
        ld a,8
        ld (g_speed),a
        ld (g_t1),a
        xor a
        ld (sl_row),a
        call sl_skier
        jp sl_hud

sl_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

sl_skier:
        ld d,7
        ld a,(sl_x)
        ld e,a
        ld a,13h
        ld c,79h                ; blue ink on white
        jp putcell

sl_tick:
        ld hl,sl_t
        inc (hl)
        ld a,(hl)
        and 1
        jr nz,.ns
        call joy
        ld b,a
        ld a,(sl_x)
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
        jr z,.ns
        ld (sl_x),a
        ld d,7
        ld e,c
        ld a,32
        ld c,SL_SNOW
        call putcell
        ld d,7
        ld a,(sl_x)
        ld e,a
        call getcell
        cp 32
        jp nz,sl_crash
        call sl_skier
.ns:    ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(g_speed)
        ld (hl),a
        ; scroll up
        ld a,7
        ld (vs_row0),a
        ld a,15
        ld (vs_rows),a
        ld a,8
        ld (vs_col0),a
        ld a,16
        ld (vs_w),a
        xor a
        ld (vs_dir),a
        call vscroll
        ; new bottom row
        ld de,1508h
        ld b,1
        ld h,16
        ld c,SL_SNOW
        call g_clear
        ld hl,sl_row
        inc (hl)
        ld a,(hl)
        and 7
        jr nz,.trees
        ; gate: two flags with gap of 4
        ld b,9
        ld c,15
        call rndr
        add a,9
        ld e,a
        ld d,21
        ld a,15h
        ld c,7Ah                ; red flag
        call putcell
        ld a,e
        add a,5
        ld e,a
        ld a,15h
        ld c,7Ah
        call putcell
        jr .sc
.trees: call rand
        and 3
        jr nz,.sc
        ld b,16
        ld c,15
        call rndr
        add a,8
        ld e,a
        ld d,21
        ld a,14h
        ld c,7Ch                ; green tree
        call putcell
.sc:    ld a,1
        call g_addsc
        ld a,(g_score)
        and 63
        jr nz,.nsp
        ld a,(g_speed)
        cp 3
        jr z,.nsp
        dec a
        ld (g_speed),a
.nsp:   call sl_hud
        ; collision at skier
        ld d,7
        ld a,(sl_x)
        ld e,a
        call getcell
        cp 32
        jr nz,sl_crash
        jp sl_skier

sl_crash:
        ld hl,sfx_crash
        call sfx
        ld d,7
        ld a,(sl_x)
        ld e,a
        ld a,10h
        ld c,7Ah
        call putcell
        ld b,40
.w:     halt
        djnz .w
        ; clear skier row
        ld de,0708h
        ld b,1
        ld h,16
        ld c,SL_SNOW
        call g_clear
        ld hl,g_lives
        dec (hl)
        push af
        call sl_hud
        pop af
        jp z,g_over
        jp sl_skier
