# Prompts for: Settle a footwear stop-sale with credits and replacements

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
> Occupation: Billing and Posting Clerks. Compile, compute, and record billing, accounting, statistical, and other numerical data for billing purposes. Prepare billing invoices for services rendered or for delivery or shipment of goods.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create billing documents, shipping labels, credit memorandums, or credit forms."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Verify accuracy of billing data and revise any errors.
> - Prepare itemized statements, bills, or invoices and record amounts due for items purchased or services rendered.
> - Keep records of invoices and support documents.
> - Review compiled data on operating costs and revenues to set rates.
> - Track accumulated hours and dollar amounts charged to each client job to calculate client fees for professional services, such as legal or accounting services.
> - Review documents, such as purchase orders, sales tickets, charge slips, or hospital records, to compute fees or charges due.
> - Compile reports of cost factors, such as labor, production, storage, and equipment.
> - Resolve discrepancies in accounting records.
> - Compute credit terms, discounts, shipment charges, or rates for goods or services to complete billing documents.
> - Perform bookkeeping work, including posting data or keeping other records concerning costs of goods or services or the shipment of goods.
> - Update manuals when rates, rules, or regulations are amended.
> - Compare previously prepared bank statements with canceled checks and reconcile discrepancies.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Grand Rapids, MI. When: December 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: formal.
> - Names for anyone who appears: Keoni Wheeler, Alice Moretti, Margaret Bergstrom, Janice Watkins, Logan Vasquez, Sara Jackson, Henry Rahman, Ebony Johnston, Mei Gomez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Billing and Posting Clerks. Compile, compute, and record billing, accounting, statistical, and other numerical data for billing purposes. Prepare billing invoices for services rendered or for delivery or shipment of goods.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Wholesale Billing, Kessler-Dunn** · Monday, December 14, 2026
>
> **Margaret Bergstrom** 8:06 AM  
> Good morning, Alice. Please prepare the full document packet that settles the Kessler-Dunn stop-sale, QN-26-118, for both the US and the Canadian company. The twelve files for it are in the shared folder.
>
> **Margaret Bergstrom** 8:09 AM  
> I shall need the following from you:
>
> 1. The credit memoranda, in one PDF, ready to send to the customer. Please date them today.
> 2. The no-charge invoice for each of the two replacement consignments, in one PDF, dated for shipment on Wednesday. The Canadian one must also serve as the commercial invoice for customs.
> 3. The carton labels for both consignments, in one PDF, one label to a page at 4 × 6 inches, ready for the label printer at DC1.
> 4. A settlement register in Excel with one line for each claim line. It should show what was decided and why, the pairs credited or replaced, the original invoice, the amount, and the document that carries it. Please include the carton list in the same workbook.
> 5. A cover note in Word, no longer than one page, addressed to Ms. Watkins and me. It should give the totals, say how each company's account will stand once the credits are posted, and set out anything that either of us must decide or that another department must act upon.
>
> **Janice Watkins** 8:21 AM  
> Good morning. If I may add one point, Kessler-Dunn's payables office will work directly from these credit memoranda, and I should like them to be able to post each one without telephoning us. I have made no separate written agreements with Kessler-Dunn this season beyond the terms in Ms. Johnston's email.
>
> **Margaret Bergstrom** 8:24 AM  
> Thank you, Janice. Alice, our design staff have not supplied a form for the credit memoranda or the no-charge invoices, so please lay them out as you think proper for a document that leaves this company. The approval lines should be left blank for signature.
>
> **Margaret Bergstrom** 8:26 AM  
> Mr. Wheeler will pick and pack from your carton list and labels on Tuesday afternoon, and the trailers leave on Wednesday, December 16. I would be grateful to have everything by noon tomorrow. Thank you for your care with this.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
