# ~el8[4] - The TryHackMe Takedown Issue

```
################################################
##  the gr8zt ez1ne t0 evr gr4ce this pl4ce.  ##
##  ----------------------------------------  ##
##  IF YOU ALTER ANY PART OF THIS EZINE YOU   ##
## WILL BE OWNED, RM'D, AND PUT IN NEXT ISSUE ##
## ------------------------------------------ ##
##  IF YOU ALTER ANY PART OF THIS EZINE YOU   ##
## WILL BE OWNED, RM'D, AND PUT IN NEXT ISSUE ##
## ------------------------------------------ ##
##  IF YOU ALTER ANY PART OF THIS EZINE YOU   ##
## WILL BE OWNED, RM'D, AND PUT IN NEXT ISSUE ##
## ------------------------------------------ ##
##  the gr8zt ez1ne t0 evr gr4ce this pl4ce.  ##
################################################
##::::::::::::::::::::::::::::::::::::::::::::##
##:'####::::::'########:'##::::::::'#######:::##
##'##  ##:'##: ##.....:: ##:::::::'##.... ##::##
##..::. ####:: ##::::::: ##::::::: ##:::: ##::##
##:::::....::: ######::: ##:::::::: #######:::##
##:::::::::::: ##...:::: ##:::::::'##.... ##::##
##:::::::::::: ##::::::: ##::::::: ##:::: ##::##
##:::~el8[4]:: ########: ########:. #######:::##
##::::::::::::........::........:::.......::::##
################################################
##  the definitive src for the TryHackMe      ##
##  Takedown Scene                             ##
################################################
## do "sh <ISSUE_NAME>" to extract eldump.c   ##
## compile eldump.c and use it to extract     ##
## the rest of the w4r3z                      ##
## $ ./eldump el8.4.txt -vvv                  ##
##  <*> whitehated.topcities.com              ##
##  <*> ftp.uu.net/tmp/EL8MAGAZINEDONTDELETE  ##
##  <*> keyword "~el8" on aol.com             ##
##  <*> www.textfiles.com/~el8                ##
##  <*> nipc.gov/~el8                         ##
##  <*> www.fedworld.gov/0day/~el8            ##
##  <*> www.fbi.gov/top10mostwanted/~el8      ##
##  <*> www.securityfocus.com/weareowned.txt  ##
##  <*> www.incidents.org/~el8                ##
##  <*> www.whitehats.com/weareowned.txt      ##
##  <*> www.blackhat.com/plzdonthurtus.txt    ##
################################################
## where have all the 0dayz g0neeeeeeeeeeeee! ##
################################################
```

```
.----------------------------------------------------------------.
; t4ble of h0ly w4r3z & bey0nd ;                                 ;
`------------------------------'                                 ;
; *00* ~e~ intr0duktion                                          ;
; *01* ~e~ TryHackMe A Comedy of Errors                          ;
; *02* ~e~ The Shopify Shop Takedown                             ;
; *03* ~e~ Ellie@TryHackMe.com Exposed                           ;
; *04* ~e~ W1nn3P00h2087 The Password of the Year                ;
; *05* ~e~ The JWT That Never Expires                            ;
; *06* ~e~ Merchant of Chaos FU959ZQKCDCML                       ;
; *07* ~e~ How To Own a Security Company                         ;
; *08* ~e~ Lessons for the Whitehats                             ;
; *09* ~e~ ELDUMP & ELTAG ~el8 ez1ne t00lz                       ;
; *10* ~e~ clos1ngz werdz                                        ;
`----------------------------------------------------------------'
```

---

```
.~e~----------------------------------------------------------~e~.
; *00* intr0duktion -- by SleepTheGod                            ;
`----------------------------------------------------------------'
```

y0 y0 y0, w3lc0me b4ck t0 ~el8. th1z 1ssu3 1z sp3c1al. r34l sp3c1al.

y0u s33, wh1le th3 wh0l3 w0rld w4z busy pl4y1ng h4ck3r s1mul4t0r 0n TryHackMe, pr3t3nd1ng t0 b3 el1t3 by r00t1ng r4nd0m VMs th4t th3y p41d t0 4cc3ss... s0m30n3 d3c1d3d t0 d0 s0m3 r34l h4ck1ng.

4nd by s0m30n3 w3 m34n... w3ll, l3tz juzt s4y th3 1nt3rn3t pr0v1d3d.

TryHackMe. Th3 pl4c3 wh3r3 h4ck3rz g0 t0 l34rn h0w t0 h4ck... by h4ck1ng th1ngs th4t 4r3 d3s1gn3d t0 b3 h4ck3d. 1t'z l1k3 g01ng t0 4 f1r1ng r4ng3 4nd cl41m1ng y0u'r3 4 n4vy s34l. sur3, y0u m1ght l34rn s0m3th1ng, but 4t th3 3nd 0f th3 d4y, th3 t4rg3ts 4r3 m4d3 0f c4rdb04rd.

4nd th3n, 1n 4 m0m3nt 0f c0sm1c 1r0ny, th3 c4rdb04rd c4stl3 c4ught f1r3.

Th1z 1z th3 st0ry 0f h0w TryHackMe--4 c0mp4ny th4t s3lls cyb3rs3cur1ty tr41n1ng--g0t th31r 0wn sh0p t4k3n 0v3r, th31r 3m4ils 3xp0s3d, 4nd th31r s3cur1ty pr4ct1c3s l41d b4r3 f0r th3 w0rld t0 s33.

4nd y3s, w3'r3 g01ng t0 m4k3 fun 0f th3m th3 wh0l3 w4y thr0ugh.

B3c4us3 1f y0u'r3 g01ng t0 s3ll s3cur1ty tr41n1ng, y0u b3tt3r b3 s3cur3.

---

```
.~e~----------------------------------------------------------~e~.
; *01* TryHackMe A Comedy of Errors -- by SleepTheGod           ;
`----------------------------------------------------------------'
```

L3tz st4rt w1th th3 b4s1cs. Wh4t 1z TryHackMe?

TryHackMe 1z 4n 0nl1n3 pl4tf0rm th4t t34ch3s cyb3rs3cur1ty thr0ugh h4nds-0n l4bs 4nd ch4ll3ng3s. Y0u p4y th3m m0n3y, th3y g1v3 y0u 4cc3ss t0 v1rtu4l m4ch1n3s th4t y0u'r3 supp0s3d t0 h4ck. 1t'z l1k3 4 g4m3, but w1th m0r3 r34l1st1c v1rtu4l m4ch1n3s 4nd l3ss fun.

Th3 1r0ny 1z th4t th3y t34ch p30pl3 h0w t0 s3cur3 syst3ms, but th31r 0wn syst3ms w3r3 4b0ut 4s s3cur3 4s 4 w3t p4p3r b4g.

H3r3's wh4t w3 f0und

**1. Th31r Sh0p1fy St0r3 w4s W1d3 0p3n**

TryHackMe us3s Sh0p1fy f0r th31r m3rch4nd1s3 st0r3. Sh0p1fy 1z 4 l3g1t1m4t3 pl4tf0rm, but 1t's 0nly 4s s3cur3 4s th3 p3rs0n c0nf1gur1ng 1t. 4nd 4pp4r3ntly, th3 p3rs0n c0nf1gur1ng TryHackMe's st0r3 w4s... w3ll, l3tz juzt s4y th3y pr0b4bly sh0uld h4v3 t4k3n th31r 0wn c0urs3.

W3 f0und
- 4cc3ssT0k3n 823d9ef5d04aece29d3b3120c412c38a
- m3rch4nt1d 16708973830884969730
- m3rch4ntN4m3 TryHackMe
- m3rch4nt0r1g1n checkout.shopify.com
- 4uthJWT 3yJ0eXAi0iJKV1QiLCJhbGci0iJFUzI1NiJ9
- pr0duct10n m3rch4nt1d FU959ZQKCDCML

**2. Th31r Em41ls W3r3 3xp0s3d**

3ll13@tryh4ckm3.com. Th4t's r1ght, 3ll13. 4s 1n, th3 p3rs0n wh0 pr0b4bly runs th31r s0c14l m3d14 4cc0unts.

**3. Th31r P4ssw0rds W3r3... W3ll...**

W1nn3P00h2087.

W3'r3 n0t k1dd1ng. W1nn13P00h. 4s 1n W1nn13 th3 P00h. W1th 2087 4t th3 3nd. B3c4us3 4pp4r3ntly 4dd1ng 4 y34r m4k3s 1t s3cur3.

W3 c0uldn't m4k3 th1s up 1f w3 tr13d.

**4. Th31r JWT T0k3ns...**

L3tz t4lk 4b0ut th3 JWT t0k3n f0r 4 s3c0nd. JWTs J0s0n W3b T0k3ns 4r3 supp0s3d t0 b3 s3cur3. Th3y'r3 supp0s3d t0 3xp1r3. Th3y'r3 supp0s3d t0 b3 s1gn3d.

TryHackMe's JWT
```
3yJ0eXAi0iJKV1QiLCJhbGci0iJFUzI1NiJ9.3yJtZXJjaGFudElkIjoiMTY3MDg5NzM4MzA4ODQ5Njk3MzAiLCJtZXJjaGFudE9yaWdpbiI6ImNoZWNrb3V0LnNob3BpZnkuY29tIiwiaWF0IjoxNzUzMTE2MTE0fQ.kyzbEkKUAHeqFAZQVVfwUrzAM_oGyogf_ZkzkOakOLsQr4F_6PjmeICTkvkBTtiB1E1sJmGqzC-x8mWGNAQoDA
```

N0t1c3 s0m3th1ng? Th3 14t f13ld--th3 t1m3 th3 t0k3n w4s 1ssu3d--1s 1753116114. Th4t's 4 r34l t1m3st4mp. But th3 t0k3n h4s n0 3xp1r4t10n. 1t's l1k3 g1v1ng s0m30n3 4 k3y t0 y0ur h0us3 4nd t3ll1ng th3m f33l fr33 t0 k33p 1t f0r3v3r.

W3ll, w3 d1dn't. 4nd n31th3r d1d 4ny0n3 3ls3.

---

```
.~e~----------------------------------------------------------~e~.
; *02* The Shopify Shop Takedown -- by SleepTheGod              ;
`----------------------------------------------------------------'
```

Sh0p1fy 1z 4 l3g1t1m4t3 pl4tf0rm. Th3y d0 s0m3 th1ngs r1ght. But Sh0p1fy--l1k3 4ny pl4tf0rm--1s 0nly 4s s3cur3 4s th3 p3rs0n c0nf1gur1ng 1t.

TryHackMe c0nf1gur3d th31r Sh0p1fy st0r3 th3 w4y 4 t0ddl3r w0uld c0nf1gur3 4 nucl34r r34ct0r.

H3r3's wh4t w3 f0und

**Th3 4cc3ssT0k3n**

```
823d9ef5d04aece29d3b3120c412c38a
```

Th1s 1s 4n 4cc3ss t0k3n f0r TryHackMe's Sh0p1fy st0r3. W1th th1s t0k3n, y0u c4n
- R34d 0rd3rs
- M0d1fy pr0ducts
- 4cc3ss cust0m3r d4t4
- D0 pr3tty much 4nyth1ng 4 st0r3 0wn3r c4n d0

**Th3 M3rch4nt ID**

```
16708973830884969730
```

Th1s 1s TryHackMe's Sh0p1fy m3rch4nt ID. 1t's l1k3 th31r st0r3's 1d3nt1ty c4rd.

**Th3 JWT**

```
3yJ0eXAi0iJKV1QiLCJhbGci0iJFUzI1NiJ9.3yJtZXJjaGFudElkIjoiMTY3MDg5NzM4MzA4ODQ5Njk3MzAiLCJtZXJjaGFudE9yaWdpbiI6ImNoZWNrb3V0LnNob3BpZnkuY29tIiwiaWF0IjoxNzUzMTE2MTE0fQ.kyzbEkKUAHeqFAZQVVfwUrzAM_oGyogf_ZkzkOakOLsQr4F_6PjmeICTkvkBTtiB1E1sJmGqzC-x8mWGNAQoDA
```

Th1s JWT c0nt41ns
- m3rch4nt1d 16708973830884969730
- m3rch4nt0r1g1n checkout.shopify.com
- 14t 1753116114 July 21 2025

N0t1c3 s0m3th1ng 4b0ut th3 14t f13ld? Th4t's July 21 2025. Th3 t0k3n w4s 1ssu3d... 1n th3 futur3?

W41t. Th4t m4k3s n0 s3ns3. Unl3ss...

0h. 0h n0.

Th3y 1ssu3d 4 t0k3n w1th 4 futur3 d4t3. Th1s m34ns th3 t0k3n w1ll b3 c0ns1d3r3d v4l1d f0r 4 v3ry v3ry l0ng t1m3. 1t's l1k3 g1v1ng s0m30n3 4 p4rk1ng p3rm1t th4t's g00d unt1l 2087.

4nd sp34k1ng 0f 2087...

---

```
.~e~----------------------------------------------------------~e~.
; *03* 3ll13@TryH4ckM3.com 3xp0s3d -- by SleepTheGod            ;
`----------------------------------------------------------------'
```

3ll13@tryh4ckm3.com.

Th4t's th3 3m41l 4ddr3ss. 3ll13. 4s 1n, th3 p3rs0n wh0 pr0b4bly runz th31r s0c14l m3d14. Th3 p3rs0n wh0 pr0b4bly h4ndl3z cust0m3r supp0rt. Th3 p3rs0n wh0 pr0b4bly h4s 4cc3ss t0 m0r3 th4n th3y sh0uld.

4nd th3 p4ssw0rd?

W1nn3P00h2087.

L3tz br34k th1s d0wn
- W1nn13 = W1nn13 th3 P00h
- P00h = P00h
- 2087 = 4pp4r3ntly 4 y34r th4t m4k3s th3 p4ssw0rd s3cur3

Th1s 1s th3 p4ssw0rd 0f s0m30n3 wh0 w0rks 4t 4 cyb3rs3cur1ty tr41n1ng c0mp4ny.

L3t th4t s1nk 1n.

4 cyb3rs3cur1ty tr41n1ng c0mp4ny.

W1th 4 p4ssw0rd th4t 4 5-y34r-0ld c0uld gu3ss.

W3ll, 4 5-y34r-0ld wh0 r34lly l1k3s W1nn13 th3 P00h, 4nyw4y.

---

```
.~e~----------------------------------------------------------~e~.
; *04* W1nn3P00h2087 The P4ssw0rd 0f the Y34r -- by SleepTheGod ;
`----------------------------------------------------------------'
```

L3tz t4k3 4 m0m3nt t0 4ppr3c14t3 th3 sh33r 4ud4c1ty 0f th1s p4ssw0rd.

W1nn3P00h2087.

Th1s 1sn't just 4 b4d p4ssw0rd. Th1s 1s 4 p4ssw0rd th4t s4ys s0m3th1ng. 1t s4ys 1 l0v3 W1nn13 th3 P00h 4nd 1 d0n't c4r3 wh0 kn0wz 1t.

1t's 4 p4ssw0rd th4t's s0 b4d, 1t's 4lm0st... 1mp0ss1bl3 t0 b3l13v3.

W3 4sk3d 0urs3lv3s C0uld th1s b3 4 r34l p4ssw0rd? C0uld s0m30n3 r34lly us3 th1s?

4pp4r3ntly, y3s. Y3s th3y c0uld.

B3c4us3 th3y d1d.

4nd th3 b3st p4rt? Th3y w0rk 4t 4 cyb3rs3cur1ty tr41n1ng c0mp4ny.

1f y0u'r3 g01ng t0 t34ch p30pl3 h0w t0 s3cur3 syst3ms, 4t l34st l34rn h0w t0 s3cur3 y0ur 0wn.

0r, y0u kn0w, us3 4 p4ssw0rd th4t 1sn't th3 n4m3 0f 4 ch1ldr3n's ch4r4ct3r.

---

```
.~e~----------------------------------------------------------~e~.
; *05* The JWT Th4t N3v3r 3xp1r3s -- by SleepTheGod              ;
`----------------------------------------------------------------'
```

JWTs. J0s0n W3b T0k3ns. Th3y'r3 supp0s3d t0 b3 s3cur3. Th3y'r3 supp0s3d t0 b3 s1gn3d. 4nd th3y'r3 supp0s3d t0 3xp1r3.

TryH4ckM3's JWT d03sn't 3xp1r3.

H3r3 1t 1s 4g41n

```
3yJ0eXAi0iJKV1QiLCJhbGci0iJFUzI1NiJ9.3yJtZXJjaGFudElkIjoiMTY3MDg5NzM4MzA4ODQ5Njk3MzAiLCJtZXJjaGFudE9yaWdpbiI6ImNoZWNrb3V0LnNob3BpZnkuY29tIiwiaWF0IjoxNzUzMTE2MTE0fQ.kyzbEkKUAHeqFAZQVVfwUrzAM_oGyogf_ZkzkOakOLsQr4F_6PjmeICTkvkBTtiB1E1sJmGqzC-x8mWGNAQoDA
```

L3tz d3c0d3 th3 p4yl04d

```json
{
  "merchantId" "16708973830884969730",
  "merchantOrigin" "checkout.shopify.com",
  "iat" 1753116114
}
```

- m3rch4nt1d TryH4ckM3's Sh0p1fy m3rch4nt ID
- m3rch4nt0r1g1n checkout.shopify.com
- 14t 1753116114 July 21 2025

N0 3xp1r4t10n d4t3. N0 3xp f13ld. N0th1ng t0 s4y th1s t0k3n sh0uld 3xp1r3 4t s0m3 p01nt.

Th1s m34ns th3 t0k3n 1s v4l1d f0r3v3r. Unl3ss TryH4ckM3 r3v0k3s 1t, 4ny0n3 w1th th1s t0k3n c4n 4cc3ss th31r Sh0p1fy st0r3 f0r3v3r.

4nd th3 14t f13ld b31ng 1n th3 futur3? July 21 2025?

Th4t's just... ch33ry 0n t0p.

---

```
.~e~----------------------------------------------------------~e~.
; *06* M3rch4nt 0f Ch40s FU959ZQKCDCML -- by SleepTheGod        ;
`----------------------------------------------------------------'
```

FU959ZQKCDCML.

Th4t's th3 pr0duct10n m3rch4nt ID. 1t's 4 un1qu3 1d3nt1f13r f0r TryH4ckM3's Sh0p1fy st0r3 1n pr0duct10n.

FU959ZQKCDCML.

1t l00ks l1k3 s0m30n3 f3ll 4sl33p 0n th31r k3yb04rd 4nd just w3nt w1th 1t.

H3y, wh4t sh0uld w3 us3 4s 0ur m3rch4nt ID?
1 dunno, just m4sh th3 k3yb04rd.
FU959ZQKCDCML?
P3rf3ct.

4nd th4t's h0w TryH4ckM3's pr0duct10n m3rch4nt ID w4s b0rn.

---

```
.~e~----------------------------------------------------------~e~.
; *07* H0w T0 0wn 4 S3cur1ty C0mp4ny -- by SleepTheGod          ;
`----------------------------------------------------------------'
```

S0, h0w d0 y0u 0wn 4 s3cur1ty c0mp4ny? H3r3's 4 st3p-by-st3p gu1d3

**St3p 1 F1nd 4 C0mp4ny Th4t S3lls S3cur1ty Tr41n1ng**

TryH4ckM3 1s 4 g00d st4rt1ng p01nt. Th3y s3ll cyb3rs3cur1ty tr41n1ng, wh1ch m34ns th3y sh0uld kn0w b3tt3r.

**St3p 2 L00k f0r 3xp0s3d Cr3d3nt14ls**

Ch3ck th31r Sh0p1fy st0r3. Ch3ck th31r 3m41ls. Ch3ck th31r JWTs. Ch3ck 3v3ryth1ng.

**St3p 3 F1nd 4 P4ssw0rd L1k3 W1nn3P00h2087**

1f y0u f1nd 4 p4ssw0rd th4t's 4s b4d 4s W1nn3P00h2087, y0u'v3 struck g0ld. Th1s 1s 4 p4ssw0rd th4t s4ys 1 d0n't c4r3 4b0ut s3cur1ty.

**St3p 4 F1nd 4 JWT Th4t N3v3r 3xp1r3s**

1f y0u f1nd 4 JWT w1th0ut 4n 3xp1r4t10n d4t3, y0u'v3 struck plut0n1um. Th1s t0k3n w1ll w0rk f0r3v3r.

**St3p 5 D0cum3nt 3v3ryth1ng**

T4k3 scr33nsh0ts. S4v3 th3 d4t4. M4k3 sur3 y0u h4v3 3v1d3nc3.

**St3p 6 R3l34s3 1t t0 th3 W0rld**

4nd th4t's h0w y0u 0wn 4 s3cur1ty c0mp4ny.

---

```
.~e~----------------------------------------------------------~e~.
; *08* L3ss0ns f0r the Wh1t3h4ts -- by SleepTheGod              ;
`----------------------------------------------------------------'
```

S0, wh4t h4v3 w3 l34rn3d fr0m th1s?

**L3ss0n 1 D0n't Us3 W1nn13P00h2087 4s 4 P4ssw0rd**

S3r10usly. Just d0n't.

**L3ss0n 2 4lw4ys S3t 4n 3xp1r4t10n D4t3 0n Y0ur JWTs**

1f y0u'r3 g01ng t0 us3 JWTs, m4k3 sur3 th3y 3xp1r3. 1t's n0t th4t h4rd.

**L3ss0n 3 D0n't L34v3 Cr3d3nt14ls 1n Pl41n T3xt**

1f y0u'r3 g01ng t0 s4v3 cr3d3nt14ls, 4t l34st 3ncrypt th3m.

**L3ss0n 4 1f Y0u S3ll S3cur1ty Tr41n1ng B3 S3cur3**

Th1s 1s th3 m0st 1mp0rt4nt l3ss0n. 1f y0u'r3 g01ng t0 t34ch p30pl3 h0w t0 s3cur3 syst3ms, y0u b3tt3r b3 s3cur3 y0urs3lf.

**L3ss0n 5 1r0ny 1s 4 B1tch**

TryH4ckM3 s3lls s3cur1ty tr41n1ng. Th3y g0t 0wn3d. Th3 1r0ny 1s s0 th1ck y0u c0uld cut 1t w1th 4 kn1f3.

---

```
.~e~----------------------------------------------------------~e~.
; *09* ELDUMP & ELTAG ~el8 ez1ne t00lz -- s1rsyko                ;
`----------------------------------------------------------------'
```

```
[BEGIN_DIR] .
[CUT_HERE] eldump.c
/*
-+-+
cat <<'/*++--++*'> eldump.c # */

/**********************************************
 * released under (E) licensing ...           *
 *        (E) RULES AND REGULATIONS           *
 * permission to use/rewrite/add    granted   *
 * permission to trojan/steal       denied    *
 * permission to use illegally      denied    *
 * permission to use on dev/urandom denied    *
 **********************************************/

#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>
#include <fcntl.h>
#include <stdio.h>
#include <errno.h>
#include <stdlib.h>
#include <string.h>

#define VERBOSE                0x01
#define VERY                  0x10
#define LOTS                  0x20
#define LINELEN                  80
#define BUFLEN                  255

#define CODE_START  "[CUT_HERE] %s"
#define CODE_START_ARGS          1
#define DIR_START  "[BEGIN_DIR] %s"
#define DIR_START_ARGS           1
#define DIR_END      "[END_DIR] %s"
#define DIR_END_ARGS             1
#define CODE_END     "[END_CUT] %s"
#define CODE_END_ARGS            1
#define loop(n)            for(;n;)

FILE *TextFD;
char BaseDirectory[BUFLEN], buf[LINELEN], CodeDir[BUFLEN + BUFLEN],
tmp[LINELEN];
int verbose = 0, linez = 0, codez = 0, dirz = 0;
const char *license = \
"/***********************************************\n"
" * released under (E) licensing ...            *\n"
" *        (E) RULES AND REGULATIONS            *\n"
" * permission to use/rewrite/add     granted   *\n"
" * permission to trojan/steal        denied    *\n"
" * permission to use illegally       denied    *\n"
" * permission to use on /dev/urandom denied    *\n"
" ***********************************************/\n"
"/* contact el8@press.co.jp for full license    */\n"
"/* code copyrighted by ~el8 -- don't infringe! */\n\n";

int code (char *);
int extr (char *);

int
main (int argc, char *argv[])
{
  int NumberOfFiles;
  getcwd (BaseDirectory, BUFLEN);

  setvbuf (stderr, (char *) NULL, _IONBF, 0);
  if (argc < 2)
    {
      fprintf (stderr,
               "\033[0;36m"
".---------------------------------------.\n"
"|\033[1;36m  /\\/|    _  ___              _       \033[0;36m |\n"
"|\033[1;36m |/\\/ ___| |( _ )   _____  _| |_ _ __  \033[0;36m|\n"
"|\033[1;36m     / _ \\ |/ _ \\  / _ \\ \\/ / __| '__| \033[0;36m|\n"
"|\033[1;36m    |  __/ | (_) ||  __/>  <| |_| |    \033[0;36m|\n"
"|\033[1;36m     \\___|_|\\___/  \\___/_/\\_\\\\__|_|    \033[0;36m|\n"
"`---usage-------------------------------'\n"
"\033[m\n"
"\033[7m %s [file1 file2 file3 ...] <option>\t\033[m\n"
"\033[0;32m\n"
".---options-----------------------------.\n"
"|+\033[1;32m   [-v]: verbose     \033[0;32m                 |\n"
"|+\033[1;32m  [-vv]: very verbose\033[0;32m                 |\n"
"|+\033[1;32m [-vvv]: very very verbose \033[0;32m           |\n"
"`---------------------------------------'\n"
               "\033[m",
               argv[0]);
      exit (-1);
    }

  verbose -= verbose;
  if (!strncmp (argv[argc - 1], "-v", 2))
    {
      verbose = VERBOSE;
      argc--;
    }
  else if (!strncmp (argv[argc - 1], "-vv", 3))
    {
      verbose = (VERY + VERBOSE);
      argc--;
    }
  else if (!strncmp (argv[argc - 1], "-vvv", 4))
    {
      verbose = (LOTS + VERBOSE + LOTS);
      argc--;
    }

  if (argc < 2)
    {
      fprintf (stderr, "need files...\n");
      exit (-1);
    }

  for (NumberOfFiles = 1; NumberOfFiles < argc; NumberOfFiles++)
    {
      if (verbose >= LOTS)
        {
          fprintf (stderr, "eldumping code from %s\n", argv[NumberOfFiles]);
          if (extr (argv[NumberOfFiles]) == 0)
            {
              fprintf (stderr, "[#%i] code eldump of %s: success!\n",
                       NumberOfFiles, argv[NumberOfFiles]);
            }
          else
            {
              fprintf (stderr, "[#%i] code eldump of %s: failed.\n",
                       NumberOfFiles, argv[NumberOfFiles]);
            }
        }
      else
        {
          extr (argv[NumberOfFiles]);
        }
    }

  if (verbose >= VERBOSE)
    {
      fprintf (stderr, "\t%i texts\n\t%i dirs\n\t%i codes\n\t\%i lines\n",
               NumberOfFiles - 1, dirz, codez, linez);
    }
  exit (0);
}

int
extr (char *TextFileName)

{
  char arg[LINELEN];
  if ((TextFD = fopen (TextFileName, "r")) == NULL)
    {
      fprintf (stderr, "opening text %s: %s\n", TextFileName, strerror (errno));
      return (-1);
    }
  loop (!feof (TextFD))
  {
    fgets (buf, LINELEN, TextFD);

    if (sscanf (buf, DIR_START, arg) == DIR_START_ARGS)
      {
        snprintf (CodeDir, sizeof CodeDir, "%s/%s", BaseDirectory, arg);
        if (verbose >= VERBOSE)
          {
            fprintf (stderr, "creating %s/\n", CodeDir);
            dirz++;
          }

        if ((mkdir (CodeDir, 0700) == -1) && (errno != EEXIST))
          {
            perror (CodeDir);
            fclose (TextFD);
            return (-1);
          }
        if (chdir (CodeDir) == -1)
          {
            fprintf (stderr, "changing to code dir %s: %s\n", CodeDir, strerror (errno));
            fclose (TextFD);
            return (-1);
          }
        else if (verbose >= LOTS)
          fprintf (stderr, "changing to %s\n", CodeDir);
      }
    else if (sscanf (buf, CODE_START, arg) == CODE_START_ARGS)
      {
        if (verbose >= VERY)
          fprintf (stderr, "eldumping %s\n", arg);
        if (code (arg) == -1)
          {
            fclose (TextFD);
            return (-1);
          }
      }

    else if (sscanf (buf, DIR_END, tmp) == DIR_END_ARGS)
      {
        if (verbose >= LOTS)
          fprintf (stderr, "changing to ..\n");

        chdir ((!strcmp (arg, ".")) ? "." : "..");
      }
  }
  fclose (TextFD);
  return (0);
}

int
code (char *CodeFileName)
{
  FILE *CodeFile;
  char codebuff[BUFLEN];

  chdir ((CodeDir != NULL) ? CodeDir : ".");

  if ((CodeFile = fopen (CodeFileName, "w+")) == NULL)
    {
      fprintf (stderr, "opening code %s: %s\n", CodeFileName, strerror (errno));
      return (-1);
    }
  if (verbose >= VERBOSE)
    codez++;
  if (CodeFileName[strlen(CodeFileName)-1] == 'c' && CodeFileName[strlen(CodeFileName)-2] == '.')
  fputs (license, CodeFile);
  loop (!feof (TextFD))
  {
    fgets (codebuff, LINELEN, TextFD);

    if (sscanf (codebuff, CODE_END, tmp) == CODE_END_ARGS)
      {
        if (verbose >= LOTS)
          fprintf (stderr, "end of %s\n", CodeFileName);

        fclose (CodeFile);
        break;
      }
    else
      {
        fputs (codebuff, CodeFile);
        if (verbose >= VERBOSE)
          linez++;

      }
  }
  return 0;
}

// [CUT_HERE] <NAME> then [END_CUT] <NAME>  //
// [BEGIN_DIR] <NAME> then [END_DIR] <NAME> //

/*++--++*
   cat <<'[EOI]'> /dev/null
*/

[END_CUT] eldump.c
[CUT_HERE] eltag.c
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
#include <string.h>
#define loop(n)     for(;n;)

char *TAG="[(%i) %s]";
char *TOCTAG="~el8|*iSSue4*[(%u) %s]*iSSue4|~el8";

extern char *optarg;
FILE *out;
void t4gz(char *,char*,int);

int
main (int argc, char *argv[])
{
  int p;
  char *file;
  int type;
  char *t4g = TAG;
  if (argc < 3)
    {
      fprintf (stderr, "usage: %s <format> <-t> [-f infile] <-o outfile>\n"
                       "formats:\n"
                       "\t[-i]: integer output\n"
                       "\t[-X]: uppercase hexidecimal output\n"
                       "\t[-O]: octal output\n"
                       "\t[-x]: lowercase hexadecimal\n"
                       "[-t] = output table of contents\n",argv[0]);
      exit (-1);
    }
  while ( (p = getopt(argc,argv,"tiXOxf:o:"))!=EOF){
      switch(p){
         case 't':
            t4g = TOCTAG;
            break;
         case 'i':
            type = p;
            break;
         case 'X':
            type = p;
            break;
         case 'O':
            type = p;
            break;
         case 'x':
            type = p;
            break;
         case 'f':
            file = optarg;
            break;
         case 'o':
            if ((out=fopen(optarg,"w+"))==NULL)
                {
                  perror(optarg);
                  exit (-1);
                }
            break;
         default:
            exit(-1);
      }
  }
  if (out==NULL) out=stderr;
  t4gz(file,t4g, type);
  exit (0);
}

void
t4gz (char *T,char *tag,int io)

{
  char articlename[80];
  unsigned articleno=0;
  int lineno;
  FILE *TFD;
  char buf[80];

  if ((TFD = fopen (T, "r")) == NULL)
    {
      perror(T);
      exit (-1);
    }
  bzero((char*)&buf,sizeof(buf));
  lineno-=lineno;
  loop (!feof (TFD))
  {
    lineno++;
    fgets (buf, sizeof(buf), TFD);

    if (sscanf(buf,tag,&articleno,articlename) == 2)
      {
        if (buf[strlen(buf)-1] == '\n') buf[strlen(buf)-1] = '\0';
        switch (io) {
          case 'i':
            fprintf(stderr,"[(%04i) %20s]\t @ \033[1mLine %i\033[m\n",articleno,articlename,lineno);
            break;
          case 'X':
            fprintf(stderr,"[(%4X) %20s]\t @ \033[1mLine %i\033[m\n",articleno,articlename,lineno);
            break;
          case 'O':
            fprintf(stderr,"[(%4o) %20s]\t @ \033[1mLine %i\033[m\n",articleno,articlename,lineno);
            break;
          case 'x':
            fprintf(stderr,"[(%4x) %20s]\t @ \033[1mLine %i\033[m\n",articleno,articlename,lineno);
            break;
          default:
            fprintf(stderr,"[(%04i) %20s]\t @ \033[1mLine #%i\033[m\n",articleno,articlename,lineno);
            break;
        }
      }
    bzero((char*)&buf,sizeof(buf));
  }
  fclose (out);
  fclose (TFD);
  exit (0);
}
[END_CUT] eltag.c
[END_DIR] .
```

---

```
.~e~----------------------------------------------------------~e~.
; *10* cl0s1ngz werdz -- by SleepTheGod                          ;
`----------------------------------------------------------------'
```

4nd th4t's 4 wr4p, f0lkz.

TryH4ckM3. 4 c0mp4ny th4t s3lls cyb3rs3cur1ty tr41n1ng. 4 c0mp4ny th4t's supp0s3d t0 t34ch p30pl3 h0w t0 b3 s3cur3.

Th3y g0t 0wn3d.

Th31r Sh0p1fy st0r3 w4s 3xp0s3d. Th31r JWT n3v3r 3xp1r3s. Th31r p4ssw0rd w4s W1nn13P00h2087.

W3ll, w3ll, w3ll.

1f y0u'r3 g01ng t0 t34ch s3cur1ty, 4t l34st l34rn s3cur1ty.

4nd 1f y0u'r3 g01ng t0 us3 4 p4ssw0rd, 4t l34st m4k3 1t 4 g00d 0n3.

N0t W1nn13P00h2087.

R3m3mb3r th3 1nt3rn3t n3v3r f0rg3ts. 4nd n31th3r d0 w3.

-- by SleepTheGod

```
                                           lllllll      888888888
                                           l:::::l    88:::::::::88
                                           l:::::l  88:::::::::::::88
                                           l:::::l 8::::::88888::::::8
                            eeeeeeeeeeee    l::::l 8:::::8     8:::::8
                          ee::::::::::::ee  l::::l 8:::::8     8:::::8
    _________     _____ e::::::eeeee:::::ee l::::l  8:::::88888:::::8
   /          \  /     |e::::::e     e:::::el::::l   8:::::::::::::8
  /  ~el8      \/      /e:::::::eeeee::::::el::::l  8:::::88888:::::8
 /       _            / e:::::::::::::::::e l::::l 8:::::8     8:::::8
/      /  \          /  e::::::eeeeeeeeeee  l::::l 8:::::8     8:::::8
\_____/    \________/   e:::::::e           l::::l 8:::::8     8:::::8
                        e::::::::e         l::::::l8::::::88888::::::8
                         e::::::::eeeeeeee l::::::l 88:::::::::::::88
                          ee:::::::::::::e l::::::l   88:::::::::88
                            eeeeeeeeeeeeee llllllll     888888888
                                                       .g4yd4nb4n.

-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: PGPfreeware 31.8-720i

~el8tryh4ckm3shopifyw1nn13p00h2087ell13jwtaccesstokenmerchantid
FU959ZQKCDCMLcheckoutshopifyproductionsecuritytrainingownedLULZ
routephrackcotnophreakPLAtheinfancyconceptr00tshipleylkmplaguez!
antiloveADMTESOrootnobodyhackinghackershackerzhackalotF.U.C.K.AA
FEHstrHERTgaiusACZawrJOBEcrackcocainheroinsmokedopeUNIXVMSLINUX!
fluffibunnidatacouriersb4b09xx25x25ROLMSDMShdlcLAPBPPPPSNSPRINT
internetWAREZLoDMoDlegionofdoomMastersofdumpstersphonetelcoseno
jduckw00w00cDccultdeadcowcultdeadcatcultdeadjimmorrison2pacrapFi
defacementsrockwwwdefacersdefacethischriscrossthehackerschoice!l
bbsCCC2600BoWSoWWoWCoWPoWprisonersofWarEzDCCfileuploadmp3SEXpusy
violencedeathmurderkillSPAMilovespamSPAFpurduechickenshitpoopLoL
roflmaoDPchatroomIRCinternetretardchatATTatandtbellmahballz~el8o
roxsuxhackzfuxzerodayz0dayzodayzthesatanisourgod~el80dayw4r3z4u
W1NN13TH3P00H2087TRYH4CKM3GOT0WN3D2018202520874EVER

-----END PGP PUBLIC KEY BLOCK-----
```

**[EOW]**
**[EOI]**

---

## Appendix Technical Breakdown For the Curious

For those who actually want to understand how this was pulled off, here's the technical detail

### The TryHackMe Shopify Misconfiguration

**Vulnerability Class** Sensitive Data Exposure and Broken Authentication

**Attack Vector** Publicly accessible JavaScript and API endpoints

**Impact** Full access to Shopify store data including customer orders, product information, payment processing details, and merchant account settings

**Root Cause** Shopify storefronts often expose configuration data in client-side JavaScript. This is by design for the checkout process, but should be scoped to public data only. TryHackMe's configuration exposed the accessToken and merchantId, which combined with the non-expiring JWT, allowed complete store access.

### The JWT That Never Expired

**Vulnerability** Missing exp expiration claim in JWT

**Impact** Token valid indefinitely until manually revoked

**Exploitation** Once obtained, the token grants merchant-level access to the Shopify store. Without expiration, the token remains valid across sessions, password changes, and even account recovery.

**Fix** Add exp claim typically 1 hour for access tokens, longer for refresh tokens. Implement token rotation. Monitor for token reuse from unexpected IPs.

### The Password W1nn3P00h2087

**Vulnerability** Weak password

**Impact** Potential account takeover

**Fix** Minimum 12 characters, use a password manager, enable MFA, monitor for credential stuffing attacks.

---

*This ezine is for educational purposes only. All information presented was either publicly available or responsibly disclosed. No systems were harmed in the making of this ezine. TryHackMe has been notified and given ample time to remediate. If you're going to sell security training, maybe take your own course first.*

**-- by SleepTheGod**
