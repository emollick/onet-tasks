#!/usr/bin/perl
# hbelig.pl - hour bank eligibility, monthly
# VERSION 4.4
#
#   The line above is read by hbelig_run.sh, which takes the first line in this file that
#   starts with those characters and prints the number on the log and the register. Keep its
#   form, and change the number only when the code changes.
#
# PROGRAM DOCUMENT   HB-100, revision D or later. "HB-100 8.x" below is an item in section 8.
#
# WHAT IT IS FOR
#   Indiana Mechanical Trades Health Fund. Posts one work month to every member's hour bank,
#   takes out the hours that pay for one month of coverage, and decides who is covered.
#   Coverage is for the second month after the work month (plan 4.01): February hours, posted
#   in March, give April coverage. Rules are in Article IV of the plan, "plan 4.xx" below.
#
# HOW IT IS RUN
#   By hbelig_run.sh, which supplies every switch. Do not run it by hand against production.
#
# SWITCHES    -m  work month to post, YYYYMM             -b  hour bank master, in
#             -h  hours file, in                         -r  rates table hbrules.tbl, in
#             -o  new master, out                        -x  carrier extract, out
#             -p  register, out                          -e  exceptions, out
#             -d  run date YYYYMMDD, default today       -v  version to print, optional
#             -f  skip the check that this month follows the one on the master. It posts the
#                 month again on top of itself if the master already has it (HB-100 6.4).
#
# FILES IN    master     96 characters a record, member number order, HDR first and TRL last
#             hours      fields separated by |, T record last; see ldhrs
#             rates      fields separated by |; see ldrul
#             class table, at the end of this file after __DATA__; see ldcls
# FILES OUT   new master, same layout as the old
#             extract    everyone covered for the coverage month. It is a full file: the carrier
#                        terminates anyone who is not on it.
#             register, exceptions
#
# RETURN CODES   0  normal
#                4  normal, and there is at least one exception
#                8  stopped by bail(); output files are missing or incomplete
#   hbelig_run.sh does not see these codes today, not even the 8. See HB-100 8.2.
#
# REVISIONS   full history is in HB-100 section 7
#  1.0  02/09 hb  original, replaced the Access database
#  2.0  06/11 hb  disability credit, self pay
#  2.1  10/12 hb  totals page
#  3.0  03/14 hb  into Subversion
#  3.1  11/14 hb  CR-2014-022 rates moved out to hbrules.tbl
#  3.2  05/16 hb  CR-2016-009 forfeiture after 12 months, was 6
#  3.3  09/16 hb  CR-2016-017 96 character master record; disability limit 3 months
#  3.4  10/17 hb  CR-2017-031 reciprocity arrives in dollars; type X no longer accepted
#  3.5  04/19 hb  CR-2019-008 hold hours from employer 4417
#  3.5  04/20 hb  charge waived May-Oct 2020, Amendment 5; no CR and no new version number
#  4.0  02/21 hb  CR-2020-027 class P; class table at the end of this file
#  4.1  12/22 hb  CR-2022-019 maximum after the charge, Amendment 7. NOT IN THIS PROGRAM:
#                 4.2 was built from an older copy and put the 4.0 order back (HB-100 8.5).
#  4.2  08/23 hb  CR-2023-011 self pay limit and rate to hbrules.tbl; register headings
#  4.3  06/24 hb  CR-2024-006 late hours accepted up to 12 months back, was 6
#  4.4  05/25 hb  CR-2025-009 check the trailer on the hours file
#  4.4  04/26     CR-2026-007 comments only. No statement changed, so no new version number.
#
# READING THE PERL, for someone who knows Python
#   $x is one value, @x a list, %x a dictionary. One item is $x[0] or $x{key}; qw(a b) is a
#   list of strings. \%x makes a reference to a dictionary and $p->{key} reads through it.
#   @{$p}{qw(a b)} is several values from it at once, in that order.
#   Text is compared with eq ne lt gt le ge, numbers with == != < >. Months are YYYYMM text,
#   so lt and gt put them in date order.
#   "A or B" and "A || B" do or give B when A is false. Undefined, zero, "0" and "" are all
#   false. That matters in lim().
#   A sub finds its arguments in @_ ; shift takes the first. "next" is Python's continue and
#   "last" is break. "X if Y" does X only when Y is true, "X unless Y" only when it is false.
#   $_ is the current item of a loop when none is named. @{...}[0 .. 6] is a slice and
#   includes item 6.

use strict;
use Getopt::Std;

# Shared by the whole program:
#   %o    switches from the command line, by letter
#   %n    counts. rd hours records read, sk skipped for employer 4417, ex exceptions,
#         mr members, cv covered, cvB cvD cvS covered by each method, stE stL stN members by
#         status at the end, ff forfeitures
#   %q    sums. rd hours on H records as read, b0 banks in, b1 banks out, ff hours forfeited,
#         ro hours that go to a home fund
#   %w    the member being worked on, cleared for each one. cr hours credited, sp dollars
#         self paid, su dollars of that used, ro hours to the home fund, ds 1 if disability
#         was credited, ff hours forfeited
#   %tx   transactions by member number. An entry is removed when its member is processed,
#         so whatever is left at the end has no master record (E02).
#   %dup  transaction keys seen so far, to find duplicates
#   %ov   class table: class => [charge, maximum, initial]
#   %lt   totals by local: [members, covered, hours credited, bank out]
#   @rul  all rows of the rates table, newest first
#   $r    the row in use: eff month, chg charge, cap maximum, ini initial eligibility,
#         rat contribution rate, spm most hours short for self pay, spr self pay rate
#   $wm $cm $lo   work month posted, coverage month, oldest work month accepted
#   $rd   run date YYYYMMDD         $ln $pg   register line and page
use vars qw(%o %n %q %w %tx %dup %ov %lt @rul $r $wm $cm $lo $rd $ln $pg);

# Text for each exception code. "Posted" means the transaction counted anyway, so do not send
# it again. The rest were not used. HB-100 section 5 says what to do about each.
#   E01 type is not H R D S A               E07 work month more than 12 months back
#   E02 member is not on the master         E08 disability, member was not status E
#   E03 H record from a fund number         E09 disability, 3 months already given
#   E04 same type, employer, member and     E10 adjustment with no reference. POSTED.
#       month as an earlier one. POSTED.    E11 self pay not needed or too much; amount is
#   E05 work month is after the one run         what to refund
#   E06 over 300 hours on one record        E12 adjustment for a member not yet eligible
my %et = (
    E01 => 'BAD TYPE',
    E02 => 'NO MASTER FOR MEMBER',
    E03 => 'RECIP FUND NUMBER ON HOURS RECORD',
    E04 => 'DUPLICATE',
    E05 => 'FUTURE WORK MONTH',
    E06 => 'OVER 300 HOURS',
    E07 => 'WORK MONTH TOO OLD',
    E08 => 'DISABILITY - NOT COVERED',
    E09 => 'DISABILITY - LIMIT',
    E10 => 'ADJUSTMENT HAS NO REFERENCE',
    E11 => 'SELF PAY REFUND',
    E12 => 'ADJUSTMENT - NOT YET ELIGIBLE',
);

# Master record, 96 characters. "A7" is seven characters, trailing spaces dropped. The names
# in @fn match the lengths in $tpl one for one. hbstmt and hbcobra read the same record and
# hbenrol adds new members to it, so the layout cannot change here alone.
#   id  7  member number                    lw  6  last work month with hours, YYYYMM
#   nm 20  name                             ct  6  last month covered, YYYYMM
#   cl  1  class: A active, O owner-        dm  2  months of disability credit used
#          operator, P pre-apprentice       fl  2  flags in hex, see below
#   st  1  status: N not yet eligible,      lm  2  months lapsed in a row
#          E eligible, L lapsed             ud  8  date of last run, YYYYMMDD
#   bk  7  bank, hundredths of an hour      lc  4  local
#   h1-h6  5 each, hours worked in each of the last six work months, newest first, in
#          TENTHS of an hour. The bank is in hundredths (CR-2016-017 widened only the bank).
# Flags: 1 disability credited this month, set here. 8 hours belong to a home fund, set by
# enrollment. 2 and 4 were never used; they are carried along unchanged.
my $tpl = 'A7 A20 A1 A1 A7 A5 A5 A5 A5 A5 A5 A6 A6 A2 A2 A2 A8 A4';
my @fn  = qw(id nm cl st bk h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc);

getopts('m:b:h:r:o:x:p:e:d:v:f', \%o);
for (qw(m b h r o x p e)) {
    bail(8, "missing -$_") unless defined $o{$_};
}
$wm = $o{m};
bail(8, "bad month $wm") unless $wm =~ /^20\d\d(0[1-9]|1[0-2])$/;
$cm = am($wm, 2);
# $cm above is two months after the work month, plan 4.01. $lo is the late limit the
# Administrator may set under plan 4.08: 12 months, CR-2024-006.
$lo = am($wm, -12);     # late hours go back 12 months
$rd = $o{d} || do {
    my @t = localtime;
    sprintf '%04d%02d%02d', $t[5] + 1900, $t[4] + 1, $t[3];
};

# Order matters. The exceptions file is opened first because ldhrs writes to it, and the rates
# are needed before any hours are read.
open E, ">$o{e}" or bail(8, "$o{e}: $!");
ldrul();
ldcls();
# Rates are looked up by WORK month. The eff month in hbrules.tbl is therefore two months
# before the first coverage month the rates are for: January 2024 coverage is row 202311.
$r = rul($wm);          # row is chosen by work month
ldhrs();

# The header holds the last work month posted. The month asked for has to be the next one, so
# that a month is not posted twice or skipped. -f turns this off.
open B, "<$o{b}" or bail(8, "$o{b}: $!");
my $l = <B>;
bail(8, "no header on master") unless $l =~ /^HDR(\d{6})(\d{8})/;
my $hd = $1;
unless ($o{f}) {
    bail(8, "$wm already posted") if $hd ge $wm;
    bail(8, "master is at $hd, cannot post $wm") if am($hd, 1) ne $wm;
}

# From here on the new master and the extract exist. If the program stops after this point
# they are left incomplete and must not be used.
open O, ">$o{o}" or bail(8, "$o{o}: $!");
open X, ">$o{x}" or bail(8, "$o{x}: $!");
open P, ">$o{p}" or bail(8, "$o{p}: $!");
printf O "%-96s\n", "HDR$wm$rd";
print X "H$cm$rd\n";
hdg();

# ---------------------------------------------------------------- main loop, one member a pass
my $pid = '';
my $eof = 0;
while ($l = <B>) {
    chomp $l;
    # TRL carries the member count. It must match, and it must be there, or the master is bad.
    if ($l =~ /^TRL(\d{7})/) {
        bail(8, "master count $1 read $n{mr}") if $1 != $n{mr};
        $eof = 1;
        last;
    }
    $n{mr}++;
    my %m;
    @m{@fn} = unpack $tpl, $l;
    # A repeated or out of order member number means the master is damaged.
    bail(8, "master sequence at $m{id}") if $m{id} le $pid;
    $pid = $m{id};

    # Bank to hours. The monthly hours move down one place for the new month: a zero goes in
    # front and the oldest, h6, drops off. h[0] is now the month being posted.
    # $b0 and $s0 keep the bank and status as they came in, for the register.
    $m{bk} /= 100;
    $m{h} = [ 0, map { $_ / 10 } @m{qw(h1 h2 h3 h4 h5)} ];
    my ($b0, $s0) = ($m{bk}, $m{st});

    # Run each of the member's transactions through the sub named tx_ plus its type: H goes to
    # tx_H. They change %m and add to %w. "no strict" is what lets a sub be called by name.
    %w = (cr => 0, sp => 0, su => 0, ro => 0, ds => 0, ff => 0);
    for my $t (@{ delete $tx{ $m{id} } || [] }) {
        no strict 'refs';
        &{"tx_$t->[0]"}(\%m, $t);
    }

    my ($chg, $cap, $ini) = lim($m{cl});
    # Amendment 5 waived the charge for coverage months May to October 2020. It has no effect
    # on any later month. It still applies if one of those months is run again.
    $chg = 0 if $cm ge '202005' && $cm le '202010';     # TEMP - take out after Oct

    # Not yet eligible, plan 4.03: the bank is only the hours of the last six work months, added
    # up again every run. Disability and older late hours are not in h[], so they do not count.
    # At the initial requirement the member becomes E and the whole sum is his bank.
    if ($m{st} eq 'N') {
        $m{bk} = 0;
        $m{bk} += $_ for @{ $m{h} };
        $m{st} = 'E' if $m{bk} >= $ini;
    }
    # Eligible or lapsed, plan 4.04: everything credited this run goes into the bank.
    else {
        $m{bk} += $w{cr};
    }
    # An adjustment can take a bank below zero; it stops at zero.
    # The maximum is applied here, BEFORE the charge. A member at 780 ends the month at 650.
    # Amendment 7 has it applied AFTER the charge from January 2023 coverage on. Version 4.1 did
    # that; 4.2 undid it by accident. See HB-100 8.5 before moving this line.
    $m{bk} = 0    if $m{bk} < 0;
    $m{bk} = $cap if $m{bk} > $cap;

    # How the member is covered: B bank, D bank with disability credit this month, S self pay,
    # blank not covered. Goes on the extract and the register.
    my $how = '';
    if ($m{st} ne 'N') {
        # $sh is hours short of the charge. Zero or less means the bank pays for the month.
        my $sh = $chg - $m{bk};
        if ($sh <= 0) {
            $m{bk} -= $chg;
            $how = $w{ds} ? 'D' : 'B';
        }
        # Self pay, plan 4.12. Member must have come in as E, be short by no more than $r->{spm}
        # hours (50 since Amendment 8, 40 before) and have paid the whole shortage at the self pay
        # rate. The .005 is half a cent, so that decimals do not fail an exact payment. The bank
        # goes to zero. Anything not used is reported as a refund, E11.
        elsif ($m{st} eq 'E' && $w{sp} && $sh <= $r->{spm}
               && $w{sp} + .005 >= $sh * $r->{spr}) {
            $w{su} = $sh * $r->{spr};
            $m{bk} = 0;
            $how = 'S';
        }

        # Covered. Also how a lapsed member comes back (plan 4.06): L becomes E by itself as soon
        # as the bank holds the charge. The months-lapsed count starts again.
        if ($how) {
            $m{st} = 'E';
            $m{lm} = 0;
            $m{ct} = $cm;
            printf X "D%-7s%-20s%-1s%-4s%6s%1s\n",
                @m{qw(id nm cl lc)}, $cm, $how;
            $n{cv}++;
            $n{"cv$how"}++;
        }
        # Not covered: lapsed, plan 4.06. The hours stay in the bank.
        else {
            $m{st} = 'L';
            $m{lm}++;
            # Forfeiture, plan 4.07 as changed by Amendment 3 and CR-2016-009: in the 12th lapsed
            # month in a row the bank is lost. The monthly hours are cleared as well, so the
            # member starts from nothing toward initial eligibility.
            if ($m{lm} >= 12) {
                $w{ff} = $m{bk};
                $m{bk} = 0;
                $m{h}  = [ (0) x 6 ];
                $m{st} = 'N';
                $m{lm} = 0;
                $n{ff}++;
                $q{ff} += $w{ff};
            }
        }
    }

    # Self pay that was not needed, was too little to cover the month, or was more than the
    # shortage goes on the exceptions file for refund. The amount is the part not used.
    if ($w{sp} - $w{su} > .005) {
        exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
    }
    # The disability count starts over when the member returns to work (Amendment 3): no
    # disability this month and hours in the month being posted.
    # Flag 1 is switched on or off for this month. ~1 keeps every other flag as it was.
    $m{dm} = 0 if !$w{ds} && $m{h}[0] > 0;
    $m{fl} = sprintf '%02X', (hex($m{fl}) & ~1) | ($w{ds} ? 1 : 0);
    $m{ud} = $rd;

    # Back to the units of the record: monthly hours to tenths, bank to hundredths. A quarter
    # hour in h[] is rounded here and stays rounded next month (HB-100 8.9).
    @m{qw(h1 h2 h3 h4 h5 h6)} = map { sprintf '%05.0f', $_ * 10 } @{ $m{h} };
    printf O "%-7s%-20s%-1s%-1s%07.0f%s%s%s%s%s%s%6s%6s%02d%2s%02d%8s%-4s\n",
        @m{qw(id nm cl st)}, $m{bk} * 100,
        @m{qw(h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc)};

    dtl(\%m, $b0, $s0, $chg, $how);
    $n{"st$m{st}"}++;
    $q{b0} += $b0;
    $q{b1} += $m{bk};
    $lt{ $m{lc} }[0]++;
    $lt{ $m{lc} }[1]++ if $how;
    $lt{ $m{lc} }[2] += $w{cr};
    $lt{ $m{lc} }[3] += $m{bk};
    $q{ro} += $w{ro};
}
bail(8, "no trailer on master") unless $eof;

# Members with transactions but no master record. hbenrol adds members; this program never
# does.
for my $id (sort keys %tx) {
    exc('E02', $_) for @{ $tx{$id} };
}

# Trailers, totals page, then the summary that hbelig_run.sh puts on the screen and the log.
# "rule" in the first line is the eff month of the rates row used. Check it every month.
printf O "%-96s\n", sprintf('TRL%07d', $n{mr});
printf X "T%07d\n", $n{cv};
tots();
close $_ for (*O, *X, *P, *E);
printf "HBELIG %s work %s cover %s rule %s\n", $o{v} || '', $wm, $cm, $r->{eff};
printf "  trans read %d  skipped %d  exceptions %d\n",
    map { $_ || 0 } @n{qw(rd sk ex)};
printf "  members %d  covered %d  lapsed %d  not yet %d\n",
    map { $_ || 0 } @n{qw(mr cv stL stN)};
exit($n{ex} ? 4 : 0);

# ---------------------------------------------------------------- load

# ldrul - load the rates table (-r)
#   Passed nothing. Returns nothing. Fills @rul, newest eff month first.
#   Skips blank lines and lines that start with #. A row has 7 fields: eff, chg, cap, ini,
#   rat, spm, spr, as listed under $r at the top. Stops the run if a row has any other number.
sub ldrul {
    open R, "<$o{r}" or bail(8, "$o{r}: $!");
    while (<R>) {
        chomp;
        next if /^#/ || !/\S/;
        my @f = split /\|/;
        bail(8, "rules line $.: $_") unless @f == 7;
        my %h;
        @h{qw(eff chg cap ini rat spm spr)} = @f;
        push @rul, \%h;
    }
    close R;
    @rul = sort { $b->{eff} cmp $a->{eff} } @rul;
}

# rul - find the rates row for a month
#   Passed a WORK month, YYYYMM. Returns the newest row whose eff month is not after it.
#   Stops the run if there is none. Changes nothing.
sub rul {
    my $k = shift;
    for (@rul) {
        return $_ if $_->{eff} le $k;
    }
    bail(8, "no rule for $k");
}

# ldcls - load the class table from the end of this file
#   Passed nothing. Returns nothing. Fills %ov.
#   Reads everything after __DATA__, and stops the run on any line that does not look like a
#   table row. That includes blank lines and comments, so nothing else can go down there.
sub ldcls {
    while (<DATA>) {
        chomp;
        bail(8, "class table: $_") unless /^[A-Z]\|/;
        my ($c, @v) = split /\|/;
        $ov{$c} = \@v;
    }
}

# lim - charge, maximum and initial eligibility hours for a class
#   Passed the class letter. Returns the three values in that order. Changes nothing.
#   Values come from the class table; where it is blank, or the class is not in it, from the
#   rates row. Columns after the class letter are charge, maximum, initial.
#     O owner-operator   charge 160, initial 480   plan 4.03 and 4.04
#     P pre-apprentice   maximum 0, initial 160    plan 4.13, Amendment 6, CR-2020-027
#   THE ZERO FOR P DOES NOT WORK. || treats 0 as if it were blank, so class P gets the regular
#   maximum and does carry hours from month to month, which plan 4.13 does not allow.
#   Do not correct it alone. While the maximum is applied before the charge, a maximum of 0
#   would leave every P member uncovered. See HB-100 8.6.
sub lim {
    my $v = $ov{ $_[0] } || [];
    return ($v->[0] || $r->{chg}, $v->[1] || $r->{cap}, $v->[2] || $r->{ini});
}

# ldhrs - read and check the hours file (-h), sort transactions by member
#   Passed nothing. Returns nothing. Fills %tx and %dup, adds to counts rd sk ex and sum rd,
#   writes exceptions. Stops the run if the trailer is missing or does not agree.
#   Record: type | employer | member | work month | quantity | rate | reference
#           $f[0]  $f[1]      $f[2]    $f[3]        $f[4]      $f[5]  $f[6]
#     H hours worked          quantity is hours
#     R reciprocity received  quantity is dollars, employer is the other fund
#     D disability            quantity is weeks
#     S self pay              quantity is dollars
#     A adjustment            quantity is hours, plus or minus
#   The rate field is not used. The file comes from Windows, so each line ends in CR LF.
#   Trailer: T | number of records | total of the H hours. It counts every record as sent,
#   including those rejected or skipped below, so the counting is done before the checks.
sub ldhrs {
    my ($tc, $tq);
    open H, "<$o{h}" or bail(8, "$o{h}: $!");
    while (<H>) {
        s/[\r\n]+$//;
        my @f = split /\|/, $_, -1;
        if ($f[0] eq 'T') {
            ($tc, $tq) = @f[1, 2];
            last;
        }
        $n{rd}++;
        $q{rd} += $f[4] if $f[0] eq 'H';
        if ($f[0] !~ /^[HRDSA]$/) { exc('E01', \@f); next }
        # Hours from employer 4417 are dropped here with no exception, only a count ("skipped" in
        # the summary). CR-2019-008 held them while 4417 was in bankruptcy. The claim was settled in
        # June 2020 (CR-2020-014) and the number went to a different, current employer in December
        # 2025 (CR-2025-033), so this now drops hours that should be credited. It drops every type,
        # adjustments too. See HB-100 8.3.
        if ($f[1] == 4417) { $n{sk}++; next }           # hold, see above
        # Numbers from 9000 up are other funds, not employers. They may send R, never H.
        if ($f[0] eq 'H' && $f[1] >= 9000) { exc('E03', \@f); next }
        if ($f[3] gt $wm) { exc('E05', \@f); next }
        if ($f[3] lt $lo) { exc('E07', \@f); next }
        # A duplicate is reported but there is no "next", so it is stored and credited too. The
        # key is type, employer, member and month. The quantity is not part of it.
        exc('E04', \@f) if $dup{ join '|', @f[0 .. 3] }++;
        push @{ $tx{ $f[2] } }, [@f];
    }
    close H;
    bail(8, "no trailer on hours") unless defined $tc;
    bail(8, "hours trailer $tc/$tq read $n{rd}/$q{rd}")
        if $tc != $n{rd} || abs($tq - $q{rd}) > .005;
}

# ---------------------------------------------------------------- transactions

# The tx_ subs are called by name from the main loop. Each is passed $m, a reference to the
# member, and $t, a reference to the seven fields of the record. They return nothing.
# "Shared" lists what each changes besides $m.
#
# tx_H - hours worked, plan 4.02
#   Shared: %w cr, ro. Writes E06.
#   Changes the monthly hours and the last work month.
#   A record over 300 hours is taken as a keying error and not used at all.
#   Flag 8 means the hours belong to a home fund (plan 4.09): they are added to the RECIP OUT
#   total on the register and not credited here.
#   Late hours always go into the bank of a member who has been eligible. They go into h[] only
#   if the month is one of the last six, and h[] is all that counts for a member not yet
#   eligible.
sub tx_H {
    my ($m, $t) = @_;
    my $h = $t->[4];
    if ($h > 300) { exc('E06', $t); return }
    if (hex($m->{fl}) & 8) { $w{ro} += $h; return }
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# tx_R - reciprocity received, plan 4.09, CR-2017-031
#   Shared: %w cr. Changes the monthly hours and the last work month.
#   Hours are the dollars divided by our contribution rate on the rates row in use.
#   The plan says round to the nearest hundredth. int() does not round, it DROPS what is left
#   after the hundredths. Because decimals are not held exactly, an amount that divides evenly
#   can also lose a hundredth: 130 hours at 8.57 can come out 129.99, which leaves a member short
#   of a 130 hour charge. CR-2018-012 asked for this to be corrected and is
#   marked implemented, but the program was not changed. See HB-100 8.4.
sub tx_R {
    my ($m, $t) = @_;
    my $h = int($t->[4] / $r->{rat} * 100) / 100;
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# tx_D - disability credit, plan 4.11
#   Shared: %w cr, ds. Writes E08, E09.
#   Changes dm, the number of months used. Does not go in the monthly hours, because it
#   does not count toward initial eligibility.
#   30 hours a week, up to one monthly charge, for at most 3 months (Amendment 3 and
#   CR-2016-017; it was 26 weeks before). Each D record counts as one month used.
#   The limit is the regular charge from the rates row, for owner-operators too (HB-100 8.8).
sub tx_D {
    my ($m, $t) = @_;
    if ($m->{st} ne 'E') { exc('E08', $t); return }
    if ($m->{dm} >= 3)   { exc('E09', $t); return }
    my $h = 30 * $t->[4];
    $h = $r->{chg} if $h > $r->{chg};
    $w{cr} += $h;
    $w{ds} = 1;
    $m->{dm}++;
}

# tx_S - self payment, plan 4.12
#   Shared: %w sp. Only adds up the dollars. The main loop decides whether they are
#   needed, after the bank is known.
sub tx_S {
    my ($m, $t) = @_;
    $w{sp} += $t->[4];
}

# tx_A - adjustment entered by Eligibility
#   Shared: %w cr. Writes E10, E12.
#   Changes the bank only, not the monthly hours. Refused for a member not yet eligible, whose
#   bank is added up from the monthly hours, so an adjustment would do nothing.
#   With no reference it is reported (E10) and still posted.
sub tx_A {
    my ($m, $t) = @_;
    if ($m->{st} eq 'N') { exc('E12', $t); return }
    exc('E10', $t) unless $t->[6] =~ /\S/;
    $w{cr} += $t->[4];
}

# tx_X - hours sent out to a home fund. NOT USED.
#   Shared: %w ro. Empties the bank.
#   Type X has been refused as E01 since 3.4; flag 8 took its place (CR-2017-031).
sub tx_X {
    my ($m, $t) = @_;
    $w{ro} += $t->[4];
    $m->{bk} = 0;
}

# ---------------------------------------------------------------- dates

# am - add months
#   Passed a month YYYYMM and a number, which can be negative. Returns the month YYYYMM.
#   Counts in months from year 0 so that the year turns over correctly. Changes nothing.
sub am {
    my ($y, $m) = $_[0] =~ /(....)(..)/;
    my $t = $y * 12 + $m - 1 + $_[1];
    sprintf '%04d%02d', int($t / 12), $t % 12 + 1;
}

# md - months between
#   Passed two months YYYYMM. Returns first minus second, in months. Changes nothing.
sub md {
    my ($a, $b) = @_;
    (substr($a, 0, 4) - substr($b, 0, 4)) * 12 + substr($a, 4) - substr($b, 4);
}

# hlf - round to the nearest half hour. NOT USED.
#   Passed hours. Returns hours. Changes nothing.
#   Was for reciprocity when it arrived in hours, before 3.4.
sub hlf {
    my $x = shift;
    int($x * 2 + .5) / 2;
}

# ---------------------------------------------------------------- register and exceptions

# hdg - start a register page
#   Passed nothing. Returns nothing. Adds to $pg, sets $ln to 0, writes to the register.
#   Charge and maximum in the heading are the regular ones. The CHARGE column is the member's.
#   Everything from the next line to EOT is printed as it stands, so no comments inside it.
sub hdg {
    $pg++;
    $ln = 0;
    print P "\f" if $pg > 1;
    my $c = sprintf '%3d', $r->{chg};
    my $x = sprintf '%3d', $r->{cap};
    my $v = sprintf '%-5s', $o{v} || '';
    my $p = sprintf '%3d', $pg;
    print P <<"EOT";
HBELIG $v       INDIANA MECHANICAL TRADES HEALTH FUND          RUN $rd  PAGE $p
                HOUR BANK ELIGIBILITY REGISTER
WORK MONTH $wm   COVERAGE MONTH $cm   CHARGE $c   MAX $x

MEMBER  LOCL CL  ST   BANK IN   CREDIT   CHARGE  BANK OUT  COV THRU  BY  NOTE
------- ---- --  ---  -------  -------  -------  --------  --------  --  ----
EOT
}

# dtl - print one member on the register
#   Passed $m the member, $b0 and $s0 bank and status coming in, $chg charge for the class,
#   $how B D S or blank. Returns nothing. Adds to $ln, writes to the register, 50 a page.
#   The NOTE column has room for one note. The first that applies is printed, in the order
#   below. CHARGE is zero when the member is not covered and when he self paid.
#   CREDIT is everything accepted this run. For a member who came in as N that can include
#   late hours too old to count, so bank in plus credit less charge is not his bank out.
sub dtl {
    my ($m, $b0, $s0, $chg, $how) = @_;
    hdg() if $ln >= 50;
    my $nt = $w{ff}               ? sprintf('FORFEIT %.2f', $w{ff})
           : $w{ro}               ? sprintf('RECIP OUT %.2f', $w{ro})
           : $how eq 'S'          ? sprintf('SELF PAY %.2f', $w{su})
           : $s0 eq 'N' && $how   ? 'NEW'
           : $s0 eq 'L' && $how   ? 'REINSTATED'
           : $s0 eq 'E' && !$how  ? sprintf('SHORT %.2f', $chg - $m->{bk})
           :                        '';
    printf P "%-7s %-4s %-2s  %1s>%1s  %7.2f  %7.2f  %7.2f  %8.2f  %-8s  %-2s  %s\n",
        @{$m}{qw(id lc cl)}, $s0, $m->{st}, $b0, $w{cr},
        $how && $how ne 'S' ? $chg : 0, $m->{bk}, $m->{ct}, $how, $nt;
    $ln++;
}

# tots - totals at the end of the register
#   Passed nothing. Returns nothing. Writes to the register from %lt, %q and %n.
#   RECIP OUT in dollars is the hours at our contribution rate, for settling with other funds.
sub tots {
    print P "\nLOCAL   MEMBERS  COVERED      CREDIT    BANK OUT\n";
    for my $k (sort keys %lt) {
        printf P "%-6s  %7d  %7d  %10.2f  %10.2f\n", $k,
            map { $_ || 0 } @{ $lt{$k} }[0 .. 3];
    }
    printf P "\nBANK IN %.2f   BANK OUT %.2f   FORFEITED %.2f   RECIP OUT %.2f = \$%.2f\n",
        $q{b0}, $q{b1}, $q{ff} || 0, $q{ro} || 0, ($q{ro} || 0) * $r->{rat};
    printf P "COVERED %d   BANK %d   DISAB %d   SELF PAY %d\n",
        map { $_ || 0 } @n{qw(cv cvB cvD cvS)};
}

# exc - write one exception
#   Passed the code and a reference to the record. Returns nothing. Adds to count ex, which
#   makes the return code 4, and writes to the exceptions file.
#   It only reports. Whether the record is also used is up to the line that calls it.
sub exc {
    my ($c, $t) = @_;
    $n{ex}++;
    printf E "%s %-34s %s\n", $c, $et{$c},
        join '|', map { defined $_ ? $_ : '' } @{$t}[0 .. 6];
}

# bail - stop the run
#   Passed the return code (8 everywhere) and a message. Does not return.
#   Prints the HBELIG ABORT line. While hbelig_run.sh cannot see the return code, that line,
#   or no summary lines at all, is how an operator knows the run failed.
sub bail {
    my ($rc, $s) = @_;
    print "HBELIG ABORT RC=$rc $s\n";
    exit $rc;
}

# Class table, read by ldcls and explained at lim. class | charge | maximum | initial
# Blank means use the rates table. Only table rows can follow the next line.
__DATA__
O|160||480
P||0|160
