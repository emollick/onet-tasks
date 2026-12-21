# Prompts for: Map a rust resistance gene in beans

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
> Occupation: Geneticists. Research and study the inheritance of traits at the molecular, organism or population level. May evaluate or treat patients with genetic disorders.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Evaluate genetic data by performing appropriate mathematical or statistical calculations and analyses."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare results of experimental findings for presentation at professional conferences or in scientific journals.
> - Maintain laboratory notebooks that record research methods, procedures, and results.
> - Search scientific literature to select and modify methods and procedures most appropriate for genetic research goals.
> - Review, approve, or interpret genetic laboratory results.
> - Create or use statistical models for the analysis of genetic data.
> - Design and maintain genetics computer databases.
> - Participate in the development of endangered species breeding programs or species survival plans.
> - Plan curatorial programs for species collections that include acquisition, distribution, maintenance, or regeneration.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Twin Falls, ID. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Charlotte Schultz, Alexander Brown, Marilyn Begay, Douglas Watson, Lars Padilla, Randy Daniels, Larry Warren, Aisha McCoy, Guadalupe Welch. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Geneticists. Research and study the inheritance of traits at the molecular, organism or population level. May evaluate or treat patients with genetic disorders.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **To:** Dr. Lars Padilla, Contract Genetics Services, Perrine Seed Group, Twin Falls, Idaho (lars.padilla@perrineseedgroup.com)  
> **From:** Marilyn Begay, Director of Variety Development, Snake Plain Bean Improvement Association, Rupert, Idaho  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Analysis of rust resistance data, SPB-R14 crosses (Service Agreement PSG-26-014)
>
> Dear Dr. Padilla,
>
> Our greenhouse work on the rust resistance in SPB-R14 is complete, and I am writing to request the statistical analysis provided for in our agreement. The data are attached.
>
> Please determine the following.
>
> 1. Whether resistance is inherited as a single dominant gene. Please test every segregating generation in both crosses, and the two crosses together where that is justified.
> 2. Where the gene lies on Pv04. We need the order of the markers and the gene, with recombination fractions, LOD scores and Kosambi distances, and the closest usable marker on each side.
> 3. Which F2 plants have recombined between the gene and either of those two markers. We will keep the F3 seed of these plants.
> 4. What the cross with Mexico 309 tells us about Ur-5, including the largest recombination fraction between the two genes that the result still allows at 95% confidence.
>
> In June we will genotype F2 seedlings from new crosses with SPB-R14 at the two flanking markers, keeping only those homozygous for the SPB-R14 allele at both. Please state what proportion of the seedlings we keep should be expected not to be homozygous resistant.
>
> Kindly send an Excel workbook containing the calculations, and a report in Word of no more than three pages, with the linkage map as a figure. The report will go to the breeders at our three cooperating programs, who will order markers from it.
>
> I would be grateful to have both by Friday, March 27.
>
> Yours sincerely,
>
> Marilyn Begay  
> Director of Variety Development  
> Snake Plain Bean Improvement Association
>
> Attachments:
> - SPBIA_rust_reaction_data_2025-26.xlsx
> - Protocol_GH-12_bean_rust_scoring.docx
> - TVG-25-1187_genotyping_report.pdf
> - TVG-25-1187_genotypes.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
