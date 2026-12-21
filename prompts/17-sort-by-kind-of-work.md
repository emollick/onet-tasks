# 17. Say what kind of work it is

[All prompts](README.md)

**Who:** One agent. **What it sees:** the titles and summaries of twenty finished assignments, and what was handed in, not the grades. The answers are in the column `kind_of_work` of [assignments.csv](../data/assignments.csv), in words: `calc` is "calculation and analysis", `plan` is "plans and schedules", `judge` is "reviews and decisions", `write` is "writing", `draw` is "drawing and design", `code` is "software and data", `record` is "records and forms".

Words in [square brackets] stand for what was filled in.

## System prompt

> You are a careful research coder. You sort items with a fixed codebook, apply it literally, and give every item exactly one code.

## Prompt

> **Codebook: the kind of work, by what the main product is**
> - **calc**: The heart of it is working out numbers or answers from data: estimates, budgets, forecasts, reconciliations, engineering or statistical analysis.
> - **plan**: It sets out who does what, when, where or with what: schedules, rosters, routes, work plans, lesson plans, orders and purchasing plans.
> - **judge**: It weighs a case against criteria and reaches a finding or a choice: reviews, inspections, grading, diagnoses, eligibility, legal opinions, choosing a supplier.
> - **write**: The words are the product: articles, briefs, letters, guides, policies, scripts, training material, translations.
> - **draw**: The product is seen or heard: drawings, layouts, artwork, diagrams, maps, page design, models, music.
> - **code**: The product runs or is run on: programs, databases, queries, configuration, machine programs.
> - **record**: It enters, codes, checks, compiles or keeps records: forms, logs, registers, filings, ledgers, catalogs.
>
> **The pieces of work**
> 1. [title]. [summary] Handed in: [what was handed in].
> 2. [title]. [summary] Handed in: [what was handed in].
>
> Sort all [number] pieces: give each its number and one code.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "pieces": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "work": {
      "type": "string",
      "enum": [
       "calc",
       "plan",
       "judge",
       "write",
       "draw",
       "code",
       "record"
      ]
     }
    },
    "required": [
     "n",
     "work"
    ],
    "additionalProperties": false
   }
  }
 },
 "required": [
  "pieces"
 ],
 "additionalProperties": false
}
```
