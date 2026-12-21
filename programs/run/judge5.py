"""The third question about time (since 2026-12-12). A task counts as "no human effort needed" only if the judges leave nothing to do (judge4.py) AND the checker confirmed no mistake that matters (judge3.py, step 2). The author of the study agreed to this rule at 05:28Z.
So where the judges leave nothing to do and a mistake that matters was confirmed, three more judges, each alone, say how long it takes to put those mistakes right. The middle of their three answers is then the time left for a person.
They are asked only there. Everywhere else the time left is what the judges of judge4.py said. Their own answers stay as they are in every record (time), and these stand beside them (fix).
They are not told what the others said. The words about the minutes are those of judge4.py, and so are the folder and the person they are asked to be."""
import hashlib, json, statistics as st
from standing import SYSTEM, FOLDER
LINE = '\n- message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.'  # as in run2.py
N_FIX = 3
SCHEMA = {"type": "object", "properties": {
    "fixes": {"type": "array", "description": "One entry for every mistake on the list, in the order of the list", "items": {"type": "object", "properties": {
        "mistake": {"type": "integer", "description": "Its number on the list"},
        "what": {"type": "string", "description": "What has to be done to put it right. One plain sentence under 30 words, for a reader from outside the trade"},
        "minutes": {"type": "integer", "minimum": 0, "description": "Minutes a professional who knows the job would need for it, at least 1. Count work that two mistakes share only once, so 0 is right only where the work is already counted under another mistake"}},
        "required": ["mistake", "what", "minutes"], "additionalProperties": False}}}, "required": ["fixes"], "additionalProperties": False}


def prompt(occ, listing, mistakes, message=False):
    """mistakes: the texts of the confirmed mistakes that matter. message: the AI's message lies in the folder, as it did for those who graded the work"""
    one = len(mistakes) == 1; lst = '\n'.join(f'{k + 1}. {m}' for k, m in enumerate(mistakes))
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{FOLDER}{LINE if message else ''}
Files in views/ and submission/:
{listing}

# What has to be put right
The work was tested closely, and {'this mistake was' if one else 'these mistakes were'} confirmed. {'It matters' if one else 'Each of them matters'} for what the work is meant to do, so {'it has' if one else 'they have'} to be put right before the work is used.
{lst}

# What to do
1. Read the request and look through the files that came with it. Then open what was handed in and find {'the mistake' if one else 'each of these mistakes'}.
2. Say what has to be done to put {'it' if one else 'each of them'} right, with the minutes a professional who knows the job would need to find the place, work out what is right and change it everywhere it appears.{'' if one else ' Count work that two of them share only once.'}
Do not change anything yourself. Leave out everything else, even if you see other faults."""


def sound(v, n):
    """an answer that can be counted: every mistake once, and some time in all"""
    return sorted(x['mistake'] for x in v['fixes']) == list(range(1, n + 1)) and all(x['minutes'] >= 0 for x in v['fixes']) and sum(x['minutes'] for x in v['fixes']) > 0


def key(mistakes):
    """names the list of mistakes that the answers belong to: a piece that is graded again gets another list. mistakes: texts of the confirmed mistakes that matter"""
    return hashlib.sha1(json.dumps(list(mistakes), ensure_ascii=False).encode()).hexdigest()[:8]


def minutes(v): return sum(x['minutes'] for x in v['fixes'])


def settle(votes, h):
    """the middle of the three answers, in minutes; never more than the h hours of doing it all from scratch"""
    return min(h * 60, st.median(minutes(v) for v in votes))
