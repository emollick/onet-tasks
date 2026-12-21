"""Keeps this machine's clock right while agents work. usage: clockguard.py <log file> [<log file in the shared folder>]
An agent works as the administrator and shares the machine's clock with everybody else. Now and then one sets it ("date -s") to see how its own program behaves on another day. Then every secure connection fails,
because the certificates seem to have run out: the calls of all agents, the shared folder, and the machine's own thread, so that nobody can put it right (m4, 00:22:34Z on Dec 14: 2027-09-12 12:00:00. Probably also m8, 00:20Z on Dec 13).
So five times a second the clock is compared with the time since the machine was started, which nobody can set. When the two have moved apart by more than two seconds at once, the clock is put back to where it belongs.
After that, and every ten minutes, the true time is asked for (the date in an answer of the model's own address). If the clock is more than two minutes away from it, twice in a row, the clock is set to the true time.
It touches nothing but the clock. The agent's command succeeds, but a moment later the clock is right again."""
import email.utils, os, re, subprocess, sys, threading, time
LOGS = sys.argv[1:3] or ['/home/study/factory/clock.log']
REAL, BOOT = time.CLOCK_REALTIME, time.CLOCK_BOOTTIME
now = lambda: time.clock_gettime(REAL) - time.clock_gettime(BOOT)   # when the machine was started, by its clock. It stays the same as long as nobody sets the clock
off = now(); ask_at = 0.0; answer = []; busy = False; far = []; tell = True


def say(*a, look=False):
    """a line in the logs, written in the background: neither the shared folder nor another program's command line may hold up the guard"""
    l = time.strftime('%m-%d %H:%M:%S ', time.gmtime()) + ' '.join(map(str, a))
    def write():
        m = ' '.join([l, *(who() if look else [])])
        for f in LOGS:
            try:
                with open(f, 'a') as o: o.write(m + '\n')
            except OSError: pass
    threading.Thread(target=write, daemon=True).start()


def put(o):
    """sets the clock so that the machine was started at o"""
    try: time.clock_settime(REAL, time.clock_gettime(BOOT) + o); return True
    except OSError as x: say('THE CLOCK COULD NOT BE SET:', repr(x)); return False


def true_time():
    """asks for the true time in the background, with the certificate checked as always. [what off should be] or nothing"""
    global busy
    try:
        r = subprocess.run(['curl', '-sI', '-m', '15', 'https://api.anthropic.com/'], capture_output=True, text=True, timeout=25, env={**os.environ, 'LC_ALL': 'C'}).stdout; b = time.clock_gettime(BOOT); m = re.search(r'(?im)^date:\s*(.+?)\s*$', r)
        if m: answer.append(email.utils.parsedate_to_datetime(m[1]).timestamp() + .5 - b)
    except Exception: pass
    finally: busy = False


def who():
    """commands at work that name a way to set the clock, for the log: which piece, and what it ran"""
    out = []
    for p in os.listdir('/proc'):
        if not p.isdigit() or int(p) == os.getpid(): continue
        try: c = open(f'/proc/{p}/cmdline').read().replace('\0', ' ')
        except OSError: continue
        if len(c) < 200000 and 'clockguard' not in c and (m := re.search(r'date\s+(-u\s+)?(-s|--set)|clock_settime|settimeofday|timedatectl|hwclock', c)):
            q = int(p); box = ''
            for _ in range(40):
                try: s = open(f'/proc/{q}/stat').read(); q = int(s[s.rindex(')') + 2:].split()[1]); b = re.search(r'/tasks/(\S+)', open(f'/proc/{q}/cmdline').read().replace('\0', ' '))
                except (OSError, ValueError, IndexError): break
                if b: box = b[1]; break
                if q < 2: break
            out.append(f'[{p} {box}] ' + re.sub(r'\s+', ' ', c[max(0, m.start() - 160):m.end() + 160]))
    return out[:6]


say('started, the clock says', time.strftime('%F %T', time.gmtime()), 'as number', os.getpid())
while True:
    d = now() - off
    if abs(d) > 2: put(off); say(f'somebody set the clock by {d:+.1f} s. It is put back.', look=True); ask_at = 0.0; tell = True
    else: off += d   # the small corrections that a machine makes to its own clock
    b = time.clock_gettime(BOOT)
    if answer:
        e = answer.pop() - off
        if abs(e) > 120:
            far.append(e)
            if len(far) > 1 and abs(far[-1] - far[-2]) < 5: off += e; put(off); say(f'the clock was {-e:+.1f} s away from the true time. It is set.'); far.clear()
            else: ask_at = b + 5
        else:
            if tell: say(f'compared with the true time: {-e:+.1f} s away')
            far.clear(); tell = False; ask_at = b + 600
    elif b >= ask_at and not busy: busy = True; ask_at = b + 60; threading.Thread(target=true_time, daemon=True).start()   # no answer within a minute: once more
    time.sleep(.2)
