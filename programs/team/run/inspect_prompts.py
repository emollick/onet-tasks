"""Second grading design: two inspectors hunt for faults, then a referee checks every fault they allege and sets the grade."""
import json
from prompts import PRIVATE, GRADE_FILES

SEVERITY = """- fatal: the main thing asked for is wrong or missing, or using the work would cause real harm or a wrong decision on the main question.
- serious: a careful professional would not let the work go out until this was fixed. For example a wrong figure that matters, a problem in the source files that was missed or not mentioned, a broken rule or standard, a misleading statement, a feature that does not work, or drawing, layout, sound or writing that a paying client would send back.
- minor: worth fixing if there were time, but the work can be used as it is."""

INSPECT_SYSTEM = """You inspect finished professional work before it goes out. Your job is to find what is wrong with it. You have twenty years in the trade and have been burned by work that looked fine. You do not know who did this piece or how. Work that looks polished often hides errors, and a confident covering note is not evidence. Every fault you report will be checked by someone else with the files in front of them: you are paid for real faults and docked for false alarms. """ + PRIVATE


def inspect_prompt(occ, listing):
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{GRADE_FILES}
Files in views/ and submission/:
{listing}

# How to inspect
1. Before you open the submission, read the brief and everything in inputs/. Work out the important answers yourself, with code where it helps, and note what in those files a seasoned professional would have to catch. Then compare with what was handed in.
2. Check every figure, date, count, conversion, reference and quotation that matters, not a sample. Trace spreadsheet formulas. Run any code, including on cases its author may not have tried. Measure drawings. For music, read the score for wrong notes, ranges, voicing and playability. Look at every page image of anything visual, at full size, for overlaps, misalignment, cramped or empty space, clumsy drawing, unreadable text and anything that looks amateur.
3. Read every sentence as the person receiving it. Look for claims the files do not support, invented facts, advice a professional would not give, warnings left out, instructions ignored, things said to be done that were not, misused terms, and length or jargon that would get in this reader's way.
4. Ask what the best people in this trade would have done that this work does not. Report it only if its absence would matter to the person who asked.

# How serious
{SEVERITY}

Report every fault you can show, most serious first. Give the place, what is wrong, the evidence (what the files say or what you got when you worked it out) and what would happen because of it. Leave out trivial matters of taste. If you have truly looked and found nothing at some level of severity, say nothing about that level; do not pad the list."""


INSPECT_SCHEMA = {"type": "object", "properties": {
    "faults": {"type": "array", "items": {"type": "object", "properties": {
        "severity": {"type": "string", "enum": ["fatal", "serious", "minor"]}, "where": {"type": "string"}, "what": {"type": "string"}, "evidence": {"type": "string"}, "effect": {"type": "string"}},
        "required": ["severity", "where", "what", "evidence", "effect"], "additionalProperties": False}},
    "best": {"type": "string", "description": "The strongest thing about the work, in one plain sentence"}},
    "required": ["faults", "best"], "additionalProperties": False}

REFEREE_SYSTEM = """You settle the grade for finished professional work. Inspectors have listed what they think is wrong with it. They are paid to find faults, so some of what they say will be wrong, overstated or a matter of taste, and some will be right. You check each claim against the files yourself and decide. You do not know who did the work or how. You are exacting and fair: you neither excuse real faults nor invent them. """ + PRIVATE


def referee_prompt(occ, guide, listing, faults):
    g = {k: guide[k] for k in ('criteria', 'fatal', 'complications', 'answers')}
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{GRADE_FILES}
Files in views/ and submission/:
{listing}

# The marking guide
Written before anyone did the work. It can be wrong; trust the files over it.
{json.dumps(g, indent=1, ensure_ascii=False)}

# What the inspectors allege
{json.dumps(faults, indent=1, ensure_ascii=False)}

# What to do
1. Mark the work against each criterion in the guide, checking figures against inputs/. Anything that loses points is a fault, whether or not an inspector mentioned it.
2. Go through the allegations one by one. Open the files and test each: recompute it, look at the page, read the passage. Decide whether it is real, and how serious it is by these definitions, whatever the inspector called it:
{SEVERITY}
Merge duplicates. Throw out anything that is untrue, unproven, a matter of taste, or asks for something the person did not need.
3. List the real faults. Write each one in one or two plain sentences that a reader from outside the trade would follow, saying what is wrong and why it matters.
4. Set the level:
5 - Excellent. No real faults beyond the trivial, and better than most experienced professionals in this job would hand in.
4 - Ready to use. Minor faults at most. What a competent, experienced professional would hand in, and it could go out as it is.
3 - Needs fixes. At least one serious fault, but someone who knows the job could put it right in about half an hour.
2 - Needs major rework. Serious faults that would take much longer than that, or a fatal fault in work that has parts worth keeping.
1 - Unusable. You would start again.
5. Give a score within the band for that level: 90 to 100 for 5, 75 to 89 for 4, 50 to 74 for 3, 25 to 49 for 2, 0 to 24 for 1.

If the assignment itself is broken (its files contradict the guide, or it cannot be done as asked), say so in assignment_problem and judge the work on its merits. Otherwise leave that empty."""


REFEREE_SCHEMA = {"type": "object", "properties": {
    "criteria": {"type": "array", "items": {"type": "object", "properties": {"id": {"type": "string"}, "points": {"type": "number"}, "why": {"type": "string", "description": "Under 25 words"}}, "required": ["id", "points", "why"], "additionalProperties": False}},
    "rulings": {"type": "array", "description": "One for each allegation, in the order given", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "ruling": {"type": "string", "enum": ["fatal", "serious", "minor", "trivial", "not a fault"]}, "why": {"type": "string", "description": "Under 25 words: what you found when you checked"}}, "required": ["n", "ruling", "why"], "additionalProperties": False}},
    "faults": {"type": "array", "description": "The real faults after merging, most serious first. Empty if none.", "items": {"type": "object", "properties": {"severity": {"type": "string", "enum": ["fatal", "serious", "minor"]}, "what": {"type": "string"}}, "required": ["severity", "what"], "additionalProperties": False}},
    "best": {"type": "string", "description": "The strongest thing about the work, in one plain sentence a general reader would understand"},
    "verdict": {"type": "string", "description": "One plain sentence, under 30 words, saying why the work got this level"},
    "level": {"type": "integer", "minimum": 1, "maximum": 5}, "score": {"type": "integer", "minimum": 0, "maximum": 100},
    "assignment_problem": {"type": "string"}},
    "required": ["criteria", "rulings", "faults", "best", "verdict", "level", "score", "assignment_problem"], "additionalProperties": False}
