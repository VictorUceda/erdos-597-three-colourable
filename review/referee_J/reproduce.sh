#!/bin/zsh
# Run in review/referee_J. Separate tasks below are single-threaded. Run sequentially.
set -eu
setopt pipefail
export TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
D=../..
py=/opt/miniconda3/bin/python3
/usr/bin/cc -std=c++17 -O3 sat.cpp -I/opt/homebrew/include /opt/homebrew/lib/libcadical.a -lc++ -o sat
/usr/bin/cc -std=c++17 -O3 cycles.cpp -lc++ -o cycles
/usr/bin/cc -O3 k4.c -o k4
/usr/bin/cc -O2 $D/scripts/couplec.c -o couplec
/usr/bin/cc -O2 $D/scripts/admissible.c -o adm
/usr/bin/cc -O3 $D/scripts/sinkc.c -o sinkc
/usr/bin/cc -O3 $D/scripts/checkc.c -o checkc
awk '!/^#/ && $2!="good"{print $1}' $D/data/{minimal_obstructions,no_schedule_11,no_schedule_12,no_sink_schedule_13,minimal_obstructions_14}.txt | LC_ALL=C sort -u > bad.g6
./sat <bad.g6 >bad2.out
./sat noc <$D/data/no_schedule_11.txt >noc.out
./sat <$D/data/couplings_14.txt >positives.out
./sat simple <$D/data/couplings_14.txt >simple.out
"$py" literal.py
"$py" compare.py >compare.log
"$py" small.py >small.log
"$py" stress.py >stress.log
"$py" $D/scripts/couplings.py selftest
"$py" $D/scripts/couplings.py check <$D/data/couplings_14.txt
"$py" $D/scripts/admissible.py selftest
"$py" $D/scripts/admissible.py check <$D/data/open_14.txt
"$py" $D/scripts/admissible.py creation <$D/data/couplings_14.txt
awk '!/^#/{print $1}' $D/data/couplings_14.txt >pos.g6
./adm -a <pos.g6 >adm.out
./couplec <$D/data/open_14.txt >open.out
gzip -cd $D/data/no_orientation_14.g6.gz >neg.g6
./cycles hasse <$D/data/no_schedule_11.txt
./cycles list <pos.g6 >arcs.out
./cycles <neg.g6 >neg.out
./cycles cover <neg.g6 >cover.out
"$py" $D/scripts/critical.py $D/data/no_sink_schedule_13.txt <neg.g6 >crit.g6
awk '!/^#/{print $1}' $D/data/critical_14.txt >crit_orig.g6
cmp crit.g6 crit_orig.g6
"$py" census.py >census.log
"$py" extend.py
/opt/homebrew/bin/shortg -q extensions.g6 ext.g6
./cycles <ext.g6 >ext.out
awk '$NF==1{print $1}' ext.out >good.g6
./cycles list <good.g6 >extarcs.out
"$py" orders.py >orders.log
{ for n in {1..10};do /opt/homebrew/bin/geng -qk $n;done; }| ./k4 >k4.log
/opt/homebrew/bin/geng -utC 14 2>count.log
/opt/homebrew/bin/geng -tC 14 43/512 >part.g6
./sinkc <part.g6 >part.out
./checkc part.g6 <part.out >part.bad
"$py" supplement.py >supplement.log
