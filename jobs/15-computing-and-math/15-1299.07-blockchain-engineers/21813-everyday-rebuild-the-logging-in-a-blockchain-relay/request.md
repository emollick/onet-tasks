**LEDG-2217: Proper logging for custody-relay**

Queue: Ledger Platform
Opened by: Maria Rogers, Tuesday, September 15, 2026
Needed by: Monday, September 21 (release window is Thursday the 24th)

Hi! So, custody-relay. It logs like something we wrote in a weekend, because we did. Last Wednesday Rosemary and Olga spent two hours in the log looking for one tank car, and then Scott found the signer token and people's cell numbers in there while he was helping. The token has been changed, so don't worry about that part.

Could you please redo the logging, start to finish, so that it meets the company standard (ITS-STD-014, attached) and support can answer Rosemary's questions from it? Her email is attached too. Scott pulled Wednesday morning's log so you can see what we're living with. He x'd out the sensitive bits first.

Only the logging, please. What the relay does with a message, what goes on the ledger and what ends up in the dead letter file should all come out the same as now. If you spot something else, put it in a comment on the ticket and we'll get to it another day.

Oh, and the README has how to run it on your laptop against the stand-in node. No real network needed.

What I need back:

1. The updated `custody-relay` folder as a .zip, version bumped to 2.4.0, README brought up to date, and with the log from one full run of the sample file in it as `sample_run.jsonl`. Ingrid likes to look at real output.
2. The event register, .xlsx, laid out the way section 10 of the standard says. Daniel's team builds the Splunk parsing and alerts straight from it, so the names have to match the code.

Thank you!! Coffee's on me.

Maria
