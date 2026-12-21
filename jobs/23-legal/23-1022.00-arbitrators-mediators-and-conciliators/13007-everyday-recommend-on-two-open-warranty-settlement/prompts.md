# Prompts for: Recommend on two open warranty settlement offers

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
> Occupation: Arbitrators, Mediators, and Conciliators. Facilitate negotiation and conflict resolution through dialogue. Resolve conflicts outside of the court system by mutual consent of parties involved.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend acceptance or rejection of compromise settlement offers."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare written opinions or decisions regarding cases.
> - Apply relevant laws, regulations, policies, or precedents to reach conclusions.
> - Determine extent of liability according to evidence, laws, or administrative or judicial precedents.
> - Evaluate information from documents, such as claim applications, birth or death certificates, or physician or employer records.
> - Research laws, regulations, policies, or precedent decisions to prepare for hearings.
> - Set up appointments for parties to meet for mediation.
> - Prepare settlement agreements for disputants to sign.
> - Authorize payment of valid claims.
> - Conduct studies of appeals procedures to ensure adherence to legal requirements or to facilitate disposition of cases.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chicago, IL. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Cynthia Simmons, Richard Diaz, Jorge Kealoha, Edward Romero, Hiroshi Ferguson, Juan Wright, Sharon Santiago, Jeanette Clark, Josiah Hoffman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Arbitrators, Mediators, and Conciliators. Facilitate negotiation and conflict resolution through dialogue. Resolve conflicts outside of the court system by mutual consent of parties involved.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Cynthia Simmons, Director of Dispute Resolution <c.simmons@lakemarkwarranty.com>  
> **To:** Josiah Hoffman, Conciliator <j.hoffman@lakemarkwarranty.com>  
> **Date:** Monday, December 7, 2026, 8:42 a.m.  
> **Subject:** LHW-26-0417, Ainsley Court: written Recommendation on the open offers
>
> Mr. Hoffman,
>
> Counsel for both parties have asked for a written Recommendation in the Ainsley Court claim. Please prepare it under Part 6 of the Conciliation Rules.
>
> Two offers are open: the Builder's of November 24 and the Association's of December 1. For each, please state whether the party receiving it should accept or reject it, and why. If you can recommend neither, state the amount and terms on which you would advise both parties to settle.
>
> Please send me two files by noon on Wednesday, December 9:
>
> 1. The Recommendation, as a Word document, addressed to both parties through counsel and ready for your signature. The Board members will read it themselves at their meeting on December 15, and Mr. Romero will read it as well, so please write for them as much as for the attorneys. Five pages should be ample.
> 2. The valuation schedule, as an Excel workbook. It should show item by item how you valued the claim, how each offer compares with that value, and what arbitration would likely bring each side. It will go out with the Recommendation as Attachment A.
>
> I intend to release both to the parties on Friday, December 11. Both offers expire at 5:00 p.m. on December 18, and I should like the parties' written answers by then.
>
> The complete file is attached: the Rules, Mr. Kealoha's report and Determination, the two offers, both contractors' figures, the current reference tables and your own notes. Nothing further is expected from either side before the Recommendation is issued.
>
> Thank you for your attention to this.
>
> Cynthia Simmons  
> Director of Dispute Resolution  
> Lakemark Home Warranty Corporation
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
