# Prompts for: Update the Marisol Avenue parcel database and map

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
> Occupation: Appraisers and Assessors of Real Estate. Appraise real estate, exclusively, and estimate its fair value. May assess taxes in accordance with prescribed schedules.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare and maintain current data on each parcel assessed, including maps of boundaries, inventories of land and structures, property characteristics, and any applicable exemptions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compute final estimation of property values, taking into account such factors as depreciation, replacement costs, value comparisons of similar properties, and income potential.
> - Prepare written reports that estimate property values, outline methods by which the estimations were made, and meet appraisal standards.
> - Search public records for transactions such as sales, leases, and assessments.
> - Obtain county land values and sales information about nearby properties to aid in establishment of property values.
> - Maintain familiarity with aspects of local real estate markets.
> - Collect and analyze relevant data to identify real estate market trends.
> - Review information about transfers of property to ensure its accuracy, checking basic information on buyers, sellers, and sales prices and making corrections as necessary.
> - Analyze trends in sales prices, construction costs, and rents, to assess property values or determine the accuracy of assessments.
> - Check building codes and zoning bylaws to determine any effects on the properties being appraised.
> - Verify legal descriptions of properties by comparing them to county records.
> - Examine income records and operating costs of income properties.
> - Estimate building replacement costs, using building valuation manuals and professional cost estimators.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Diego, CA. When: January 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Janet Yoshida, Stephanie Hollis, Jessica Nelson, Gloria Lawrence, Earl Bowman, Willie Walker, Pedro Barnes, Douglas Turner, Ngozi Gomez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Appraisers and Assessors of Real Estate. Appraise real estate, exclusively, and estimate its fair value. May assess taxes in accordance with prescribed schedules.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Janet Yoshida <janet.yoshida@baylinedistrict.com>  
> **Date:** Tuesday, January 13, 2026, 8:52 AM  
> **Subject:** FW: parcel list + map for Feb board packet
>
> Good morning! This one is yours if you'll have it. Stephanie's note is below. It's the yearly Marisol Avenue CBD parcel update, for the FY 2026-27 roll.
>
> Everything I have is in the folder: last year's database and base map, the County and City pulls, the recorded documents, the permit log and plan sheets, Willie's field notes and sketch, the owner letters, and the Management District Plan.
>
> What I need back:
>
> 1. The updated parcel database, Excel. Keep our columns, since the County upload reads them. Add a change log that says what changed, from what to what, and why. Also an exemptions tab covering every parcel with a County exemption or an owner asking for one, and how we treat it.
> 2. The base map brought up to date, as a DXF on the same layers, plus a PDF of it the board can print at 11x17 and actually read. Use a second sheet or insets if you need them.
> 3. A cover memo to Stephanie, Word, two pages at most. She'll forward bits of it to owners, so plain words please.
>
> Use this year's rates. The board hasn't voted on next year's.
>
> Jessica built the base map and she's out until March, so you're on your own with her layers. Sorry! Oh, and I'm in Sacramento Wednesday through Friday, so if something needs a call, make it and tell me what you did.
>
> Thank you!!  
> Janet
>
> ---------- Forwarded message ----------  
> **From:** Stephanie Hollis, Marisol Avenue CBD  
> **Date:** Monday, January 12, 2026, 4:37 PM  
> **Subject:** parcel list + map for Feb board packet
>
> Hi Janet, happy new year! Is it still happy new year on the 12th?
>
> The board meets February 3 and I'd love the new parcel list and map in the packet. They'll want to know how many parcels we have now, what the total assessment comes to at this year's rates, and why it moved from last year. So much got built!
>
> A few owners are waiting on me. New Harbor Fellowship bought the old bank and the City bought the Harborside parking lot, so I think those two just come off? I told Gloria I'd confirm. Earl Bowman wants off as well, bless him. And Pedro Barnes says we have his building too big. Can you tell me what to say to each of them?
>
> Thanks a million,  
> Stephanie
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
