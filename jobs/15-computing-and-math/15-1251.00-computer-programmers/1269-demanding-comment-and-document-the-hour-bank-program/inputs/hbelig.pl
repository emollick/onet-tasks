#!/usr/bin/perl
# hbelig.pl - hour bank eligibility, monthly
# VERSION 4.4
#
#  1.0  02/09 hb  orig, replaces the Access thing
#  2.0  06/11 hb  disab credit, self pay
#  2.1  10/12 hb  totals page
#  3.0  03/14 hb  into svn
#  3.1  11/14 hb  CR-2014-022 rates out to hbrules.tbl
#  3.2  05/16 hb  CR-2016-009 forfeiture
#  3.3  09/16 hb  CR-2016-017 bigger record
#  3.4  10/17 hb  CR-2017-031 recip in dollars
#  3.5  04/19 hb  CR-2019-008 hold 4417
#  3.5  04/20 hb  waiver per Arthur
#  4.0  02/21 hb  CR-2020-027 class P, class table at the bottom
#  4.2  08/23 hb  CR-2023-011 self pay limits to table, rpt headings
#  4.3  06/24 hb  CR-2024-006 late hours
#  4.4  05/25 hb  CR-2025-009 trailer check

use strict;
use Getopt::Std;

use vars qw(%o %n %q %w %tx %dup %ov %lt @rul $r $wm $cm $lo $rd $ln $pg);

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

# 80 byte record
my $tpl = 'A7 A20 A1 A1 A7 A5 A5 A5 A5 A5 A5 A6 A6 A2 A2 A2 A8 A4';
my @fn  = qw(id nm cl st bk h1 h2 h3 h4 h5 h6 lw ct dm fl lm ud lc);

getopts('m:b:h:r:o:x:p:e:d:v:f', \%o);
for (qw(m b h r o x p e)) {
    bail(8, "missing -$_") unless defined $o{$_};
}
$wm = $o{m};
bail(8, "bad month $wm") unless $wm =~ /^20\d\d(0[1-9]|1[0-2])$/;
$cm = am($wm, 2);
$lo = am($wm, -12);     # take late hours up to 6 months back
$rd = $o{d} || do {
    my @t = localtime;
    sprintf '%04d%02d%02d', $t[5] + 1900, $t[4] + 1, $t[3];
};

open E, ">$o{e}" or bail(8, "$o{e}: $!");
ldrul();
ldcls();
$r = rul($wm);          # rates for the coverage month
ldhrs();

open B, "<$o{b}" or bail(8, "$o{b}: $!");
my $l = <B>;
bail(8, "no header on master") unless $l =~ /^HDR(\d{6})(\d{8})/;
my $hd = $1;
unless ($o{f}) {
    bail(8, "$wm already posted") if $hd ge $wm;
    bail(8, "master is at $hd, cannot post $wm") if am($hd, 1) ne $wm;
}

open O, ">$o{o}" or bail(8, "$o{o}: $!");
open X, ">$o{x}" or bail(8, "$o{x}: $!");
open P, ">$o{p}" or bail(8, "$o{p}: $!");
printf O "%-96s\n", "HDR$wm$rd";
print X "H$cm$rd\n";
hdg();

my $pid = '';
my $eof = 0;
while ($l = <B>) {
    chomp $l;
    if ($l =~ /^TRL(\d{7})/) {
        bail(8, "master count $1 read $n{mr}") if $1 != $n{mr};
        $eof = 1;
        last;
    }
    $n{mr}++;
    my %m;
    @m{@fn} = unpack $tpl, $l;
    bail(8, "master sequence at $m{id}") if $m{id} le $pid;
    $pid = $m{id};

    $m{bk} /= 100;
    $m{h} = [ 0, map { $_ / 10 } @m{qw(h1 h2 h3 h4 h5)} ];
    my ($b0, $s0) = ($m{bk}, $m{st});

    %w = (cr => 0, sp => 0, su => 0, ro => 0, ds => 0, ff => 0);
    for my $t (@{ delete $tx{ $m{id} } || [] }) {
        no strict 'refs';
        &{"tx_$t->[0]"}(\%m, $t);
    }

    my ($chg, $cap, $ini) = lim($m{cl});
    $chg = 0 if $cm ge '202005' && $cm le '202010';     # TEMP - take out after Oct

    if ($m{st} eq 'N') {
        $m{bk} = 0;
        $m{bk} += $_ for @{ $m{h} };
        $m{st} = 'E' if $m{bk} >= $ini;
    }
    else {
        $m{bk} += $w{cr};
    }
    $m{bk} = 0    if $m{bk} < 0;
    $m{bk} = $cap if $m{bk} > $cap;

    my $how = '';
    if ($m{st} ne 'N') {
        my $sh = $chg - $m{bk};
        if ($sh <= 0) {
            $m{bk} -= $chg;
            $how = $w{ds} ? 'D' : 'B';
        }
        # self pay ok if 40 hrs or less short
        elsif ($m{st} eq 'E' && $w{sp} && $sh <= $r->{spm}
               && $w{sp} + .005 >= $sh * $r->{spr}) {
            $w{su} = $sh * $r->{spr};
            $m{bk} = 0;
            $how = 'S';
        }

        if ($how) {
            $m{st} = 'E';
            $m{lm} = 0;
            $m{ct} = $cm;
            printf X "D%-7s%-20s%-1s%-4s%6s%1s\n",
                @m{qw(id nm cl lc)}, $cm, $how;
            $n{cv}++;
            $n{"cv$how"}++;
        }
        else {
            $m{st} = 'L';
            $m{lm}++;
            # lose the bank after 6 months not covered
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

    if ($w{sp} - $w{su} > .005) {
        exc('E11', [ 'S', '', $m{id}, $wm, sprintf('%.2f', $w{sp} - $w{su}) ]);
    }
    $m{dm} = 0 if !$w{ds} && $m{h}[0] > 0;
    $m{fl} = sprintf '%02X', (hex($m{fl}) & ~1) | ($w{ds} ? 1 : 0);
    $m{ud} = $rd;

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

for my $id (sort keys %tx) {
    exc('E02', $_) for @{ $tx{$id} };
}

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

sub rul {
    my $k = shift;
    for (@rul) {
        return $_ if $_->{eff} le $k;
    }
    bail(8, "no rule for $k");
}

sub ldcls {
    while (<DATA>) {
        chomp;
        bail(8, "class table: $_") unless /^[A-Z]\|/;
        my ($c, @v) = split /\|/;
        $ov{$c} = \@v;
    }
}

# class limits. pre-appr (P) have no bank, see table
sub lim {
    my $v = $ov{ $_[0] } || [];
    return ($v->[0] || $r->{chg}, $v->[1] || $r->{cap}, $v->[2] || $r->{ini});
}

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
        if ($f[1] == 4417) { $n{sk}++; next }           # delinquent, hold
        if ($f[0] eq 'H' && $f[1] >= 9000) { exc('E03', \@f); next }
        if ($f[3] gt $wm) { exc('E05', \@f); next }
        if ($f[3] lt $lo) { exc('E07', \@f); next }
        exc('E04', \@f) if $dup{ join '|', @f[0 .. 3] }++;
        push @{ $tx{ $f[2] } }, [@f];
    }
    close H;
    bail(8, "no trailer on hours") unless defined $tc;
    bail(8, "hours trailer $tc/$tq read $n{rd}/$q{rd}")
        if $tc != $n{rd} || abs($tq - $q{rd}) > .005;
}

# ---------------------------------------------------------------- trans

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

# recip money in, convert to our hours, nearest 1/100
sub tx_R {
    my ($m, $t) = @_;
    my $h = int($t->[4] / $r->{rat} * 100) / 100;
    $w{cr} += $h;
    my $i = md($wm, $t->[3]);
    $m->{h}[$i] += $h if $i < 6;
    $m->{lw} = $t->[3] if $t->[3] gt $m->{lw};
}

# 30 hrs/wk, 26 wks max
# 8/18 mbr 1002218 ssn 987-65-4324 out w/ back surgery, dm was wrong, fixed by hand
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

sub tx_S {
    my ($m, $t) = @_;
    $w{sp} += $t->[4];
}

sub tx_A {
    my ($m, $t) = @_;
    if ($m->{st} eq 'N') { exc('E12', $t); return }
    exc('E10', $t) unless $t->[6] =~ /\S/;
    $w{cr} += $t->[4];
}

sub tx_X {
    my ($m, $t) = @_;
    $w{ro} += $t->[4];
    $m->{bk} = 0;
}

# ---------------------------------------------------------------- dates

sub am {
    my ($y, $m) = $_[0] =~ /(....)(..)/;
    my $t = $y * 12 + $m - 1 + $_[1];
    sprintf '%04d%02d', int($t / 12), $t % 12 + 1;
}

sub md {
    my ($a, $b) = @_;
    (substr($a, 0, 4) - substr($b, 0, 4)) * 12 + substr($a, 4) - substr($b, 4);
}

sub hlf {
    my $x = shift;
    int($x * 2 + .5) / 2;
}

# ---------------------------------------------------------------- print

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

sub exc {
    my ($c, $t) = @_;
    $n{ex}++;
    printf E "%s %-34s %s\n", $c, $et{$c},
        join '|', map { defined $_ ? $_ : '' } @{$t}[0 .. 6];
}

sub bail {
    my ($rc, $s) = @_;
    print "HBELIG ABORT RC=$rc $s\n";
    exit $rc;
}

__DATA__
O|160||480
P||0|160
