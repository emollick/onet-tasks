# Prompts for: Announce the loan closet's new building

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
> Occupation: Fundraising Managers. Plan, direct, or coordinate activities to solicit and maintain funds for special projects or nonprofit organizations.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write interesting and effective press releases, prepare information for media kits, and develop and maintain company internet or intranet Web pages."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop strategies to encourage new or increased contributions.
> - Manage fundraising budgets.
> - Develop fundraising activity plans that maximize participation or contributions and minimize costs.
> - Establish goals for soliciting funds, develop policies for collection and safeguarding of contributions, and coordinate disbursement of funds.
> - Compile or develop materials to submit to granting or other funding organizations.
> - Conduct research to identify the goals, net worth, charitable donation history, or other data related to potential donors, potential investors, or general donor markets.
> - Formulate policies and procedures related to fundraising programs.
> - Evaluate advertising and promotion programs for compatibility with fundraising efforts.
> - Design and edit promotional publications, such as brochures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: September 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Joan Little, Dwight Jordan, Guadalupe Jenkins, Earl Franklin, Lawrence Morris, Logan Long, Barbara Price, Russell Bishop, Rosa Parker. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Fundraising Managers. Plan, direct, or coordinate activities to solicit and maintain funds for special projects or nonprofit organizations.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Barbara Price <barbara@oakcliffloancloset.org>  
> **To:** Logan Long <logan@oakcliffloancloset.org>  
> **Date:** Friday, September 18, 2026, 9:12 AM  
> **Subject:** Fwd: Your opening announcement
>
> Good morning Logan,
>
> See Guadalupe's lovely note below. We really did it, and I am so proud of this little crew. Now let's tell people properly.
>
> Could you get me three things by noon Tuesday?
>
> 1. **The press release** (Word), dated Thursday, September 24, for the Dallas papers, TV desks and neighborhood outlets. The news is the new building and the October 17 opening. One to two pages, set up like last year's.
> 2. **A one-page fact sheet** for the media kit (PDF) that a reporter can lift numbers from.
> 3. **Our New Home web page**, rewritten from "help us get there" to "we're opening" (HTML, same file name, so Russell can drop it in on the 24th). The campaign is finished, so the donate button should go to donate.html. People who need a wheelchair that week will land on this page too, so please make the moving dates and new hours easy to find.
>
> Everything is attached: Dwight's opening notes, the approved quotes, loan numbers, the final gift report, last year's release, the current page, our logo and the architect's drawing. Please use fiscal 2026 for anything about the past year.
>
> Thank you, friend. Go home on time tonight.
>
> Barbara
>
> ---------- Forwarded message ---------  
> **From:** Guadalupe Jenkins <gjenkins@blacklandhealthfdn.org>  
> **Date:** Thursday, September 17, 2026, 4:40 PM  
> **Subject:** Your opening announcement
>
> Dear Barbara,
>
> Congratulations to all of you! We would love to send your release to our own press list on the 24th and link to your web page.
>
> Three small requests. Please write out Blackland Health Foundation in full rather than BHF, call our support a "\$400,000 grant," and mention the Blackland Health Foundation Repair Shop by name. My quote is with Logan.
>
> I'll be there on the 17th, and I fully intend to push a chair.
>
> Warmly,  
> Guadalupe
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
