"""The everyday assignments: what the author agent is asked for in the full run. An assignment is an ordinary piece of the job's real work, with no traps."""
import json
from prompts import PRIVATE

AUTHOR_SYSTEM = """You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.

You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. """ + PRIVATE

CARD = """{
  "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",
  "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",
  "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",
  "deliverable": "what is handed over, such as 'Excel workbook' or 'Floor plan drawing and parts list'",
  "expert_hours": 3.0,
  "answers": ["each main answer that can be checked, with its value and how it follows from the files"]
}"""


def author_prompt(task, occ, s, siblings):
    sib = "\n".join(f"- {t}" for t in siblings)
    return f"""# The task

Occupation: {occ['title']}. {occ['desc']}

Task statement, from the U.S. O*NET occupational database:
"{task['text']}"

Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
""" + (f"""
Other assignments already cover the rest of this job, so keep clear of these:
{sib}
""" if sib else "") + f"""
# Setting

These keep assignments different from one another. Use them, dropping any that make no sense for this job.
- Where: {s['place']}. When: {s['month']}.
- Employer: {s['size']}. Pick a kind of employer that really has this work, and not the first one that comes to mind.
- The request arrives as {s['channel']}. Tone: {s['tone']}.
- Names for anyone who appears: {', '.join(s['names'])}. Email addresses use the employer's own invented domain.
- Invent organization names that sound like real ones in that trade and place.

# What kind of work

Make it an ordinary piece of this job's real work: the kind that comes up every week or every month, and that a good, experienced professional working with normal care is expected to do well. Think first of three or four different pieces of work that this line covers in practice, and take one that people in the job would recognize at once as typical.

- **Size.** Give it the size this work really has. Some of it takes an hour, much of it takes half a day, and some takes a day or two.
- **Product.** Ask for the finished thing this work really produces, at full professional size: the drawing, the program, the schedule, the score, the lesson, the contract, the reconciled ledger. Do not ask for a sample or an outline of it, or for a report about it unless a report is what this work produces. Ask for one thing, or for the few things that normally go out together. Leave out the extra memo or summary unless this person would really want one.
- **Skill.** It must call for the knowledge of this occupation, not generic office work.
- **Texture.** Real files have odd cases, abbreviations and old entries, and so may yours, because that is how such files come about. But set no traps. Nothing is there to catch the worker out, nothing is missing that this person would obviously have sent, and the request is not vague on purpose.
- **Sound.** Everything the work depends on is in the files or is standard knowledge in the occupation. The request can be met, and the files agree with it and with each other. Work out the main answers yourself, with code or careful reasoning, to be sure of that.

# What to build

**assignment/brief.md** is the request, exactly as the worker would receive it, in 80 to 350 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, describe how the work will be judged, or mention tests, AI or O*NET.

**assignment/inputs/** holds one to eight files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific: reference numbers, dates, enough rows or pages to feel like the real thing. Keep the total under 3 MB. If the work needs no source material, supply at least the one document such a request would come with.

**key/card.json** is a private record of the assignment, in this shape:
{CARD}
expert_hours is your honest estimate of the hours an experienced professional would normally spend. Give three to eight answers, or fewer where the work is mostly a matter of craft.

Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.

# Before you finish

Open each input file and read it as the worker would. Read the brief once more and check that someone who sees only the brief and the inputs could do all of it. Check that card.json parses. Then reply with the single word done."""
