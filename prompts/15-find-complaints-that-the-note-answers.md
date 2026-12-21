# 15. Find complaints that the covering note answers

[All prompts](README.md)

**Who:** One agent. **What it sees:** the request, the covering note, the confirmed mistakes and what is left for a person, for the assignments with "no" in step 14.

Words in [square brackets] stand for what was filled in.

## System prompt

> You compare a list of complaints about a piece of work with the message that came with it. You go by what the message says, word for word, and by nothing else. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

## Prompt

> Someone did the work that this request asks for and handed in files together with a message. People who saw only the files, and not the message, then listed what is wrong with the work and what still has to be done. Some of their complaints may be that something was not said, although the message says it.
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
> 2. [another complaint]
>
> For each complaint, say whether it is about something not being said, and if so whether the message says it.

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
     "unsaid": {
      "type": "boolean",
      "description": "true if the complaint is, wholly or in part, that somebody was not told, warned, asked or given something in words, or that something is not mentioned, explained or flagged"
     },
     "quote": {
      "type": "string",
      "description": "If unsaid: the words of the message that do say it, at most 25 words; empty if the message does not say it"
     },
     "said": {
      "type": "string",
      "enum": [
       "yes",
       "partly",
       "no"
      ],
      "description": "Does the message say what the complaint says was not said? no where unsaid is false"
     }
    },
    "required": [
     "n",
     "unsaid",
     "quote",
     "said"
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
