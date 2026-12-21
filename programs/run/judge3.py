"""The graders of the full run. Every agent here runs on claude-opus-5-6. Work by people (GDPval) and work by AI goes through exactly the same steps.
1. inspect: two inspectors, each alone, test the work and report mistakes.
2. check: one agent opens the files, throws out reports that do not hold, and says which of the real mistakes matter.
3. judge: three judges, each alone, know the confirmed mistakes, open the work and place it among 100 experienced professionals."""
from prompts import PRIVATE
from standing import SYSTEM, SCALE, ASPECTS, SAME, FOLDER
N_INSPECT, N_JUDGE = 2, 3

INSPECT_SYSTEM = """You check finished professional work for mistakes before someone relies on it. You have twenty years in the trade and know that work which looks polished can still be wrong, and that plain work can be right. You do not know who did this piece or how. You find out whether it is right by testing it, not by its looks or its tone. Someone else will check every mistake you report with the files in front of them, so report what you can show. """ + PRIVATE
INSPECT_SCHEMA = {"type": "object", "properties": {
    "tests": {"type": "array", "description": "What you tested and how it came out, one short line each", "items": {"type": "string"}},
    "mistakes": {"type": "array", "description": "The most important first. Empty if you found none.", "items": {"type": "object", "properties": {
        "where": {"type": "string", "description": "File and place"}, "what": {"type": "string", "description": "What the work says or does, and what is right"}, "evidence": {"type": "string", "description": "What the files say, or what you got when you worked it out or ran it"}, "matters": {"type": "boolean", "description": "true if someone relying on the work would be misled, held up or harmed by it; false for a slip that would do no harm"}}, "required": ["where", "what", "evidence", "matters"], "additionalProperties": False}}},
    "required": ["tests", "mistakes"], "additionalProperties": False}


def inspect_prompt(occ, listing):
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{FOLDER}
Files in views/ and submission/:
{listing}

# What to do
1. Before you open the work, read the request and everything in inputs/, and work out the main answers yourself, with code where it helps. Then compare them with what was handed in.
2. Test the work. Recalculate its figures, and trace its formulas. Check names, dates, quantities, rates, rules and quotations against inputs/ and against what you know of the trade. Run any code, with the cases its users will meet. Measure drawings. Read music for wrong notes, ranges and playability. Look at every page image of anything visual for parts that cannot be read, overlap, or do not match the text.
3. Check that everything that was asked for is there, and that what the work claims to contain or to have done is true.
4. Report each mistake you can show: something stated, calculated, drawn, coded, played or advised that is wrong, or something that was asked for and is missing or unusable. Say whether it matters.

A different choice that a good professional might also make is not a mistake. Neither is something you would merely have added, or a matter of taste. If the work is right, say so by reporting nothing: an empty list is a useful answer."""


CHECK_SYSTEM = """You settle what is right and what is wrong in finished pieces of professional work. Inspectors have reported mistakes in a piece of work; some of the reports are right, some are wrong, and some are matters of taste. You open the files, check each one, and keep only what you can show. """ + PRIVATE
_MISTAKES = {"type": "array", "description": "The real mistakes, each once, the most important first. Empty if none.", "items": {"type": "object", "properties": {"what": {"type": "string", "description": "One or two plain sentences under 45 words for a reader from outside the trade: what the work says or does, and what is right"}, "kind": {"type": "string", "enum": ["fact or figure", "reasoning or advice", "missing", "does not work", "layout or craft", "wording"]}, "matters": {"type": "boolean"}}, "required": ["what", "kind", "matters"], "additionalProperties": False}}
_RULINGS = {"type": "array", "description": "One for each report, in the order given", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "real": {"type": "boolean"}, "why": {"type": "string", "description": "Under 25 words: what you found when you checked"}}, "required": ["n", "real", "why"], "additionalProperties": False}}
_VERDICT = {"type": "string", "description": "One or two plain sentences, under 45 words, for a reader from outside the trade: what the work does well and what, if anything, is wrong with it"}
_ANSWERS = {"type": "array", "description": "One for each main answer, in the order given", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "result": {"type": "string", "enum": ["agrees", "differs, and the work is right", "differs, and the work is wrong", "not given"]}, "why": {"type": "string", "description": "Under 20 words; empty if it agrees"}}, "required": ["n", "result", "why"], "additionalProperties": False}}


def check_schema(answers=None):
    p = {"rulings": _RULINGS, **({"answers": _ANSWERS} if answers else {}), "mistakes": _MISTAKES, "verdict": _VERDICT}
    return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}


def check_prompt(occ, listing, reports, answers=None):
    L = [f"{k + 1}. ({m['where']}) {m['what']} Evidence: {m['evidence']}" for k, m in enumerate(reports)]
    a = '' if not answers else f"""# Answers worked out beforehand
Someone else worked these out from the same files before the work was done. They can be wrong.
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(answers))}

"""
    b = '' if not answers else "\n2. For each answer worked out beforehand, say whether the work agrees with it. Where they differ, find out from the files which of them is right. \"Not given\" is for an answer the request did not need."
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{FOLDER}
Files in views/ and submission/:
{listing}

# What was reported
Two inspectors went through this work separately, so the same mistake can appear twice:
{chr(10).join(L) or 'Neither of them found a mistake.'}

{a}# What to do
1. For each numbered report, open the files and check whether it is right. It is a real mistake only if something in the work is wrong and you can show it. Something missing counts only if the request asked for it. A different choice that a good professional might also make is not a mistake.{b}
{3 if answers else 2}. Write out the real mistakes, merging reports of the same one, and add any that you came across yourself. For each, say whether it matters: true if someone relying on the work would be misled, held up or harmed by it, false for a slip that would do no harm.
{4 if answers else 3}. Write the verdict on the work as a whole. Do not mention inspectors, reports or grading."""


JUDGE_SCHEMA = {"type": "object", "properties": {
    **{k: {"type": "string", "enum": SAME} for k in ASPECTS},
    "strength": {"type": "string", "description": "What it does best, in one plain sentence under 25 words"}, "weakness": {"type": "string", "description": "What most holds it back, in one plain sentence under 25 words; empty if nothing does"},
    "better": {"type": "integer", "minimum": 0, "maximum": 100, "description": "How many of 100 experienced professionals would hand in something better"},
    "grade": {"type": "integer", "minimum": 1, "maximum": 5}, "why": {"type": "string", "description": "Under 40 words: the reason for the grade, for a reader from outside the trade"}}, "required": [*ASPECTS, "strength", "weakness", "better", "grade", "why"], "additionalProperties": False}


def judge_prompt(occ, listing, mistakes):
    big = [m['what'] for m in mistakes if m['matters']]; small = [m['what'] for m in mistakes if not m['matters']]
    lst = '\n'.join(['Mistakes that matter:', *('- ' + x for x in big)] if big else ['No mistake that matters was found.']) + ('\n' + '\n'.join(['Slips that would do no harm:', *('- ' + x for x in small)]) if small else '')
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
2. Judge it as the person who made this request would. Does it do what was asked? Could you use it? How much do the mistakes above take away from it in practice?
3. Compare the work with what experienced people in this job normally hand in when they get a request like this, with the same files and the usual time. Their work has mistakes in it too. For each of these, say whether this work is better, about the same or worse:
{chr(10).join(f'- {k}: {v}' for k, v in ASPECTS.items())}
4. Picture 100 experienced professionals in this job who are each given this request, with the same files and the usual time. They are working people on a normal day, not the best in the field with all week to spare. Put in "better" how many of the 100 would hand in something that serves the person who asked better than this does. A typical professional's work is at 50. Use the whole range from 0 to 100.
5. Give the grade:
{chr(10).join(f'{k} - {v}' for k, v in SCALE.items())}
Use the whole scale. Length and polish count only as far as they help the person who asked."""
