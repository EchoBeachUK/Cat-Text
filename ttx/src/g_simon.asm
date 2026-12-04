; ---------------------------------------------------------------- 7 COLOUR CODE
CC_SEQ  EQU GRAM
cc_len:  DB 0
cc_pos:  DB 0
cc_mode: DB 0
cc_t:    DB 0
cc_lit:  DB 0FFh
cc_lt:   DB 0
; block table: row, col, colour, key
cc_blk: DB 5,3,2,K_R
        DB 5,18,4,K_G
        DB 12,3,6,K_Y
        DB 12,18,5,K_C
cc_tones: DW sfx_tone0,sfx_tone1,sfx_tone2,sfx_tone3

cc_start:
        ld hl,0
        ld (g_score),hl
        xor a
        ld (cc_len),a
        call cc_hud
        ld b,4
.u:     ld a,b
        dec a
        push bc
        call cc_dim
        pop bc
        djnz .u
        ld de,1300h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
cc_next:                        ; add a colour, go to SHOW after a pause
        ld a,(cc_len)
        ld e,a
        ld d,0
        ld hl,CC_SEQ
        add hl,de
        call rand
        and 3
        ld (hl),a
        inc e
        ld a,e
        ld (cc_len),a
        xor a
        ld (cc_pos),a
        ld a,2
        ld (cc_mode),a
        ld a,40
        ld (cc_t),a
        ld hl,cc_watch
        ld d,19
        ld c,46h
        jp g_msgc
cc_watch: DB "   WATCH...   ",0
cc_your:  DB "  YOUR TURN!  ",0

cc_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        jp g_num5

; A = block: light it
cc_light:
        push af
        call cc_rec
        ld a,(hl)               ; colour
        add a,a
        add a,a
        add a,a
        or 40h
        ld c,a
        ld a,32
        jr cc_fill
cc_dim: push af
        call cc_rec
        ld a,(hl)
        or 40h
        ld c,a
        ld a,0FFh
cc_fill:
        dec hl
        ld e,(hl)
        dec hl
        ld d,(hl)
        ld b,6
        ld h,11
        call fillrect
        pop af
        ret
cc_rec: ld l,a                  ; HL -> colour byte of record A
        add a,a
        add a,a
        add a,low cc_blk
        ld l,a
        ld h,high cc_blk
        jr nc,$+3
        inc h
        inc hl
        inc hl
        ret

cc_tone:                        ; A = block
        add a,a
        ld hl,cc_tones
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        jp sfx

cc_tick:
        ; lit block timeout
        ld a,(cc_lt)
        or a
        jr z,.m
        dec a
        ld (cc_lt),a
        jr nz,.m
        ld a,(cc_lit)
        call cc_dim
.m:     ld a,(cc_mode)
        or a
        jr z,.show
        dec a
        jr z,.input
        ; pause
        ld hl,cc_t
        dec (hl)
        ret nz
        xor a
        ld (cc_mode),a
        ld (cc_pos),a
        ld a,1
        ld (cc_t),a
        ret
.show:  ld hl,cc_t
        dec (hl)
        ret nz
        ld a,(cc_pos)
        ld hl,cc_len
        cp (hl)
        jr nz,.sh
        ; done showing
        ld a,1
        ld (cc_mode),a
        xor a
        ld (cc_pos),a
        ld hl,cc_your
        ld d,19
        ld c,44h
        jp g_msgc
.sh:    ld e,a
        ld d,0
        ld hl,CC_SEQ
        add hl,de
        ld a,(hl)
        ld (cc_lit),a
        call cc_light
        call cc_tone
        ld a,14
        ld (cc_lt),a
        ld a,22
        ld (cc_t),a
        ld hl,cc_pos
        inc (hl)
        ret
.input: ld b,0
.k:     ld a,b
        add a,a
        add a,a
        add a,3
        ld hl,cc_blk
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        call keynew
        jr nz,.press
        inc b
        ld a,b
        cp 4
        jr nz,.k
        ret
.press: ld a,(cc_lt)
        or a
        jr z,.p1
        ld a,(cc_lit)
        call cc_dim
.p1:    ld a,b
        ld (cc_lit),a
        call cc_light
        ld a,b
        call cc_tone
        ld a,10
        ld (cc_lt),a
        ld a,(cc_pos)
        ld e,a
        ld d,0
        ld hl,CC_SEQ
        add hl,de
        ld a,(hl)
        cp b
        jr z,.right
        ld hl,sfx_buzz
        call sfx
        jp g_over
.right: ld hl,cc_pos
        inc (hl)
        ld a,(cc_len)
        cp (hl)
        ret nz
        ld a,1
        call g_addsc
        call cc_hud
        jp cc_next
