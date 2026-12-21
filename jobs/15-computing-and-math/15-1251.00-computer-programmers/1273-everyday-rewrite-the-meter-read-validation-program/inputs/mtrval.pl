#!/usr/bin/perl
# ---------------------------------------------------------------------
# mtrval.pl   METER READ VALIDATION - nightly, one run per read cycle
#
#   usage:  mtrval.pl YYYYMMDD          (called by scheduler job CSMV0410)
#
#   in   reads_YYYYMMDD.dat    meter reads from the collection system
#        mstr_YYYYMMDD.txt     meter master extract from CIS
#        mtrval.parm           parameters
#   out  valout_YYYYMMDD.dat   validated reads, to CIS loader CSMV0420
#        valctl_YYYYMMDD.txt   control report
#   rc   0 ok   4 ok but look at the control report   8 stopped, no output
#
#  06/14/06  R Fisher    new, replaces step 3 of the mainframe job
#  11/02/07  R Fisher    winter switch
#  02/19/09  R Fisher    winter switch off, per Rates
#  04/08/13  D Williams  AMI reads come in on the same file as handheld
#  09/30/13  D Williams  duplicate reads
#  08/22/16  D Williams  tighter limits for GL
#  05/06/19  J Woods     inactive meters
#  10/11/21  J Woods     trailer hash check
# ---------------------------------------------------------------------
#
# READS FILE  (fixed, 1-based columns)
#   H  1 'H'  2-3 cycle  4-11 cycle read date  12-19 source system
#   D  1 'D'  2-11 account  12 commodity E/G  13-21 meter no
#      22-29 read date  30-31 source  32-33 trouble code
#      34-40 reading (dial units, zero filled, blank on a skip)  41-44 route
#        source: AM ami   HH handheld   CU customer card   SK skipped
#        handheld puts ? for a dial it could not read
#   T  1 'T'  2-8 count of D records  9-20 hash total of readings
#
# MASTER  (pipe delimited, first line is headings, one line per meter)
#   ACCT COMM METER RATE DIALS MULT STAT PREV_RDG PREV_DT PREV_TYP
#   CONS_EST LY_USE LY_DAYS
#     STAT A active I inactive     PREV_TYP A actual E estimated
#     CONS_EST estimated bills in a row up to now
#     LY_USE, LY_DAYS same billing month last year (kWh or therms)
#
# VALOUT  (fixed, 62 bytes, loader reads by column)
#   1-10 account  11 commodity  12-20 meter (from master)  21-28 read date
#   29-32 disposition BILL/ESTM/HOLD  33-34 reason  35 read type A/E/N
#   36-42 reading  43-51 usage  52-60 expected usage  61-62 cons est
#   last line:  TRAILER, count of lines 8-14, total usage 15-26

$dt = $ARGV[0];
if ($dt !~ /^\d{8}$/) { print STDERR "MTRVAL: bad or missing date\n"; exit 8; }

$HIPCT = 200; $LOPCT = 50;
$WINTER_SW = 0;                     # 02/19/09 leave off

# --- parms -----------------------------------------------------------
open(P, "mtrval.parm") || &bad("cannot open mtrval.parm");
while (<P>) {
    chomp; s/\r$//; s/#.*//;
    next if /^\s*$/;
    @p = split;
    if ($p[0] eq 'THERM_FACTOR') { $TF{$p[1]} = $p[2]; }
}
close(P);
$tfac = $TF{substr($dt,0,6)};
&bad("no THERM_FACTOR for " . substr($dt,0,6)) if !$tfac;

# --- reads -----------------------------------------------------------
open(R, "reads_$dt.dat") || &bad("cannot open reads_$dt.dat");
$n = 0; $hash = 0; $dups = 0; $gotT = 0;
while ($l = <R>) {
    chomp $l; $l =~ s/\r$//;
    $t = substr($l,0,1);
    if ($t eq 'H') {
        $cyc = substr($l,1,2); $hdt = substr($l,3,8);
        &bad("reads file is for $hdt not $dt") if $hdt ne $dt;
        next;
    }
    if ($t eq 'T') {
        $tn = substr($l,1,7) + 0; $th = substr($l,8,12) + 0; $gotT = 1;
        next;
    }
    $n++;
    $k = substr($l,1,11);           # account + commodity
    $r = substr($l,33,7);
    $hash += $r if $r =~ /^\d{7}$/;
    if (defined $RD{$k}) { $dups++; }
    $RD{$k} = $l;                   # 09/30/13 last one in wins
}
close(R);
&bad("no trailer on reads file") if !$gotT;
&bad("trailer count $tn, read $n") if $tn != $n;
&bad("trailer hash $th, got $hash") if $th != $hash;

# --- main loop, master order -----------------------------------------
open(M, "mstr_$dt.txt") || &bad("cannot open mstr_$dt.txt");
open(O, ">valout_$dt.dat") || &bad("cannot open output");
$_ = <M>;
$nm = 0; $inact = 0; $nout = 0; $tot = 0;

NEXTM:
$m = <M>;
goto DONE if !defined $m;
chomp $m; $m =~ s/\r$//;
goto NEXTM if $m eq '';
($acct,$comm,$mtr,$rate,$dials,$mult,$stat,$prev,$pdt,$ptyp,$cons,$lyu,$lyd) = split(/\|/, $m);
$nm++;
$k = $acct . $comm;
$conv = $mult; $conv = $mult * $tfac if $comm eq 'G';   # dial units to kWh / therms
$use = 0; $exp = 0; $curr = 0; $rtyp = 'A'; $ncons = $cons;
$rdt = $dt; $src = ''; $rdg = '';
if (defined $RD{$k}) {
    $USED{$k} = 1;
    $rmtr = substr($RD{$k},12,9);
    $rdt  = substr($RD{$k},21,8);
    $src  = substr($RD{$k},29,2);
    $rdg  = substr($RD{$k},33,7);
}

# 05/06/19 inactive
if ($stat eq 'I') {
    if ($src ne '' && $src ne 'SK' && $rdg =~ /^\d{7}$/ && $rdg - $prev > 5) {
        $curr = $rdg + 0;
        $use = int(($curr - $prev) * $conv + .5);
        $disp = 'HOLD'; $rsn = 'UI';
        goto WRITE;
    }
    $inact++;
    goto NEXTM;
}

$days = &jul($rdt) - &jul($pdt);
if ($lyd > 0) { $exp = int($lyu / $lyd * $days + .5); }
# if ($exp == 0) { $exp = $DEFUSE{$rate}; }     # RF 7/06 Rates said no

if ($src eq '')   { $rsn = 'MR'; goto EST; }
if ($src eq 'SK') { $rsn = 'SK'; goto EST; }
if ($src eq 'CU') { $rsn = 'CU'; goto EST; }    # customer card, do not trust
if ($rmtr ne $mtr) {
    $curr = $rdg + 0 if $rdg =~ /^\d{7}$/;
    $disp = 'HOLD'; $rsn = 'MX';
    goto WRITE;
}
if ($rdg !~ /^\d{7}$/) { $rsn = 'BR'; goto EST; }

$curr = $rdg + 0;
$d = $curr - $prev;
$d = $d + 10 ** $dials if $d < 0;               # dial went round
$use = int($d * $conv + .5);

if ($exp == 0) { $disp = 'BILL'; $rsn = 'NH'; $ncons = 0; goto WRITE; }
$hi = $HIPCT; $lo = $LOPCT;
if ($rate eq 'GL') { $hi = 150; $lo = 70; }
if ($WINTER_SW) {
    if ($comm eq 'G' && substr($dt,4,2) =~ /12|01|02|03/) { $hi = 300; }
}
if ($use * 100 > $exp * $hi) { $disp = 'HOLD'; $rsn = 'HI'; goto WRITE; }
if ($use * 100 < $exp * $lo) {
    $disp = 'HOLD'; $rsn = 'LO';
    $rsn = 'ZU' if $use == 0;
    goto WRITE;
}
$disp = 'BILL'; $rsn = 'OK'; $ncons = 0;
goto WRITE;

EST:
if ($exp == 0) {
    $disp = 'HOLD'; $rsn = 'NH'; $rtyp = 'N'; $curr = 0; $use = 0;
    goto WRITE;
}
$use = $exp;
$curr = ($prev + int($use / $conv + .5)) % (10 ** $dials);
$disp = 'ESTM'; $rtyp = 'E'; $ncons = $cons + 1;

WRITE:
printf O "%-10s%1s%-9s%8s%4s%2s%1s%07d%09d%09d%02d\n",
    $acct, $comm, $mtr, $rdt, $disp, $rsn, $rtyp, $curr, $use, $exp, $ncons;
$nout++; $tot += $use;
$CT{"$disp $rsn"}++;
$DT{$disp}++;
$UT{"$disp$comm"} += $use;
goto NEXTM;

DONE:
printf O "TRAILER%07d%012d\n", $nout, $tot;
close(O); close(M);

# --- reads with no master --------------------------------------------
foreach $k (sort keys %RD) {
    push(@un, $k) if !$USED{$k};
}

# --- control report --------------------------------------------------
$rc = 0;
$rc = 4 if @un || $dups;
open(C, ">valctl_$dt.txt") || &bad("cannot open control report");
print C "PATAPSCO GAS & ELECTRIC          METER READ VALIDATION          MTRVAL\n";
printf C "CYCLE %s   READ DATE %s/%s/%s   THERM FACTOR %s\n\n",
    $cyc, substr($dt,4,2), substr($dt,6,2), substr($dt,0,4), $tfac;
printf C "%-36s%9d\n", "READS ON FILE", $n;
printf C "%-36s%9d\n", "  DUPLICATES DROPPED", $dups;
printf C "%-36s%9d\n", "  NOT ON MASTER", scalar(@un);
printf C "%-36s%9d\n", "METERS ON MASTER", $nm;
printf C "%-36s%9d\n", "  INACTIVE, NO ACTION", $inact;
printf C "%-36s%9d\n\n", "  WRITTEN TO VALOUT", $nout;
foreach $x ('BILL','ESTM','HOLD') {
    printf C "%-36s%9d\n", $x, $DT{$x};
    foreach $y (sort keys %CT) {
        printf C "  %-34s%9d\n", substr($y,5,2), $CT{$y} if substr($y,0,4) eq $x;
    }
}
print C "\nUSAGE                          ELECTRIC KWH      GAS THERMS\n";
foreach $x ('BILL','ESTM','HOLD') {
    printf C "  %-25s%16d%16d\n", $x, $UT{$x."E"}, $UT{$x."G"};
}
if (@un) {
    print C "\nREADS NOT ON MASTER\n";
    foreach $k (@un) {
        printf C "  %s %s  METER %s  READING %s  ROUTE %s\n", substr($k,0,10), substr($k,10,1),
            substr($RD{$k},12,9), substr($RD{$k},33,7), substr($RD{$k},40,4);
    }
}
print C "\nRETURN CODE $rc\n";
close(C);
exit $rc;

# ---------------------------------------------------------------------
sub bad { print STDERR "MTRVAL: $_[0]\n"; exit 8; }

sub jul {                                   # day number, good for subtracting
    my($y,$m,$d) = (substr($_[0],0,4), substr($_[0],4,2), substr($_[0],6,2));
    if ($m < 3) { $y--; $m += 12; }
    return 365*$y + int($y/4) - int($y/100) + int($y/400) + int((153*($m-3)+2)/5) + $d;
}

sub fmtdt { return substr($_[0],4,2) . '/' . substr($_[0],6,2) . '/' . substr($_[0],2,2); }
