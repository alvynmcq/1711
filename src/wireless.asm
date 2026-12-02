; ============================================================
;  The wireless (stage 4, v1.1): the set's face, three dials (date,
;  time, place) and a row of name switches. O/P move between the
;  dials and along the names, Q/A turn a dial (held: it repeats,
;  faster after a while), SPACE switches a name on or off (four at
;  most), ENTER tunes, X leaves the set (the title).
;  A tuning that matches an echo exactly (the date, the time, the
;  place, and the people on: all of them, no one else) warms the set
;  up and returns that echo's chunk; anything else is static and the
;  needle drops. The set keeps its setting between tunings.
;  Tables: src/echoes.inc (scripts/echoes.py, from data/echoes.py).
; ============================================================
WL_RD   EQU 11              ; the dials' rows: date, time, place
WL_RN   EQU 15              ; the names: two rows of three
WL_RS   EQU 18              ; the signal
WL_BAR  EQU 9               ; its first cell, and how many
WL_BARN EQU 20
WL_BARP EQU 5049h           ; pixel line 0 of row 18, cell 9
WGRN    EQU 04h             ; a dial, a name switched off
WBGRN   EQU 44h             ; the chosen dial
WON     EQU 46h             ; a name switched on: lit, bright yellow
WL_MAX  EQU 4               ; names on at once

wireless:                   ; A = 1: the set as Ruth finds it.
        or a                ; Returns A = the chunk to load (0: the title)
        jr z,wl_go
        ld hl,wl_kp0        ; the tag's people and places
        ld de,wl_kp
        ld bc,6
        ldir
        ld hl,wl_set0       ; day, month, time, place
        ld de,wl_day
        ld bc,4
        ldir
        ld hl,wl_on         ; nobody on
        ld b,4
wl0:    ld (hl),0
        inc hl
        djnz wl0
        xor a
        ld (wl_cur),a
        ld (wl_top),a
wl_go:  call wl_lists
        call wl_screen
        ld a,0FFh           ; the key that brought us here is ignored
        ld (wl_held),a      ; until it is let go
wl_loop:
        halt
        call getkey
        or a
        jr nz,wl_key
        ld (wl_held),a      ; nothing held
        jr wl_loop
wl_key: ld hl,wl_held
        cp (hl)
        jr z,wl_hold
        ld b,a
        ld a,(hl)
        inc a
        jr z,wl_loop        ; 0FFh: still the key from before
        ld (hl),b           ; a new key: act now, repeat later
        ld a,14
        ld (wl_rep),a
        xor a
        ld (wl_nrep),a
        ld a,b
        jr wl_act
wl_hold:                    ; held: only Q and A repeat
        cp 'Q'
        jr z,wl_h1
        cp 'A'
        jr nz,wl_loop
wl_h1:  ld b,a
        ld hl,wl_rep
        dec (hl)
        jr nz,wl_loop
        ld hl,wl_nrep
        inc (hl)
        ld a,(hl)
        cp 12               ; every other frame, then every frame
        ld a,2
        jr c,wl_h2
        ld a,1
wl_h2:  ld (wl_rep),a
        ld a,b
wl_act: cp 'O'
        jp z,wl_left
        cp 'P'
        jp z,wl_right
        cp 'Q'
        jp z,wl_up
        cp 'A'
        jp z,wl_down
        cp ' '
        jp z,wl_switch
        cp 13
        jp z,wl_tune
        cp 'X'
        jr nz,wl_loop
        call wl_quiet
        xor a               ; X: the title
        ret

wl_ok:  call wl_show
        jp wl_loop
wl_okd: ld a,(wl_cur)        ; Q/A: that dial only (quick enough to repeat)
        call wl_dialn
        jp wl_loop

; ---- O, P: the dials, then along the names ----
wl_left:
        ld a,(wl_cur)
        or a
        jp z,wl_loop
        dec a
        jr wl_lr
wl_right:
        ld a,(wl_np)
        add a,2
        ld b,a
        ld a,(wl_cur)
        cp b
        jp nc,wl_loop
        inc a
wl_lr:  ld (wl_cur),a
        call wl_scroll
        jr wl_ok

; ---- Q, A: turn the chosen dial ----
wl_up:  ld a,(wl_cur)
        or a
        jr z,wl_dup
        dec a
        jr z,wl_tup
        dec a
        jp nz,wl_loop       ; a name: Q does nothing
        call wl_lpos        ; the place dial: the next place named
        inc a
        ld hl,wl_nl
        cp (hl)
        jr c,wl_lset
        xor a
        jr wl_lset
wl_down:
        ld a,(wl_cur)
        or a
        jr z,wl_ddn
        dec a
        jr z,wl_tdn
        dec a
        jp nz,wl_loop
        call wl_lpos
        or a
        jr nz,wl_ld1
        ld a,(wl_nl)
wl_ld1: dec a
wl_lset:
        ld e,a
        ld d,0
        ld hl,wl_llist
        add hl,de
        ld a,(hl)
        ld (wl_place),a
        jr wl_okd
wl_tup: ld a,(wl_time)      ; MORNING NOON EVENING NIGHT, round
        inc a
        jr wl_tset
wl_tdn: ld a,(wl_time)
        dec a
wl_tset:
        and 3
        ld (wl_time),a
        jr wl_okd
wl_dup: ld hl,wl_day        ; a day on; the month rolls over
        inc (hl)
        call wl_mlen
        cp (hl)
        jp nc,wl_okd
        ld a,(wl_mon)
        cp 6
        jr z,wl_dmax
        inc a
        ld (wl_mon),a
        ld (hl),1
        jp wl_okd
wl_dmax:
        dec (hl)            ; 31 MAR 1711: the dial's end
        call wl_click
        jp wl_okd
wl_ddn: ld hl,wl_day
        dec (hl)
        jp nz,wl_okd
        ld a,(wl_mon)
        or a
        jr z,wl_dmin
        dec a
        ld (wl_mon),a
        call wl_mlen
        ld (hl),a
        jp wl_okd
wl_dmin:
        inc (hl)            ; 1 SEP 1710: the other end
        call wl_click
        jp wl_okd

wl_mlen:                    ; A = the days in month wl_mon (keeps HL)
        push hl
        ld a,(wl_mon)
        ld e,a
        ld d,0
        ld hl,wl_mdays
        add hl,de
        ld a,(hl)
        pop hl
        ret

wl_lpos:                    ; A = where wl_place is in wl_llist
        ld a,(wl_place)
        ld hl,wl_llist
        ld b,0
wlp1:   cp (hl)
        jr z,wlp2
        inc hl
        inc b
        jr wlp1
wlp2:   ld a,b
        ret

; ---- SPACE: a name on or off ----
wl_switch:
        ld a,(wl_cur)
        sub 3
        jp c,wl_loop        ; on a dial: nothing
        ld e,a
        ld d,0
        ld hl,wl_plist
        add hl,de
        ld a,(hl)
        ld hl,wl_on
        call wl_bit
        ld c,a
        and (hl)
        jr z,wsw1
        ld a,c              ; on: off
        cpl
        and (hl)
        ld (hl),a
        jp wl_ok
wsw1:   push bc
        push hl
        call wl_count
        pop hl
        pop bc
        cp WL_MAX
        jr nc,wsw2
        ld a,c              ; off: on
        or (hl)
        ld (hl),a
        jp wl_ok
wsw2:   call wl_click       ; four on already
        jp wl_loop

wl_count:                   ; A = how many names are on
        ld hl,wl_on
        ld c,0
        ld d,4
wc1:    ld a,(hl)
        inc hl
wc2:    or a
        jr z,wc3
        inc c
        ld b,a
        dec a
        and b
        jr wc2
wc3:    dec d
        jr nz,wc1
        ld a,c
        ret

; ---- ENTER: tune ----
wl_tune:
        call wl_find
        jr c,wl_hit
        call wl_miss
        jp wl_loop
wl_hit: push hl
        call wl_warm
        pop hl
        ld de,8
        add hl,de
        ld a,(hl)           ; its chunk
        ld (wl_chk),a
        inc hl
        ld de,wl_kp         ; the names and places it adds to the dials
        ld b,6
wh1:    ld a,(de)
        or (hl)
        ld (de),a
        inc hl
        inc de
        djnz wh1
        ld a,(wl_chk)
        ret

wl_find:                    ; carry and HL = the echo the set is tuned to
        ld hl,wl_echo
wf1:    ld a,(hl)
        or a
        ret z               ; none (carry clear)
        push hl
        ld de,wl_day        ; day, month, time, place, the people on
        ld b,8
wf2:    ld a,(de)
        cp (hl)
        jr nz,wf3
        inc hl
        inc de
        djnz wf2
        pop hl
        scf
        ret
wf3:    pop hl
        ld de,WL_ESIZE
        add hl,de
        jr wf1

wl_miss:                    ; static, the needle flickers and drops
        ld hl,ay_static
        call aysnd
        ld b,36
wm1:    halt
        ld a,r
        and 7
        call wl_bar
        djnz wm1
        ld b,6
wm2:    halt
        halt
        halt
        ld a,b
        dec a
        call wl_bar
        djnz wm2
        ret

wl_warm:                    ; the set warms up: a rising hum, the needle up
        ld a,7
        ld e,3Eh
        call ayw
        ld b,0
wwm1:   ld a,b
        call wl_bar
        ld l,b              ; tone A: 300h - 32 x the level
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ex de,hl
        ld hl,0300h
        or a
        sbc hl,de
        ld a,0
        ld e,l
        call ayw
        ld a,1
        ld e,h
        call ayw
        ld a,b              ; louder as it warms
        srl a
        add a,3
        ld e,a
        ld a,8
        call ayw
        halt
        halt
        halt
        inc b
        ld a,b
        cp WL_BARN+1
        jr c,wwm1
        ld b,50
wwm2:   halt
        djnz wwm2
wl_quiet:
        ld a,8
        ld e,0
        jp ayw

ayw:    push bc             ; AY register A = E
        ld bc,0FFFDh
        out (c),a
        ld b,0BFh
        out (c),e
        pop bc
        ret

wl_click:
        ld hl,ay_click
        jp aysnd

; ---- the screen ----
wl_screen:
        ld a,WL_PIC
        call drawpic
        ld hl,wl_tag        ; the tag, then the labels and keys
        call wl_recs
        ld hl,wl_fixed
        call wl_recs
        xor a
        call wl_bar
wl_show:                    ; the dials and the names
        call wl_dials
        jp wl_names
wl_dials:
        xor a
        call wl_dialn
        ld a,1
        call wl_dialn
        ld a,2
wl_dialn:                   ; dial A (0 date, 1 time, 2 place), drawn
        or a
        jr nz,wdn1
        call wl_date
        xor a
        jr wdn3
wdn1:   dec a
        jr nz,wdn2
        ld a,(wl_time)
        ld hl,wl_tname
        call wl_ptr
        ld a,1
        jr wdn3
wdn2:   ld a,(wl_place)
        ld hl,wl_lname
        call wl_ptr
        ld a,2
wdn3:   ld b,a
        push af
        ld a,WL_RD
        add a,b
        ld b,a
        pop af
        jp wl_dial

wl_recs:                    ; textat records from HL until 0FFh
        ld a,(hl)
        cp 0FFh
        ret z
        call textat
        jr wl_recs

wl_bar:                     ; the signal at level A (0-20): lit segments
        push bc             ; solid, the rest a dotted line (keeps BC)
        ld c,a
        ld hl,ATTR+WL_RS*32+WL_BAR
        ld de,WL_BARP+200h  ; pixel line 2 of its first cell
        ld b,WL_BARN
wbr1:   ld a,c
        or a
        jr z,wbr2
        dec c
        ld (hl),WBGRN
        ld a,7Eh
        call wl_seg
        jr wbr3
wbr2:   ld (hl),WGRN
        xor a
        call wl_seg
        inc d
        inc d
        ld a,22h            ; at rest: a dot on line 4
        ld (de),a
        dec d
        dec d
wbr3:   inc e
        inc hl
        djnz wbr1
        pop bc
        ret

wl_seg: ld (de),a            ; pixel lines DE to DE+3 (down) = A
        inc d
        ld (de),a
        inc d
        ld (de),a
        inc d
        ld (de),a
        dec d
        dec d
        dec d
        ret

wl_dial:                    ; dial A's value HL at row B: "> value", lit if chosen
        ld c,a
        ld a,(wl_cur)
        cp c
        ld de,wl_vbuf
        ld a,' '
        ld c,WGRN
        jr nz,wdl1
        ld a,'>'
        ld c,WBGRN
wdl1:   ld (de),a
        inc de
        ld a,' '
        ld (de),a
        inc de
wdl2:   ld a,(hl)
        ld (de),a
        inc hl
        inc de
        or a
        jr nz,wdl2
        ld a,16
        ld (wl_w),a
        ld hl,wl_vbuf
        ld a,c
        ld c,7
        jp wl_txt

wl_names:                   ; two rows of three, from row wl_top
        ld a,(wl_top)
        ld c,a
        add a,a
        add a,c
        ld (wl_k),a
        ld a,WL_RN
        ld (wl_r),a
wn1:    ld a,2
        ld (wl_c),a
wn2:    call wl_name1
        ld hl,wl_k
        inc (hl)
        ld a,(wl_c)
        add a,9
        ld (wl_c),a
        cp 29
        jr c,wn2
        ld a,(wl_r)
        inc a
        ld (wl_r),a
        cp WL_RN+2
        jr c,wn1
        ret

wl_name1:                   ; the name in slot wl_k at wl_r, wl_c (or blank):
        ld a,11             ; bright if on, on green paper if chosen
        ld (wl_w),a
        ld a,(wl_k)
        ld e,a
        ld a,(wl_np)
        cp e
        ld hl,wl_none
        ld a,WGRN
        jr c,wn_put
        jr z,wn_put
        ld d,0
        ld hl,wl_plist
        add hl,de
        ld a,(hl)
        ld (wl_p),a
        ld hl,wl_on
        call wl_bit
        and (hl)
        ld c,WGRN
        jr z,wn3
        ld c,WON
wn3:    ld a,(wl_cur)
        sub 3
        jr c,wn4
        cp e
        jr nz,wn4
        ld a,c              ; chosen: on green paper, black ink if off,
        cp WON              ; a yellow box if on
        ld c,20h
        jr nz,wn4
        ld c,70h            ; on: black on bright yellow
wn4:    ld a,(wl_p)
        ld hl,wl_pname
        call wl_ptr
        ld a,c
wn_put: push af
        ld a,(wl_r)
        ld b,a
        ld a,(wl_c)
        ld c,a
        pop af
        jp wl_txt

wl_scroll:                  ; keep the chosen name's row on screen
        ld a,(wl_cur)
        sub 3
        ret c
        ld c,0
wsc1:   sub 3
        jr c,wsc2
        inc c
        jr wsc1
wsc2:   ld a,(wl_top)       ; C = its row
        cp c
        jr c,wsc3
        ld a,c              ; above the top: it is the top
        ld (wl_top),a
        ret
wsc3:   inc a
        cp c
        ret nc
        ld a,c              ; below: it is the second row
        dec a
        ld (wl_top),a
        ret

wl_txt:                     ; string HL at row B, col C in colour A,
        ld (c_attr),a       ; padded with spaces to (wl_w) characters
        ld a,b
        ld (c_row),a
        ld a,c
        ld (c_col),a
        ld de,wl_buf
        ld a,(wl_w)
        ld b,a
wt1:    ld a,(hl)
        or a
        jr z,wt2
        inc hl
        ld (de),a
        inc de
        djnz wt1
        jr wt3
wt2:    ld a,' '
wt2b:   ld (de),a
        inc de
        djnz wt2b
wt3:    xor a
        ld (de),a
        ld hl,wl_buf
        jp textraw

wl_date:                    ; HL = "28 FEB 1711" (wl_dbuf)
        ld hl,wl_dbuf
        ld a,(wl_day)
        ld b,'0'-1
wdt1:   inc b
        sub 10
        jr nc,wdt1
        add a,'0'+10
        ld c,a
        ld a,b
        cp '0'
        jr z,wdt2
        ld (hl),a
        inc hl
wdt2:   ld (hl),c
        inc hl
        ld (hl),' '
        inc hl
        ex de,hl
        ld a,(wl_mon)
        ld c,a
        add a,a
        add a,c
        ld c,a
        ld b,0
        ld hl,wl_mname
        add hl,bc
        ld bc,3
        ldir
        ex de,hl
        ld (hl),' '
        inc hl
        ld (hl),'1'
        inc hl
        ld (hl),'7'
        inc hl
        ld (hl),'1'
        inc hl
        ld a,(wl_mon)
        cp 4                ; SEP-DEC 1710, JAN-MAR 1711
        ld a,'0'
        jr c,wdt3
        inc a
wdt3:   ld (hl),a
        inc hl
        ld (hl),0
        ld hl,wl_dbuf
        ret

wl_lists:                   ; the names and places on the dials, in order
        ld hl,wl_kp
        ld de,wl_plist
        ld c,WL_NP
        call wl_list
        ld (wl_np),a
        ld hl,wl_kl
        ld de,wl_llist
        ld c,WL_NL
        call wl_list
        ld (wl_nl),a
        ret

wl_list:                    ; the bits set among the first C of mask HL,
        push de             ; as indices to DE; A = how many
        ld b,0
wli1:   ld a,b
        cp c
        jr nc,wli3
        push hl
        call wl_bit
        and (hl)
        pop hl
        jr z,wli2
        ld a,b
        ld (de),a
        inc de
wli2:   inc b
        jr wli1
wli3:   pop hl
        ex de,hl
        or a
        sbc hl,de
        ld a,l
        ret

wl_bit:                     ; bit A of the mask at HL: HL = its byte,
        push bc             ; A = the bit (keeps BC, DE)
        ld c,a
        rrca
        rrca
        rrca
        and 1Fh
        add a,l
        ld l,a
        jr nc,wb1
        inc h
wb1:    ld a,c
        and 7
        ld b,a
        ld a,1
        jr z,wb3
wb2:    add a,a
        djnz wb2
wb3:    pop bc
        ret

wl_ptr: add a,a             ; HL = the word A of table HL
        ld e,a
        ld d,0
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ret

; ---- text and sounds ----
wl_fixed:
        db WL_RD,2,WGRN,"DATE",0
        db WL_RD+1,2,WGRN,"TIME",0
        db WL_RD+2,2,WGRN,"PLACE",0
        db WL_RS,2,WGRN,"SIGNAL",0
        db 22,1,07h,"O P choose   Q A turn   SPACE on/off",0
        db 23,1,07h,"ENTER tune   X leave the set",0
        db 0FFh
wl_none: db 0
ay_static:  db 6,10h,7,37h,8,10h,11,5Ah,12,01h,13,0,0FFh   ; noise, dying away
ay_click:   db 0,40h,1,0,7,3Eh,8,10h,11,80h,12,0,13,0,0FFh

; ---- state: the set (kept between tunings) ----
wl_day:     db 0            ; these four and wl_on in this order
wl_mon:     db 0            ; (wl_find compares them with an echo)
wl_time:    db 0
wl_place:   db 0
wl_on:      ds 4            ; the names switched on
wl_kp:      ds 4            ; the names on the switches, then
wl_kl:      ds 2            ; the places on the dial (in this order)
wl_cur:     db 0            ; 0-2 a dial, 3 on the names
wl_top:     db 0            ; the first row of names shown
; ---- working ----
wl_np:      db 0
wl_plist:   ds 32
wl_nl:      db 0
wl_llist:   ds 16
wl_held:    db 0
wl_rep:     db 0
wl_nrep:    db 0
wl_chk:     db 0
wl_k:       db 0
wl_r:       db 0
wl_c:       db 0
wl_p:       db 0
wl_w:       db 0
wl_vbuf:    ds 20
wl_dbuf:    ds 12
wl_buf:     ds 44
