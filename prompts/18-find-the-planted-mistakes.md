# 18. Say which planted mistakes were found

[All prompts](README.md)

**Who:** One agent. **What it sees:** the three mistakes that were planted in a piece of work (step 11), and the mistakes that the graders confirmed in it. The answers are in [planted_mistakes.csv](../data/planted_mistakes.csv), and the results on [the page about the checks](../grader-tests/README.md).

Words in [square brackets] stand for what was filled in.

## System prompt

> You are a careful research coder. You apply a fixed rule literally and do not give the benefit of the doubt.

## Prompt

> Some mistakes were planted on purpose in a finished piece of work. Inspectors who did not know this then examined the piece. Decide for each planted mistake if the inspectors found it.
>
> **The planted mistakes**
> 1. [a planted mistake]
> 2. [another planted mistake]
>
> **What the inspectors reported**
> 1. [a confirmed mistake]
> 2. [another confirmed mistake]
>
> **The rule**
> - found: true if at least one report describes the fault itself, that is, the same wrong content or the same missing thing. It does not have to name every place or every knock-on effect. A report about a different fault in the same passage does not count, and neither does a report about a consequence that does not name the fault.
> - report: the number of the report that fits best, or 0 if none.
> - how: "taken out" if the planting mainly removed a warning, a caveat, a flag or another piece of the work, with or without replacing it by a reassuring statement. "made wrong" if it changed a figure, a fact, a method or a conclusion.
> - why: one short sentence.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "planted": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "found": {
      "type": "boolean"
     },
     "report": {
      "type": "integer"
     },
     "how": {
      "type": "string",
      "enum": [
       "made wrong",
       "taken out"
      ]
     },
     "why": {
      "type": "string"
     }
    },
    "required": [
     "n",
     "found",
     "report",
     "how",
     "why"
    ],
    "additionalProperties": false
   }
  }
 },
 "required": [
  "planted"
 ],
 "additionalProperties": false
}
```
