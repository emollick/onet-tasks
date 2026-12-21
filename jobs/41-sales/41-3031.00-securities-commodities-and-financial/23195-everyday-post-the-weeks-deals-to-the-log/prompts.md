# Prompts for: Post the week's deals to the log

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Securities, Commodities, and Financial Services Sales Agents. Buy and sell securities or commodities in investment and trading firms, or provide financial services to businesses and individuals. May advise customers about stocks, bonds, mutual funds, commodities, and market conditions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Keep accurate records of transactions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Make bids or offers to buy or sell securities.
> - Monitor markets or positions.
> - Buy or sell stocks, bonds, commodity futures, foreign currencies, or other securities on behalf of investment dealers.
> - Complete sales order tickets and submit for processing of client-requested transactions.
> - Report all positions or trading results.
> - Develop financial plans, based on analysis of clients' financial status.
> - Review all securities transactions to ensure accuracy of information and conformance to governing agency regulations.
> - Devise trading, option, or hedge strategies.
> - Track and analyze factors that affect price movement, such as trade policies, weather conditions, political developments, or supply and demand changes.
> - Inform other traders, managers, or customers of market conditions, including volume, price, competition, or dynamics.
> - Calculate costs for billings or commissions.
> - Prepare financial reports to monitor client or corporate finances.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Houston, TX. When: December 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: harried, written between meetings.
> - Names for anyone who appears: Aaron Garza, Debra Miller, Vincent Wallace, Abigail Delgado, Brittany Gomez, Andrew Parker, Ann Abernathy, Jack Harvey, Diana Rivera. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What kind of work**
>
> Make it an ordinary piece of this job's real work: the kind that comes up every week or every month, and that a good, experienced professional working with normal care is expected to do well. Think first of three or four different pieces of work that this line covers in practice, and take one that people in the job would recognize at once as typical.
>
> - **Size.** Give it the size this work really has. Some of it takes an hour, much of it takes half a day, and some takes a day or two.
> - **Product.** Ask for the finished thing this work really produces, at full professional size: the drawing, the program, the schedule, the score, the lesson, the contract, the reconciled ledger. Do not ask for a sample or an outline of it, or for a report about it unless a report is what this work produces. Ask for one thing, or for the few things that normally go out together. Leave out the extra memo or summary unless this person would really want one.
> - **Skill.** It must call for the knowledge of this occupation, not generic office work.
> - **Texture.** Real files have odd cases, abbreviations and old entries, and so may yours, because that is how such files come about. But set no traps. Nothing is there to catch the worker out, nothing is missing that this person would obviously have sent, and the request is not vague on purpose.
> - **Sound.** Everything the work depends on is in the files or is standard knowledge in the occupation. The request can be met, and the files agree with it and with each other. Work out the main answers yourself, with code or careful reasoning, to be sure of that.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 80 to 350 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, describe how the work will be judged, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds one to eight files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific: reference numbers, dates, enough rows or pages to feel like the real thing. Keep the total under 3 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/card.json** is a private record of the assignment, in this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook' or 'Floor plan drawing and parts list'",  
>   "expert_hours": 3.0,  
>   "answers": ["each main answer that can be checked, with its value and how it follows from the files"]  
> }  
> expert_hours is your honest estimate of the hours an experienced professional would normally spend. Give three to eight answers, or fewer where the work is mostly a matter of craft.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone who sees only the brief and the inputs could do all of it. Check that card.json parses. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Securities, Commodities, and Financial Services Sales Agents. Buy and sell securities or commodities in investment and trading firms, or provide financial services to businesses and individuals. May advise customers about stocks, bonds, mutual funds, commodities, and market conditions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **BUFFALO BEND ENERGY BROKERS LLC**  
> **MEMO**
>
> **To:** Vincent Wallace  
> **From:** Debra Miller, NGL desk  
> **Date:** Monday, December 14, 2026  
> **Re:** Last week's deals need to go in the log
>
> Vincent,
>
> I have about four minutes before the next call, so this is short. Brittany has been out since last Monday afternoon and nobody has posted a deal since. The log stops at Friday the 4th. You were on the road all week and have no deals of your own in this, so you get it.
>
> Please post every NGL desk deal from Monday 12/7 through Friday 12/11 to the Q4 deal log, swaps and physical. Then fill in the weekly tie-out for week ended 12/11. Do it the way Brittany does. Her rules are on the last tab, and the rest of the quarter shows you what it should look like.
>
> What you have:
>
> - NGL_Deal_Log_2026-Q4.xlsx, the log itself
> - Jack's chat export (his deals are the DONE lines, the rest is chatter)
> - Diana's own sheet
> - Andrew's deal slips
> - the ClearPort activity file for the week
> - three emails about tickets that changed. One of them is on a deal Brittany had already posted on the 4th, so fix that in the log too.
>
> Jack, Diana and Andrew each wrote down their own side, so where two of them worked a deal together you will see it twice.
>
> Initial your rows VW and use today as the date entered. Anything odd about a deal goes in Notes on its row. I don't want a separate write-up.
>
> Send me back the same workbook, same file name, .xlsx, with everything already in it left alone apart from that one fix. Ann Abernathy in Accounting bills from it tomorrow morning and it is also what we show the NFA if they ask, so it has to be right.
>
> Thanks. Running.
>
> Debra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
