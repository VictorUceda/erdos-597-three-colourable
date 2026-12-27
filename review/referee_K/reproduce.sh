#!/bin/sh
# Referee K: reproduction of the checks V1-V13 of REPORT_K.md.
# Run from this folder (review/referee_K/ of the repository).  Needs cc, python3 and nauty
# (geng, labelg) in the PATH.  Times observed on a Mac with 8 cores (one process unless stated
# otherwise).  The commands marked  [>5 min]  take more than five minutes.
# Each command can be run separately after the section "preparation".
# (no 'set -e': grep -c returns 1 when it counts 0)
# (The comments of this script were translated from Spanish for publication; the commands are
# unchanged.  Some messages of the programs are in Spanish: 'C en pick de 4 (vecino 2 ligado)'
# means '(C) fails at the pick of 4 (its neighbour 2 is bound)', 'fallos de C' means 'failures
# of (C)', 'sin C' means 'without (C)', 'antes de' means 'before'.)
PY=${PY:-python3}
D=../../data
S=../../scripts
export PYTHONDONTWRITEBYTECODE=1

# ---------------------------------------------------------------- preparation (~30 s)
cc -O2 -o ksearch ksearch.c
cc -O2 -o korient korient.c
cc -O2 -o kbrute_adm kbrute_adm.c
cc -O2 -o couplec $S/couplec.c
cc -O2 -o admissible $S/admissible.c
cc -O2 -o sinkc $S/sinkc.c
for n in 5 6 7 8; do geng -q -t $n > g_t$n.g6; done
for n in 3 4 5; do geng -q -t $n; done > g_t345.g6
for n in 6 7 8 9; do geng -q -tc $n > g_tc$n.g6; done
for n in 1 2 3 4 5 6 7; do geng -q $n; done > all_le7.g6
grep -v '^#' $D/couplings_14.txt | cut -d' ' -f1 > all769.g6
grep -v '^#' $D/open_14.txt | cut -d' ' -f1 > open11.g6
gunzip -c $D/no_orientation_14.g6.gz > no_or14.g6
grep -v '^#' $D/no_sink_schedule_13.txt | cut -d' ' -f1 > ns13.g6
{ echo 'Bw'; grep -v '^#' $D/no_schedule_11.txt | cut -d' ' -f1
  grep -v '^#' $D/no_schedule_12.txt | grep -v good | cut -d' ' -f1
  grep -v '^#' $D/minimal_obstructions.txt | awk '{print $1}'
  grep -v '^#' $D/minimal_obstructions_14.txt | cut -d' ' -f1; } > bad_lists.g6   # 231 lines
$PY -B kmisc.py sample ns13.g6 400 2 > ns13_s400.g6
$PY -B kmisc.py sample g_tc9.g6 1000 1 > g_tc9_s1000.g6

# ---------------------------------------------------------------- V1 (<1 s)
$PY -B kcheck.py check < $D/couplings_14.txt
#   lines 769 valid 758 NONE 11 invalid 0
$PY -B kcheck.py check < $D/sink_schedules_12.txt
#   lines 2 valid 2 NONE 0 invalid 0

# ---------------------------------------------------------------- V2 (3 processes)
$PY -B diff_test.py mut 140                                   # 4 s
#   mut total 106120 valid_in_both 31877 disagreements 0
cat g_t5.g6 g_t6.g6 g_t7.g6 | $PY -B diff_test.py rand 300    # ~10 s
#   rand total 47700 valid_in_both 22675 disagreements 0
$PY -B diff_test.py rand 100 < g_t8.g6                        # ~10 s
#   rand total 41000 valid_in_both 9383 disagreements 0
$PY -B diff_test.py rand 60 < g_tc9_s1000.g6                  # ~20 s
#   rand total 60000 valid_in_both 3905 disagreements 0

# ---------------------------------------------------------------- V3 (3 processes)
$PY -B lemma_test.py exh < g_t345.g6                          # 5 s
#   ['exh'] {'seqs': 216884, 'valid': 206526, 'withc': 606, 'viol': 0, 'capped': 0}
$PY -B lemma_test.py exh < g_tc6.g6                           # 14 s
#   ['exh'] {'seqs': 887060, 'valid': 374998, 'withc': 24608, 'viol': 0, 'capped': 0}
$PY -B lemma_test.py exh < g_tc7.g6                           # [>5 min] (time not recorded; less than ~30 min with 3 processes)
#   ['exh'] {'seqs': 76650538, 'valid': 23878298, 'withc': 1785375, 'viol': 0, 'capped': 6}
$PY -B lemma_test.py rand 3000 < g_tc8.g6                     # [>5 min] (time not recorded)
#   ['rand', '3000'] {'seqs': 801000, 'valid': 106434, 'withc': 5569, 'viol': 0, 'capped': 0}

# ---------------------------------------------------------------- V4 (<1 s)
$PY -B examples.py
#   theta (True, {'sinks': [], 'couplings': [(0, 1, 2, 3)]})
#   theta b antes de w1 (False, 'C en pick de 4 (vecino 2 ligado)')
#   And4 circulante? False          (circulant +-4,+-5 in this labelling, isomorphic to C11(1,4))
#   And4 seq (False, 'C en pick de 10 (vecino 5 ligado)')
#   [[4, 5, 6, 7], ...]
#   And4 sin C: (True, {'sinks': [8], 'couplings': [(0, 4, 5, 6)]}) fallos de C: [(10, 5, [4])]
$PY -B ex10.py                                                # ~5 s
#   edges 15 / hasse_notd True / linear extensions 1296 admissible 0 / g6 IsXPaCcE?
echo 'IsXPaCcE?' | ./admissible -a
#   IsXPaCcE? count 648 647
echo 'IsXPaCcE?' | ./korient -h
#   IsXPaCcE? m=15 notd=648 cover=648

# ---------------------------------------------------------------- V5
./ksearch < all769.g6 > ks769.txt 2> /dev/null                # [>5 min] 7 min 52 s
grep -c NONE ks769.txt                                        #   11
$PY -B kcheck.py check < ks769.txt                            #   lines 769 valid 758 NONE 11 invalid 0
./couplec < all769.g6 > cc769.txt 2> /dev/null                # [>5 min] 6 min 10 s
grep NONE ks769.txt > a.tmp; grep NONE cc769.txt > b.tmp; cmp a.tmp b.tmp && echo sameNONE
#   sameNONE
grep -v '^#' $D/couplings_14.txt | cmp - cc769.txt && echo "couplec reproduces data file exactly"
grep -v '^#' $D/couplings_14.txt | grep NONE | cut -d' ' -f1 | sort > none11.txt
sort open11.g6 | cmp - none11.txt && echo "NONE == open_14"

# ---------------------------------------------------------------- V6 (samples, as in the report)
head -111 bad_lists.g6 | ./ksearch 2>/dev/null | grep -c NONE  # [>5 min] ~35 min (the 33 with 14 vertices ~1 min each)
#   111   (triangle, 2 + 35 + 40 graphs, and the first 33 of the 153)
head -60 ns13_s400.g6 | ./ksearch 2>/dev/null | grep -c NONE   # 1 min 49 s
#   60
sed -n '61,260p' ns13_s400.g6 | ./ksearch 2>/dev/null | grep -c NONE   # [>5 min] ~8 min
#   200
head -117 bad_lists.g6 | ./couplec 2>/dev/null | grep -c NONE   # [>5 min] ~12 min
#   117

# ---------------------------------------------------------------- V7
./couplec -s < all769.g6 2>/dev/null | grep -c NONE           # [>5 min] ~25 min
#   769
head -294 all769.g6 | ./ksearch -s 2>/dev/null | grep -c NONE  # [>5 min] ~25 min
#   294
./korient -L < all769.g6 > k769.out                           # ~2 s
awk '{split($3,a,"=");split($5,b,"="); if(a[2]==b[2]) all++; else if (b[2]==0) none++; else part++} END{print "all-linked",all,"none-linked",none,"partial",part}' k769.out
#   all-linked 753 none-linked 12 partial 4
awk '{split($3,a,"=");split($5,b,"="); if(a[2]!=b[2]) print $1}' k769.out | sort > notlinked16.g6
head -294 all769.g6 | sort > first294.g6
comm -23 notlinked16.g6 first294.g6 > nl_todo.g6             # 9 graphs (the other 7 are among the 294)
./ksearch -s < nl_todo.g6 2>/dev/null | grep -c NONE          # 7 s
#   9
{ cat g_t345.g6 g_t6.g6 g_t7.g6 g_t8.g6; geng -q -t 9; grep -v '^#' $D/no_schedule_11.txt | cut -d' ' -f1
  grep -v '^#' $D/no_schedule_12.txt | cut -d' ' -f1; head -30 ns13.g6; } > sinkcmp.g6     # 2545 graphs
./sinkc < sinkcmp.g6 > sc.txt 2>/dev/null; ./couplec -s < sinkcmp.g6 > ccs.txt 2>/dev/null
./ksearch -s < sinkcmp.g6 > kss.txt 2>/dev/null                # each < 100 s
for f in sc ccs kss; do awk '{print $1,($2=="NONE")}' $f.txt > $f.yn; done
cmp sc.yn kss.yn && cmp ccs.yn kss.yn && echo "sinkc = couplec -s = ksearch -s"; grep -c NONE kss.txt   #   67
$PY -B kcheck.py check < kss.txt                              #   lines 2545 valid 2478 NONE 67 invalid 0

# ---------------------------------------------------------------- V8
$PY -B kmisc.py relabel                                       # writes relab758.g6, relab_none.g6
./couplec < relab758.g6 2>/dev/null > cc_relab.txt            # [>5 min] ~6 min
grep -c NONE cc_relab.txt                                     #   0
$PY -B kcheck.py check < cc_relab.txt                         #   lines 758 valid 758 NONE 0 invalid 0
./couplec < relab_none.g6 2>/dev/null | grep -c NONE          # ~3 min
#   33

# ---------------------------------------------------------------- V9 (<5 s)
./korient < open11.g6                                         # columns m= and notd= = columns 2 and 3 of open_14.txt
$PY -B gprops.py < open11.g6                                  #   {(14, True, True): 11}
$PY -B kmisc.py openorders                                    #   11 lines "... True True"
$PY -B maxcheck.py                                            #   ... maximal: 10 (the 3rd graph + an edge = M??E@_ik?]GmtG~??)

# ---------------------------------------------------------------- V10
$PY -B gprops.py < all769.g6                                  #   {(14, True, True): 769}
labelg -q all769.g6 | sort -u > c769.can; wc -l < c769.can    #   769
labelg -q no_or14.g6 | sort -u > no14.can; wc -l < no14.can   #   121254
comm -12 c769.can no14.can | wc -l                            #   0
./korient < no_or14.g6 > no_or14.out                          # 3 min
awk '{print $3}' no_or14.out | sort | uniq -c                 #   121254 notd=0
grep -c "cover=0" no_or14.out                                 #   62414
$PY -B gprops.py < no_or14.g6                                 #   {(14, True, True): 121254}   (~1 min)
./korient -v < no_or14.g6 > no_or14_vdel.out                  # 57 s
grep "vdel=-1" no_or14_vdel.out | cut -d' ' -f1 | sort > crit_mine.txt
grep -v '^#' $D/critical_14.txt | cut -d' ' -f1 | sort > crit_theirs.txt
cmp crit_mine.txt crit_theirs.txt && echo "critical set identical (4290)"
./korient < ns13.g6 | awk '{print $3}' | sort | uniq -c       #   1815 notd=0
./korient -m < crit_theirs.txt > crit_min.out                 # 5 s
grep "minimal=yes" crit_min.out | cut -d' ' -f1 | sort > min_mine.txt
grep -v '^#' $D/minimal_obstructions_14.txt | cut -d' ' -f1 | sort > min_theirs.txt
cmp min_mine.txt min_theirs.txt && echo "153 identical"
awk '{print $4}' crit_min.out | sort | uniq -c                #   394 cover=0 / 3896 cover=1
$PY -B kmisc.py edgedel | ./korient -c | awk '{print $3}' | sort | uniq -c   #   4137 notd=0
$PY -B kmisc.py min14cols
#   rows 153 mismatches 0 {(3, 'cover'): 117, (4, 'noncover'): 36} / distinct iso classes 153
grep -v '^#' $D/minimal_obstructions.txt | awk '{print $1}' | ./korient -m | awk '{print $5}' | sort | uniq -c
#   40 minimal=yes

# ---------------------------------------------------------------- V11
$PY -B kmisc.py creation                                      #   creation orders admissible: 758 not: 0
$PY -B adm_diff.py | tail -1                                  # ~1 min
#   orders 167550 admissible 80988 disagreements 0
cat all_le7.g6 g_t8.g6 > adm_test.g6                          # 1662 graphs
./kbrute_adm < adm_test.g6 > kb.out                           # [>5 min] 12 min
./admissible < adm_test.g6 > ad.out 2>/dev/null
paste -d' ' kb.out ad.out | awk '{mine=($2>0)?"yes":"no"; theirs=($5=="admissible")?"yes":"no"; if(mine!=theirs) print "DIFF",$0; c[mine" "theirs]++} END{for(k in c) print k, c[k]}'
#   yes yes 582 / no no 1080
$PY -B ext15.py | labelg -q | sort -u > ext15.g6; wc -l < ext15.g6   # 3 s;  173190
./korient -c < ext15.g6 > ext15.out                           # 2 min 37 s
grep -v "notd=0" ext15.out | cut -d' ' -f1 > ext15_good.g6; wc -l < ext15_good.g6    #   128015
./admissible < ext15_good.g6 > ext15_adm.txt                  # 11 s; stderr: ... with an admissible order: 128015 ...
$PY -B kmisc.py ext15verify ext15_adm.txt                     #   orders verified by kadm: 128015 bad 0

# ---------------------------------------------------------------- V12 (~30 s)
$PY -B onesum.py                                              #   pool 364 one-sum tests 20000 failures 0
$PY -B onesum_merge.py | tail -1                              #   pool 364 one-sum tests 20000 failures 524  (control)

# ---------------------------------------------------------------- V13
$PY -B kmisc.py sample g_t8.g6 40 3 > g_t8_s40.g6
cat g_t345.g6 g_t6.g6 g_t7.g6 g_t8_s40.g6 > le7.g6            # 209 graphs
$PY -B brute_orient.py < le7.g6 > bo_py.txt                   # ~2-4 min
./korient -h < le7.g6 > bo_c.txt
cmp bo_py.txt bo_c.txt && echo IDENTICAL
printf 'J?BD@g]Qvo?\nJ?bFF`wN?{?\nGhdHKc\n' | ./korient -h -m
#   J?BD@g]Qvo? m=20 notd=0 cover=0 minimal=yes
#   J?bFF`wN?{? m=22 notd=0 cover=176 minimal=yes
#   GhdHKc m=12 notd=64 cover=64 minimal=no(good)
