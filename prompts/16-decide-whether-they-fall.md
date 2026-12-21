# 16. Decide whether these complaints fall

[All prompts](README.md)

**Who:** One agent. **What it sees:** the same, with only the complaints that step 15 found. These complaints come from first gradings. All of this work has been graded again with the note since then.

Words in [square brackets] stand for what was filled in.

## System prompt

> You decide whether complaints about a piece of work still hold once the message that came with it has been read. You are strict in both directions. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

## Prompt

> Someone did the work that this request asks for and handed in files together with a message. The person who asked got both. People who saw only the files made the complaints below.
>
> &lt;request>  
> [the request]  
> &lt;/request>
>
> &lt;message>  
> [the covering note]  
> &lt;/message>
>
> Complaints:
> 1. [a complaint]
>
> For each complaint, say what becomes of it once the message has been read:
> - falls: the complaint was that the person who asked was not told, asked, warned or given something in words, or that a gap was not pointed out, and the message does exactly that. Nothing in the files has to change because of this complaint.
> - smaller: the message takes care of a part of it, but something in the files is still wrong or missing, or somebody who gets only the files would still be misled.
> - stands: the message does not change it.

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "complaints": {
   "type": "array",
   "description": "One for each complaint, in the order given",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "why": {
      "type": "string",
      "description": "Under 30 words"
     },
     "now": {
      "type": "string",
      "enum": [
       "falls",
       "smaller",
       "stands"
      ]
     }
    },
    "required": [
     "n",
     "why",
     "now"
    ],
    "additionalProperties": false
   }
  }
 },
 "required": [
  "complaints"
 ],
 "additionalProperties": false
}
```
