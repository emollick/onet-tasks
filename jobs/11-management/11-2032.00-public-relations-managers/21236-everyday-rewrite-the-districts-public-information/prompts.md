# Prompts for: Rewrite the district's public information policy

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
> Occupation: Public Relations Managers. Plan, direct, or coordinate activities designed to create or maintain a favorable public image or raise issue awareness for their organization or client.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Formulate policies and procedures related to public information programs, working with public relations executives."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify main client groups and audiences, determine the best way to communicate publicity information to them, and develop and implement a communication plan.
> - Develop, implement, or maintain crisis communication plans.
> - Write interesting and effective press releases, prepare information for media kits, and develop and maintain company internet or intranet web pages.
> - Manage communications budgets.
> - Develop and maintain the company's corporate image and identity, which includes the use of logos and signage.
> - Observe and report on social, economic, and political trends that might affect employers.
> - Draft speeches for company executives and arrange interviews and other forms of contact for them.
> - Respond to requests for information about employers' activities or status.
> - Evaluate advertising and promotion programs for compatibility with public relations efforts.
> - Design and edit promotional publications, such as brochures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Denver, CO. When: December 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: formal.
> - Names for anyone who appears: Denise Espinoza, Yuki Griffin, Winona Stewart, Paul Cruz, Donna Rodriguez, Luz Riley, Kathleen West, Yolanda Allen, Cheryl Smith. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Public Relations Managers. Plan, direct, or coordinate activities designed to create or maintain a favorable public image or raise issue awareness for their organization or client.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **SAND CREEK MOSQUITO CONTROL DISTRICT**  
> **MEMORANDUM**
>
> **TO:** Yuki Griffin, Public Information Manager  
> **FROM:** Winona Stewart, Assistant Director, Administration and External Affairs  
> **CC:** Denise Espinoza, District Director  
> **DATE:** December 7, 2026  
> **RE:** Replacement of Policy 3.4, News Media and Public Information
>
> Please prepare the replacement for Policy 3.4 for action by the Board at its regular meeting on January 13, 2027. The decisions we reached with Ms. Espinoza on December 3 are recorded in the attached notes. Ms. West's and Ms. Smith's emails supply the legal and operational points.
>
> I ask for two items, both as Word files:
>
> 1. **Policy 3.4, Public Information, complete and ready for the Board packet.** It is to follow Policy 1.2, with Part A for adoption by the Board and Part B for issue by Ms. Espinoza. Part B should include, as attachments, the approval table, the spray notice timetable and the contacts page. The approval table must place every type of item on the Codes sheet of the 2026 log and state who checks it, who approves it, how long they have and who stands in for them.
>
> 2. **A field card for crew members,** one side of a letter-size sheet, to be kept in each truck. It should tell a seasonal employee what to say and do when approached by a resident or a reporter. English only for now; Ms. Riley will translate it once it is approved.
>
> The turnaround times for Tiers 2 and 3 were left for you to set from the log. Please put a short note under the approval table showing how each figure was reached, as the approvers will wish to see it.
>
> Where the 2015 policy still serves us, kindly retain its substance. Where it conflicts with the December 3 decisions or with counsel's advice, the latter govern.
>
> I should be grateful to have both files by noon on Thursday, December 17, so that Ms. Espinoza may read them before the holidays.
>
> W. Stewart
>
> Attachments: Policy 3.4 (2015); Policy 1.2; notes of December 3; Ms. West's email; Ms. Smith's email; 2026 public information log; position and contact list
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
