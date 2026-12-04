; ---------------------------------------------------------------- 9 NOUGHTS & CROSSES
; squares k: row 5+4r, col 8+6c, mark in cols +1..+3 rows +0..+2
xo_board: DS 9
xo_cur:  DB 4
xo_wait: DB 0
xo_n:    DB 0
xo_win:  DB 0
xo_lose: DB 0
xo_draw: DB 0
xo_X:   DB 0ABh,0B0h,097h,080h,0BFh,080h,0BAh,083h,0B5h
xo_O:   DB 09Eh,083h,0ADh,095h,080h,0AAh,0ADh,0B0h,09Eh
xo_lines: DB 0,1,2, 3,4,5, 6,7,8, 0,3,6, 1,4,7, 2,5,8, 0,4,8, 2,4,6
xo_pref: DB 4,0,2,6,8,1,3,5,7

xo_start:
        ld de,1100h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
        ld hl,xo_board
        ld b,9
.c:     ld (hl),0
        inc hl
        djnz .c
        xor a
        ld (xo_wait),a
        ld (xo_n),a
        ld a,4
        ld (xo_cur),a
        ld de,1300h
        ld b,1
        ld h,32
        ld c,47h
        call g_clear
        ld a,8
.d:     push af
        call xo_sq
        pop af
        dec a
        jp p,.d
        jp xo_hud

xo_hud: ld hl,xo_tally
        ld de,1400h
        ld c,47h
        call print
        ld a,(xo_win)
        ld l,a
        ld h,0
        ld de,1405h
        ld c,46h
        ld b,2
        call printnum
        ld a,(xo_lose)
        ld l,a
        ld h,0
        ld de,140Fh
        ld b,2
        call printnum
        ld a,(xo_draw)
        ld l,a
        ld h,0
        ld de,1418h
        ld b,2
        jp printnum
xo_tally: DB " YOU    CATFAX    DRAWS    ",0

; draw square A
xo_sq:  ld (xo_k),a
        ld c,0
.dv:    cp 3
        jr c,.dd
        sub 3
        inc c
        jr .dv
.dd:    ld b,a                  ; col idx
        add a,a
        add a,b
        add a,a
        add a,8
        ld e,a
        ld a,c
        add a,a
        add a,a
        add a,5
        ld d,a
        ; paper
        ld a,(xo_k)
        ld hl,xo_cur
        cp (hl)
        ld a,40h
        jr nz,.p
        ld a,48h                ; blue paper for cursor
.p:     ld (xo_pap),a
        ld c,a
        push de
        ld b,3
        ld h,5
        call g_clear
        pop de
        ld a,(xo_k)
        ld hl,xo_board
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        ret z
        ld hl,xo_X
        ld b,42h
        dec a
        jr z,.x
        ld hl,xo_O
        ld b,45h
.x:     ld a,(xo_pap)
        or b
        ld c,a
        inc e
        ld b,3
.r:     push bc
        push de
        ld b,3
.cc:    ld a,(hl)
        call putcell
        inc hl
        inc e
        djnz .cc
        pop de
        pop bc
        inc d
        djnz .r
        ret
xo_k:   DB 0
xo_pap: DB 0

xo_tick:
        ld a,(xo_wait)
        or a
        jr z,.pl
        dec a
        ld (xo_wait),a
        ret nz
        jp xo_cpu
.pl:    call joyn
        or a
        ret z
        ld b,a
        ld a,(xo_cur)
        ld c,a
        ; right
        bit 0,b
        jr z,.a
        cp 2
        jr z,.a
        cp 5
        jr z,.a
        cp 8
        jr z,.a
        inc a
.a:     bit 1,b
        jr z,.b
        or a
        jr z,.b
        cp 3
        jr z,.b
        cp 6
        jr z,.b
        dec a
.b:     bit 2,b
        jr z,.c
        cp 6
        jr nc,.c
        add a,3
.c:     bit 3,b
        jr z,.d
        cp 3
        jr c,.d
        sub 3
.d:     ld (xo_cur),a
        cp c
        jr z,.nm
        push bc
        ld a,c
        call xo_sq
        ld a,(xo_cur)
        call xo_sq
        ld hl,sfx_move
        call sfx
        pop bc
.nm:    ld a,b
        and 30h
        ret z
        ld a,(xo_cur)
        ld hl,xo_board
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        ret nz
        ld (hl),1
        ld a,(xo_cur)
        call xo_sq
        ld hl,sfx_hit
        call sfx
        call xo_check
        ret nz
        ld a,25
        ld (xo_wait),a
        ret

; check result: NZ if game ended
xo_check:
        ld ix,xo_lines
        ld b,8
.l:     ld a,(ix+0)
        call xo_get
        or a
        jr z,.n
        ld c,a
        ld a,(ix+1)
        call xo_get
        cp c
        jr nz,.n
        ld a,(ix+2)
        call xo_get
        cp c
        jr nz,.n
        ; winner c
        ld a,c
        cp 1
        jr nz,.cpu
        ld hl,xo_win
        inc (hl)
        ld hl,xo_youwin
        ld de,sfx_win
        jr xo_end
.cpu:   ld hl,xo_lose
        inc (hl)
        ld hl,xo_cpuwin
        ld de,sfx_die
        jr xo_end
.n:     inc ix
        inc ix
        inc ix
        djnz .l
        ; full?
        ld hl,xo_board
        ld b,9
.f:     ld a,(hl)
        or a
        ret z
        inc hl
        djnz .f
        ld hl,xo_draw
        inc (hl)
        ld hl,xo_drawn
        ld de,sfx_hit
xo_end: push de
        ld d,19
        ld c,0F1h
        call g_msgc
        pop hl
        call sfx
        call xo_hud
        ld a,2
        ld (gstate),a
        or a
        ret
xo_youwin: DB " YOU WIN! SPACE=PLAY AGAIN ",0
xo_cpuwin: DB " CATFAX WINS! SPACE=AGAIN ",0
xo_drawn:  DB " A DRAW! SPACE=PLAY AGAIN ",0

xo_get: ld hl,xo_board
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        ret

; find a cell completing a line of two 'A' -> carry clear + A=cell, else carry set
xo_find:
        ld (xo_who),a
        ld ix,xo_lines
        ld b,8
.l:     ld c,0                  ; count of who
        ld e,0FFh               ; empty cell
        ld d,3
.k:     ld a,(ix+0)
        push af
        call xo_get
        ld l,a
        pop af
        inc ix
        push af
        ld a,l
        or a
        jr nz,.ne
        pop af
        ld e,a
        jr .nx
.ne:    ld a,(xo_who)
        cp l
        jr nz,.no
        inc c
.no:    pop af
.nx:    dec d
        jr nz,.k
        ld a,c
        cp 2
        jr nz,.n
        ld a,e
        cp 0FFh
        jr z,.n
        or a
        ret
.n:     djnz .l
        scf
        ret
xo_who: DB 0

xo_cpu:
        ld a,2
        call xo_find
        jr nc,.mv
        ld a,1
        call xo_find
        jr nc,.mv
        call rand
        and 3
        jr nz,.pref
.rnd:   ld b,9
        ld c,15
        call rndr
        ld e,a
        call xo_get
        or a
        ld a,e
        jr nz,.rnd
        jr .mv
.pref:  ld hl,xo_pref
        ld b,9
.p:     ld a,(hl)
        push hl
        ld e,a
        call xo_get
        pop hl
        or a
        ld a,e
        jr z,.mv
        inc hl
        djnz .p
        ret
.mv:    ld e,a
        ld d,0
        ld hl,xo_board
        add hl,de
        ld (hl),2
        call xo_sq
        ld hl,sfx_hit
        call sfx
        jp xo_check
