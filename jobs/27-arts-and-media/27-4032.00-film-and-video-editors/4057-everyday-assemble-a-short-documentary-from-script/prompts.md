# Prompts for: Assemble a short documentary from script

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
> Occupation: Film and Video Editors. Edit moving images on film, video, or other media. May work with a producer or director to organize images for final production. May edit or synchronize soundtracks with images.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Organize and string together raw footage into a continuous whole according to scripts or the instructions of directors and producers."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Edit films and videotapes to insert music, dialogue, and sound effects, to arrange films into sequences, and to correct errors, using editing equipment.
> - Select and combine the most effective shots of each scene to form a logical and smoothly running story.
> - Review footage sequence by sequence to become familiar with it before assembling it into a final product.
> - Trim film segments to specified lengths and reassemble segments in sequences that present stories with maximum effect.
> - Cut shot sequences to different angles at specific points in scenes, making each individual cut as fluid and seamless as possible.
> - Review assembled films or edited videotapes on screens or monitors to determine if corrections are necessary.
> - Verify key numbers and time codes on materials.
> - Program computerized graphic effects.
> - Study scripts to become familiar with production concepts and requirements.
> - Determine the specific audio and visual effects and music necessary to complete films.
> - Mark frames where a particular shot or piece of sound is to begin or end.
> - Piece sounds together to develop film soundtracks.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Philadelphia, PA. When: July 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Regina Delgado, Isabella Brooks, Kimberly Castillo, Theresa Jimenez, Nancy Jones, Julie Robertson, Roger Barnes, Danielle Stallworth, Nicole Hernandez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Film and Video Editors. Edit moving images on film, video, or other media. May work with a producer or director to organize images for final production. May edit or synchronize soundtracks with images.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Regina Delgado  
> **To:** Isabella Brooks <isabella.brooks@frankfordavemedia.coop>  
> **Cc:** Nicole Hernandez  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** Cornice on Colerick Street: first assembly, due Friday noon
>
> Isabella,
>
> The script is approved, so please build the first assembly of the Cornice film for the Norris Square Preservation Trades Workshop. I need the whole film strung together in script order, all 45 blocks, exactly as written.
>
> Attached:
>
> - Assembly script v4
> - Assembly spec (one page, please follow it to the letter)
> - Nicole's footage log, with interviews, B-roll, scratch narration and stills on separate tabs
> - Four interview transcripts with timecode
>
> The takes are already chosen. Use the ones marked in the log and don't substitute. The bites are chosen too, and the wording in the script is the wording I want, including where I've taken lines out. What I'm leaving to you is where the picture changes when I've listed more than one shot for a stretch.
>
> It will run close to ten minutes. That is longer than the final film and I know it. Leave it long. I'll trim once I've seen it whole.
>
> Shot 58 doesn't exist yet. We pick it up on July 28, so hold its place with the card as scripted.
>
> The media stays on my drive and I'll relink here. That only works if file names and source timecodes are exact, so please check them before you send.
>
> Send me two files by noon on Friday, July 17:
>
> 1. The sequence as a Final Cut Pro 7 XML (.xml) that I can import into Premiere
> 2. The cut list as an Excel workbook (.xlsx), which I'll tick against the script line by line
>
> I'm screening it for Kimberly Castillo on Monday morning, and there's no time for a second pass before then.
>
> Regina
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
