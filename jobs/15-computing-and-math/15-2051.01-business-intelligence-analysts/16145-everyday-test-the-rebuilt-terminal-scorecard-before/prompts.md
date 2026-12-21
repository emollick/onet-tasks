# Prompts for: Test the rebuilt terminal scorecard before release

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
> Occupation: Business Intelligence Analysts. Produce financial and market intelligence by querying data repositories and generating periodic reports. Devise methods for identifying data patterns and trends in available information sources.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Conduct or coordinate tests to ensure that intelligence is consistent with defined needs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Generate standard or custom reports summarizing business, financial, or economic data for review by executives, managers, clients, and other stakeholders.
> - Maintain or update business intelligence tools, databases, dashboards, systems, or methods.
> - Manage timely flow of business intelligence information to users.
> - Provide technical support for existing reports, dashboards, or other tools.
> - Identify and analyze industry or geographic trends with business strategy implications.
> - Document specifications for business intelligence or information technology reports, dashboards, or other outputs.
> - Create business intelligence tools or systems, including design of related databases, spreadsheets, or outputs.
> - Collect business intelligence data from available industry reports, public information, field reports, or purchased sources.
> - Disseminate information regarding tools, reports, or metadata enhancements.
> - Synthesize current business intelligence or trend data to support recommendations for action.
> - Analyze competitive market strategies through analysis of related product, market, or share trends.
> - Identify or monitor current and potential customers, using business intelligence tools.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Greenville, SC. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Kayla Esposito, Beverly Cole, Bradley Olson, Mason Morrison, Donna Bryant, Amber Wells, Gerald Nunez, Hiroshi Yazzie, Arthur Wood. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Business Intelligence Analysts. Produce financial and market intelligence by querying data repositories and generating periodic reports. Devise methods for identifying data patterns and trends in available information sources.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ticket BI-4817: UAT, Terminal Service Scorecard, build 1.0 RC2**
>
> Opened: Tue 03/10/2026  
> Requested by: Beverly Cole, BI Manager  
> Assigned to: Kayla Esposito, BI Analyst  
> Priority: High  
> Due: Fri 03/13/2026, 12:00 noon
>
> Kayla,
>
> Bradley's build of the Terminal Service Scorecard is in UAT. Test it against BRD-0263 v1.2 and tell me whether it can be promoted. Donna Bryant and I decide at the release review on Monday 03/16. If it passes, it replaces the hand-built workbook starting with the March scorecard.
>
> Test the February 2026 output attached. Mason pulled the shipment and claims extracts from the same warehouse load the report reads, so timing will not explain a difference.
>
> Follow BI-STD-07. In particular:
>
> 1. Every numbered requirement in the BRD gets at least one test case.
> 2. Every figure is recalculated from the extracts and compared on all 16 rows. No sampling.
> 3. One defect per root cause. List every affected row with expected and actual values, and be specific enough about the cause that Bradley can fix it without calling you.
> 4. The Summary tab carries a recommendation and the retest scope.
>
> Do not correct the report, and do not change the requirements. If the build and the BRD disagree, the BRD is right. Access and e-mail delivery are Hiroshi's, under IT-22960; leave them out.
>
> Hand over one file: the completed BI-F-12 form with your evidence tabs added, saved as `BI-4817_UAT_Test_Results.xlsx`. Leave my sign-off line and Donna's blank. Bradley will work straight from the Defect Log, and Donna will read only the Summary, so write each for its reader.
>
> Beverly Cole  
> bcole@reedyforkfreight.com
>
> Attachments:
> - BRD-0263_Terminal_Service_Scorecard_v1.2.docx
> - BI-STD-07_Report_Testing_Standard.pdf
> - UAT_Test_Results_form_BI-F-12.xlsx
> - Terminal_Service_Scorecard_2026-02_UAT.xlsx
> - Terminal_Service_Scorecard_2026-01_published.pdf
> - tms_shipments_20260304.csv
> - cargo_claims_20260304.csv
> - scorecard_reference_data.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
