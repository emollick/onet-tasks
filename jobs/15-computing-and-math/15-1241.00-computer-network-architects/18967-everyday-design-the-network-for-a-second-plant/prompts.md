# Prompts for: Design the network for a second plant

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
> Occupation: Computer Network Architects. Design and implement computer and information networks, such as local area networks (LAN), wide area networks (WAN), intranets, extranets, and other data communications networks. Perform network modeling, analysis, and planning, including analysis of capacity needs for network infrastructures. May also design network and computer security measures. May research and recommend network and data communications hardware and software.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop conceptual, logical, or physical network designs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop disaster recovery plans.
> - Develop or recommend network security measures, such as firewalls, network security audits, or automated security probes.
> - Maintain networks by performing activities such as file addition, deletion, or backup.
> - Monitor and analyze network performance and reports on data input or output to detect problems, identify inefficient use of computer resources, or perform capacity planning.
> - Develop network-related documentation.
> - Develop and write procedures for installation, use, or troubleshooting of communications hardware or software.
> - Evaluate network designs to determine whether customer requirements are met efficiently and effectively.
> - Develop plans or budgets for network equipment replacement.
> - Determine specific network hardware or software requirements, such as platforms, interfaces, bandwidths, or routine schemas.
> - Prepare detailed network specifications, including diagrams, charts, equipment configurations, or recommended technologies.
> - Estimate time and materials needed to complete projects.
> - Develop procedures to track, project, or report network availability, reliability, capacity, or utilization.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Charlotte, NC. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: plain and specific.
> - Names for anyone who appears: Ryan Hart, Victoria Santos, Guadalupe Harrison, Lars Day, Billy Alvarez, Soo-ah Silva, Andrea Washington, Luis Chapman, William Kelly. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Network Architects. Design and implement computer and information networks, such as local area networks (LAN), wide area networks (WAN), intranets, extranets, and other data communications networks. Perform network modeling, analysis, and planning, including analysis of capacity needs for network infrastructures. May also design network and computer security measures. May research and recommend network and data communications hardware and software.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Plant 2 network: notes from Tuesday, June 9, and your action item**
>
> Present: Ryan Hart, Lars Day, Billy Alvarez, Guadalupe Harrison, me.
>
> **What we settled**
>
> - Plant 2 on Shopton Road West opens October 5. Endpoint schedule rev D is what we design to.
> - Ryan has three rooms held for wiring closets besides the MDF: TR-1, TR-2 and TR-3. He gets back any we don't use.
> - Lars needs all the Brandt & Keller laundry controls on one segment. Their requirements sheet is attached.
> - Guadalupe's condition: losing any one circuit, core switch, firewall or closet uplink can't stop washing or scanning.
> - Ryan's cabling contractor will pull from your drawings. Billy starts configs on June 29 from the same set, so he doesn't need configs or a parts list from you.
>
> **Action item for you: the Plant 2 network design, to me by Tuesday, June 23**
>
> 1. Drawing set, one PDF, 11x17, three sheets:
>    - Site layout on the T-101 floor plan: closets we use, the area each one serves, backbone fiber routes, carrier entrances.
>    - Physical topology: core, firewalls, access stacks, every link between them, and where each circuit lands.
>    - Logical design: VLANs, subnets, gateways, routing inside the plant, and the paths to the colo and the internet.
> 2. Excel workbook behind the drawings:
>    - Subnet plan, with the host counts behind each size.
>    - Closet for every line in the endpoint schedule, with route length and ports.
>    - Port, PoE and switch counts for each closet.
>    - Link, loopback and WAN addresses.
>
> Follow NET-02. Where it leaves a choice to you, put a short note on the drawing saying what you chose and why. Make it clear which rooms go back to Ryan.
>
> **Attached**
>
> - NET-02 site network design standard
> - T-101 floor plan, PDF and DXF
> - Endpoint schedule rev D
> - IPAM export, June 8
> - WAN-N-100, current WAN
> - Luis Chapman's email on the Plant 2 circuits
> - Brandt & Keller network requirements
>
> Andrea Washington  
> IT Infrastructure, Sugar Creek Healthcare Linen
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
