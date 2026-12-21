# Prompts for: Write the escrow payment explainer video script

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
> Occupation: Writers and Authors. Originate and prepare written material, such as scripts, stories, advertisements, and other material.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write to customers in their terms and on their level so that the script, story, or advertisement message is more readily received."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write fiction or nonfiction prose, such as short stories, novels, biographies, articles, descriptive or critical analyses, and essays.
> - Revise written material to meet personal standards and to satisfy needs of clients, publishers, directors, or producers.
> - Edit or rewrite existing written material as necessary, and submit written material for approval by supervisor, editor, or publisher.
> - Vary language and tone of messages based on product and medium.
> - Write articles, bulletins, sales letters, speeches, and other related informative, marketing and promotional material.
> - Write advertising material for use by publication, broadcast, or internet media to promote the sale of goods and services.
> - Prepare works in appropriate format for publication, and send them to publishers or producers.
> - Plan project arrangements or outlines, and organize material accordingly.
> - Follow appropriate procedures to get copyrights for completed work.
> - Review advertising trends, consumer surveys, and other data regarding marketing of goods and services to determine the best way to promote products.
> - Invent names for products and write the slogans that appear on packaging, brochures and other promotional material.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: brisk.
> - Names for anyone who appears: Shirley Tidwell, Carmen Nguyen, Luis Jenkins, Minh Watkins, Floyd Edwards, Judith Elliott, Tammy Gardner, Christian Soto, Joyce Delgado. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Writers and Authors. Originate and prepare written material, such as scripts, stories, advertisements, and other material.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Judith Elliott, Director, Customer Communications, Whitlock Home Loans  
> **To:** Minh Watkins, Senior Writer  
> **Date:** Monday, August 17, 2026, 8:06 AM  
> **Subject:** Escrow video script, need it Wednesday
>
> Minh,
>
> The new Texas escrow statements start mailing September 18. Every one will carry a QR code to a two-minute video on why the payment went up. I need you to write that script.
>
> It goes to Texas homeowners with fixed-rate loans. They've opened the envelope, they've seen a bigger number, and they're about to call us. Last year they called a lot, and half of what we told them was in our language instead of theirs. Tammy's file has the counts and what people actually said. Write it for those people.
>
> What I want:
>
> - The full shooting script, every scene, in Luis's template. Picture, on-screen text, voiceover, timings, end card.
> - It should answer the five things people call about most. Leave the rest to the website and the reps.
> - Use Joyce Delgado's statement as the example, start to finish. It's the test record on the form proof, so viewers will be holding the same page with their own numbers on it.
> - Fill in the top of the template too, including the title customers see and the line that prints beside the QR code.
>
> Carmen's email has what must be said and what can't be. The notice on the end card goes in as she wrote it. Floyd's KB article has how it all works, but it's written for reps, so don't borrow the wording. Our writing guide applies as always.
>
> Send me one Word file (.docx), clean enough to go to Carmen and then straight to Luis. He records the voiceover August 27. Wednesday end of day, please.
>
> Judith
>
> **Attached:**  
> Escrow_Statement_Proof_Delgado.pdf  
> TX_Escrow_Calls_Sep25-Jul26.xlsx  
> Compliance_Points_CR-26-1188.eml  
> KB-2214_Escrow_Shortages_TX.pdf  
> How_We_Write_to_Customers_2026.docx  
> Video_Script_Template_VID-2026-0817.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
