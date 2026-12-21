# Prompts for: Check the Duck Creek Crossing closing package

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
> Occupation: Real Estate Brokers. Operate real estate office, or work for commercial real estate firm, overseeing real estate transactions. Other duties usually include selling real estate or renting properties and arranging loans.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Check work completed by loan officers, attorneys, or other professionals to ensure that it is performed properly."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compare a property with similar properties that have recently sold to determine its competitive market price.
> - Generate lists of properties for sale, their locations, descriptions, and available financing options, using computers.
> - Maintain knowledge of real estate law, local economies, fair housing laws, types of available mortgages, financing options, and government programs.
> - Monitor fulfillment of purchase contract terms to ensure that they are handled in a timely manner.
> - Review property details to ensure that environmental regulations are met.
> - Maintain awareness of current income tax regulations, local zoning, building and tax laws, and growth possibilities of a property's area.
> - Arrange for title searches of properties being sold.
> - Maintain working knowledge of various factors that determine a farm's capacity to produce, such as agricultural variables and proximity to market centers and transportation facilities.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Raul Hunter, Kathleen Bradley, Liam Moore, Julia Hawkins, Emily Butler, Carlos Lewis, Otis Andrews, Alexander Novak, Vernon Wong. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Real Estate Brokers. Operate real estate office, or work for commercial real estate firm, overseeing real estate transactions. Other duties usually include selling real estate or renting properties and arranging loans.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Otis Andrews <otis@blacklandnetlease.com>  
> **Sent:** Monday, July 13, 2026, 8:52 AM  
> **Subject:** FW: Duck Creek Crossing - closing folder
>
> Morning. This is Vernon Wong's purchase of Duck Creek Crossing in Garland, the one he's buying with the money from his Richardson sale. We represent Vernon only. He signs Thursday the 16th and it funds Friday the 17th.
>
> Everybody's paperwork is finally in, and I don't want Vernon signing on the strength of other people's say-so. Can you go through what Liam at the bank, Julia (Vernon's lawyer) and Emily at title have sent, and check they did it right? Check it against the contract, the bank's commitment and the tenant paper, not just against each other.
>
> What I need by Wednesday, 9 AM:
>
> 1. **An Excel workbook** with the settlement statement redone the way it should read at closing, both sides, and the loan sizing and prorations behind it, so Emily and Liam can follow the math.
> 2. **A Word memo to me, three pages tops,** that I can hand straight to Vernon. What's wrong, whose it is, what it's worth to him, what has to be fixed before he signs, what can wait, and whether he should sign Thursday. He's sharp but he isn't a real estate guy, so keep it plain. Give me an actual recommendation.
> 3. **A Word doc with three emails,** one each to Liam, Julia and Emily, ready for me to send. Heads up: Emily copies both sides on everything.
>
> If you have to assume something, say so and keep rolling. I'm showing property in Fort Worth until Wednesday, so I won't be much use before then.
>
> Thanks, I owe you a lunch.
>
> Otis
>
> ---
>
> **From:** Kathleen Bradley <kathleen@blacklandnetlease.com>  
> **Sent:** Friday, July 10, 2026, 5:37 PM  
> **To:** Otis Andrews  
> **Subject:** Duck Creek Crossing - closing folder
>
> Otis, folder's complete. Twelve files: contract and amendment, pad lease excerpts, bank commitment, exchange company letter, estoppels, title commitment with the tax certs, seller's rent roll and ledger, then Liam's sizing sheet and loan docs, Emily's draft statement and Julia's closing set. Liam, Julia and Emily have each told me their piece is final unless they hear from us.
>
> Have a good weekend!
>
> Kathleen Bradley  
> Transaction Coordinator  
> Blackland Net Lease Advisors, LLC, Dallas
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
