; ---------------------------------------------------------------- 11 REACTION TEST
; panel rows 7..15, cols 5..26. rows 10/11 are double height on the page.
rt_st:  DB 0
rt_t:   DB 0
rt_cnt: DW 0
rt_best: DW 9999

rt_start:
        xor a
        ld (rt_st),a
        ld c,50h                ; red paper
        call rt_panel
        ld hl,rt_wait
        call rt_text
        call rand
        and 127
        add a,40
        ld (rt_t),a
        ret
rt_wait: DB "WAIT FOR GREEN...",0
rt_now:  DB "  NOW!  ",0
rt_soon: DB "TOO SOON!",0
rt_slow: DB "TOO SLOW!",0
rt_ms:   DB "     ms",0

rt_panel:
        ld a,c
        ld (rt_pap),a
        ld de,0705h
        ld b,9
        ld h,22
        jp g_clear
rt_pap: DB 0

rt_text:                        ; HL string centred in rows 10 and 11
        push hl
        ld de,0A06h
        ld b,1
        ld h,20
        ld a,(rt_pap)
        ld c,a
        call g_clear
        ld de,0B06h
        ld b,1
        ld h,20
        call g_clear
        pop hl
        push hl
        ld a,(rt_pap)
        or 7
        ld c,a
        ld d,10
        call g_msgc
        pop hl
        ld d,11
        jp g_msgc

rt_fire:
        ld a,K_SP
        call keynew
        ret nz
        ld a,K_M
        jp keynew

rt_tick:
        ld a,(rt_st)
        or a
        jr nz,.s1
        call rt_fire
        jr nz,.soon
        ld hl,rt_t
        dec (hl)
        ret nz
        ld a,1
        ld (rt_st),a
        ld hl,0
        ld (rt_cnt),hl
        ld c,60h                ; green paper
        call rt_panel
        ld hl,rt_now
        call rt_text
        ld hl,sfx_tone3
        jp sfx
.soon:  ld hl,rt_soon
        ld c,58h
        call rt_res
        ld hl,sfx_buzz
        jp sfx
.s1:    dec a
        jr nz,.s2
        ld hl,(rt_cnt)
        inc hl
        ld (rt_cnt),hl
        ld a,h
        or a
        jr nz,.slow
        call rt_fire
        ret z
        ; result
        ld hl,(rt_cnt)
        add hl,hl
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,de               ; *10
        add hl,hl               ; *20 ms
        ld (rt_cnt),hl
        ld de,(rt_best)
        push hl
        or a
        sbc hl,de
        pop hl
        jr nc,.nb
        ld (rt_best),hl
.nb:    ld c,68h
        ld hl,rt_ms
        call rt_res
        ld hl,(rt_cnt)
        ld de,0A0Ch
        ld a,(rt_pap)
        or 7
        ld c,a
        ld b,4
        call printnum
        ld hl,(rt_cnt)
        ld de,0B0Ch
        ld b,4
        call printnum
        ld hl,(rt_best)
        ld de,1214h
        ld c,46h
        ld b,4
        call printnum
        ld hl,sfx_eat
        jp sfx
.slow:  ld hl,rt_slow
        ld c,58h
        jr rt_res
.s2:    call rt_fire
        ret z
        jp rt_start

rt_res: push hl
        call rt_panel
        pop hl
        call rt_text
        ld a,2
        ld (rt_st),a
        ld hl,rt_again
        ld d,14
        ld a,(rt_pap)
        or 7
        ld c,a
        jp g_msgc
rt_again: DB "SPACE = GO AGAIN",0
