# 14. Say whether a request wants something said in the reply

[All prompts](README.md)

**Who:** One agent. **What it sees:** eight requests at a time, not the work and not the grades. This was asked about all work that had first been graded without the AI's covering note. Work for requests with "yes" or "maybe" was the first to be graded again with the note. [Why, and what it changed](../grader-tests/covering-notes.md)

Words in [square brackets] stand for what was filled in.

## System prompt

> You read requests that people send to someone who does work for them, and say exactly what they ask for. You go by the words of each request and by nothing else. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

## Prompt

> Each request below was answered with one or more files. With the files, the person who did the work could also send back a message: a reply, an email or a covering note. For each request, say whether it wants something said in that message.
>
> - yes: it wants something told, answered, explained, listed or flagged in the reply, in an email or in a note that comes with the files, and not in the files themselves. For example "in your reply, tell me which ones need a signature", "email me a few lines on what changed", "let me know if anything is missing when you send it back".
> - maybe: it wants something told or flagged to the person who asked and leaves open whether that goes into a file or into the message. For example "tell me which of the two you would pick" where no report or memo is asked for that would hold it, or "flag anything that looks off".
> - no: everything it asks for belongs in the files. This also holds where "tell me" or "explain" is about what a report, memo, letter or sheet should say, and where the request only thanks, sets a date or says where to send the files.
>
> &lt;request n="1">  
> [a request]  
> &lt;/request>
>
> &lt;request n="2">  
> [another request]  
> &lt;/request>

## The form for the answer

```json
{
 "type": "object",
 "properties": {
  "requests": {
   "type": "array",
   "description": "One for each request, in the order given",
   "items": {
    "type": "object",
    "properties": {
     "n": {
      "type": "integer"
     },
     "quote": {
      "type": "string",
      "description": "The words of the request that decide it, at most 25 words; empty for no"
     },
     "message": {
      "type": "string",
      "enum": [
       "yes",
       "maybe",
       "no"
      ]
     }
    },
    "required": [
     "n",
     "quote",
     "message"
    ],
    "additionalProperties": false
   }
  }
 },
 "required": [
  "requests"
 ],
 "additionalProperties": false
}
```
