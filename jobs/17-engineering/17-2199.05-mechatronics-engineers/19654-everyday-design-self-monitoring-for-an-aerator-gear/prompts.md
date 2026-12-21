# Prompts for: Design self-monitoring for an aerator gear drive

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
> Occupation: Mechatronics Engineers. Research, design, develop, or test automation, intelligent systems, smart devices, or industrial systems control.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Design self-monitoring mechanical systems, such as gear systems that monitor loading or condition of systems to detect and prevent failures."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create mechanical design documents for parts, assemblies, or finished products.
> - Design advanced precision equipment for accurate or controlled applications.
> - Design engineering systems for the automation of industrial tasks.
> - Maintain technical project files.
> - Identify materials appropriate for mechatronic system designs.
> - Publish engineering reports documenting design details or qualification test results.
> - Upgrade the design of existing devices by adding mechatronic elements.
> - Create mechanical models to simulate mechatronic design concepts.
> - Analyze existing development or manufacturing procedures and suggest improvements.
> - Determine the feasibility, costs, or performance benefits of new mechatronic equipment.
> - Create embedded software design programs.
> - Design advanced electronic control systems for mechanical systems.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tupelo, MS. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Tuan Begay, Adaeze Dixon, Madison Gilbert, Patricia Foster, Roy Banks, Abigail Papadakis, Edward Castillo, Sara Walsh, Doris Spencer. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mechatronics Engineers. Research, design, develop, or test automation, intelligent systems, smart devices, or industrial systems control.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order ENG-26-0417**
>
> **Opened:** Monday, 10 August 2026  
> **Requested by:** Patricia Foster, Engineering Manager (pfoster@chiwapaprocess.com)  
> **Assigned to:** Mechatronics Engineering  
> **Order:** SO-26118, Luxapalila Paperboard LLC, three CPD-3350 aerator drives with Option CM  
> **Required by:** Friday, 14 August 2026, 12:00
>
> **Subject:** Monitoring design for the CPD-3350 drives on SO-26118
>
> The first drive, serial 3350-118, has passed its loaded run. Please complete the monitoring design so that Assembly can fit the sensors and the panel shop can load the DM-4 monitors. One design will cover all three drives.
>
> The design is to follow ES-417 Rev D. The gear data sheet, general arrangement, run test record, stock list and order data sheet are attached.
>
> Please issue the following:
>
> 1. **Form A, Monitored Drive Design Sheet (.xlsx).** Complete every sheet of the attached blank. Add rows where they are needed, and leave the calculations live. Edward Castillo's panel shop will key the values straight into the monitors.
> 2. **Sensor location drawing (.pdf, one sheet).** Build it on 3350-GA-01 Rev B. The GA is attached in DXF and PDF. Assembly will work from a D-size print on the floor.
>
> Devices are to come from the stock list. We ship on 18 September, and there is no time for a special order.
>
> Please give particular care to the runback decisions. Doris Spencer at Luxapalila has asked which conditions will slow the drive, which will stop it, and why. Her comments are in section 5 of the order data sheet. Adaeze Dixon will send her the completed Form A, so the reasons must be clear to a controls engineer who does not work with gearboxes.
>
> Please leave the "Checked by" line open. Tuan Begay will check the package before release.
>
> P. Foster
>
> **Attachments**
>
> - ES-417_RevD_Monitored_Drives.docx
> - ES-417_Form_A_blank.xlsx
> - GDS-3350_RevE_Gear_Data_Sheet.pdf
> - 3350-GA-01_RevB.dxf
> - 3350-GA-01_RevB.pdf
> - TR-26-0804_Loaded_Run_Test.xlsx
> - Monitoring_Stock_List_2026-07.xlsx
> - SO-26118_Order_Data_Sheet.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
