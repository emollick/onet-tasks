# Prompts for: Build a district's new levee assessment system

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
> "Establish uniform and equitable systems for assessing all classes and kinds of property."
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
> - Where: Sacramento, CA. When: January 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: brisk.
> - Names for anyone who appears: Martha Papadakis, Guadalupe Ferguson, Noah Morris, Amber Foster, Melissa Baker, Mason Rice, Marvin Andrews, Frank Rojas, Joe Knight. Email addresses use the employer's own invented domain.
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

> **RECLAMATION DISTRICT NO. 2187**  
> 8140 Tract Road, Sacramento, CA
>
> **MEMO**
>
> **To:** District Assessor  
> **From:** Martha Papadakis, General Manager  
> **Date:** January 12, 2026  
> **Re:** New assessment system for FY 2026-27
>
> The 1994 schedule is finished. I need a complete replacement that covers every kind of property we have, ready for the Board on February 12. Send me your package by January 30 so Melissa Baker can read it first. If the Board approves, we ballot the owners under Proposition 218 and bill on the 2026-27 tax roll.
>
> Three things:
>
> 1. **Assessment workbook (.xlsx).** How the budget divides, the classes and rates, and a roll with every parcel's 2026-27 charge next to what it pays now and its share of the ballot weight. Include a test of how evenly the system treats like property. Keep the formulas live. Guadalupe has to be able to change a budget figure or a parcel and see the roll move.
>
> 2. **Assessment manual (.docx).** The standing rules. The Board adopts it, Marvin Andrews builds his engineer's report on it, and Guadalupe runs the roll from it every summer. An owner should be able to read it and work out their own bill. It has to settle the calls she gets, listed in her email.
>
> 3. **Memo to the Board (.docx), two pages at most.** What each class pays now and would pay, where the ballot weight sits, and your answer on each of the seven points of direction in the December minutes. Include the answer Noah Morris asked for. The Board wants one recommendation, not a menu. Give the dates we have to hit to make the tax roll.
>
> The trustees are not technical. The memo has to make sense to them without the workbook open.
>
> Use Marvin's inputs as he gives them. He is out until February, so if you have to settle something he left open, settle it and write down what you did. Same for anything you find in the roll.
>
> The school district's letter is in the folder. Tell me in the Board memo what we do about those three parcels. I will write back to Mason Rice myself.
>
> Files are in inputs:
>
> - Board minutes, December 11
> - Resolution 94-07
> - Parcel roll, building inventory, GIS export
> - Floor elevation index
> - Marvin's technical memo, unit values and curves
> - Preliminary budget
> - School district letter
> - Guadalupe's email about the roll
>
> Martha
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
