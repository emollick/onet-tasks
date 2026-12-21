# Prompts for: Build the plant firewall install package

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
> Occupation: Computer Network Support Specialists. Analyze, test, troubleshoot, and evaluate existing network systems, such as local area networks (LAN), wide area networks (WAN), cloud networks, servers, and other data communications networks. Perform network maintenance to ensure networks operate correctly with minimal interruption.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Install network software, including security or firewall software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Back up network data.
> - Configure security settings or access permissions for groups or individuals.
> - Analyze and report computer network security breaches or attempted breaches.
> - Document network support activities.
> - Configure wide area network (WAN) or local area network (LAN) routers or related equipment.
> - Evaluate local area network (LAN) or wide area network (WAN) performance data to ensure sufficient availability or speed, to identify network problems, or for disaster recovery purposes.
> - Analyze network data to determine network usage, disk space availability, or server function.
> - Configure and define parameters for installation or testing of local area network (LAN), wide area network (WAN), hubs, routers, switches, controllers, multiplexers, or related networking equipment.
> - Monitor industry Web sites or publications for information about patches, releases, viruses, or potential problem identification.
> - Create or update technical documentation for network installations or changes to existing installations.
> - Maintain logs of network activity.
> - Document help desk requests and resolutions.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: September 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Miguel Little, Jack Yoshida, Marcus Kelly, Mark Mensah, Yolanda Wagner, Abigail Carroll, Sergio Dominguez, Delia Warren, Carmen Hart. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Network Support Specialists. Analyze, test, troubleshoot, and evaluate existing network systems, such as local area networks (LAN), wide area networks (WAN), cloud networks, servers, and other data communications networks. Perform network maintenance to ensure networks operate correctly with minimal interruption.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Abigail Carroll  
> **To:** Marcus Kelly  
> **Date:** Wednesday, September 9, 2026, 9:22 AM  
> **Subject:** FW: Corvane for the plants (wave 2)
>
> Hi Marcus,
>
> Can you take this one? Delia's note is below. It's the scale, dispatch, office and QC PCs at all 24 plants, and Brightwall comes off in the same go. Two things please:
>
> 1. The install script, Install-Corvane.ps1, ready for me to load in ConfigMgr. It's a package/program like Mark's Brightwall one last year, so borrow whatever you like. Same log folder and exit codes. If yours reads a lookup file, send that too.
> 2. The rollout workbook (.xlsx). One row per PC with the night, start time, available time and Corvane group. A tab for the PCs that can't go yet and what each one needs. And a by-night tab Miguel can send to the plants.
>
> Oh, and Miguel's rules! No more than three plants a night, each plant done in one night, never a plant and its backup on the same night. Irving goes by itself the first night, since Sergio can drive over if it goes sideways. Windows and no-go nights are in Miguel's workbook. Jack's pilot notes have most of the gotchas.
>
> Batch PCs stay out. The panel vendor has to be there, so they're wave 3.
>
> End of day Monday the 14th would be great. I'll run it on the two lab PCs Tuesday, then it goes to change board Wednesday.
>
> Thanks!! Sorry for the pile.  
> Abby
>
> ---
>
> **From:** Delia Warren  
> **To:** Abigail Carroll  
> **Date:** Tuesday, September 8, 2026, 4:47 PM  
> **Subject:** Corvane for the plants (wave 2)
>
> Hi Abby,
>
> 7.3.2 is on the share, listing attached. First night is Monday, September 21, and I need everything that can go done by Thursday, October 8. The Brightwall license ends on the 16th.
>
> Please put everyone in Monitor mode. I'll switch them to Enforce from the console later, and Windows Firewall has to stay on until then. The manager is corvane-mgr.caddoridgematerials.com, port 8443. Uninstall protection on Brightwall is already off for the plants.
>
> Thank you!  
> Delia Warren  
> Information Security, Caddo Ridge Materials  
> delia.warren@caddoridgematerials.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
