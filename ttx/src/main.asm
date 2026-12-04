; =============================================================================
;  CATFAX - a teletext service for the ZX Spectrum 128K
;  Written by Steve Broad for Mycat Software
; =============================================================================
        DEVICE ZXSPECTRUM128

VECJP   EQU 5D5Dh               ; IM2 jump (JP isr)
VECTAB  EQU 5E00h               ; 257 bytes of 5Dh
FONT    EQU 6000h               ; 2048 bytes, 256 glyphs
CHARS   EQU 6800h               ; page buffer: 768 chars
ATTRS   EQU 6B00h               ;              768 attributes
ROWFL   EQU 6E00h               ;              24 row flags (0 normal,1 dh top,2 dh bottom)
TUNEBUF EQU 6E20h               ; decompressed current tune (up to 1K)
GRAM    EQU 7220h               ; 2K scratch for games
CODE    EQU 7A20h

; key codes = row*8 + bit
K_CAPS EQU 0
K_Z EQU 1
K_X EQU 2
K_C EQU 3
K_V EQU 4
K_A EQU 8
K_S EQU 9
K_D EQU 10
K_F EQU 11
K_G EQU 12
K_Q EQU 16
K_W EQU 17
K_E EQU 18
K_R EQU 19
K_T EQU 20
K_1 EQU 24
K_2 EQU 25
K_3 EQU 26
K_4 EQU 27
K_5 EQU 28
K_0 EQU 32
K_9 EQU 33
K_8 EQU 34
K_7 EQU 35
K_6 EQU 36
K_P EQU 40
K_O EQU 41
K_I EQU 42
K_U EQU 43
K_Y EQU 44
K_ENT EQU 48
K_L EQU 49
K_K EQU 50
K_J EQU 51
K_H EQU 52
K_SP EQU 56
K_SYM EQU 57
K_M EQU 58
K_N EQU 59
K_B EQU 60

        ORG FONT
        INCBIN "../build/font.bin"

        ORG CODE
start:
        di
        ld sp,6000h
        ld a,10h
        ld (curport),a
        ld bc,7FFDh
        out (c),a
        ld hl,VECTAB
        ld (hl),5Dh
        ld de,VECTAB+1
        ld bc,256
        ldir
        ld a,0C3h
        ld (VECJP),a
        ld hl,isr
        ld (VECJP+1),hl
        ld a,5Eh
        ld i,a
        im 2
        xor a
        out (0FEh),a
        call ay_silence
        call cls
        ei
        ld a,1
        call play_tune
        call setup
        ld hl,0100h
        call load_page
mainloop:
        halt
        call readkeys
        call clock_tick
        call input
        call search_tick
        call subpage_tick
        call game_tick
        call flash_tick
        jr mainloop

; -----------------------------------------------------------------------------
isr:
        push af
        push bc
        push de
        push hl
        push ix
        ld hl,(frames)
        inc hl
        ld (frames),hl
        ld a,(flcnt)
        inc a
        cp 50
        jr c,.fc
        xor a
.fc:    ld (flcnt),a
        call music_tick
        pop ix
        pop hl
        pop de
        pop bc
        pop af
        ei
        reti

; -----------------------------------------------------------------------------
cls:
        ld hl,4000h
        ld de,4001h
        ld bc,6144
        ld (hl),0
        ldir
        ld (hl),47h
        ld bc,767
        ldir
        ret

; page a bank in at C000h: A = bank
setbank:
        push bc
        ld b,a
        ld a,(curport)
        and 0F8h
        or b
        ld (curport),a
        ld bc,7FFDh
        out (c),a
        pop bc
        ret

; -----------------------------------------------------------------------------
; keyboard
readkeys:
        ld hl,keys
        ld de,prevkeys
        ld bc,8
        ldir
        ld hl,keys
        ld bc,0FEFEh
.rk:    in a,(c)
        cpl
        and 1Fh
        ld (hl),a
        inc hl
        rlc b
        jr c,.rk
        ret

; A = key code -> NZ if held
keyheld:
        push hl
        push bc
        call keyrow
        ld a,(hl)
        jr keybit
; A = key code -> NZ if newly pressed this frame
keynew:
        push hl
        push bc
        call keyrow
        push hl
        ld a,l
        add a,8
        ld l,a
        jr nc,.k1
        inc h
.k1:    ld a,(hl)
        cpl
        pop hl
        and (hl)
keybit: inc b
.sh:    dec b
        jr z,.t
        rrca
        jr .sh
.t:     and 1
        pop bc
        pop hl
        ret
keyrow: ld c,a
        and 7
        ld b,a
        ld a,c
        rrca
        rrca
        rrca
        and 7
        ld hl,keys
        add a,l
        ld l,a
        ret nc
        inc h
        ret

; any key held? -> NZ
anykey:
        ld hl,keys
        ld b,8
        xor a
.ak:    or (hl)
        inc hl
        djnz .ak
        or a
        ret

; -----------------------------------------------------------------------------
; cell drawing.  D=row E=col
cellidx:                        ; -> HL = offset 0..767, keeps DE
        ld a,d
        rrca
        rrca
        rrca
        ld l,a
        and 3
        ld h,a
        ld a,l
        and 0E0h
        or e
        ld l,a
        ret

drawcell:
        push de
        push bc
        ld a,d
        add a,low ROWFL
        ld l,a
        ld h,high ROWFL
        ld a,(hl)
        ld (dcmode),a
        call cellidx
        push hl
        ld a,h
        add a,high ATTRS
        ld h,a
        ld c,(hl)
        ld a,(reveal)
        or a
        jr z,.nr
        ld a,c
        and 7
        ld b,a
        ld a,c
        rrca
        rrca
        rrca
        and 7
        cp b
        jr nz,.nr
        ld a,c
        xor 7
        ld c,a
.nr:    pop hl
        ld a,h
        add a,58h
        ld d,a
        ld e,l
        ld a,c
        call flattr
        ld (de),a
        ld a,h
        add a,a
        add a,a
        add a,a
        add a,40h
        ld d,a                  ; DE = screen address
        ld a,h
        add a,high CHARS
        ld h,a
        ld l,(hl)
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld bc,FONT
        add hl,bc
        ld a,(dcmode)
        or a
        jr nz,.dbl
        REPT 7
        ld a,(hl)
        ld (de),a
        inc hl
        inc d
        ENDR
        ld a,(hl)
        ld (de),a
        pop bc
        pop de
        ret
.dbl:   cp 1
        jr z,.top
        ld bc,4
        add hl,bc
.top:   ld b,4
.l2:    ld a,(hl)
        ld (de),a
        inc d
        ld (de),a
        inc d
        inc hl
        djnz .l2
        pop bc
        pop de
        ret

; put char A with attr C at D,E (buffer + screen)
putcell:
        push hl
        push af
        call cellidx
        ld a,h
        add a,high CHARS
        ld h,a
        pop af
        ld (hl),a
        ld a,h
        add a,3
        ld h,a
        ld (hl),c
        call drawcell
        pop hl
        ret

; read cell D,E -> A = char, C = attr
getcell:
        push hl
        call cellidx
        ld a,h
        add a,high ATTRS
        ld h,a
        ld c,(hl)
        sub 3
        ld h,a
        ld a,(hl)
        pop hl
        ret

; print 0-terminated string HL at D,E with attr C
print:
        ld a,(hl)
        or a
        ret z
        call putcell
        inc hl
        inc e
        jr print

; draw rows D..B-1 (all 32 columns)
drawrows:
.r:     ld e,0
.c:     call drawcell
        inc e
        ld a,e
        cp 32
        jr nz,.c
        inc d
        ld a,d
        cp b
        jr nz,.r
        ret

drawpage:
        ld d,0
        ld b,24
        jr drawrows

; fill rect: D,E top-left, B rows, H cols, A char, C attr
fillrect:
        ld (fillch),a
.r:     push de
        push hl
.c:     ld a,(fillch)
        call putcell
        inc e
        dec h
        jr nz,.c
        pop hl
        pop de
        inc d
        djnz .r
        ret

; print HL as decimal, B digits (1..5), at D,E attr C
printnum:
        push de
        push bc
        ld de,numbuf
        ld bc,-10000
        call .dig
        ld bc,-1000
        call .dig
        ld bc,-100
        call .dig
        ld bc,-10
        call .dig
        ld a,l
        add a,'0'
        ld (de),a
        pop bc
        pop de
        ld a,5
        sub b
        ld hl,numbuf
        add a,l
        ld l,a
        jr nc,.p
        inc h
.p:     ld a,(hl)
        call putcell
        inc hl
        inc e
        djnz .p
        ret
.dig:   ld a,'0'-1
.d1:    inc a
        add hl,bc
        jr c,.d1
        sbc hl,bc
        ld (de),a
        inc de
        ret

; random -> A
rand:
        push hl
        ld hl,(seed)
        ld a,h
        rra
        ld a,l
        rra
        xor h
        ld h,a
        ld a,l
        rra
        ld a,h
        rra
        xor l
        ld l,a
        xor h
        ld h,a
        ld (seed),hl
        ld a,r
        xor l
        pop hl
        ret

; -----------------------------------------------------------------------------
; header row:  P100 CATFAX 100 Fri 04 17:00/00
hdr_full:
        ld hl,hdrtext
        ld de,0
        ld c,47h
.l:     ld a,(hl)
        or a
        jr z,.done
        call putcell
        inc hl
        inc e
        jr .l
.done:  call hdr_entry
        call hdr_roll
        call hdr_hold
        jp draw_clock

hdr_entry:                      ; cols 1-3 = entry digits
        ld hl,entrybuf
        ld de,1
        ld c,47h
        ld b,3
.l:     ld a,(hl)
        call putcell
        inc hl
        inc e
        djnz .l
        ret

hdr_roll:                       ; cols 12-14 = page number (rollnum BCD)
        ld hl,(rollnum)
        ld de,12
        ld c,47h
        jp bcd3

; print BCD word HL (3 digits) at D,E attr C
bcd3:   ld a,h
        and 0Fh
        add a,'0'
        call putcell
        inc e
        ld a,l
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,'0'
        call putcell
        inc e
        ld a,l
        and 0Fh
        add a,'0'
        jp putcell

hdr_hold:
        ld hl,hdrday
        ld c,47h
        ld a,(hold)
        or a
        jr z,.n
        ld hl,hdrhold
        ld c,0D6h               ; flashing red on yellow... bright, flash
.n:     ld de,16
        jp print

draw_clock:
        ld de,23
        ld c,46h
        ld a,(hours)
        call bcd2
        ld a,':'
        call putcell
        inc e
        ld a,(mins)
        call bcd2
        ld a,'/'
        call putcell
        inc e
        ld a,(secs)
bcd2:   push af
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,'0'
        call putcell
        inc e
        pop af
        and 0Fh
        add a,'0'
        call putcell
        inc e
        ret

clock_tick:
        ld hl,(frames)
        ld de,(lastsec)
        or a
        sbc hl,de
        ld a,h
        or a
        jr nz,.inc
        ld a,l
        cp 50
        ret c
.inc:   ld hl,(lastsec)
        ld de,50
        add hl,de
        ld (lastsec),hl
        ld a,(secs)
        add a,1
        daa
        cp 60h
        jr c,.s
        xor a
        ld (secs),a
        ld a,(mins)
        add a,1
        daa
        cp 60h
        jr c,.m
        xor a
        ld (mins),a
        ld a,(hours)
        add a,1
        daa
        cp 24h
        jr c,.h
        call date_next
        xor a
.h:     ld (hours),a
        jr .d
.m:     ld (mins),a
        jr .d
.s:     ld (secs),a
.d:     jp draw_clock

; -----------------------------------------------------------------------------
; input handling
digitkeys:
        DB K_0,K_1,K_2,K_3,K_4,K_5,K_6,K_7,K_8,K_9

input:
        ld a,(gstate)
        cp 1
        jr nz,.dok
        ld a,(gameid)
        cp 16
        jr nc,.nodig
.dok:   ld hl,digitkeys
        ld b,0
.dk:    ld a,(hl)
        call keynew
        jp nz,.digit
        inc hl
        inc b
        ld a,b
        cp 10
        jr nz,.dk
.nodig: ; fastext
        ld a,K_R
        call keynew
        ld b,0
        jp nz,.fast
        ld a,K_G
        call keynew
        ld b,2
        jp nz,.fast
        ld a,K_Y
        call keynew
        ld b,4
        jp nz,.fast
        ld a,K_C
        call keynew
        ld b,6
        jp nz,.fast
        ld a,K_I
        call keynew
        jr z,.ni
        ld hl,0100h
        jp start_search
.ni:    ld a,K_H
        call keynew
        jr z,.nh
        ld a,(hold)
        xor 1
        ld (hold),a
        jp hdr_hold
.nh:    ld a,K_X
        call keynew
        jr z,.nx
        ld a,(reveal)
        xor 1
        ld (reveal),a
        ld d,1
        ld b,24
        jp drawrows
.nx:    ld a,K_N
        call keynew
        jr z,.nb
        ld a,(gameid)
        or a
        ret nz
        call sethold
        jp next_sub
.nb:    ld a,K_B
        call keynew
        jr z,.nn
        ld a,(gameid)
        or a
        ret nz
        call sethold
        jp prev_sub
.nn:    ld a,K_S
        call keynew
        ret z
        ld a,(mute)
        xor 1
        ld (mute),a
        ret
.fast:  ld hl,(curdir)
        ld a,h
        or l
        ret z
        ld a,b
        add a,8
        add a,l
        ld l,a
        jr nc,.f1
        inc h
.f1:    ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        or h
        ret z
        ld a,10
        jr start_search_t
.digit: ; B = digit value
        ld a,(entrycnt)
        or a
        jr nz,.d1
        ld a,'-'
        ld (entrybuf),a
        ld (entrybuf+1),a
        ld (entrybuf+2),a
.d1:    ld a,(entrycnt)
        ld hl,entrybuf
        add a,l
        ld l,a
        jr nc,.d2
        inc h
.d2:    ld a,b
        add a,'0'
        ld (hl),a
        ld a,(entrycnt)
        inc a
        ld (entrycnt),a
        cp 3
        jp nz,hdr_entry
        xor a
        ld (entrycnt),a
        call hdr_entry
        ; build BCD target
        ld a,(entrybuf)
        sub '0'
        ld h,a
        ld a,(entrybuf+1)
        sub '0'
        add a,a
        add a,a
        add a,a
        add a,a
        ld l,a
        ld a,(entrybuf+2)
        sub '0'
        or l
        ld l,a
; HL = BCD page
start_search:
        call rand
        and 31
        add a,30
start_search_t:
        ld (searchtimer),a
        ld (target),hl
        ld a,1
        ld (searching),a
        xor a
        ld (carousel),a
        ; show target in entry field
        push hl
        ld a,h
        add a,'0'
        ld (entrybuf),a
        ld a,l
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,'0'
        ld (entrybuf+1),a
        ld a,l
        and 0Fh
        add a,'0'
        ld (entrybuf+2),a
        pop hl
        jp hdr_entry

search_tick:
        ld a,(searching)
        or a
        ret z
        ; roll the header through the directory
        ld a,(frames)
        and 1
        jr nz,.t
        ld hl,(rollptr)
        ld de,16
        add hl,de
        ld de,dirend
        push hl
        or a
        sbc hl,de
        pop hl
        jr c,.ok
        ld hl,directory
.ok:    ld (rollptr),hl
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld (rollnum),hl
        call hdr_roll
.t:     ld a,(searchtimer)
        or a
        jr z,.look
        dec a
        ld (searchtimer),a
        ret
.look:  ld hl,(target)
        call finddir
        ret z                   ; not found: keep rolling
        xor a
        ld (searching),a
        ld hl,(target)
        jp load_page

; HL = BCD page -> NZ and HL = entry if found
finddir:
        ex de,hl
        ld hl,directory
        ld bc,(dircount)
.f:     ld a,(hl)
        cp e
        jr nz,.n
        inc hl
        ld a,(hl)
        dec hl
        cp d
        jr nz,.n
        or 1
        ret
.n:     push bc
        ld bc,16
        add hl,bc
        pop bc
        dec bc
        ld a,b
        or c
        jr nz,.f
        ret                     ; Z

; -----------------------------------------------------------------------------
; load page HL (BCD). Directory entry:
;  +0 num(2) +2 firstblob(2) +4 nsub +5 tune +6 game +7 flags +8 links(4x2)
load_page:
        push hl
        call finddir
        pop de
        ret z
        ld (curdir),hl
        ld (rollnum),de
        push hl
        call game_stop
        pop hl
        xor a
        ld (subpage),a
        ld (reveal),a
        ld (hold),a
        ld (entrycnt),a
        ld hl,0
        ld (subtimer),hl
        ; entry field shows page
        ld hl,(rollnum)
        call start_search_t_show
        call load_sub
        ; carousel?
        ld ix,(curdir)
        ld a,(carousel)
        or a
        jr nz,.nocar            ; already in carousel: keep tune
        ld a,(ix+7)
        and 1
        jr z,.tune
        ld a,1
        ld (carousel),a
        xor a
        ld (caridx),a
        ld hl,0
        ld (cartimer),hl
.tune:  ld a,(ix+5)
        call play_tune
.nocar: ld ix,(curdir)
        ld a,(ix+6)
        ld (gameid),a
        or a
        ret z
        jp game_start

start_search_t_show:
        ld a,h
        add a,'0'
        ld (entrybuf),a
        ld a,l
        rrca
        rrca
        rrca
        rrca
        and 0Fh
        add a,'0'
        ld (entrybuf+1),a
        ld a,l
        and 0Fh
        add a,'0'
        ld (entrybuf+2),a
        ret

; decompress subpage (subpage) of current dir entry and draw it
load_sub:
        ld ix,(curdir)
        ld l,(ix+2)
        ld h,(ix+3)
        push hl                 ; base blob index
        ld a,(subpage)
        ld e,a
        ld d,0
        add hl,de
        call blobptr
        bit 7,(hl)
        jr z,.plain
        ex (sp),hl              ; delta: base first, then XOR the delta over it
        call blobptr
        ld de,CHARS
        call unblob
        pop hl
        ld de,GRAM
        call unblob
        ld hl,GRAM
        ld de,CHARS
        ld bc,1560
.x:     ld a,(de)
        xor (hl)
        ld (de),a
        inc hl
        inc de
        dec bc
        ld a,b
        or c
        jr nz,.x
        jr .drawn
.plain: pop de
        ld de,CHARS
        call unblob
.drawn: call hdr_full
        call drawpage
        jp dyn_hook

; HL = blob index -> HL = blobtab entry
blobptr:
        ld d,h
        ld e,l
        add hl,hl
        add hl,de
        ld de,blobtab
        add hl,de
        ret
; HL = blobtab entry, DE = destination
unblob: ld a,(hl)
        and 7
        inc hl
        ld c,(hl)
        inc hl
        ld b,(hl)
        call setbank
        ld h,b
        ld l,c
        jp dzx0_standard

sethold:
        ld ix,(curdir)
        ld a,(ix+4)
        cp 2
        ret c
        ld a,1
        ld (hold),a
        jp hdr_hold

prev_sub:
        ld ix,(curdir)
        ld a,(ix+4)
        cp 2
        ret c
        ld a,(subpage)
        or a
        jr nz,.p
        ld a,(ix+4)
.p:     dec a
        ld (subpage),a
        ld hl,0
        ld (subtimer),hl
        jp load_sub

next_sub:
        ld ix,(curdir)
        ld a,(ix+4)
        cp 2
        ret c
        ld b,a
        ld a,(subpage)
        inc a
        cp b
        jr c,.s
        xor a
.s:     ld (subpage),a
        ld hl,0
        ld (subtimer),hl
        jp load_sub

subpage_tick:
        ld a,(searching)
        or a
        ret nz
        ld a,(carousel)
        or a
        jr nz,.car
        ld a,(hold)
        or a
        ret nz
        ld a,(gameid)
        or a
        ret nz
        ld hl,(subtimer)
        inc hl
        ld (subtimer),hl
        ld de,-400
        add hl,de
        ret nc
        jp next_sub
.car:   ld a,(hold)
        or a
        ret nz
        ld hl,(cartimer)
        inc hl
        ld (cartimer),hl
        ld de,-450
        add hl,de
        ret nc
        ld hl,0
        ld (cartimer),hl
        ld a,(caridx)
        ld l,a
        ld h,0
        add hl,hl
        ld de,carlist
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        or h
        jr nz,.go
        xor a
        ld (caridx),a
        ld hl,(carlist)
.go:    ld a,(caridx)
        inc a
        ld (caridx),a
        jp load_page

; -----------------------------------------------------------------------------
; music
; play tune A (0 = keep, FFh = silence)
play_tune:
        or a
        ret z
        ld b,a
        ld a,(curtune)
        cp b
        ret z
        ld a,b
        ld (curtune),a
        xor a
        ld (musicon),a
        call ay_silence
        ld a,b
        cp 0FFh
        ret z
        ; tune blob index
        dec a
        ld l,a
        ld h,0
        add hl,hl
        ld de,tunetab
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a                  ; blob index
        ld d,h
        ld e,l
        add hl,hl
        add hl,de
        ld de,blobtab
        add hl,de
        ld a,(hl)
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        call setbank
        ex de,hl
        ld de,TUNEBUF
        call dzx0_standard
        ; init channels
        ld ix,chans
        ld hl,TUNEBUF
        ld b,3
.ic:    ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push hl
        ld hl,TUNEBUF
        add hl,de
        ld (ix+0),l
        ld (ix+1),h
        ld (ix+10),l
        ld (ix+11),h
        ld (ix+2),1
        ld (ix+4),1
        ld (ix+5),0
        ld hl,env_silent
        ld (ix+6),l
        ld (ix+7),h
        ld (ix+8),l
        ld (ix+9),h
        ld de,16
        add ix,de
        pop hl
        djnz .ic
        ld a,1
        ld (musicon),a
        ret

ay_silence:
        ld a,7
        ld e,3Fh
        call ay_out
        ld a,8
        ld e,0
        call ay_out
        ld a,9
        call ay_out
        ld a,10
        jp ay_out

ay_out:                         ; A = reg, E = value
        push bc
        ld bc,0FFFDh
        out (c),a
        ld b,0BFh
        out (c),e
        pop bc
        ret

; channel struct (16 bytes):
; +0,1 ptr +2 counter +4 duration +5 note +6,7 envptr +8,9 inststart +10,11 loop
; +12 vol +13 mix bits +14,15 period
music_tick:
        ld a,(musicon)
        or a
        jr z,.sfxonly
        ld ix,chans
        call chan_tick
        ld ix,chans+16
        call chan_tick
        ld ix,chans+32
        call chan_tick
        jr .out
.sfxonly:
        ld a,(sfxlen)
        or a
        ret z
        xor a
        ld (chans+12),a
        ld (chans+28),a
        ld (chans+44),a
        ld a,3Fh
        ld (chans+13),a
        ld (chans+29),a
        ld (chans+45),a
.out:   ; sound effect overrides channel C
        ld a,(sfxlen)
        or a
        jr z,.nosfx
        ld hl,(sfxptr)
        ld a,(hl)
        cp 0FFh
        jr nz,.sf
        xor a
        ld (sfxlen),a
        jr .nosfx
.sf:    ld c,a
        and 0Fh
        ld (chans+44),a
        ld a,c
        and 30h
        ld (chans+45),a         ; bit4 noise on, bit5 tone off (shifted later)
        inc hl
        ld a,(hl)
        ld (chans+46),a
        inc hl
        ld a,(hl)
        ld (chans+47),a
        inc hl
        ld (sfxptr),hl
        ld a,(chans+46)
        ld (noiseper),a
.nosfx:
        ; mixer: bit set = off. tone bits 0-2, noise bits 3-5
        ld c,3Fh
        ld a,(chans+13)
        bit 5,a
        jr nz,.a1
        res 0,c
.a1:    bit 4,a
        jr z,.a2
        res 3,c
.a2:    ld a,(chans+29)
        bit 5,a
        jr nz,.b1
        res 1,c
.b1:    bit 4,a
        jr z,.b2
        res 4,c
.b2:    ld a,(chans+45)
        bit 5,a
        jr nz,.c1
        res 2,c
.c1:    bit 4,a
        jr z,.c2
        res 5,c
.c2:    ld a,7
        ld e,c
        call ay_out
        ld hl,chans+14
        xor a
        call .per
        ld hl,chans+30
        ld a,2
        call .per
        ld hl,chans+46
        ld a,4
        call .per
        ld a,(noiseper)
        and 1Fh
        ld e,a
        ld a,6
        call ay_out
        ld a,(mute)
        or a
        ld b,0
        jr nz,.mv
        ld b,0Fh
.mv:    ld a,(chans+12)
        and b
        ld e,a
        ld a,8
        call ay_out
        ld a,(chans+28)
        and b
        ld e,a
        ld a,9
        call ay_out
        ld a,(chans+44)
        and b
        ld e,a
        ld a,10
        jp ay_out
.per:   ld e,(hl)
        call ay_out
        inc a
        inc hl
        ld e,(hl)
        jp ay_out

chan_tick:
        dec (ix+2)
        jr nz,.env
.rd:    ld l,(ix+0)
        ld h,(ix+1)
.ev:    ld a,(hl)
        inc hl
        cp 7Fh
        jr z,.tie
        cp 80h
        jr c,.note
        cp 0C0h
        jr c,.dur
        cp 0FFh
        jr z,.loop
        and 1Fh                 ; instrument
        push hl
        add a,a
        ld l,a
        ld h,0
        ld de,insttab
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld (ix+8),a
        ld (ix+9),h
        pop hl
        jr .ev
.loop:  ld l,(ix+10)
        ld h,(ix+11)
        jr .ev
.dur:   and 3Fh
        inc a
        ld (ix+4),a
        jr .ev
.tie:   ld (ix+0),l
        ld (ix+1),h
        ld a,(ix+4)
        ld (ix+2),a
        jr .env
.note:  ld (ix+0),l
        ld (ix+1),h
        ld (ix+5),a
        ld a,(ix+4)
        ld (ix+2),a
        ld a,(ix+5)
        or a
        ld hl,env_silent
        jr z,.setenv
        ld l,(ix+8)
        ld h,(ix+9)
.setenv:
        ld (ix+6),l
        ld (ix+7),h
.env:   ld l,(ix+6)
        ld h,(ix+7)
.e1:    ld a,(hl)
        cp 80h
        jr nz,.e2
        dec hl                  ; hold: step back to previous entry
        dec hl
        ld (ix+6),l
        ld (ix+7),h
        jr .e1
.e2:    cp 81h
        jr nz,.e3
        inc hl
        ld a,(hl)               ; loop back n entries
        dec hl
        add a,a
        ld e,a
        ld d,0
        or a
        sbc hl,de
        ld (ix+6),l
        ld (ix+7),h
        jr .e1
.e3:    ld c,a                  ; vol | flags
        inc hl
        ld b,(hl)               ; pitch offset
        inc hl
        ld (ix+6),l
        ld (ix+7),h
        ld a,c
        and 0Fh
        ld (ix+12),a
        ld a,c
        and 30h
        ld (ix+13),a
        ld a,(ix+5)
        bit 4,c
        jr z,.tone
        ; noise: period from note number + offset
        add a,b
        ld (noiseper),a
        bit 5,c
        ret nz
        ld a,(ix+5)
.tone:  add a,b
        cp 96
        jr c,.t1
        ld a,95
.t1:    add a,a
        ld l,a
        ld h,0
        ld de,periods
        add hl,de
        ld a,(hl)
        ld (ix+14),a
        inc hl
        ld a,(hl)
        ld (ix+15),a
        ret

; HL = sfx data (vol|flags, period lo, period hi)... FFh
sfx:
        ld (sfxptr),hl
        ld a,1
        ld (sfxlen),a
        ret

env_silent:
        DB 0,0,80h,0

; -----------------------------------------------------------------------------
; games
game_start:                     ; A = game id (1..)
        dec a
        add a,a
        add a,a
        ld l,a
        ld h,0
        ld de,gametab
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (gstartp),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (gametickp),de
        xor a
        ld (gstate),a
        ret

game_tick:
        ld a,(gameid)
        or a
        ret z
        ld a,(gstate)
        cp 1
        jr nz,.wait
        ld hl,(gametickp)
        jp (hl)
.wait:  ld a,K_SP
        call keynew
        jr nz,.go
        ld a,K_M
        call keynew
        ret z
.go:    ld a,(gstate)
        cp 2
        call z,load_sub         ; replay: redraw the page to clear leftovers
        ld a,1
        ld (gstate),a
        ld hl,(gstartp)
        jp (hl)

game_stop:
        xor a
        ld (gameid),a
        ld (sfxlen),a
        ret

        INCLUDE "dzx0_standard.asm"
        INCLUDE "games.asm"
        INCLUDE "dyn.asm"
        INCLUDE "../build/music_data.asm"
        INCLUDE "../build/dir.asm"

; -----------------------------------------------------------------------------
; variables
hdrtext: DB "P100 CATFAX 100 Fri 04 17:00/00 ",0
hdrday:  DB "Fri 04",0
hdrhold: DB " HOLD ",0
frames:  DW 0
lastsec: DW 0
secs:    DB 0
mins:    DB 0
hours:   DB 17h
curport: DB 10h
keys:    DS 8
prevkeys: DS 8
dcmode:  DB 0
fillch:  DB 0
reveal:  DB 0
hold:    DB 0
mute:    DB 0
entrycnt: DB 0
entrybuf: DB "100"
numbuf:  DS 5
seed:    DW 0ACE1h
target:  DW 0100h
rollnum: DW 0100h
rollptr: DW directory
searching: DB 0
searchtimer: DB 0
curdir:  DW 0
subpage: DB 0
subtimer: DW 0
carousel: DB 0
caridx:  DB 0
cartimer: DW 0
gameid:  DB 0
gametickp: DW 0
gstartp: DW 0
gstate:  DB 0
curtune: DB 0
musicon: DB 0
noiseper: DB 0
sfxptr:  DW 0
sfxlen:  DB 0
chans:   DS 48
code_end:
        ASSERT code_end <= 0C000h
        DISPLAY "code end: ",/H,code_end
        ORG 5B00h
        INCLUDE "lowdata.asm"
low_end:
        ASSERT low_end <= VECJP
        DISPLAY "low end: ",/H,low_end

        INCLUDE "../build/banks.asm"

        PAGE 0
        SAVESNA "../build/catfax.sna",start
