# Prompts for: Prepare Line 30 schedule change contacts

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
> Occupation: Reservation and Transportation Ticket Agents and Travel Clerks. Make and confirm reservations for transportation or lodging, or sell transportation tickets. May check baggage and direct passengers to designated concourse, pier, or track; deliver tickets and contact individuals and groups to inform them of package tours; or provide tourists with travel or transportation information.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Contact customers or travel agents to advise them of travel conveyance changes or to confirm reservations."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Make and confirm reservations for transportation and accommodations, using telephones, faxes, mail, and computers.
> - Determine whether space is available on travel dates requested by customers, assigning requested spaces when available.
> - Inform clients of essential travel information, such as travel times, transportation connections, or medical and visa requirements.
> - Plan routes, itineraries, and accommodation details, and compute fares and fees, using schedules, rate books, and computers.
> - Maintain computerized inventories of available passenger space and provide information on space reserved or available.
> - Assemble and issue required documentation, such as tickets, travel insurance policies, or itineraries.
> - Contact motel, hotel, resort, and travel operators to obtain current advertising literature.
> - Provide customers with travel suggestions and information sources, such as guides, directories, brochures, or maps.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Salt Lake City, UT. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Sean Hunter, Lucas Martin, Austin Green, Samantha Freeman, Ashley Contreras, Richard Wang, Jesse Pierce, Robert Woods, Kathryn Ross. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Reservation and Transportation Ticket Agents and Travel Clerks. Make and confirm reservations for transportation or lodging, or sell transportation tickets. May check baggage and direct passengers to designated concourse, pier, or track; deliver tickets and contact individuals and groups to inform them of package tours; or provide tourists with travel or transportation information.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Kathryn Ross, Reservations  
> **To:** Jesse Pierce  
> **Date:** Tuesday, September 15, 2026, 8:52 AM  
> **Subject:** Fwd: Line 30 winter timetable is final
>
> Morning Jesse,
>
> Sean's locked in the Line 30 winter changes (his note's below). Could you get the customer contacts ready today? Two files:
>
> 1. **A contact sheet in Excel.** One row for each person or agency we need to reach, in the order we should work them. Austin and Samantha start calling off it at 9 tomorrow, so give them the number, when to call, what's changing with old and new times, what to suggest if the new trip doesn't work, the reply-by, and room to log what happened.
> 2. **The notices in Word.** Every email, text and letter written out with the real details, so we can just paste and send. Put a short call script and a voicemail script at the front.
>
> Desk Guide section 7 has the rules, same as always. I pulled the bookings this morning. Just the folks who are affected, please, no need to bug anybody else. Keep the notices friendly and short, since most people will read them on a phone.
>
> I'll look everything over before it goes out. Thanks!
>
> Kathryn
>
> ---------- Forwarded message ----------  
> **From:** Sean Hunter  
> **To:** Kathryn Ross  
> **Date:** Monday, September 14, 2026, 4:37 PM  
> **Subject:** Line 30 winter timetable is final
>
> Hi Kathryn,
>
> Bulletin 26-38 is attached. It starts Monday, September 28. Section 5 shows where booked riders move.
>
> I'm holding seats, bike spots and lift requests on the new trips. Line 30 is light all October and most riders buy the same day, so if anybody wants a different trip, there's room. Just send me the changes once you've heard back.
>
> Sean
>
> **Attachments:** Bulletin_26-38_Line_30_Winter.pdf, Line30_bookings_0919-1018_pulled_0915.csv, Desk_Guide_Section_7.docx, Agency_Directory.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
