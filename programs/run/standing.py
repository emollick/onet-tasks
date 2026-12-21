"""Grading against people instead of against perfection.
standing: one judge opens one piece of work and says how it compares with what experienced professionals hand in.
side: one judge opens two pieces for the same request, not told who made them, and says which it would rather have received."""
from prompts import PRIVATE
MODELS = ('claude-opus-5-5', 'claude-sonnet-5-5', 'claude-opus-5-6')
SCALE = {5: "Better than most. Better than most experienced professionals would hand in for this request.",
         4: "Professional. What a good, experienced professional would hand in. It may have the odd slip or gap, as such people's work does.",
         3: "Good enough. It does the job and you would accept it, though most experienced professionals would have done it better.",
         2: "Not good enough. You would send it back, because something that matters for its use is wrong, missing or badly done.",
         1: "Wrong or unsafe. The main thing asked for is wrong or missing, or using the work would do real harm."}
ASPECTS = {'accuracy': 'facts, figures and quotations are right, and claims go no further than the evidence', 'coverage': 'it does everything that was asked and tells the reader what they need to know', 'judgment': 'it shows knowledge of the trade: the right priorities, and advice that would work', 'clarity': 'its reader can find and follow what matters', 'finish': 'layout, drawing, sound or writing is up to the standard of the trade'}
SYSTEM = """You have run teams in many trades for thirty years. Thousands of pieces of finished work by experienced, well-paid people have crossed your desk, and you know what good professional work looks like in practice. It is seldom perfect. Good people leave small gaps, make the odd slip and do not write down every assumption, and their work is still accepted, paid for and used. Work that fails at something important also crosses your desk, some of it well presented, and you send it back. You judge by that experience, not against an ideal. """ + PRIVATE
SAME = ['better', 'about the same', 'worse']
SCHEMA = {"type": "object", "properties": {
    **{k: {"type": "string", "enum": SAME} for k in ASPECTS},
    "strength": {"type": "string", "description": "What it does best, in one plain sentence under 25 words"}, "weakness": {"type": "string", "description": "What most holds it back, in one plain sentence under 25 words; empty if nothing does"},
    "grade": {"type": "integer", "minimum": 1, "maximum": 5}, "why": {"type": "string", "description": "Under 40 words: the reason for the grade, for a reader from outside the trade"}}, "required": [*ASPECTS, "strength", "weakness", "grade", "why"], "additionalProperties": False}
FOLDER = """- brief.md, the request
- inputs/, the files that came with it
- submission/, what was handed in
- views/, the same work converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start here, and open the originals in submission/ when you need to check something."""


def standing_prompt(occ, listing, faults=None):
    lst = '' if faults is None else f"""# What checkers found
Checkers went through this work for far longer than anyone normally would, and these points were confirmed. A check like that turns up a list for nearly every piece of work, whoever made it, so the length of the list says little. What matters is whether any point would matter in practice, and how the work stands as a whole.
{chr(10).join('- ' + f for f in faults) or '- Nothing.'}

"""
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
{FOLDER}
Files in views/ and submission/:
{listing}

{lst}# What to do
1. Read the request and look through the files that came with it. Then open everything that was handed in, to the end, including the page images of anything visual.
2. Judge it as the person who made this request would. Does it do what was asked? Are its main answers right? Check the ones that matter most against inputs/. Could you use it?
3. Compare it with what experienced people in this job normally hand in when they get a request like this, with the same files and the usual time. For each of these, say whether it is better, about the same or worse:
{chr(10).join(f'- {k}: {v}' for k, v in ASPECTS.items())}
4. Give the grade:
{chr(10).join(f'{k} - {v}' for k, v in SCALE.items())}
Use the whole scale. Length and polish count only as far as they help the person who asked."""


SIDE_SCHEMA = {"type": "object", "properties": {
    **{k: {"type": "string", "enum": ["A", "same", "B"]} for k in ASPECTS},
    "accept_A": {"type": "boolean", "description": "Would you accept A as finished work from an experienced professional?"}, "accept_B": {"type": "boolean", "description": "Would you accept B as finished work from an experienced professional?"},
    "prefer": {"type": "string", "enum": ["A clearly", "A slightly", "equal", "B slightly", "B clearly"]}, "why": {"type": "string", "description": "Under 50 words"}}, "required": [*ASPECTS, "accept_A", "accept_B", "prefer", "why"], "additionalProperties": False}


def side_prompt(occ, la, lb):
    return f"""# The job
{occ['title']}. {occ['desc']}

# The folder
Two people were given the same request. You do not know who either of them is.
- brief.md, the request
- inputs/, the files that came with it
- A/ and B/, what each of them handed in. In each, submission/ holds the files and views/ the same work converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start with views/, and open the originals when you need to check something.
Files in A/:
{la}
Files in B/:
{lb}

# What to do
1. Read the request and look through the files that came with it. Then open everything in A/ and in B/, to the end, including the page images of anything visual.
2. Check the answers that matter most in each against inputs/.
3. For each of these, say which of the two is better, or that they are about the same:
{chr(10).join(f'- {k}: {v}' for k, v in ASPECTS.items())}
4. Say whether you would accept each as finished work from an experienced professional.
5. Say which of the two you, as the person who made this request, would rather have received. Length and polish count only as far as they help that person. Say equal if you would be as happy with either."""
