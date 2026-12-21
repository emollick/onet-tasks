# Prompts for: Trace the money behind a theft ring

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
> Occupation: Intelligence Analysts. Gather, analyze, or evaluate information from a variety of sources, such as law enforcement databases, surveillance, intelligence networks or geographic information systems. Use intelligence data to anticipate and prevent organized crime activities, such as terrorism.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Study the assets of criminal suspects to determine the flow of money from or to targeted groups."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Validate known intelligence with data from other sources.
> - Gather, analyze, correlate, or evaluate information from a variety of resources, such as law enforcement databases.
> - Evaluate records of communications, such as telephone calls, to plot activity and determine the size and location of criminal groups and members.
> - Analyze intelligence data to identify patterns and trends in criminal activity.
> - Prepare comprehensive written reports, presentations, maps, or charts, based on research, collection, and analysis of intelligence data.
> - Link or chart suspects to criminal organizations or events to determine activities and interrelationships.
> - Establish criminal profiles to aid in connecting criminal organizations with their members.
> - Identify gaps in information.
> - Design, use, or maintain databases and software applications, such as geographic information systems (GIS) mapping and artificial intelligence tools.
> - Predict future gang, organized crime, or terrorist activity, using analyses of intelligence data.
> - Study activities relating to narcotics, money laundering, gangs, auto theft rings, terrorism, or other national security threats.
> - Develop defense plans or tactics, using intelligence and other information.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Rapid City, SD. When: September 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: friendly and a little scattered.
> - Names for anyone who appears: Helen Barnes, Roy Begay, Sergio Lopez, Tammy Singh, Caleb Richards, Tamika Wagner, Sandra Tran, Diane Turner, Gregory Woods. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Intelligence Analysts. Gather, analyze, or evaluate information from a variety of sources, such as law enforcement databases, surveillance, intelligence networks or geographic information systems. Use intelligence data to anticipate and prevent organized crime activities, such as terrorism.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Sergio Lopez, Battle Creek County Sheriff's Office <slopez.member@northernplainsisc.org>  
> **To:** Tammy Singh, Financial Analysis, Northern Plains Information Sharing Center, Rapid City <tsingh@northernplainsisc.org>  
> **Date:** Tuesday, September 15, 2026, 4:52 PM  
> **Subject:** the trailer guys, money this time (26-00417)
>
> Hi Tammy,
>
> Hope you survived rally season! Ours was mostly parking complaints and one loose goat.
>
> The bank stuff finally all came in on Caleb Richards and Diane Turner, so I'm hoping you can work your magic. Tamika Wagner at the State's Attorney's office is deciding what to go after for forfeiture and we sit down with her Thursday the 24th.
>
> What I need is an Excel workbook with:
>
> - all the accounts in one ledger, January through June, with the back-and-forth between their own accounts marked so nothing counts twice
> - a source and application of funds for the household. Treat Caleb, Diane and the LLC as one. How much went out beyond the income we can confirm? Tamika wants the careful version, so give them credit for the cash on hand they claimed and any cash they pulled out of the bank
> - money in from Gregory Woods and money back to him, plus who else Caleb is paying. I have a feeling it isn't just the two of them
> - cash deposits, all of them, by date and account
> - each thing they bought this year, what paid for it, where that money came from, and the equity in it now. Roy Begay's sheet has what we know about. If you see something they bought that isn't on it, add it
>
> And a one-page flow chart of the money as a PDF, something Tamika can follow without me talking over it.
>
> Oh, Woods' money isn't legit income as far as we're concerned, but keep it on its own line, same for the app sales. The boat and the Buick are old, don't spend time on those.
>
> Background, records and Roy's purchase paperwork are attached. Coffee's on me next time I'm in Rapid.
>
> Thanks a million,  
> Sergio
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
