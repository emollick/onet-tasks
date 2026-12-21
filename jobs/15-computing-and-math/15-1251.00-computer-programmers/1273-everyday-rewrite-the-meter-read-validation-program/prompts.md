# Prompts for: Rewrite the meter read validation program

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
> Occupation: Computer Programmers. Create, modify, and test the code and scripts that allow computer applications to run. Work from specifications drawn up by software and web developers or other individuals. May develop and write computer programs to store, locate, and retrieve specific documents, data, and information.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write, analyze, review, and rewrite programs, using workflow chart and diagram, and applying knowledge of computer capabilities, subject matter, and symbolic logic."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Correct errors by making appropriate changes and rechecking the program to ensure that the desired results are produced.
> - Write, update, and maintain computer programs or software packages to handle specific jobs such as tracking inventory, storing or retrieving data, or controlling other equipment.
> - Conduct trial runs of programs and software applications to be sure they will produce the desired information and that the instructions are correct.
> - Prepare detailed workflow charts and diagrams that describe input, output, and logical operation, and convert them into a series of instructions coded in a computer language.
> - Compile and write documentation of program development and subsequent revisions, inserting comments in the coded instructions so others can understand the program.
> - Perform systems analysis and programming tasks to maintain and control the use of computer systems software as a systems programmer.
> - Write or contribute to instructions or manuals to guide end users.
> - Develop Web sites.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Baltimore, MD. When: March 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: friendly and a little scattered.
> - Names for anyone who appears: Robert Haddad, Jennifer Johnston, Gabriel Jensen, Jack Dixon, Tiffany Tanaka, Jacob Woods, Dylan Williams, Raul Fisher, Raymond Hunter. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Programmers. Create, modify, and test the code and scripts that allow computer applications to run. Work from specifications drawn up by software and web developers or other individuals. May develop and write computer programs to store, locate, and retrieve specific documents, data, and information.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#mtc-apps**, Thursday, March 12, 2026
>
> **Gabriel Jensen** 9:14 AM  
> morning! ok so mtrval.pl, the nightly meter read validation. It's finally your turn with it, sorry 😅
>
> **Gabriel Jensen** 9:15 AM  
> I need it rewritten in Python as mtrval.py, with the rev 4 logic. The flow chart is redone (mtrval_flow_rev4.pdf, 4 sheets) and the numbered triangles are what's new. Anything the chart doesn't cover, do what the Perl does.
>
> **Gabriel Jensen** 9:17 AM  
> same command line, same file names, same layouts and return codes, because the scheduler and the CIS loader aren't changing. New server has Python 3.9 and nothing extra installed, so standard library only please
>
> **Gabriel Jensen** 9:18 AM  
> and please don't just translate it line by line, all the gotos and globals... Jacob and Dylan have to live with this one after us
>
> **Tiffany Tanaka** 9:24 AM  
> hi! billing exceptions here 👋 could I also get a list of what comes out different? Tuesday's cycle 07 is the one I know best. My team worked those holds by hand, and it's the night that 99,991 kWh bill went through on a brand new account 😬
>
> **Gabriel Jensen** 9:26 AM  
> oh yes good idea. So run the new one on 3/10. Inputs are in the folder, plus what the Perl really put out that night (the two old_ files)
>
> **Tiffany Tanaka** 9:29 AM  
> csv is great. One row per meter where the disposition, reason or usage changed, old and new next to each other, and which triangle number did it. I don't need the ones where only the expected usage moved, that'll be nearly everybody
>
> **Gabriel Jensen** 9:31 AM  
> so, to hand over:
> - mtrval.py
> - valout_20260310.dat and valctl_20260310.txt from the new program
> - changes_20260310.csv for Tiffany
>
> Robert wants to look through the code Monday morning, so end of day tomorrow would be lovely. thank you!!
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
