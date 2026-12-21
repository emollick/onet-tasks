# Prompts for: Write the words for a winter choral piece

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
> Occupation: Poets, Lyricists and Creative Writers. Create original written works, such as scripts, essays, prose, poetry or song lyrics, for publication or performance.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write words to fit musical compositions, including lyrics for operas, musical plays, and choral works."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write fiction or nonfiction prose, such as short stories, novels, biographies, articles, descriptive or critical analyses, and essays.
> - Develop factors such as themes, plots, characterizations, psychological analyses, historical environments, action, and dialogue to create material.
> - Revise written material to meet personal standards and to satisfy needs of clients, publishers, directors, or producers.
> - Choose subject matter and suitable form to express personal feelings and experiences or ideas, or to narrate stories or events.
> - Prepare works in appropriate format for publication, and send them to publishers or producers.
> - Plan project arrangements or outlines, and organize material accordingly.
> - Follow appropriate procedures to get copyrights for completed work.
> - Write narrative, dramatic, lyric, or other types of poetry for publication.
> - Adapt text to accommodate musical requirements of composers and singers.
> - Write humorous material for publication, or for performances such as comedy routines, gags, and comedy shows.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Greenville, SC. When: September 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: laid-back.
> - Names for anyone who appears: Robert Andrews, Paul Ramirez, Gerald Warren, Svetlana Dubois, Gloria Webb, Margaret Mejia, Henry Henderson, Katherine Hussain, Willie Gilbert. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Poets, Lyricists and Creative Writers. Create original written works, such as scripts, essays, prose, poetry or song lyrics, for publication or performance.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Margaret Mejia, Golden Strip Community Chorus  
> **To:** Paul Ramirez, Cedar Shoals Choral Press  
> **Date:** Monday, September 14, 2026  
> **Subject:** Words for our winter piece
>
> Hi Paul,
>
> Henry tells me you're the words person, so over to you! He's finished the music for our December 5 concert and we love it. Now it needs something to say. He's got his score, the demo and some notes in the folder for you.
>
> Here's what we're after. Every winter song in our library is full of snow, and we get about one snow every few years. I'd like a song about the winter we really have. I asked the chorus what December is like where they live, and their answers are in the spreadsheet. Please work in at least four or five of them so people hear themselves in it. No singers' names though, they'd never live it down.
>
> A few other things:
>
> - No snow, no sleighs, no bells.
> - Winter, not Christmas, and not churchy. We've got all kinds in this chorus.
> - Plain words, the kind folks actually say. Warm is great, but I don't want people reaching for a tissue.
> - I'm going to have the audience join in on the last refrain, so keep that part easy to pick up.
> - It needs a title. I have to put something in the program.
>
> What I need back is the full set of words on one page in Word, so I can copy it for folders, and the score with the words in under all four parts. A PDF of that is perfect for me, and Henry wants the MusicXML too. He says the press has a style sheet for how all this should look, so that's in there as well.
>
> We start rehearsing it Tuesday the 29th, so if I could have everything by Friday the 25th I'd be thrilled.
>
> Can't wait to sing it!
>
> Margaret
>
> Margaret Mejia  
> Artistic Director, Golden Strip Community Chorus
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
