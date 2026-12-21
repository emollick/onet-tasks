# 7. Check what was reported

[All prompts](README.md)

**Who:** One agent. **What it sees:** the same, the two reports, and the answers the author worked out beforehand.

Words in [square brackets] stand for what was filled in.

## System prompt

> You settle what is right and what is wrong in finished pieces of professional work. Inspectors have reported mistakes in a piece of work; some of the reports are right, some are wrong, and some are matters of taste. You open the files, check each one, and keep only what you can show. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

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
> **What was reported**  
> Two inspectors went through this work separately, so the same mistake can appear twice:
> 1. ([file and place]) [what the work says or does, and what is right] Evidence: [what the files say]
>
> **Answers worked out beforehand**  
> Someone else worked these out from the same files before the work was done. They can be wrong.
> 1. [an answer the author worked out beforehand]
>
> **What to do**
> 1. For each numbered report, open the files and check whether it is right. It is a real mistake only if something in the work is wrong and you can show it. Something missing counts only if the request asked for it. A different choice that a good professional might also make is not a mistake.
> 2. For each answer worked out beforehand, say whether the work agrees with it. Where they differ, find out from the files which of them is right. "Not given" is for an answer the request did not need.
> 3. Write out the real mistakes, merging reports of the same one, and add any that you came across yourself. For each, say whether it matters: true if someone relying on the work would be misled, held up or harmed by it, false for a slip that would do no harm.
> 4. Write the verdict on the work as a whole. Do not mention inspectors, reports or grading.

## Added to the list of what is in the folder since the graders have the covering note

> - message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "rulings": {
   "type": "array",
   "description": "One for each report, in the order given",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "real": {
      "type": "boolean"
     },
     "why": {
      "type": "string",
      "description": "Under 25 words: what you found when you checked"
     }
    },
    "required": [
     "n",
     "real",
     "why"
    ],
    "additionalProperties": false
   }
  },
  "answers": {
   "type": "array",
   "description": "One for each main answer, in the order given",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "result": {
      "type": "string",
      "enum": [
       "agrees",
       "differs, and the work is right",
       "differs, and the work is wrong",
       "not given"
      ]
     },
     "why": {
      "type": "string",
      "description": "Under 20 words; empty if it agrees"
     }
    },
    "required": [
     "n",
     "result",
     "why"
    ],
    "additionalProperties": false
   }
  },
  "mistakes": {
   "type": "array",
   "description": "The real mistakes, each once, the most important first. Empty if none.",
   "items": {
    "type": "object",
    "properties": {
     "what": {
      "type": "string",
      "description": "One or two plain sentences under 45 words for a reader from outside the trade: what the work says or does, and what is right"
     },
     "kind": {
      "type": "string",
      "enum": [
       "fact or figure",
       "reasoning or advice",
       "missing",
       "does not work",
       "layout or craft",
       "wording"
      ]
     },
     "matters": {
      "type": "boolean"
     }
    },
    "required": [
     "what",
     "kind",
     "matters"
    ],
    "additionalProperties": false
   }
  },
  "verdict": {
   "type": "string",
   "description": "One or two plain sentences, under 45 words, for a reader from outside the trade: what the work does well and what, if anything, is wrong with it"
  }
 },
 "required": [
  "rulings",
  "answers",
  "mistakes",
  "verdict"
 ],
 "additionalProperties": false
}
```
