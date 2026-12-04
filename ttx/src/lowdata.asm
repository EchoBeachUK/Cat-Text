su_pos: DB 9,12, 9,13, 9,15, 9,16, 9,18, 9,19, 9,20, 9,21
        DB 12,12, 12,13, 12,15, 12,16
su_buf: DB "041220261700"
su_cur: DB 0
su_text:
        DB 2,1,4Eh, "CATFAX      SET THE CLOCK",0
        DB 3,1,4Eh, "CATFAX      SET THE CLOCK",0
        DB 6,1,47h, "Type the date and time, then",0
        DB 7,1,47h, "press ENTER to start CATFAX.",0
        DB 9,5,45h, "DATE",0
        DB 9,14,47h, "/",0
        DB 9,17,47h, "/",0
        DB 12,5,45h, "TIME",0
        DB 12,14,47h, ":",0
        DB 14,5,44h, "O and P move the cursor",0
        DB 16,1,46h, "KEYS ONCE YOU ARE IN",0
        DB 17,1,47h, "0-9 page    R G Y C links",0
        DB 18,1,47h, "H hold    N B next/back screen",0
        DB 19,1,47h, "X reveal  S sound   I index",0
        DB 20,1,47h, "SPACE starts a game on a page",0
        DB 22,1,43h, "Steve Broad / Mycat Software",0
        DB 0FFh

; variables
dday:   DB 4
dmon:   DB 12
dyear:  DW 2026
wday:   DB 5
doy:    DW 338
qz_pool: DW 0
qz_n:   DB 0
qz_num: DB 0
qz_ans: DB 0
qz_t:   DB 0
flcnt:  DB 0
flphase: DB 0
strbuf: DS 34
