; ---------------------------------------------------------------- 3 PIXEL RAIDERS
; play area rows 3..21. aliens 4 rows x 8, spacing 3 cols / 2 rows. ship row 20.
RD_ALIVE EQU GRAM               ; 32 bytes
rd_ox:  DB 0
rd_oy:  DB 0
rd_dir: DB 0
rd_anim: DB 0
rd_count: DB 0
rd_px:  DB 0
rd_by:  DB 0                    ; bullet row (0 = none)
rd_bx:  DB 0
rd_my:  DB 0                    ; bomb row (0 = none)
rd_mx:  DB 0
rd_mt:  DB 0
rd_pt:  DB 0
rd_wave: DB 0
rd_rowattr: DB 42h,43h,46h,44h

rd_start:
        ld hl,0
        ld (g_score),hl
        ld a,3
        ld (g_lives),a
        xor a
        ld (rd_wave),a
rd_newwave:
        ld de,0300h
        ld b,19
        ld h,32
        ld c,47h
        call g_clear
        ld hl,RD_ALIVE
        ld b,32
.a:     ld (hl),1
        inc hl
        djnz .a
        ld a,32
        ld (rd_count),a
        ld a,2
        ld (rd_ox),a
        ld a,(rd_wave)
        cp 4
        jr c,.w
        ld a,4
.w:     add a,4
        ld (rd_oy),a
        ld a,1
        ld (rd_dir),a
        xor a
        ld (rd_by),a
        ld (rd_my),a
        ld a,15
        ld (rd_px),a
        ld a,20
        ld (g_t1),a
        call rd_drawall
        call rd_ship
        jp rd_hud

rd_hud: ld hl,g_score
        ld de,021Ah
        ld c,46h
        call g_num5
        ld a,(g_lives)
        add a,'0'
        ld de,0209h
        ld c,45h
        jp putcell

rd_ship:
        ld d,20
        ld a,(rd_px)
        ld e,a
        ld a,0Eh
        ld c,45h
        jp putcell

; draw (A=char mode: 0 erase, 1 draw) all aliens
rd_drawall:
        ld (rd_mode),a
        ld hl,RD_ALIVE
        ld a,(rd_oy)
        ld d,a
        ld ix,rd_rowattr
        ld b,4
.r:     push bc
        ld a,(rd_ox)
        ld e,a
        ld b,8
.c:     ld a,(hl)
        or a
        jr z,.n
        ld a,(rd_mode)
        or a
        ld a,32
        ld c,47h
        jr z,.p
        ld c,(ix+0)
        ld a,(rd_anim)
        and 1
        add a,0Ch
.p:     call putcell
.n:     inc hl
        inc e
        inc e
        inc e
        djnz .c
        inc d
        inc d
        inc ix
        pop bc
        djnz .r
        ret
rd_mode: DB 0

rd_tick:
        ; ship movement every 2 frames
        ld hl,rd_pt
        inc (hl)
        ld a,(hl)
        and 1
        jr nz,.ns
        call joy
        ld b,a
        ld a,(rd_px)
        ld c,a
        bit 0,b
        jr z,.r
        cp 31
        jr z,.r
        inc a
.r:     bit 1,b
        jr z,.l
        or a
        jr z,.l
        dec a
.l:     cp c
        jr z,.ns
        push af
        ld d,20
        ld e,c
        ld a,32
        ld c,47h
        call putcell
        pop af
        ld (rd_px),a
        call rd_ship
.ns:    ; fire
        ld a,(rd_by)
        or a
        jr nz,.bul
        call joy
        bit 4,a
        jp z,.nobul
        ld a,19
        ld (rd_by),a
        ld a,(rd_px)
        ld (rd_bx),a
        ld hl,sfx_shoot
        call sfx
        jr .drawb
.bul:   ; move bullet up
        ld d,a
        ld a,(rd_bx)
        ld e,a
        ld a,32
        ld c,47h
        call putcell
        dec d
        ld a,d
        ld (rd_by),a
        cp 3
        jr z,.kill
.drawb: ld a,(rd_by)
        ld d,a
        ld a,(rd_bx)
        ld e,a
        call getcell
        cp 0Ch
        jr z,.hit
        cp 0Dh
        jr z,.hit
        ld a,7Ch
        ld c,47h
        call putcell
        jr .nobul
.kill:  xor a
        ld (rd_by),a
        jr .nobul
.hit:   ; alien index from position
        ld a,(rd_oy)
        ld b,a
        ld a,d
        sub b
        srl a                   ; row index
        add a,a
        add a,a
        add a,a                 ; *8
        ld c,a
        ld a,(rd_ox)
        ld b,a
        ld a,e
        sub b
        ld b,0
.dv:    cp 3
        jr c,.dd
        sub 3
        inc b
        jr .dv
.dd:    ld a,c
        add a,b
        ld hl,RD_ALIVE
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld (hl),0
        ld a,BOOMCH
        ld c,46h
        call putcell
        ld (rd_boomd),de
        ld a,6
        ld (rd_boomt),a
        xor a
        ld (rd_by),a
        ld hl,rd_count
        dec (hl)
        ld a,10
        call g_addsc
        call rd_hud
        ld hl,sfx_boom
        call sfx
.nobul: ; explosion timer
        ld a,(rd_boomt)
        or a
        jr z,.nbo
        dec a
        ld (rd_boomt),a
        jr nz,.nbo
        ld de,(rd_boomd)
        call getcell
        cp BOOMCH
        jr nz,.nbo
        ld a,32
        ld c,47h
        call putcell
.nbo:   call rd_bomb
        ld a,(gstate)
        cp 1
        ret nz
        ld a,(rd_count)
        or a
        jr nz,.step
        ld hl,rd_wave
        inc (hl)
        ld hl,sfx_win
        call sfx
        jp rd_newwave
.step:  ld hl,g_t1
        dec (hl)
        ret nz
        ld a,(rd_count)
        srl a
        srl a
        add a,3
        ld (hl),a
        ; erase, move, draw
        xor a
        call rd_drawall
        ld hl,rd_anim
        inc (hl)
        ld a,(rd_dir)
        ld b,a
        ld a,(rd_ox)
        add a,b
        ; extents: leftmost / rightmost alive column
        call rd_extent          ; -> B = min col idx, C = max col idx
        ld a,(rd_ox)
        ld e,a
        ld a,(rd_dir)
        add a,e
        ld e,a                  ; new ox
        ; check left: ox + 3*min >= 0  ; right: ox + 3*max <= 31
        ld a,b
        add a,a
        add a,b
        add a,e
        bit 7,a
        jr nz,.down
        ld a,c
        add a,a
        add a,c
        add a,e
        cp 32
        jr nc,.down
        ld a,e
        ld (rd_ox),a
        jr .draw
.down:  ld a,(rd_dir)
        neg
        ld (rd_dir),a
        ld hl,rd_oy
        inc (hl)
.draw:  ld a,1
        call rd_drawall
        ; reached bottom? last alive row
        call rd_lowrow          ; A = lowest row index alive
        add a,a
        ld b,a
        ld a,(rd_oy)
        add a,b
        cp 20
        ret c
        jp g_over
rd_boomt: DB 0
rd_boomd: DW 0
BOOMCH  EQU 10h

rd_extent:
        ld b,7
        ld c,0
        ld hl,RD_ALIVE
        ld e,0                  ; index
.l:     ld a,(hl)
        or a
        jr z,.n
        ld a,e
        and 7
        cp b
        jr nc,.m1
        ld b,a
.m1:    cp c
        jr c,.n
        ld c,a
.n:     inc hl
        inc e
        ld a,e
        cp 32
        jr nz,.l
        ret

rd_lowrow:
        ld hl,RD_ALIVE+31
        ld b,32
.l:     ld a,(hl)
        or a
        jr nz,.f
        dec hl
        djnz .l
        xor a
        ret
.f:     ld a,b
        dec a
        srl a
        srl a
        srl a
        ret

rd_bomb:
        ld a,(rd_my)
        or a
        jr nz,.move
        ; spawn from random alive alien
        call rand
        and 31
        ld hl,RD_ALIVE
        add a,l
        ld l,a
        jr nc,$+3
        inc h
        ld a,(hl)
        or a
        ret z
        ld a,l
        sub low RD_ALIVE
        ld c,a
        and 7
        ld b,a
        add a,a
        add a,b
        ld b,a
        ld a,(rd_ox)
        add a,b
        ld (rd_mx),a
        ld a,c
        srl a
        srl a
        srl a
        add a,a
        ld b,a
        ld a,(rd_oy)
        add a,b
        inc a
        ld (rd_my),a
        ret
.move:  ld hl,rd_mt
        inc (hl)
        ld a,(hl)
        and 3
        ret nz
        ld a,(rd_my)
        ld d,a
        ld a,(rd_mx)
        ld e,a
        call getcell
        cp 095h
        jr nz,.n1
        ld a,32
        ld c,47h
        call putcell
.n1:    inc d
        ld a,d
        ld (rd_my),a
        cp 21
        jr z,.gone
        call getcell
        cp 0Eh
        jr z,.hitme
        cp 32
        ret nz                  ; passes behind aliens
        ld a,095h
        ld c,42h
        jp putcell
.gone:  xor a
        ld (rd_my),a
        ret
.hitme: xor a
        ld (rd_my),a
        ld a,BOOMCH
        ld c,42h
        call putcell
        ld hl,sfx_die
        call sfx
        ld hl,g_lives
        dec (hl)
        push af
        call rd_hud
        pop af
        jp z,g_over
        ld b,25
.w:     halt
        djnz .w
        jp rd_ship
