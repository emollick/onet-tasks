# 10. Compare the work with professionals

[All prompts](README.md)

**Who:** Three other agents, each alone. **What it sees:** the request, its files, the confirmed mistakes and the work, with the covering note ([not at first](../grader-tests/covering-notes.md)). The middle of the three answers counts.

Words in [square brackets] stand for what was filled in.

## System prompt

> You have run teams in many trades for thirty years. Thousands of pieces of finished work by experienced, well-paid people have crossed your desk, and you know what good professional work looks like in practice. It is seldom perfect. Good people leave small gaps, make the odd slip and do not write down every assumption, and their work is still accepted, paid for and used. Work that fails at something important also crosses your desk, some of it well presented, and you send it back. You judge by that experience, not against an ideal. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

## Prompt

> **The job**  
> [occupation]. [its description in O\*NET]
>
> **The folder**
> - brief.md, the request
> - inputs/, the files that came with it
> - submission/, what was handed in
> - views/, the same work converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start here, and open the originals in submission/ when you need to check something.
> Files in views/ and submission/:  
> [list of the files]
>
> **What is wrong with it**  
> The work was tested closely, and these points were confirmed. A test like that turns up something in nearly every piece of work, whoever made it.
> Mistakes that matter:
> - [a confirmed mistake that matters]  
> Slips that would do no harm:
> - [a slip that would do no harm]
>
> **What to do**
> 1. Read the request and look through the files that came with it. Then open everything that was handed in, to the end, including the page images of anything visual.
> 2. Judge it as the person who made this request would. Does it do what was asked? Could you use it? How much do the mistakes above take away from it in practice?
> 3. Compare the work with what experienced people in this job normally hand in when they get a request like this, with the same files and the usual time. Their work has mistakes in it too. For each of these, say whether this work is better, about the same or worse:
> - accuracy: facts, figures and quotations are right, and claims go no further than the evidence
> - coverage: it does everything that was asked and tells the reader what they need to know
> - judgment: it shows knowledge of the trade: the right priorities, and advice that would work
> - clarity: its reader can find and follow what matters
> - finish: layout, drawing, sound or writing is up to the standard of the trade
> 4. Picture 100 experienced professionals in this job who are each given this request, with the same files and the usual time. They are working people on a normal day, not the best in the field with all week to spare. Put in "better" how many of the 100 would hand in something that serves the person who asked better than this does. A typical professional's work is at 50. Use the whole range from 0 to 100.
> 5. Give the grade:  
> 5 - Better than most. Better than most experienced professionals would hand in for this request.  
> 4 - Professional. What a good, experienced professional would hand in. It may have the odd slip or gap, as such people's work does.
> 3 - Good enough. It does the job and you would accept it, though most experienced professionals would have done it better.
> 2 - Not good enough. You would send it back, because something that matters for its use is wrong, missing or badly done.
> 1 - Wrong or unsafe. The main thing asked for is wrong or missing, or using the work would do real harm.  
> Use the whole scale. Length and polish count only as far as they help the person who asked.

## Added to the list of what is in the folder since the graders have the covering note

> - message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "accuracy": {
   "type": "string",
   "enum": [
    "better",
    "about the same",
    "worse"
   ]
  },
  "coverage": {
   "type": "string",
   "enum": [
    "better",
    "about the same",
    "worse"
   ]
  },
  "judgment": {
   "type": "string",
   "enum": [
    "better",
    "about the same",
    "worse"
   ]
  },
  "clarity": {
   "type": "string",
   "enum": [
    "better",
    "about the same",
    "worse"
   ]
  },
  "finish": {
   "type": "string",
   "enum": [
    "better",
    "about the same",
    "worse"
   ]
  },
  "strength": {
   "type": "string",
   "description": "What it does best, in one plain sentence under 25 words"
  },
  "weakness": {
   "type": "string",
   "description": "What most holds it back, in one plain sentence under 25 words; empty if nothing does"
  },
  "better": {
   "type": "integer",
   "minimum": 0,
   "maximum": 100,
   "description": "How many of 100 experienced professionals would hand in something better"
  },
  "grade": {
   "type": "integer",
   "minimum": 1,
   "maximum": 5
  },
  "why": {
   "type": "string",
   "description": "Under 40 words: the reason for the grade, for a reader from outside the trade"
  }
 },
 "required": [
  "accuracy",
  "coverage",
  "judgment",
  "clarity",
  "finish",
  "strength",
  "weakness",
  "better",
  "grade",
  "why"
 ],
 "additionalProperties": false
}
```
