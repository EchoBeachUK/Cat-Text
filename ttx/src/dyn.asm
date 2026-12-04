; =============================================================================
;  CATFAX: start-up date/time, Today page, live pages, music facts, quiz game,
;  teletext-style timed flash
; =============================================================================

; ---------------------------------------------------------------- blob loader
; HL = blob index -> decompressed into GRAM
loadblob:
        call blobptr
        ld de,GRAM
        jp unblob

; HL = BC + A*12
rec12:  ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        ld d,h
        ld e,l
        add hl,hl
        add hl,de
        add hl,bc
        ret

; HL = A*N  (B = N)
mulab:  ld hl,0
        ld d,0
        ld e,a
        or a
        ret z
.l:     add hl,de
        djnz .l
        ret

; print HL (0..9999) with no leading zeros at D,E attr C; E advances
pnumz:  push de
        push hl
        ld b,1
        ld de,10
        call .c
        ld de,100
        call .c
        ld de,1000
        call .c
        pop hl
        pop de
        jp printnum
.c:     or a
        sbc hl,de
        add hl,de
        ret c
        inc b
        ret

; ---------------------------------------------------------------- date maths
isleap: ld a,(dyear)               ; Z if leap (1980-2099)
        and 3
        ret

; A = days in month (dmon)
dim:    ld a,(dmon)
        ld e,a
        ld d,0
        ld hl,dimtab-1
        add hl,de
        cp 2
        ld a,(hl)
        ret nz
        push af
        call isleap
        pop bc
        ld a,b
        ret nz
        inc a
        ret

calc_date:
        ld a,(dmon)
        dec a
        add a,a
        ld e,a
        ld d,0
        ld hl,cumtab
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld a,(dday)
        ld l,a
        ld h,0
        add hl,de
        ld a,(dmon)
        cp 3
        jr c,.nl
        call isleap
        jr nz,.nl
        inc hl
.nl:    ld (doy),hl
        dec hl
        ld bc,(dyear)
        ld de,1980
.y:     ld a,e
        cp c
        jr nz,.add
        ld a,d
        cp b
        jr z,.dn
.add:   push de
        ld a,e
        and 3
        ld de,365
        jr nz,.n4
        inc de
.n4:    add hl,de
        pop de
        inc de
        jr .y
.dn:    inc hl                     ; 1 Jan 1980 was a Tuesday
        inc hl
        ld de,7000
.m1:    or a
        sbc hl,de
        jr nc,.m1
        add hl,de
        ld de,7
.m2:    or a
        sbc hl,de
        jr nc,.m2
        add hl,de
        ld a,l
        ld (wday),a
        ; header "Fri 04"
        ld b,a
        add a,a
        add a,b
        ld e,a
        ld d,0
        ld hl,wdshort
        add hl,de
        ld de,hdrday
        ld bc,3
        ldir
        inc de
        ld a,(dday)
        call tobcd
        ld b,a
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,'0'
        ld (de),a
        inc de
        ld a,b
        and 0Fh
        add a,'0'
        ld (de),a
        ret

tobcd:  ld b,0
.l:     sub 10
        jr c,.d
        inc b
        jr .l
.d:     add a,10
        ld c,a
        ld a,b
        rlca
        rlca
        rlca
        rlca
        or c
        ret

date_next:
        push af
        ld hl,dday
        inc (hl)
        call dim
        ld hl,dday
        cp (hl)
        jr nc,.ok
        ld (hl),1
        ld hl,dmon
        inc (hl)
        ld a,(hl)
        cp 13
        jr c,.ok
        ld (hl),1
        ld hl,(dyear)
        inc hl
        ld (dyear),hl
.ok:    call calc_date
        call hdr_hold
        pop af
        ret

; sleeps to Christmas -> HL
xmas_days:
        ld hl,359
        call isleap
        jr nz,.a
        inc hl
.a:     ld de,(doy)
        or a
        sbc hl,de
        ret nc                     ; doy <= christmas
        ; after christmas: (days in year - doy) + 359 + next-year leap
        ld de,(doy)
        ld hl,365+359
        call isleap
        jr nz,.b
        inc hl
.b:     or a
        sbc hl,de
        ld a,(dyear)
        inc a
        and 3
        ret nz
        inc hl
        ret

dimtab: DB 31,28,31,30,31,30,31,31,30,31,30,31
cumtab: DW 0,31,59,90,120,151,181,212,243,273,304,334
wdshort: DB "SunMonTueWedThuFriSat"

; ---------------------------------------------------------------- start-up screen
setup:
        ld hl,ROWFL
        ld b,24
.z:     ld (hl),0
        inc hl
        djnz .z
        ld a,1
        ld (ROWFL+2),a
        inc a
        ld (ROWFL+3),a
        ld de,0
        ld b,24
        ld h,32
        ld c,47h
        call g_clear
        ld de,0200h
        ld b,2
        ld h,32
        ld c,4Eh
        call g_clear
        ld hl,su_text
.t:     ld a,(hl)
        cp 0FFh
        jr z,.k
        ld d,a
        inc hl
        ld e,(hl)
        inc hl
        ld c,(hl)
        inc hl
        call print
        inc hl
        jr .t
.k:     halt
        call readkeys
        call su_field
        ld hl,digitkeys
        ld b,0
.dk:    ld a,(hl)
        call keynew
        jr nz,.dig
        inc hl
        inc b
        ld a,b
        cp 10
        jr nz,.dk
        ld a,K_P
        call keynew
        jr nz,.right
        ld a,K_O
        call keynew
        jr nz,.left
        ld a,K_ENT
        call keynew
        jr z,.k
        call su_parse
        ret nc
        ld hl,sfx_buzz
        call sfx
        jr .k
.dig:   ld a,(su_cur)
        ld e,a
        ld d,0
        ld hl,su_buf
        add hl,de
        ld a,b
        add a,'0'
        ld (hl),a
        ld hl,sfx_move
        call sfx
.right: ld a,(su_cur)
        inc a
        cp 12
        jr c,.s
        xor a
.s:     ld (su_cur),a
        jr .k
.left:  ld a,(su_cur)
        or a
        jr nz,.l1
        ld a,12
.l1:    dec a
        jr .s

su_field:
        ld hl,su_buf
        ld ix,su_pos
        ld b,0
.l:     ld d,(ix+0)
        ld e,(ix+1)
        ld c,47h
        ld a,(su_cur)
        cp b
        jr nz,.n
        ld c,70h
.n:     ld a,(hl)
        call putcell
        inc hl
        inc ix
        inc ix
        inc b
        ld a,b
        cp 12
        jr nz,.l
        ret

; two ASCII digits at HL -> A, HL += 2
d2:     ld a,(hl)
        sub '0'
        ld b,a
        add a,a
        add a,a
        add a,b
        add a,a
        inc hl
        add a,(hl)
        sub '0'
        inc hl
        ret

; parse + validate. C set = bad
su_parse:
        ld hl,su_buf
        call d2
        ld (dday),a
        call d2
        ld (dmon),a
        call d2
        push hl
        ld b,100
        call mulab
        ex (sp),hl
        call d2
        ex (sp),hl
        ld e,a
        ld d,0
        add hl,de
        ld (dyear),hl
        ld de,1980
        or a
        sbc hl,de
        pop hl
        ret c
        push hl
        ld hl,(dyear)
        ld de,2100
        or a
        sbc hl,de
        ccf
        pop hl
        ret c
        ld a,(dmon)
        dec a
        cp 12
        ccf
        ret c
        push hl
        call dim
        ld b,a
        pop hl
        ld a,(dday)
        dec a
        cp b
        ccf
        ret c
        ld a,(su_buf+8)
        sub '0'
        rlca
        rlca
        rlca
        rlca
        ld b,a
        ld a,(su_buf+9)
        sub '0'
        or b
        cp 24h
        ccf
        ret c
        ld (hours),a
        ld a,(su_buf+10)
        sub '0'
        cp 6
        ccf
        ret c
        rlca
        rlca
        rlca
        rlca
        ld b,a
        ld a,(su_buf+11)
        sub '0'
        or b
        ld (mins),a
        xor a
        ld (secs),a
        ld hl,(frames)
        ld (lastsec),hl
        set 0,l
        ld (seed),hl            ; human key timing seeds the random facts and quizzes
        call calc_date
        or a
        ret

; ---------------------------------------------------------------- live pages
dyn_hook:
        ld ix,(curdir)
        ld l,(ix+0)
        ld h,(ix+1)
        ld a,h
        cp 6
        jr nz,.n6
        ld a,l
        cp 11h
        jr c,.n6
        cp 35h
        jp c,tune_dyn
.n6:    ld de,0181h
        or a
        sbc hl,de
        jp z,today_dyn
        add hl,de
        ld de,0179h
        or a
        sbc hl,de
        jr z,xmas_dyn
        add hl,de
        ld de,0641h
        or a
        sbc hl,de
        jp z,fact_show
        ret

; A = attr of cell D,E (keeps DE)
attrat: call getcell
        ld a,c
        ret

xmas_dyn:
        call xmas_days
        ld de,0616h
        call attrat
        push hl
        call .p
        pop hl
        ld de,0716h
.p:     push de
        ld a,32
        call putcell
        inc e
        call putcell
        inc e
        call putcell
        pop de
        jp pnumz

; centre 0-terminated string HL on rows D and D+1 (attr from cell D,0)
dhcentre:
        push hl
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
        push de
        ld e,1
        call attrat
        pop de
        pop hl
        push hl
        push de
        call print
        pop de
        pop hl
        inc d
        jp print

tune_dyn:
        ld hl,D_TODAY
        call loadblob
        ld ix,(curdir)
        ld a,(ix+5)
        push af
        ld l,a
        ld h,0
        ld de,031Ah
        ld c,46h
        call pnumz
        pop af
        dec a
        ld b,16
        call mulab
        ld de,T_TUNES
        add hl,de
        ld d,7
        jr dhcentre

; build "Friday 4 December" in strbuf
today_dyn:
        ld hl,D_TODAY
        call loadblob
        ld de,strbuf
        ld a,(wday)
        ld bc,T_WDAY
        call cpyrec
        ld a,(dday)
        call tobcd
        ld b,a
        and 0F0h
        jr z,.one
        rrca
        rrca
        rrca
        rrca
        add a,'0'
        ld (de),a
        inc de
.one:   ld a,b
        and 0Fh
        add a,'0'
        ld (de),a
        inc de
        ld a,' '
        ld (de),a
        inc de
        ld a,(dmon)
        dec a
        ld bc,T_MON
        call cpyrec
        dec de
        xor a
        ld (de),a
        ld hl,strbuf
        ld d,4
        call dhcentre
        ; year, day of year
        ld hl,(dyear)
        ld de,0706h
        ld c,46h
        call pnumz
        ld hl,(doy)
        ld de,0710h
        call pnumz
        inc e
        ld hl,txt_of
        call print
        ld hl,365
        call isleap
        jr nz,.n
        inc hl
.n:     call pnumz
        ; star sign
        ld a,(dmon)
        dec a
        ld e,a
        ld d,0
        ld hl,T_CUT
        add hl,de
        ld b,a
        ld a,(dday)
        cp (hl)
        ld a,b
        jr nc,.sg
        add a,11
        cp 12
        jr c,.sg
        sub 12
.sg:    ld bc,T_SIGN
        ld de,090Ch
        call prrec
        ld a,(dmon)
        dec a
        ld bc,T_STONE
        ld de,0A0Ch
        call prrec
        ld a,(dmon)
        dec a
        ld e,a
        ld d,0
        ld hl,T_SEAMAP
        add hl,de
        ld a,(hl)
        ld bc,T_SEASON
        ld de,0B0Ch
        call prrec
        ; sunrise/sunset "08.00 16.20"
        ld a,(dmon)
        dec a
        ld bc,T_SUN
        call rec12
        ld b,5
        ld de,0C09h
        ld c,46h
.s1:    ld a,(hl)
        call putcell
        inc hl
        inc e
        djnz .s1
        inc hl
        ld b,5
        ld e,23
.s2:    ld a,(hl)
        call putcell
        inc hl
        inc e
        djnz .s2
        ; christmas
        call xmas_days
        ld de,0E0Bh
        ld c,46h
        ld a,h
        or l
        jr nz,.xn
        ld hl,txt_xday
        call print
        jr .mf
.xn:    push hl
        ld hl,txt_in
        call print
        pop hl
        call pnumz
        ld hl,txt_sleeps
        call print
.mf:    ld hl,D_MFACT
        call loadblob
        ld a,(dmon)
        dec a
        ld b,90
        call mulab
        ld de,GRAM
        add hl,de
        ld d,17
        ld b,3
.f:     push bc
        ld e,1
        ld c,4Fh
        push hl
        call print
        pop hl
        ld bc,30
        add hl,bc
        inc d
        pop bc
        djnz .f
        ret

; copy record A from table BC to DE, then a space (DE advances)
cpyrec: push de
        call rec12
        pop de
.l:     ld a,(hl)
        or a
        jr z,.d
        ld (de),a
        inc hl
        inc de
        jr .l
.d:     ld a,' '
        ld (de),a
        inc de
        ret

; print record A of table BC at D,E in yellow
prrec:  push de
        call rec12
        pop de
        ld c,46h
        jp print

txt_of:     DB "of ",0
txt_in:     DB "in ",0
txt_sleeps: DB " sleeps",0
txt_xday:   DB "is TODAY! Merry Christmas!",0

; ---------------------------------------------------------------- music facts (game 15)
fact_show:
        ld b,D_MF_N
        ld c,7
        call rndr
        ld l,a
        ld h,0
        ld de,D_MF0
        add hl,de
        call loadblob
        ld b,16
        ld c,15
        call rndr
        ld b,90
        call mulab
        ld de,GRAM
        add hl,de
        push hl
        ld de,0701h
        ld b,5
        ld h,30
        ld c,4Fh
        call g_clear
        pop hl
        ld d,8
        ld b,3
.l:     push bc
        ld e,2
        ld c,4Eh
        push hl
        call print
        pop hl
        ld bc,30
        add hl,bc
        inc d
        pop bc
        djnz .l
        ret
fact_tick:
        xor a
        ld (gstate),a
        ret

; ---------------------------------------------------------------- quiz (games 16, 17)
qg_start:
        ld hl,D_QG0
        ld a,D_QG_N
        jr qz_init
qm_start:
        ld hl,D_QM0
        ld a,D_QM_N
qz_init:
        ld (qz_pool),hl
        ld (qz_n),a
        xor a
        ld (qz_num),a
        ld (qz_t),a
        ld hl,0
        ld (g_score),hl
        call qz_score
qz_next:
        ld de,0400h
        ld b,17
        ld h,32
        ld c,47h
        call g_clear
        ld a,(qz_num)
        inc a
        ld (qz_num),a
        cp 11
        jr c,.q
        ; finished
        ld de,0603h
        ld c,46h
        ld hl,txt_yousc
        call print
        ld hl,(g_score)
        call pnumz
        ld hl,txt_of10
        call print
        jp g_over
.q:     ld de,0401h
        ld c,45h
        ld hl,txt_qn
        call print
        ld a,(qz_num)
        ld l,a
        ld h,0
        call pnumz
        ld hl,txt_of10
        call print
        ld a,(qz_n)
        ld b,a
        ld c,3
        call rndr
        ld l,a
        ld h,0
        ld de,(qz_pool)
        add hl,de
        call loadblob
        ld b,15
        ld c,15
        call rndr
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,GRAM
        add hl,de
        ld de,0601h
        ld c,47h
        push hl
        call print
        pop hl
        ld bc,30
        add hl,bc
        ld de,0701h
        ld c,47h
        push hl
        call print
        pop hl
        ld bc,30
        add hl,bc                  ; answers
        ld b,3
        ld c,3
        push hl
        call rndr
        pop hl
        ld (qz_ans),a
        ld c,a                     ; slot for answer k = (k + r) mod 3
        ld b,0
.a:     push bc
        push hl
        ld a,b
        add a,c
        cp 3
        jr c,.s
        sub 3
.s:     ld b,a
        add a,a
        add a,10
        ld d,a
        ld e,2
        ld a,b
        add a,'1'
        ld c,46h
        call putcell
        ld e,5
        ld c,45h
        call print
        pop hl
        ld bc,20
        add hl,bc
        pop bc
        inc b
        ld a,b
        cp 3
        jr nz,.a
        ld de,1101h
        ld c,44h
        ld hl,txt_123
        jp print

qz_tick:
        ld a,(qz_t)
        or a
        jr z,.k
        dec a
        ld (qz_t),a
        ret nz
        jp qz_next
.k:     ld b,0
        ld hl,qz_keys
.l:     ld a,(hl)
        push hl
        push bc
        call keynew
        pop bc
        pop hl
        jr nz,.got
        inc hl
        inc b
        ld a,b
        cp 3
        jr nz,.l
        ret
.got:   ld a,(qz_ans)
        cp b
        ld de,1101h
        jr nz,.wrong
        ld hl,(g_score)
        inc hl
        ld (g_score),hl
        call qz_score
        ld hl,sfx_win
        call sfx
        ld c,60h
        ld hl,txt_right
        ld de,1101h
        jr .msg
.wrong: ld hl,sfx_buzz
        call sfx
        ld c,57h
        ld hl,txt_wrong
        call print
        ld a,(qz_ans)
        add a,'1'
        ld c,57h
        call putcell
        ld a,' '
        inc e
        call putcell
        jr .w
.msg:   call print
.w:     ld a,75
        ld (qz_t),a
        ret

qz_score:
        ld hl,(g_score)
        ld de,021Ah
        ld c,46h
        ld b,5
        jp printnum

qz_keys:  DB K_1,K_2,K_3
txt_qn:   DB "QUESTION ",0
txt_of10: DB " OF 10",0
txt_yousc: DB "YOU SCORED ",0
txt_123:  DB "Press 1, 2 or 3              ",0
txt_right: DB " RIGHT! WELL DONE! ",0
txt_wrong: DB " WRONG! IT WAS ",0

; ---------------------------------------------------------------- timed flash
; called each main-loop pass: 3/4 s on, 1/4 s off
flash_tick:
        ld a,(flcnt)
        cp 37
        ld a,0
        jr c,.p
        inc a
.p:     ld hl,flphase
        cp (hl)
        ret z
        ld (hl),a
flash_scan:
        ld hl,ATTRS
        ld de,5800h
        ld bc,768
.l:     bit 7,(hl)
        jr z,.n
        ld a,(hl)
        call flattr
        ld (de),a
.n:     inc hl
        inc de
        dec bc
        ld a,b
        or c
        jr nz,.l
        ret

; A = stored attr -> screen attr (flash bit becomes timed blink)
flattr: bit 7,a
        ret z
        and 7Fh
        push hl
        ld hl,flphase
        bit 0,(hl)
        pop hl
        ret z
        push bc
        ld b,a
        and 38h
        rrca
        rrca
        rrca
        ld c,a
        ld a,b
        and 0F8h
        or c
        pop bc
        ret

