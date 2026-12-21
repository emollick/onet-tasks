# Prompts for: Write the Fogelsville network outage report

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
> "Document network support activities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Back up network data.
> - Configure security settings or access permissions for groups or individuals.
> - Analyze and report computer network security breaches or attempted breaches.
> - Configure wide area network (WAN) or local area network (LAN) routers or related equipment.
> - Install network software, including security or firewall software.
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
> - Where: Allentown, PA. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Christina Hussain, Jeffrey Henry, Reggie Graham, Jacob Harper, Alexander Vandenberg, Alejandra Weber, Fatima Walsh, Gloria Montgomery, Kyle Banks. Email addresses use the employer's own invented domain.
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

> **From:** Christina Hussain, IT Manager <chussain@littlelehighbaking.com>  
> **To:** Kyle Banks <kbanks@littlelehighbaking.com>  
> **Date:** Thursday, April 16, 2026, 8:42 AM  
> **Subject:** Incident report for Tuesday's Fogelsville outage
>
> Kyle,
>
> I need the network incident report written up for Tuesday's outage at the Fogelsville DC. Jacob worked it overnight and is off until Monday the 27th, so please write it from what he left. Use our form, NET-F-07, fill in every section except the signatures, and number it NIR-2026-07. Send it back to me as a Word document by noon tomorrow. I'll sign it and send it to Alexander Vandenberg and Alejandra Weber.
>
> What I want in it:
>
> - One timeline in Eastern time, from the first failure to when Jacob closed it. The routers log in UTC.
> - Why the circuit went down and, separately, why the site didn't move to the LTE backup by itself. Jacob saved the router output but never got to work through it.
> - Every temporary change he made that morning and whether it was put back.
> - What it did to the DC, from Alejandra's dispatch log and the channel messages. Only count late trucks that the outage caused.
> - The credit Kittatinny owes us under the service order, with the times and the math. Gloria Montgomery in AP will file the claim from that section.
> - Follow-up actions, each with an owner and a date. The owners can be you, Jacob or me. Our next change window is Sunday, April 19, 10 PM to 2 AM. Nobody has touched the routers since Tuesday.
>
> Alexander runs operations and isn't a network person, so the summary has to make sense to him on its own. Keep the router detail in the cause section.
>
> Attached:
>
> - NET-F-07_Network_Incident_Report.docx (blank form)
> - jharper_notes_fogelsville.txt
> - router_captures_2026-04-14.txt
> - monitoring_alerts_2026-04-14.csv
> - Kittatinny_TT-884213_thread.eml
> - KFN-SO-20418_service_order.pdf
> - FOG_channel_messages.pdf
> - dispatch_log_FOG_2026-04-14.xlsx
>
> Thanks,  
> Christina
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
