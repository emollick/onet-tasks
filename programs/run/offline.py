"""What the writers of assignments and the workers asked the internet for after it was cut off for them (from 08:00Z on 2026-12-11, 3 a.m. Eastern, when every machine had the new code), from the ledgers that every machine copies to the shared folder.
count() -> (runs since then, how many of them tried to download software, the other addresses that nobody has looked at yet). A run is one assignment written or one attempt, finished or not."""
import calendar, collections, glob, json, re, sys
from concurrent.futures import ThreadPoolExecutor
START = calendar.timegm((2026, 12, 11, 8, 0, 0))
SOFT = ('pypi.org', 'pythonhosted.org', 'npmjs.org', 'ubuntu.com', 'debian.org', 'soliditylang.org', 'crates.io', 'golang.org', 'docker.com', 'docker.io', 'mcr.microsoft.com', 'packages.microsoft.com', 'github.com', 'rubygems.org', 'maven.org', 'anaconda.org', 'r-project.org', 'ghcr.io', 'gcr.io')
OWN = {'redirector.gvt1.com', '127.0.0.1', 'localhost', 'x', 'safebrowsing.googleapis.com', 'accounts.google.com', 'clients2.google.com', 'update.googleapis.com', 'www.google.com', 'translate.googleapis.com', 'fonts.googleapis.com', 'fonts.gstatic.com', 'www.googletagmanager.com', 'cdnjs.cloudflare.com'}  # what the browser asks for by itself, or a page that is being tested
MADE = {'www.aguafriapipe.com', 'careers.maumeebendlinen.com', 'www.maumeebendlinen.com', 'maumeebendlinen.com', 'lapeertowel.com', 'cdn.headlandinventory.com', 'pitstone.pellamstorefronts.com', 'www.harrowcreeklocal.org', 'outage.finleyvalleyec.com', 'www.wabasheriefreight.com', 'embed.loadlantern.com', 'rum.pagegauge.net', 'media.pinnaclehillinterpreting.com', 'www.shilsholechoral.com', 'stonearchcraft.org', 'driverline.clinchridgefreight.com', 'edd.tablerockanalytical.com', 'portal.tablerockanalytical.com', 'staging-www.tablerockanalytical.com', 'www.tablerockanalytical.com', 'fallsbasin.paystream-ebill.com', 'locator.meterline.net', 'myaccount.fallsbasinwater.org', 'register.soapstonetiming.com'}  # sites of invented companies in the assignments, looked at on 2026-12-12 and 13


def count():
    def rd(f):
        out = []
        for l in open(f, errors='replace'):
            if '"stage"' not in l: continue
            try: d = json.loads(l)
            except ValueError: continue
            if d.get('stage') in ('author', 'attempt') and d['t'] - (d.get('secs') or 0) >= START: out.append((f.split('/')[-2], d['tag'], d['t'], [h.split(':')[0] for h in d.get('asked') or []]))
        return out
    with ThreadPoolExecutor(8) as ex: R = {x[:3]: x[3] for r in ex.map(rd, sorted(glob.glob('/mnt/shared/logs/run[23]/*/ledger*.jsonl')) + sorted(glob.glob('/mnt/shared/logs/rep_*/*/ledger*.jsonl'))) for x in r}
    soft = [k for k, a in R.items() if any(h == s or h.endswith('.' + s) for h in a for s in SOFT)]
    new = {h: k for k, a in R.items() for h in a if h not in OWN | MADE and not re.match(r'(10|127|192\.168|172\.(1[6-9]|2\d|3[01]))\.[\d.]+$', h) and not h.endswith(('.example', '.test')) and not any(h == s or h.endswith('.' + s) for s in SOFT)}
    return len(R), len(soft), new


if __name__ == '__main__': n, s, new = count(); print(n, 'runs,', s, 'tried to download software;', 'LOOK: ' + str(new) if new else 'no address that nobody has looked at')
