# Prompts for: Write the interpreter course master document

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
> Occupation: Instructional Coordinators. Develop instructional material, coordinate educational content, and incorporate current technology into instruction in order to provide guidelines to educators and instructors for developing curricula and conducting courses. May train and coach teachers. Includes educational consultants and specialists, and instructional material directors.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop master course documentation or manuals according to applicable accreditation, certification, or other requirements."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Recommend, order, or authorize purchase of instructional materials, supplies, equipment, and visual aids designed to meet student educational needs and district standards.
> - Update the content of educational programs to ensure that students are being trained with equipment and processes that are technologically current.
> - Research, evaluate, and prepare recommendations on curricula, instructional methods, and materials for school systems.
> - Prepare grant proposals, budgets, and program policies and goals or assist in their preparation.
> - Prepare or approve manuals, guidelines, and reports on state educational policies and practices for distribution to school districts.
> - Adapt instructional content or delivery methods for different levels or types of learners.
> - Analyze performance data to determine effectiveness of instructional systems, courses, or instructional materials.
> - Assess effectiveness and efficiency of instruction according to ease of instructional technology use and student learning, knowledge transfer, and satisfaction.
> - Define instructional, learning, or performance objectives.
> - Design instructional aids for stand-alone or instructor-led classroom or online use.
> - Design learning products, including Web-based aids or electronic performance support systems.
> - Develop instructional materials, such as lesson plans, handouts, or examinations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Seattle, WA. When: March 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: warm.
> - Names for anyone who appears: Austin Matthews, Betty Taylor, Nadia Sanders, Ethan Jordan, Donald Le, Alexander Guerrero, George Banks, Emma Watkins, Bernice Burns. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Instructional Coordinators. Develop instructional material, coordinate educational content, and incorporate current technology into instruction in order to provide guidelines to educators and instructors for developing curricula and conducting courses. May train and coach teachers. Includes educational consultants and specialists, and instructional material directors.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Emma Watkins, Program Manager, Rainier Valley Newcomer Alliance  
> **To:** nadia.sanders@cedarsoundhealth.org  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Master course document for our interpreter course
>
> Hi Nadia,
>
> I was so glad to hear that Cedar Sound's community education team could take this on, and that it would be you!
>
> As I mentioned to your group, we're applying to the Council for Healthcare Interpreter Education to accredit our 40-hour course, Foundations of Healthcare Interpreting (FHI-40). What we don't have is the master course document. We have Bernice's binder, her very good memory and the files attached here.
>
> Could you write it for us, complete and ready for Bernice and me to sign? The Council's Standards are attached; Part 4 sets out what goes in and in what order. One Word file, please, with their crosswalk at the back.
>
> Two things to know:
>
> - Bernice suspects the hours won't all meet the Council's new minimums as we taught it last fall. Please rework the schedule so they do, within the same ten Saturdays. Her notes say where she can give time up and where she'd love to see it go, and she's happy for you to settle the details.
> - Our participant handbook is from 2024, before these Standards. Where the two disagree, go with the Standards. Everything else in it still holds. We'll update the handbook to match afterward.
>
> The document takes effect with our next class, on May 2, 2026. The application is due April 3, so having it by Friday, March 20 would give us time to read it properly. When you send it, just tell me in a few lines what you moved in the schedule, so Bernice can see it at a glance.
>
> Thank you so much, Nadia. Nineteen people finished this course last fall, and several are already interpreting in clinics around the city. It means a lot to have it done right.
>
> Warmly,  
> Emma
>
> Emma Watkins  
> Program Manager, Rainier Valley Newcomer Alliance  
> 206-555-0142
>
> *Attached: CHIE_Standards_2025.pdf, FHI_Schedule_and_Outcomes_F25.xlsx, Bernice_Notes_for_2026_Course.docx, FHI_Assessment_Package_Jan2026.docx, FHI_Instructors_and_Coaches_2026.xlsx, FHI_Participant_Handbook_2024.pdf*
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
