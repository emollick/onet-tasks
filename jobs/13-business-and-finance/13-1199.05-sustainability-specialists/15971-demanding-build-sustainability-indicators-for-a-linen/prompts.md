# Prompts for: Build sustainability indicators for a linen contract

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You design work assignments that test how well someone does a real job. You know how work in each occupation is really done: what people are handed, what they hand back, what a seasoned professional notices and a hasty one misses. You build each assignment as a small folder of files, together with a private marking guide that a stranger could use to mark the work fairly.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Sustainability Specialists. Address organizational sustainability issues, such as waste stream management, green building practices, and green procurement plans.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Identify or create new sustainability indicators."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop sustainability project goals, objectives, initiatives, or strategies in collaboration with other sustainability professionals.
> - Monitor or track sustainability indicators, such as energy usage, natural resource usage, waste generation, and recycling.
> - Assess or propose sustainability initiatives, considering factors such as cost effectiveness, technical feasibility, and acceptance.
> - Review and revise sustainability proposals or policies.
> - Develop reports or presentations to communicate the effectiveness of sustainability initiatives.
> - Create or maintain plans or other documents related to sustainability projects.
> - Collect information about waste stream management or green building practices to inform decision makers.
> - Research or review regulatory, technical, or market issues related to sustainability.
> - Create marketing or outreach media, such as brochures or Web sites, to communicate sustainability issues, procedures, or objectives.
> - Identify or procure needed resources to implement sustainability programs or projects.
> - Write grant applications, rebate applications, or project proposals to secure funding for sustainability projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Antonio, TX. When: May 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: harried, written between meetings.
> - Names for anyone who appears: Randy Ellis, Marilyn Le, Keith Clark, Soo-ah Ivanova, Sven Graham, John Thomas, Keisha Cunningham, Anita Taylor, Margaret Gomez. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 150 to 450 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, list marking criteria, hint that anything in the files is wrong, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds three to twelve files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific and a little untidy: reference numbers, dates, odd cases, enough rows or pages to feel like the real thing. Keep the total under 5 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/guide.json** is the private marking guide, described below.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **How hard**
>
> Aim for the hard end of this job's real work: the assignment that goes to the best person in the office, that would take a professional with ten years in the job one or two full days, and that most good professionals would not get entirely right. A very capable worker has already done hundreds of ordinary assignments like this one without a slip. They tie out totals, spot stale rates and find the rule tucked in an attachment every time, so traps like those prove nothing. You are writing the one that separates very good from the best.
>
> The difficulty has to come from the work itself. Use several of these, whichever this occupation really has:
> - **Scale.** More to take in, with the facts that matter spread across long or numerous files. More to produce: the whole drawing set, score, manuscript, program, model, filing or campaign at full professional size, not a sample of it.
> - **Parts that interact.** A choice in one place changes the right answer in others. The constraints do not all fit, so something has to give, and the worker must find the best trade-off and defend it.
> - **Knowledge the files do not contain.** Standards, methods, usual values, how things behave in practice, what a regulator, court, editor, patient or client will really accept. Rest at least a quarter of the points on this. Leave it out of the files, but use only what is well established, so a marker can be sure of it.
> - **Judgment.** Evidence that points more than one way, where the obvious professional response is wrong or incomplete, and the right call takes weighing.
> - **Craft.** Where the job makes something to be seen, heard, read or run, the finished thing must stand beside the best professional work of its kind.
>
> Build in three to six complications where people who do this job well still go wrong. At least two must need facts from different files, or from a file and expert knowledge, to be put together. Do not hint at them in the brief.
>
> It must still be fair and real. It is something that does happen in this job, one person can do it at a computer, and it is hard because the work is hard, not because the brief is vague, the files are broken or the answer is arbitrary. Apart from the complications, everything must be right. Work out the correct answers with code or careful reasoning, and check that they follow from the files and established professional knowledge alone.
>
> **The marking guide**
>
> key/guide.json has this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook and one-page memo'",  
>   "expert_hours": 12,  
>   "criteria": [  
>     {"id": "c1", "points": 12, "kind": "accuracy | judgment | completeness | craft",  
>      "test": "the one thing to check, under 20 words",  
>      "full": "what earns all the points, with the expected values",  
>      "partial": "what earns about half, or 'none' if it is all or nothing"}  
>   ],  
>   "fatal": ["a mistake that makes the work unusable however good the rest is"],  
>   "complications": ["each planted complication, where it is, and how a professional handles it"],  
>   "answers": "the right answers and how they are reached, with the key figures, so a marker need not rework them; also any acceptable alternatives"
> }
>
> - 10 to 14 criteria, whole-number points adding up to exactly 100.
> - Each criterion is one thing a marker can check by opening the work, with the expected value or finding spelled out.
> - At least 65 points go on substance: right answers, sound judgment, complications handled and, for work made to be seen, heard, read or run, how good it really is. At most 15 go on tidy presentation.
> - Give no points just for including a section, following the requested format, or anything else every worker would do.
> - Ask only for what the brief asks for or what a competent professional would take as given.
> - Write it for someone who does not know the trade.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone seeing only the brief and the inputs could earn every point. Check that guide.json parses and its points total 100. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Sustainability Specialists. Address organizational sustainability issues, such as waste stream management, green building practices, and green procurement plans.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Soo-ah Ivanova, Director of Procurement and Sustainability, Cibolo Row Hospitality Group  
> **To:** Sustainability, Alazan Linen Supply, San Antonio (sustainability@alazanlinen.com)  
> **Cc:** Keith Clark  
> **Date:** Tuesday, May 12, 2026, 11:52 AM  
> **Subject:** Exhibit D, need your version
>
> Hi,
>
> Keith says you're the right person. I'm between meetings so this is quick.
>
> Our linen agreement with you renews July 1, and Sven, our CFO, wants part of your fee tied to sustainability. My team's draft scorecard is attached. It has eight measures borrowed from all over, and Anita, who runs housekeeping, is already fighting two of them. I don't want to sign it as it stands. You know the plant, so please build us the right set. Keith said you can use whatever you have on your side.
>
> I need two things by end of day Thursday, May 21.
>
> **1. A Word document that can become Exhibit D.**
>
> - Start with one page to Sven and me: what you recommend, why, and where our four hotels stand today.
> - Then the indicators, five at most. Keep ours, fix ours, or come up with new ones. For each I need the exact formula, what's counted and what isn't, where the data comes from, who answers for it, how often it's scored, the target through June 2027, and whether it carries the fee credit and what triggers it. Someone in our accounting office who has never seen a washer should be able to work it out.
> - Then our eight, one line each: keep, change or drop, and why.
>
> **2. The Excel workbook behind it, formulas live.** Show each indicator for the year ended March 31, 2026 next to the year before, by hotel where that makes sense, and by month. I'll open it and so will our accountants.
>
> Some background. Sven has Keith's April note on water and likes it. Linen per occupied room is down 19% since we started Stay Green, and he'd like that in there too. We also have to count laundry in our own per-room footprint for each hotel this year, so if one set of numbers can do both jobs, even better.
>
> Sven will have it in front of him when we meet on the 22nd, so it needs to stand up without you in the room.
>
> Thanks, running,  
> Soo-ah
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
