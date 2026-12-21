# Prompts for: Write a zoning, tax and growth brief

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
> Occupation: Real Estate Brokers. Operate real estate office, or work for commercial real estate firm, overseeing real estate transactions. Other duties usually include selling real estate or renting properties and arranging loans.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Maintain awareness of current income tax regulations, local zoning, building and tax laws, and growth possibilities of a property's area."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compare a property with similar properties that have recently sold to determine its competitive market price.
> - Generate lists of properties for sale, their locations, descriptions, and available financing options, using computers.
> - Maintain knowledge of real estate law, local economies, fair housing laws, types of available mortgages, financing options, and government programs.
> - Monitor fulfillment of purchase contract terms to ensure that they are handled in a timely manner.
> - Check work completed by loan officers, attorneys, or other professionals to ensure that it is performed properly.
> - Review property details to ensure that environmental regulations are met.
> - Arrange for title searches of properties being sold.
> - Maintain working knowledge of various factors that determine a farm's capacity to produce, such as agricultural variables and proximity to market centers and transportation facilities.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Fort Collins, CO. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Ronald Reed, Charles Flores, David Bryant, Wanda Wheeler, Donald Ryan, Hiroshi Gonzalez, Virginia Woods, Laura Lane, Stephanie Santiago. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Real Estate Brokers. Operate real estate office, or work for commercial real estate firm, overseeing real estate transactions. Other duties usually include selling real estate or renting properties and arranging loans.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Virginia Woods, Managing Broker <v.woods@overlandtrailland.com>  
> **To:** Charles Flores, Associate Broker <c.flores@overlandtrailland.com>  
> **Date:** Wednesday, July 15, 2026, 8:12 AM  
> **Subject:** FW: Bryant tract, Weller Road: questions from builders
>
> Mr. Flores,
>
> Mr. Bryant's message is below. Please prepare the Zoning, Tax and Growth Brief for the Bryant tract property packet. It goes to builders and investors with the sealed-bid materials.
>
> Please follow Part 4 of our Packet Standards. In the section on what can be built, set out two programs for the whole tract:
>
> - Program A: detached houses on the R-2 land and all retail on the MU-C land.
> - Program B: townhouses on the R-2 land, with apartments and the minimum nonresidential area, as retail, on the MU-C land.
>
> For each, give the raw water still owed after the ditch shares are credited, its cost, and the sewer demand.
>
> The Town amended its code this spring. Ordinance 2026-08 is attached with the code excerpts. Ms. Santiago in the Town's planning office supplied the activity log and map.
>
> Kindly send me the finished Word document by noon on Friday, July 24. Ms. Wheeler sends the packet to the printer on July 31. Bids are due September 17, and we expect to close on October 30.
>
> Virginia Woods  
> Overland Trail Land & Auction Company, Fort Collins
>
> ---
>
> **From:** David Bryant, Trustee, Bryant Family Trust  
> **To:** Virginia Woods  
> **Date:** Tuesday, July 14, 2026, 4:47 PM  
> **Subject:** Bryant tract, Weller Road: questions from builders
>
> Dear Ms. Woods,
>
> Three builders have telephoned me this month. Each asked how many homes the Town would allow, what the taxes would be, and what else is being built nearby. I would prefer that the packet answer them.
>
> Our twelve shares of the Dunmire Lateral Ditch and Reservoir Company will be sold with the land. The farm lease ends December 31, 2026, and the tenant would gladly stay on for a buyer.
>
> Respectfully,  
> David Bryant
>
> **Attachments:** the eight files in `inputs/`
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
