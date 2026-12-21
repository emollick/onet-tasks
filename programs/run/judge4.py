"""Time saved: the two questions behind the map's headline (since 2026-12-11; the author of the study asked for time as the outcome, with "no human effort needed" as a real result). Every agent is claude-opus-5-6.
hours: three people who know the trade, each alone, see the request and its files and no work at all. They say how long a typical professional would need from scratch.
left:  three judges, each alone, see the work and the mistakes that were confirmed (judge3.py, step 2). They say what a person still has to do before the work can be used: nothing, some work (each thing with its minutes), or start again.
Work by people (GDPval) gets the same questions. Every number on the map is the middle one of three answers (settle).
The two were one question in a first test (03:18Z). Judges then gave more hours when the longer of two pieces for the same request lay in the folder, so the hours are now asked before and apart from any work."""
import statistics as st
from standing import SYSTEM, FOLDER
N_HOURS, N_LEFT = 3, 3
LEFT = ['nothing', 'some work', 'start again']

HOURS_SCHEMA = {"type": "object", "properties": {"hours": {"type": "number", "description": "Hours a typical professional in this job would need to do this request from scratch"}, "why": {"type": "string", "description": "Under 40 words: what takes the time"}}, "required": ["hours", "why"], "additionalProperties": False}
LEFT_SCHEMA = {"type": "object", "properties": {
    "left": {"type": "string", "enum": LEFT},
    "todo": {"type": "array", "description": "What a person has to do before the work can be used, the most important first. Empty unless left is \"some work\"", "items": {"type": "object", "properties": {"what": {"type": "string", "description": "One plain sentence under 30 words, for a reader from outside the trade"}, "minutes": {"type": "integer", "description": "Minutes a professional who knows the job would need for it. Count work that two items share only once"}}, "required": ["what", "minutes"], "additionalProperties": False}},
    "why": {"type": "string", "description": "Under 40 words, for a reader from outside the trade: why the work can be used as it is, or why not"},
    "reading": {"type": "integer", "description": "Minutes the person who asked would need to read the work through"}}, "required": ["left", "todo", "why", "reading"], "additionalProperties": False}


def hours_prompt(occ, names):
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
- brief.md, the request
- inputs/, the files that came with it: {', '.join(names) or 'none'}

# What to do
Read the request and look through the files that came with it. Then estimate how many hours a typical professional in this job would need to do this request from scratch, with the same files and to the ordinary standard of the trade. Count working time only, at the pace of a normal day.
Do not do the work itself."""


def left_prompt(occ, listing, mistakes):
    lst = '\n'.join('- ' + m['what'] for m in mistakes) or '- Nothing was found.'
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{FOLDER}
Files in views/ and submission/:
{listing}

# What is wrong with it
The work was tested closely, and these points were confirmed. A test like that turns up something in nearly every piece of work, whoever made it.
{lst}

# What to do
1. Read the request and look through the files that came with it. Then open everything that was handed in, to the end, including the page images of anything visual.
2. Say what a person still has to do before the work can be used for what it was asked for. Decide this the way people decide it about work from a good colleague. Such work usually has small faults, and it is used as it is.
- nothing: you would use it as it stands. This is the answer whenever a sensible person would do so, even if they could see its faults. A fault needs nobody's time if a professional's own version might well have had it and it would not change what anyone does with the work.
- some work: something has to be put right or added first. List each thing that has to be done, with the minutes a professional who knows the job would need to find the place, work out what is right and change it everywhere it appears. Leave out whatever could stay as it is.
- start again: putting it right would take as long as doing the whole request afresh.
Reading the work through does not count as something left to do. Neither do matters of taste, or additions that would be nice to have.
3. Apart from all that, estimate how many minutes the person who asked would need to read the work through once."""


def sound_hours(v, last=False): return v['hours'] > 0


def sound(v, last=False):
    """an answer that can be counted: things to do, with minutes, only where some work is left"""
    if v['left'] != 'some work': v['todo'] = []
    return v['left'] != 'some work' or sum(x['minutes'] for x in v['todo']) > 0


def minutes(v, h):
    """what one judge says is left, in minutes; never more than the h hours of doing it all from scratch"""
    return 0 if v['left'] == 'nothing' else h * 60 if v['left'] == 'start again' else min(h * 60, sum(x['minutes'] for x in v['todo']))


def settle(hours, votes):
    """the middle of three answers each: a person's hours from scratch, minutes left, the share of a person's time that is saved, how many of the three say nothing is left, minutes of reading"""
    h = st.median(v['hours'] for v in hours); m = st.median(minutes(v, h) for v in votes)
    return dict(hours=h, left=round(m, 1), saved=1 - m / (h * 60), none=sum(v['left'] == 'nothing' for v in votes), again=sum(v['left'] == 'start again' for v in votes), reading=st.median(v['reading'] for v in votes))
