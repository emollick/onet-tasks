# Prompts for: Plan the 2027 fundraising breakfast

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
> Occupation: Fundraisers. Organize activities to raise funds or otherwise solicit and gather monetary donations or other gifts for an organization. May design and produce promotional materials. May also raise awareness of the organization's work, goals, and financial needs.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop fundraising activity plans that maximize participation or contributions and minimize costs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write and send letters of thanks to donors.
> - Create or update donor databases.
> - Develop strategies to encourage new or increased contributions.
> - Compile or develop materials to submit to granting or other funding organizations.
> - Conduct research to identify the goals, net worth, charitable donation history, or other data related to potential donors, potential investors, or general donor markets.
> - Establish fundraising or participation goals for special events or specified time periods.
> - Monitor progress of fundraising drives.
> - Write reports or prepare presentations to communicate fundraising program data.
> - Design or produce materials such as posters, Web sites, or newsletters to promote, market, or advertise fundraising events.
> - Write speeches, press releases, or other promotional materials to increase awareness of the causes, missions, or goals of organizations seeking funds.
> - Monitor budgets, expense reports, or other financial data for fundraising organizations.
> - Direct or coordinate Web-based fundraising activities, such as online auctions or donation Web sites.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Rochester, NY. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Heather Gonzalez, Minh Henderson, Amber Hughes, Alan Garrett, Joyce Roberts, Winona Perez, Dylan Estrada, Betty Freeman, Isabella Green. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Fundraisers. Organize activities to raise funds or otherwise solicit and gather monetary donations or other gifts for an organization. May design and produce promotional materials. May also raise awareness of the organization's work, goals, and financial needs.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Heather Gonzalez, Director of Development <hgonzalez@senecacrossingelc.org>  
> **To:** Dylan Estrada, Development Officer <destrada@senecacrossingelc.org>  
> **Date:** Friday, December 11, 2026, 9:14 a.m.  
> **Subject:** FW: Good Start Breakfast 2027
>
> Dylan,
>
> Please see Betty's message below. I would be grateful if you would prepare the complete event plan for the 2027 breakfast, for the committee's approval on January 7. It should settle on one date and one venue.
>
> Please send me two files by noon on Friday, December 18:
>
> 1. The event plan, in Word, on our standard form (DEV-07).
> 2. The accompanying workbook, in Excel, with the budget, the host list and the work schedule.
>
> Amber has gathered the venue proposals, vendor quotes, past results, committee notes and planning calendar. All are attached, with the form.
>
> With thanks,  
> Heather
>
> ---
>
> **From:** Betty Freeman <bfreeman@senecacrossingelc.org>  
> **To:** Heather Gonzalez  
> **Date:** Thursday, December 10, 2026, 4:47 p.m.  
> **Subject:** Good Start Breakfast 2027
>
> Dear Heather,
>
> At its October meeting the Board set three goals for the 2027 breakfast: 300 guests in the room, \$135,000 raised, and total expenses of no more than \$15,000. Last spring's breakfast cost more than \$20,000, and the Board was clear that more of each gift should reach the classrooms.
>
> I am pleased to confirm that Joyce Roberts has pledged a lead gift of \$20,000. It will match, dollar for dollar, the first \$20,000 given by guests that morning, and it counts toward the goal.
>
> May the committee have a full plan to approve on January 7? We should like to see where the breakfast will be held and when, how we shall fill the room, how the hour will run, what it will cost, and who is to do what. Members will begin inviting hosts as soon as it is approved.
>
> Yours sincerely,  
> Betty Freeman  
> Chair, Breakfast Committee
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
