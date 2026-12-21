# 12. Compare two pieces side by side

[All prompts](README.md)

**Who:** One agent for each vote. **What it sees:** a request from GDPval, its files, a professional's work and an AI's work, without saying which is which. Used only to see how far the graders lean toward AI work. The votes are in [data/gdpval_side_by_side.csv](../data/gdpval_side_by_side.csv).

Words in [square brackets] stand for what was filled in.

## System prompt

> You have run teams in many trades for thirty years. Thousands of pieces of finished work by experienced, well-paid people have crossed your desk, and you know what good professional work looks like in practice. It is seldom perfect. Good people leave small gaps, make the odd slip and do not write down every assumption, and their work is still accepted, paid for and used. Work that fails at something important also crosses your desk, some of it well presented, and you send it back. You judge by that experience, not against an ideal. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

## Prompt

> **The job**  
> [occupation]. [its description in O\*NET]
>
> **The folder**  
> Two people were given the same request. You do not know who either of them is.
> - brief.md, the request
> - inputs/, the files that came with it
> - A/ and B/, what each of them handed in. In each, submission/ holds the files and views/ the same work converted for reading: text versions of documents and spreadsheets (with formulas), and page images. Start with views/, and open the originals when you need to check something.
> Files in A/:  
> [list of the files]  
> Files in B/:  
> [list of the files]
>
> **What to do**
> 1. Read the request and look through the files that came with it. Then open everything in A/ and in B/, to the end, including the page images of anything visual.
> 2. Check the answers that matter most in each against inputs/.
> 3. For each of these, say which of the two is better, or that they are about the same:
> - accuracy: facts, figures and quotations are right, and claims go no further than the evidence
> - coverage: it does everything that was asked and tells the reader what they need to know
> - judgment: it shows knowledge of the trade: the right priorities, and advice that would work
> - clarity: its reader can find and follow what matters
> - finish: layout, drawing, sound or writing is up to the standard of the trade
> 4. Say whether you would accept each as finished work from an experienced professional.
> 5. Say which of the two you, as the person who made this request, would rather have received. Length and polish count only as far as they help that person. Say equal if you would be as happy with either.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "accuracy": {
   "type": "string",
   "enum": [
    "A",
    "same",
    "B"
   ]
  },
  "coverage": {
   "type": "string",
   "enum": [
    "A",
    "same",
    "B"
   ]
  },
  "judgment": {
   "type": "string",
   "enum": [
    "A",
    "same",
    "B"
   ]
  },
  "clarity": {
   "type": "string",
   "enum": [
    "A",
    "same",
    "B"
   ]
  },
  "finish": {
   "type": "string",
   "enum": [
    "A",
    "same",
    "B"
   ]
  },
  "accept_A": {
   "type": "boolean",
   "description": "Would you accept A as finished work from an experienced professional?"
  },
  "accept_B": {
   "type": "boolean",
   "description": "Would you accept B as finished work from an experienced professional?"
  },
  "prefer": {
   "type": "string",
   "enum": [
    "A clearly",
    "A slightly",
    "equal",
    "B slightly",
    "B clearly"
   ]
  },
  "why": {
   "type": "string",
   "description": "Under 50 words"
  }
 },
 "required": [
  "accuracy",
  "coverage",
  "judgment",
  "clarity",
  "finish",
  "accept_A",
  "accept_B",
  "prefer",
  "why"
 ],
 "additionalProperties": false
}
```
