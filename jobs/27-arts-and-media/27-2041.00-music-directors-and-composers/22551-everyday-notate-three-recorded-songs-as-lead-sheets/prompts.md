# Prompts for: Notate three recorded songs as lead sheets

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
> Occupation: Music Directors and Composers. Conduct, direct, plan, and lead instrumental or vocal performances by musical artists or groups, such as orchestras, bands, choirs, and glee clubs; or create original works of music.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Transcribe ideas for musical compositions into musical notation, using instruments, pen and paper, or computers."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Study scores to learn the music in detail, and to develop interpretations.
> - Apply elements of music theory to create musical and tonal structures, including harmonies and melodies.
> - Consider such factors as ensemble size and abilities, availability of scores, and the need for musical variety, to select music to be performed.
> - Determine voices, instruments, harmonic structures, rhythms, tempos, and tone balances required to achieve the effects desired in a musical composition.
> - Experiment with different sounds, and types and pieces of music, using synthesizers and computers as necessary to test and evaluate ideas.
> - Plan and schedule rehearsals and performances, and arrange details such as locations, accompanists, and instrumentalists.
> - Write musical scores for orchestras, bands, choral groups, or individual instrumentalists or vocalists, using knowledge of music theory and of instrumental and vocal capabilities.
> - Fill in details of orchestral sketches, such as adding vocal parts to scores.
> - Explore and develop musical ideas based on sources such as imagination or sounds in the environment.
> - Write music for commercial mediums, including advertising jingles or film soundtracks.
> - Transpose music from one voice or instrument to another to accommodate particular musicians.
> - Rewrite original musical scores in different musical styles by changing rhythms, harmonies, or tempos.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in rural Iowa. When: September 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Laura Lucas, Harold Kim, Tammy Evans, Christopher Coleman, Diana Richards, Joe Tran, Patricia Vargas, Bruce Nichols, Jordan Smith. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Music Directors and Composers. Conduct, direct, plan, and lead instrumental or vocal performances by musical artists or groups, such as orchestras, bands, choirs, and glee clubs; or create original works of music.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Diana Richards, Director of Programs and Interpretation <drichards@boyerridgevillage.org>  
> **To:** Joe Tran, Music Director <jtran@boyerridgevillage.org>  
> **Cc:** Harold Kim; Tammy Evans  
> **Date:** Tuesday, September 15, 2026, 8:42 a.m.  
> **Subject:** Lead sheets for the three new *Lamplight Evenings* songs
>
> Dear Mr. Tran,
>
> Mr. Kim has finished the three new songs for this December's *Lamplight Evenings*. As he does not write music, he has recorded them at the opera house piano and typed out the words. I would be grateful if you would put all three into notation, so that the cast and Ms. Evans may begin work on them at the first music rehearsal on Monday, September 21.
>
> Please prepare a finished lead sheet for each song, showing the melody, all of the words, and the chord symbols, with the form laid out as it will be performed. The songs are Mr. Kim's, and I ask that the tunes and harmonies be set down as he played them.
>
> I should like to have the following by noon on Friday, September 18:
>
> 1. One PDF containing all three lead sheets in program order, ready to photocopy for the cast books.
> 2. A MusicXML file of each song, so that Ms. Evans can change keys later if the singers require it.
>
> I attach:
>
> - Mr. Kim's recordings of the three songs, each as a MIDI file and an MP3
> - his words and playing notes (Word)
> - our Lead Sheet Standard, PRG-11 (PDF)
>
> Please mark these as Draft 1, dated September 18. The program code is LE2026.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Diana Richards  
> Director of Programs and Interpretation  
> Boyer Ridge Heritage Village  
> Alden Mills, Iowa
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
