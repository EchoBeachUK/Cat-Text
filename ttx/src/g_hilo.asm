; ---------------------------------------------------------------- 6 HIGHER OR LOWER
; 5 cards at rows 5..10, card i at col 1+6i (5 wide)
hl_vals: DS 5
hl_suit: DS 5
hl_idx:  DB 0
hl_wait: DB 0
hl_names: DB " A 2 3 4 5 6 7 8 910 J Q K"
hl_suits: DB 07h,08h,09h,0Ah

hl_start:
        ld de,0D00h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
        xor a
        ld (hl_vals),a
        ld hl,0
        ld (g_score),hl
        call hl_hud
        call hl_deal
        ld hl,hl_prompt
        ld d,16
        ld c,45h
        jp g_msgc
hl_prompt: DB "Q = HIGHER     A = LOWER",0

hl_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        jp g_num5

hl_deal:                        ; first card random (or carried), rest face down
        xor a
        ld (hl_idx),a
        ld (hl_wait),a
        ld de,0500h
        ld b,8
        ld h,32
        ld c,47h
        call g_clear
        ld a,(gstate)
        ld hl,hl_vals
        ld a,(hl)
        or a
        jr nz,.keep
        call hl_rand
.keep:  xor a
        call hl_face
        ld a,1
.b:     push af
        call hl_back
        pop af
        inc a
        cp 5
        jr nz,.b
        ret

; random card into slot 0
hl_rand:
        ld b,13
        ld c,15
        call rndr
        inc a
        ld (hl_vals),a
        ld b,4
        ld c,3
        call rndr
        ld (hl_suit),a
        ret

; A = slot -> E = left col
hl_col: ld e,a
        add a,a
        add a,e
        add a,a
        inc a
        ld e,a
        ret

hl_back:
        call hl_col
        ld d,5
        ld b,6
        ld h,5
        ld c,4Dh
        ld a,0D9h
        jp fillrect

hl_face:                        ; A = slot
        ld (hl_tmp),a
        call hl_col
        ld d,5
        ld b,6
        ld h,5
        ld c,78h
        push de
        call g_clear
        pop de
        ld a,(hl_tmp)
        ld hl,hl_suit
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        ld hl,hl_suits
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        ld (hl_sch),a
        cp 9
        ld c,7Ah
        jr c,.red
        ld c,78h
.red:   ; value
        ld a,(hl_tmp)
        ld hl,hl_vals
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        dec a
        add a,a
        ld hl,hl_names
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        call putcell
        inc e
        inc hl
        ld a,(hl)
        call putcell
        dec hl
        ; bottom right value
        inc d
        inc d
        inc d
        inc d
        inc d
        inc e
        inc e
        ld a,(hl)
        call putcell
        inc e
        inc hl
        ld a,(hl)
        call putcell
        ; suits in middle
        dec d
        dec d
        dec d
        dec e
        dec e
        ld a,(hl_sch)
        call putcell
        inc d
        ld a,(hl_sch)
        call putcell
        ret
hl_tmp: DB 0
hl_sch: DB 0

hl_tick:
        ld a,(hl_wait)
        or a
        jr z,.in
        dec a
        ld (hl_wait),a
        ret nz
        ; move last card to slot 0 and redeal
        ld a,(hl_vals+4)
        ld (hl_vals),a
        ld a,(hl_suit+4)
        ld (hl_suit),a
        jp hl_deal
.in:    call joyn
        and 0Ch
        ret z
        ld b,a
        ; draw new card into slot idx+1
        ld a,(hl_idx)
        inc a
        ld e,a
        ld d,0
        ld hl,hl_vals
        add hl,de
        push hl
        push bc
        ld b,13
        ld c,15
        call rndr
        inc a
        pop bc
        pop hl
        ld (hl),a
        ld c,a                  ; new value
        dec hl
        ld a,(hl)               ; old value
        push bc
        push af
        ld hl,hl_suit
        add hl,de
        push hl
        ld b,4
        ld c,3
        call rndr
        pop hl
        ld (hl),a
        ld a,(hl_idx)
        inc a
        call hl_face
        pop af                  ; old
        pop bc                  ; b keys, c new
        bit 3,b
        jr z,.low
        cp c                    ; old <= new ?
        jr z,.ok
        jr c,.ok
        jr .bad
.low:   cp c                    ; old >= new
        jr nc,.ok
.bad:   jp g_over
.ok:    ld a,1
        call g_addsc
        call hl_hud
        ld hl,sfx_eat
        call sfx
        ld hl,hl_idx
        inc (hl)
        ld a,(hl)
        cp 4
        ret nz
        ld a,5
        call g_addsc
        call hl_hud
        ld hl,sfx_win
        call sfx
        ld a,60
        ld (hl_wait),a
        ret
