; ---------------------------------------------------------------- 8 MINEFIELD
; grid 16x12 at rows 6..17, cols 8..23; 24 mines
MF_MINE EQU GRAM
MF_ST   EQU GRAM+192
MF_STK  EQU GRAM+384
mf_cur:  DB 0
mf_first: DB 0
mf_open: DB 0
mf_flags: DB 0
mf_dr:  DB -1,-1,-1,0,0,1,1,1
mf_dc:  DB -1,0,1,-1,1,-1,0,1
mf_ncol: DB 47h,45h,44h,42h,43h,46h,45h,47h,47h

mf_start:
        ld de,1400h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
        ld hl,MF_MINE
        ld de,MF_MINE+1
        ld bc,383
        ld (hl),0
        ldir
        xor a
        ld (mf_open),a
        ld (mf_flags),a
        ld (g_score),a
        ld (g_score+1),a
        ld a,1
        ld (mf_first),a
        ld a,6*16+8
        ld (mf_cur),a
        ld (mf_old),a
        xor a
.d:     push af
        call mf_draw
        pop af
        inc a
        cp 192
        jr nz,.d
        jp mf_hud

mf_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        jp g_num5

; A = index -> D,E
mf_pos: ld e,a
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,6
        ld d,a
        ld a,e
        and 0Fh
        add a,8
        ld e,a
        ret

; draw cell A
mf_draw:
        ld (mf_i),a
        call mf_pos
        ld a,(mf_i)
        ld hl,MF_ST
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        jr nz,.n0
        ld a,0D9h
        ld c,4Dh                ; hidden: cyan dots on blue
        jr .put
.n0:    cp 2
        jr nz,.n1
        ld a,15h
        ld c,4Ah                ; flag
        jr .put
.n1:    cp 3
        jr nz,.n2
        ld a,1Bh
        ld c,0D6h               ; mine: flashing
        jr .put
.n2:    ld a,(mf_i)
        call mf_count
        ld b,a
        ld hl,mf_ncol
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld c,(hl)
        ld a,b
        add a,'0'
        or a
        cp '0'
        jr nz,.put
        ld a,32
        ld c,47h
.put:   ld b,a
        ld a,(mf_i)
        ld hl,mf_cur
        cp (hl)
        ld a,b
        jr nz,.nc
        set 7,c
.nc:    jp putcell
mf_i:   DB 0

; neighbour k (B) of cell A -> carry set if invalid, else A = index
mf_nb:  push hl
        push de
        ld e,a
        and 0Fh
        ld hl,mf_dc
        call .add
        cp 16
        jr nc,.bad
        ld d,a                  ; col
        ld a,e
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        ld hl,mf_dr
        call .add
        cp 12
        jr nc,.bad
        add a,a
        add a,a
        add a,a
        add a,a
        or d
        pop de
        pop hl
        or a
        ret
.bad:   pop de
        pop hl
        scf
        ret
.add:   push af
        ld a,b
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        pop af
        add a,(hl)
        ret

; count mines around A -> A
mf_count:
        ld c,0
        ld b,7
.l:     push af
        call mf_nb
        jr c,.n
        ld hl,MF_MINE
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        add a,c
        ld c,a
.n:     pop af
        dec b
        jp p,.l
        ld a,c
        ret

mf_place:                       ; avoid cursor + neighbours
        ld b,24
.p:     push bc
.r:     call rand
        cp 192
        jr nc,.r
        ld e,a
        ld hl,MF_MINE
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        jr nz,.r
        ; distance to cursor
        ld a,(mf_cur)
        and 0Fh
        ld b,a
        ld a,e
        and 0Fh
        sub b
        jr nc,$+4
        neg
        cp 2
        jr nc,.ok
        ld a,(mf_cur)
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        ld b,a
        ld a,e
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        sub b
        jr nc,$+4
        neg
        cp 2
        jr c,.r
.ok:    ld (hl),1
        pop bc
        djnz .p
        ret

mf_tick:
        call joyn
        or a
        ret z
        ld b,a
        ld a,(mf_cur)
        ld c,a
        bit 0,b
        jr z,.a
        and 0Fh
        cp 15
        ld a,c
        jr z,.a
        inc a
.a:     bit 1,b
        jr z,.b
        ld c,a
        and 0Fh
        ld a,c
        jr z,.b
        dec a
.b:     bit 2,b
        jr z,.c
        cp 11*16
        jr nc,.c
        add a,16
.c:     bit 3,b
        jr z,.d
        cp 16
        jr c,.d
        sub 16
.d:     ld c,a
        ld a,(mf_cur)
        cp c
        jr z,.nm
        push bc
        ld a,c
        ld (mf_cur),a
        ld hl,sfx_move
        call sfx
        pop bc
        ld a,(mf_cur)
        push bc
        call mf_draw
        pop bc
        ; redraw old
        ld a,(mf_old)
        push bc
        call mf_draw
        pop bc
.nm:    ld a,(mf_cur)
        ld (mf_old),a
        bit 5,b
        jr nz,mf_flag
        bit 4,b
        ret z
        ; reveal
        ld a,(mf_first)
        or a
        jr z,.nf
        xor a
        ld (mf_first),a
        call mf_place
.nf:    ld a,(mf_cur)
        ld hl,MF_MINE
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        jr nz,mf_boom
        ld a,(mf_cur)
        call mf_flood
        call mf_hud
        ld a,(mf_open)
        cp 192-24
        ret nz
        ld a,2
        ld (gstate),a
        ld hl,sfx_win
        call sfx
        ld hl,mf_won
        ld d,20
        ld c,0E6h
        jp g_msgc
mf_won: DB " MINEFIELD CLEARED! WELL DONE ",0
mf_old: DB 6*16+8

mf_flag:
        ld a,(mf_cur)
        ld hl,MF_ST
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        cp 1
        ret z
        xor 2
        ld (hl),a
        ld a,(mf_cur)
        jp mf_draw

mf_boom:
        ld hl,sfx_boom
        call sfx
        ; show all mines
        ld c,0
.l:     ld hl,MF_MINE
        ld a,c
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        jr z,.n
        ld de,192
        add hl,de
        ld (hl),3
        ld a,c
        push bc
        call mf_draw
        pop bc
.n:     inc c
        ld a,c
        cp 192
        jr nz,.l
        ld b,40
.w:     halt
        djnz .w
        jp g_over

; flood reveal from A
mf_flood:
        ld hl,MF_STK
        ld (hl),a
        inc hl
.loop:  ld de,MF_STK
        or a
        sbc hl,de
        ret z
        add hl,de
        dec hl
        ld a,(hl)
        push hl
        ld (mf_j),a
        ld hl,MF_ST
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        jr nz,.skip
        ld (hl),1
        ld hl,mf_open
        inc (hl)
        ld hl,(g_score)
        inc hl
        ld (g_score),hl
        ld a,(mf_j)
        call mf_draw
        ld a,(mf_j)
        call mf_count
        or a
        jr nz,.skip
        ; push hidden neighbours
        pop hl
        ld b,7
.nb:    ld a,(mf_j)
        call mf_nb
        jr c,.nn
        ld e,a
        push hl
        ld hl,MF_ST
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        pop hl
        or a
        jr nz,.nn
        ld (hl),e
        inc hl
.nn:    dec b
        jp p,.nb
        jr .loop
.skip:  pop hl
        jr .loop
mf_j:   DB 0
