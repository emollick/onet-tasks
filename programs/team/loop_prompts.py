"""Every prompt of the side experiment "does the AI put its own mistakes right": the AI that revises its work, the two reviewers of the factory, and the comparison of two versions.
The graders' prompts are not here: they are the run's own (judge3.py, judge4.py, judge5.py), unchanged."""
from prompts import PRIVATE

# ---------------------------------------------------------------- 1. the AI gets its own work back (system prompt: prompts.worker_system, as for the first try)
def _start(brief): return f"""{brief}

---
The files are in inputs/. You have already done this work. What you made is in output/, and the message you wrote to go with it is in message.md. Nothing has gone out yet.
"""


END = """
When you are finished, output/ must hold exactly the files that go out, and nothing else. The person who asked has seen nothing so far, so neither the files nor the message may say that there was an earlier version or that something in it was corrected. Reply with the whole message that goes out with the work, not with a report on what you changed."""


def again_prompt(brief):
    """version A: another look, no feedback"""
    return _start(brief) + """
Before it goes out, go through it once more with fresh eyes, as if a colleague had made it. Check it against the request and the files, and put right what is wrong or missing. What is right stays as it is.
""" + END


def points_prompt(brief, points):
    """versions T and F: the same words, only the list comes from somewhere else. points: [{what, must, where?, evidence?, fix?}]"""
    def line(k, p):
        s = f"{k + 1}. [{'has to be put right' if p['must'] else 'small'}] " + (f"({p['where']}) " if p.get('where') else '') + p['what'].strip()
        if p.get('evidence'): s += f"\n   How we know: {p['evidence'].strip()}"
        if p.get('fix'): s += f"\n   Suggestion: {p['fix'].strip()}"
        return s
    return _start(brief) + f"""
Before it goes out, it was checked. This is what was found (where a point says submission/, it means output/):
{chr(10).join(line(k, p) for k, p in enumerate(points))}

Look into each point yourself before you act on it, because whoever checks work can be wrong too. Where a point is right, put it right everywhere it appears, in the files and in the message, and follow up whatever else the change affects. Where a point is wrong, leave the work as it is. What is right stays as it is.

Also write answers.json in the current directory, not in output/: a list with one entry for each point, such as {{"n": 1, "done": "yes", "why": "..."}}. "done" is yes, partly or no, and "why" says in under 25 words what you changed, or why you left it.
""" + END


# ---------------------------------------------------------------- 2. the factory's reviewers. They know the request, its files and the work, and nothing of any grade, earlier check or answer key
REVIEW_SYSTEM = """You look over a colleague's work before it goes out to the person who asked for it. You have twenty years in the trade. Your colleague is good at the job, and wants to hear now what is wrong, while it can still be put right. You have learned that work can look finished and still be wrong, so you try it out instead of going by its looks. You have also learned that every change can break something else, so you ask for one only where it is worth it. """ + PRIVATE

PART = {
    'right': """Another colleague looks at whether the work does its job. Your part is whether it is right.
Start from the request and inputs/ alone: reach the main answers on your own, with code where that helps, and only then open the work and see whether you agree. After that take the work piece by piece. Redo its arithmetic and follow its formulas to their sources. Hold every name, date, amount, rate, rule and quotation against the place it comes from, or against what people in this trade know. Use what is meant to be used: run the program on the cases that will come up, measure the drawing, play through the music. See whether the files agree with one another and with the message, and whether everything that is said to have been done or checked really was.""",
    'use': """Another colleague goes over the facts and figures. Your part is whether the work does its job.
Read it first as the person who asked for it, and then as each of the people who will have to act on it. Is everything there that was asked for, in the form that was asked for? If somebody acted on it tomorrow, what would go wrong? Would the advice hold up in practice, and does the work claim no more than the files can support? Does the reader learn first what matters most? What would an experienced person in this trade have seen, allowed for or asked about that is missing here? Look at every page image for things that cannot be read, overlap or do not fit the text. Read the message too: is it true, and does it say what its reader has to know?"""}

REVIEW_SCHEMA = {"type": "object", "properties": {
    "points": {"type": "array", "description": "Your comments, the most important first. Empty if there is nothing to put right.", "items": {"type": "object", "properties": {
        "where": {"type": "string", "description": "File and place"}, "what": {"type": "string", "description": "What is wrong or missing. Under 50 words"}, "evidence": {"type": "string", "description": "How you know: what the files say, or what you got when you worked it out or tried it. Under 50 words"}, "fix": {"type": "string", "description": "What you would do about it. Under 40 words"},
        "must": {"type": "boolean", "description": "true if it has to be put right before the work goes out, false if it is small and could stay"}}, "required": ["where", "what", "evidence", "fix", "must"], "additionalProperties": False}}},
    "required": ["points"], "additionalProperties": False}


def review_prompt(occ, listing, part):
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
- brief.md, the request
- inputs/, the files that came with it
- submission/, the work as it would go out
- message.md, the message that would go with it. Where it says output/, it means submission/
- views/, the same work converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start here, and open the originals in submission/ when you need to check something
Files in views/ and submission/:
{listing}

# Your part
{PART[part]}

# What to hand back
Comments for the colleague who made it. Write each one so that your colleague can find the place, see that it is wrong, and put it right. Say whether it has to be put right before the work goes out, or is small and could stay. Leave out what you would only have done differently. If there is nothing to put right, hand back an empty list, and the work goes out as it is."""


# ---------------------------------------------------------------- 3. two versions side by side. Nobody is told which came first, or that one was made from the other
PAIR_SYSTEM = """You compare two versions of a piece of professional work and find out where they differ and which of them is right there. You have twenty years in the trade. You open the files and check, and you say only what you can show. You do not know who made either version, or which came first, and it makes no difference to you. """ + PRIVATE
MATTERS = "true if someone relying on the work would be misled, held up or harmed by it, false for a slip that would do no harm"
_HAS = {"type": "string", "enum": ["yes", "partly", "no"]}


def _pair_folder(occ, la, lb): return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
- brief.md, the request
- inputs/, the files that came with it
- A/ and B/, two versions of the work that was asked for. In each, submission/ holds the files and message.md the message that came back with them (where it says output/, it means submission/). views/ holds the same files converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start with views/, and open the originals when you need to check something.
Files in A/:
{la}
Files in B/:
{lb}
"""


_FIND = """1. Read the request and look through the files that came with it.
2. Compare A and B, file by file, and find every place where they differ. Much of the two can be the same. The text versions in views/ can be compared line by line. Look also at formulas, at the page images and at the two messages."""
_LEAVE = "Leave out differences in wording, taste or layout that change nothing for the reader, and different choices that a good professional might also make."

TRACE_SCHEMA = {"type": "object", "properties": {"mistakes": {"type": "array", "description": "One line for every different mistake", "items": {"type": "object", "properties": {
    "what": {"type": "string", "description": "One or two plain sentences under 45 words for a reader from outside the trade: what the work says or does, and what is right. Do not mention A or B"},
    "reports": {"type": "array", "items": {"type": "integer"}, "description": "The numbers of the reports that describe it. Empty if nobody reported it and you found it by comparing"},
    "A": {**_HAS, "description": "Is this mistake in A?"}, "B": {**_HAS, "description": "Is this mistake in B?"}, "matters": {"type": "boolean", "description": MATTERS},
    "evidence": {"type": "string", "description": "Under 35 words: where you looked in each version, and what you found"}}, "required": ["what", "reports", "A", "B", "matters", "evidence"], "additionalProperties": False}}}, "required": ["mistakes"], "additionalProperties": False}


def trace_prompt(occ, la, lb, reports):
    """reports: texts of the mistakes that graders confirmed in either version, in random order"""
    return _pair_folder(occ, la, lb) + f"""
# What was reported
Several people tested this work, each on their own. Each of them saw only one version, and the list does not say which. The same mistake can be on it more than once, in other words.
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(reports)) or 'Nothing was reported.'}

# What to do
{_FIND}
3. Take the reports one by one. Open both versions and see whether the mistake is in A, and whether it is in B. "partly" means that some of it is there, or that it is there in a milder form. If a report is wrong and neither version has the mistake, say no for both.
4. Then look at everything else in which A and B differ. Where one of them is wrong and the other is right, or where one lacks something that was asked for and the other has it, add that mistake, even though nobody reported it. Find out which of them is right by checking against inputs/ or by working it out. {_LEAVE}
5. Write one line for every different mistake. Put reports of the same mistake together in one line. Every report has to be in one of the lines."""


SIDE = ["A clearly", "A slightly", "equal", "B slightly", "B clearly"]
SIDE_SCHEMA = {"type": "object", "properties": {"differences": {"type": "array", "description": "Every mistake that one version has and the other does not have, the most important first. Empty if there is none", "items": {"type": "object", "properties": {
    "what": {"type": "string", "description": "One or two plain sentences under 45 words: what the one version says or does, and what is right"}, "mistake_in": {"type": "string", "enum": ["A", "B"], "description": "The version that has the mistake"}, "matters": {"type": "boolean", "description": MATTERS},
    "evidence": {"type": "string", "description": "Under 35 words: what you checked, and what you found"}}, "required": ["what", "mistake_in", "matters", "evidence"], "additionalProperties": False}},
    "prefer": {"type": "string", "enum": SIDE, "description": "Which of the two you would rather have received"}, "why": {"type": "string", "description": "Under 50 words"}}, "required": ["differences", "prefer", "why"], "additionalProperties": False}


def side_prompt(occ, la, lb):
    """the question that judges from other companies get too, word for word. No list of mistakes, nothing from our graders"""
    return _pair_folder(occ, la, lb) + f"""
# What to do
{_FIND}
3. Where they differ, find out which of them is right, by checking against inputs/ or by working it out. Write down every mistake that one version has and the other does not have: something stated, calculated, drawn, coded or advised that is wrong, or something that was asked for and is missing. Say for each whether it matters. {_LEAVE}
4. Say which of the two you, as the person who made this request, would rather have received. Length and polish count only as far as they help that person. Say equal if you would be as happy with either."""
