Kayla, the termbase and the memo to Opal are ready. Please read the first part of the memo before Friday: seven of the ten packets in the translation export have errors that change the meaning. The worst is DMT-26-033 (Mexico), where "therapeutic complication" went out as "medical negligence".

**Termbase**
- It has 120 entries, which fills your tier, so any new term means taking one out. I checked it against the import sheet's rules, but I have not test-loaded it in TermDesk.
- Every cause-of-death wording found in five or more cases is in, with its count. I counted the 218 cases on their latest certificate and left out the two void lines.
- I merged wordings that mean the same thing. For example, "blunt force trauma" counts with "blunt impact injuries", and "arteriosclerotic" with "atherosclerotic". Type 2 diabetes and morbid obesity have their own rows and counts.
- The country columns follow the four consulates' own sheets. The exception is the Dominican word for sickle cell, which comes from Kai's note.
- For letters to relatives, use ES_family where it is filled, and otherwise the country form. The import sheet doesn't cover this, so please tell the freelancers.

**Memo (two pages)**
- It asks Opal to approve correcting those seven packets, and to sign off five calls.
- The first call goes against her rule on "cadáver". Families never see the word in their letters. It stays on official papers for the Dominican Republic, Mexico and Colombia, because the "restos humanos" she asked for means decomposed remains in Colombia. If she changes any of the five, edit the rows named in the memo before you load.

**For you to do**
- Don't load Kai's glossary or the old translations alongside this file; they would bring the errors back.
- Have someone search every family letter for "cadáver" and every price sheet for "bóveda". The checker can't block either word, because each is correct on other papers.
- Ask Ravi to delete SCD, CVA and FTT from his autotext when he is back on August 24.

Files are in output/:
- TermDesk_Termbase_EN-ES.xlsx
- Memo_Opal_Termbase.docx
