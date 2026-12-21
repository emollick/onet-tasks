# Prompts for: Write four fall sales outlines for reps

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
> Occupation: Advertising Sales Agents. Sell or solicit advertising space, time, or media in publications, signage, TV, radio, or Internet establishments or public spaces.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write sales outlines for use by staff."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Obtain and study information about clients' products, needs, problems, advertising history, and business practices to offer effective sales presentations and appropriate product assistance.
> - Provide clients with estimates of the costs of advertising products or services.
> - Recommend appropriate sizes and formats for advertising, depending on medium used.
> - Draw up contracts for advertising work, and collect payments due.
> - Process all correspondence and paperwork related to accounts.
> - Determine advertising medium to be used, and prepare sample advertisements within the selected medium for presentation to customers.
> - Prepare promotional plans, sales literature, media kits, and sales contracts, using computer.
> - Inform customers of available options for advertisement artwork, and provide samples.
> - Gather all relevant material for bid processes, and coordinate bidding and contract approval.
> - Identify new advertising markets, and propose products to serve them.
> - Write copy as part of layout.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Nashville, TN. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Donna Gibson, Jorge Miller, Andrew Washington, Edward Vargas, Yolanda Castro, Jacqueline Dixon, Alice Vandenberg, Hector Wagner, Julie Dunn. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Advertising Sales Agents. Sell or solicit advertising space, time, or media in publications, signage, TV, radio, or Internet establishments or public spaces.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Yolanda Castro, Vice President, Corporate Support, Harpeth Public Radio (WHXV 91.9)  
> **To:** Hector Wagner, Stones River Sponsorship Group  
> **Date:** Monday, July 20, 2026, 8:12 AM  
> **Subject:** Fall sales outlines: what I need by Friday
>
> Hector,
>
> Your reps start calling the fall list on Monday, August 3. Before anyone picks up a phone I want new sales outlines for them to work from, and I approve them first.
>
> Last fall you sent me one outline for every kind of business in Nashville. I listened to the calls. The reps were reading. I do not want that one tidied up.
>
> Please send:
>
> 1. **The outlines, one Word document.** Four of them, one for each group on the prospect list: financial and professional, health care, schools and colleges, home and retail. Two pages each at most. Anything that applies to all four goes once, on a single page at the front. A rep has to be able to use it while the other person is talking, and that includes Julie Dunn, who has never sold public radio.
>
>    Each one takes the rep from the opening, through what to ask, what to offer first and what to offer next (both priced), and what to say to the objections that group really raises, to what to ask for at the end. Each includes one sample on-air credit the rep can read aloud, and something true about our audience that matters to that group.
>
> 2. **A cover memo to me, one page, Word.** What each outline leads with and why. What you expect each group to sign. We need \$260,000 in new orders from this list, running between September 14 and December 20, and I want to know whether these outlines get us there. Four outlines that each look sensible but cannot all be sold at the same time are no use to me. Add anything I have to decide or ought to know.
>
> 3. **The arithmetic, in one Excel workbook.** Show how you got to the offers and the dollars, so that I can follow it without calling you.
>
> Use the packages on Alice's sheet as they stand. The list, the sheet, the audience profile, our agreement and a sample of last year's credits are attached. Your opportunity log, the call recordings and whatever your reps have told you are in your own files, and I expect you to have used them.
>
> I will read every line, and then Donna Gibson will.
>
> Noon on Friday, July 24.
>
> Yolanda Castro  
> Vice President, Corporate Support  
> Harpeth Public Radio
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
