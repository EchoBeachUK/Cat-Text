; =============================================================================
;  CATFAX games
; =============================================================================
G_SOLID EQU 7Fh

gametab:
        DW sn_start,sn_tick     ; 1 Wormfax
        DW bk_start,bk_tick     ; 2 Bat & Brick
        DW rd_start,rd_tick     ; 3 Pixel Raiders
        DW tr_start,tr_tick     ; 4 Toad Road
        DW sl_start,sl_tick     ; 5 Snowline Slalom
        DW hl_start,hl_tick     ; 6 Higher or Lower
        DW cc_start,cc_tick     ; 7 Colour Code
        DW mf_start,mf_tick     ; 8 Minefield
        DW xo_start,xo_tick     ; 9 Noughts & Crosses
        DW bd_start,bd_tick     ; 10 Block Drop
        DW rt_start,rt_tick     ; 11 Reaction Test
        DW ch_start,ch_tick     ; 12 Chopper Cave
        DW ra_start,ra_tick     ; 13 Rally Racer
        DW fs_start,fs_tick     ; 14 Fish Supper
        DW fact_show,fact_tick  ; 15 music facts
        DW qg_start,qz_tick     ; 16 quiz machine
        DW qm_start,qz_tick     ; 17 music quiz

; ---------------------------------------------------------------- helpers
; clear rect D,E B rows H cols attr C
g_clear:
        ld a,32
        jp fillrect

; A = random in [0,B) using mask C
rndr:   call rand
        and c
        cp b
        jr nc,rndr
        ret

; joystick (held): A bits 0 right 1 left 2 down 3 up 4 fire
joy:    push bc
        ld c,0
        ld a,K_P
        call keyheld
        jr z,$+4
        set 0,c
        ld a,K_O
        call keyheld
        jr z,$+4
        set 1,c
        ld a,K_A
        call keyheld
        jr z,$+4
        set 2,c
        ld a,K_Q
        call keyheld
        jr z,$+4
        set 3,c
        ld a,K_SP
        call keyheld
        jr z,$+4
        set 4,c
        ld a,K_M
        call keyheld
        jr z,$+4
        set 4,c
        ld a,c
        pop bc
        ret
; joystick (new presses)
joyn:   push bc
        ld c,0
        ld a,K_P
        call keynew
        jr z,$+4
        set 0,c
        ld a,K_O
        call keynew
        jr z,$+4
        set 1,c
        ld a,K_A
        call keynew
        jr z,$+4
        set 2,c
        ld a,K_Q
        call keynew
        jr z,$+4
        set 3,c
        ld a,K_SP
        call keynew
        jr z,$+4
        set 4,c
        ld a,K_M
        call keynew
        jr z,$+4
        set 5,c
        ld a,c
        pop bc
        ret

; centred message: HL string, D row, C attr
g_msgc: push hl
        ld b,0
.l:     ld a,(hl)
        or a
        jr z,.d
        inc hl
        inc b
        jr .l
.d:     ld a,32
        sub b
        srl a
        ld e,a
        pop hl
        jp print

g_over: ld a,2
        ld (gstate),a
        ld hl,sfx_over
        call sfx
        ld hl,txt_over
        ld d,11
        ld c,0D7h
        call g_msgc
        ld hl,txt_again
        ld d,12
        ld c,57h
        jp g_msgc
txt_over:  DB "  GAME OVER  ",0
txt_again: DB " SPACE TO PLAY AGAIN ",0

; print score word at (HL) -> D,E attr C, 5 digits
g_num5: ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld b,5
        jp printnum

; add A to score word (g_score)
g_addsc:
        ld hl,(g_score)
        add a,l
        ld l,a
        jr nc,.n
        inc h
.n:     ld (g_score),hl
        ret

g_score: DW 0
g_lives: DB 0
g_t1:    DB 0
g_t2:    DB 0
g_speed: DB 0

; generic vertical scroll of an area (screen + buffers)
; vs_row0, vs_rows, vs_col0, vs_w, direction: vs_dir 0 = up, 1 = down
vs_row0: DB 0
vs_rows: DB 0
vs_col0: DB 0
vs_w:    DB 0
vs_dir:  DB 0
vscroll:
        ld a,(vs_rows)
        dec a
        ld b,a                  ; number of row copies
        ld a,(vs_dir)
        or a
        ld a,(vs_row0)
        ld c,1                  ; source = dest + 1
        jr z,.up
        ld a,(vs_rows)
        dec a
        ld c,a
        ld a,(vs_row0)
        add a,c                 ; dest = last row
        ld c,0FFh               ; source = dest - 1
.up:    ld (vs_cur),a
.row:   push bc
        ld a,(vs_cur)
        ld d,a
        add a,c
        ld (vs_src),a
        call vs_copyrow
        pop bc
        ld a,(vs_cur)
        add a,c
        ld (vs_cur),a
        djnz .row
        ret
vs_cur: DB 0
vs_src: DB 0
; copy row (vs_src) -> row D over the area columns
vs_copyrow:
        ld a,(vs_col0)
        ld e,a
        call cellidx            ; HL = dest offset
        push hl
        ld a,(vs_src)
        ld d,a
        call cellidx
        ex de,hl                ; DE = src offset
        pop hl                  ; HL = dest offset
        ; buffers: chars and attrs
        push hl
        push de
        ld a,h
        add a,high CHARS
        ld h,a
        ld a,d
        add a,high CHARS
        ld d,a
        call .cp                ; chars (src DE -> dst HL)
        ld a,h
        add a,3
        ld h,a
        ld a,d
        add a,3
        ld d,a
        call .cp                ; attrs
        ld a,h
        sub (high ATTRS)-58h
        ld h,a
        ld a,d
        sub (high ATTRS)-58h
        ld d,a
        call .cp                ; screen attrs
        pop de
        pop hl
        ; pixels: hi = 40h + h*8
        ld a,h
        add a,a
        add a,a
        add a,a
        add a,40h
        ld h,a
        ld a,d
        add a,a
        add a,a
        add a,a
        add a,40h
        ld d,a
        ld b,8
.px:    push bc
        call .cp
        pop bc
        inc h
        inc d
        djnz .px
        ret
.cp:    push hl
        push de
        ex de,hl                ; HL = src, DE = dst
        ld a,(vs_w)
        ld c,a
        ld b,0
        ldir
        pop de
        pop hl
        ret

; horizontal scroll left of area (vs_row0, vs_rows, vs_col0, vs_w)
hscroll:
        ld a,(vs_row0)
        ld d,a
        ld a,(vs_rows)
        ld b,a
.row:   push bc
        push de
        ld a,(vs_col0)
        ld e,a
        call cellidx
        ld a,h
        add a,high CHARS
        ld h,a
        call .sh
        ld a,h
        add a,3
        ld h,a
        call .sh
        ld a,h
        sub (high ATTRS)-58h
        ld h,a
        call .sh
        ld a,h
        sub 58h
        add a,a
        add a,a
        add a,a
        add a,40h
        ld h,a
        ld b,8
.px:    push bc
        call .sh
        pop bc
        inc h
        djnz .px
        pop de
        pop bc
        inc d
        djnz .row
        ret
.sh:    push hl
        ld d,h
        ld e,l
        inc hl
        ld a,(vs_w)
        dec a
        ld c,a
        ld b,0
        ldir
        pop hl
        ret

        INCLUDE "g_snake.asm"
        INCLUDE "g_brick.asm"
        INCLUDE "g_raiders.asm"
        INCLUDE "g_toad.asm"
        INCLUDE "g_slalom.asm"
        INCLUDE "g_hilo.asm"
        INCLUDE "g_simon.asm"
        INCLUDE "g_mines.asm"
        INCLUDE "g_xo.asm"
        INCLUDE "g_blocks.asm"
        INCLUDE "g_react.asm"
        INCLUDE "g_chopper.asm"
        INCLUDE "g_rally.asm"
        INCLUDE "g_fish.asm"
