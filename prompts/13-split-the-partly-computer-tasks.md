# 13. Say how the partly computer tasks split

[All prompts](README.md)

**Who:** Three agents, each alone. **What it sees:** about twenty task statements at a time, with their jobs. The 4,640 tasks that step 1 sorted as partly computer work were not tried. This step only says which part of them could be done at a computer, and the middle of the three shares counts. The answers are in [data/onet_tasks.csv](../data/onet_tasks.csv).

Words in [square brackets] stand for what was filled in.

## System prompt

> You are a careful research coder. You split task statements from the U.S. O\*NET occupational database into the part that can be done at a computer and the part that cannot.

## Prompt

> **What to do**
>
> Every task below was sorted as partly computer work. A substantial piece of it could be done alone at a computer, but it also needs something that cannot: handling things, being somewhere in person, live conversation, or directing people. Say for each one how it splits.
>
> - **computer**: the work that a capable person could do sitting alone at a computer, provided the information they need reaches them as files: writing, calculating, designing, planning, analyzing, keeping records, sending messages. 3 to 12 words that begin with an -ing verb, such as "writing the lecture notes, slides and exercises".
> - **other**: what cannot be done that way, in the same form, such as "giving the lectures and answering students' questions".
> - **percent**: of all the working time that people in this job usually spend on this task, the share that goes to the computer part as defined above. Count everything the statement covers, with preparation and follow-up. From 5 to 95, in steps of 5.
>
> Judge the words of the statement in the light of what the job is. Do not lean to the middle: where one part clearly takes most of the time, say so. Write the two phrases plainly, for a reader who does not know the job.
>
> **The job: [occupation]**  
> [its description in O\*NET]
>
> 1. [task statement]
> 2. [task statement]
>
> Return one entry for each of the [number] statements, with its number.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "tasks": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "computer": {
      "type": "string"
     },
     "other": {
      "type": "string"
     },
     "percent": {
      "type": "integer",
      "minimum": 5,
      "maximum": 95
     }
    },
    "required": [
     "n",
     "computer",
     "other",
     "percent"
    ],
    "additionalProperties": false
   }
  }
 },
 "required": [
  "tasks"
 ],
 "additionalProperties": false
}
```
