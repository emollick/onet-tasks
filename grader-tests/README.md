# Checks on the graders

[Front page](../README.md) · [the same as a table](../data/grader_tests.csv) · [the same work graded twice](graded-twice.md)

With 133 of the 5,324 everyday assignments and 72 of the 5,319 demanding ones here, the graders were tested. They were never told that a piece was a test. How the AI's covering note changes the grades is on [a page of its own](covering-notes.md). Everything here is simulated, and the files in the `sabotaged` folders are wrong on purpose.

- **Second grading** (155): fresh graders got the same work. On average the two gradings differ by 0.4 mistakes that matter. They agree on whether human effort is needed in 146 of 155.
- **Hurried version** (155): the assignment was done again in a hurry, at low effort, by the same model for everyday assignments and by a smaller one, Claude Haiku 5.5, for demanding ones. The graders found more mistakes that matter than in the original in 58 of 155.
- **Planted mistakes** (205): an AI planted three mistakes in the finished work, one serious and two moderate. For the last 50, the graders had the covering note as well, changed to match the mistakes. The graders found more mistakes that matter than in the original in 165 of 205. One by one, they found 431 of 465 planted mistakes, and 154 of 155 serious ones. Something that had been made wrong was found more often (351 of 360) than something that had been taken out, such as a warning (80 of 105). [Every planted mistake](../data/planted_mistakes.csv)

## Every check

The table shows the original first, then the second grading of the same work ("again"), the hurried version and the version with planted mistakes.

| Assignment | Level | Mistakes that matter: first grading | again | hurried | planted |
|:---|:---|---:|---:|---:|---:|
| [Design an insurance program for a violin shop](720-everyday/) | everyday | 0 | 0 | 2 | 4 |
| [Type the lumber bending test report](806-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Write dining service and performance standards](1086-everyday/) | everyday | 3 | 2 | 4 | 4 |
| [Book holiday week attraction tickets for owners](1126-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write a credit report on a contractor](1251-everyday/) | everyday | 2 | 3 | 2 | 2 |
| [Chart and code the scale ticket program](1276-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Revise the seed company's data dictionary](1315-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [State Brierfield's imaging line and storage requirements](1328-demanding/) | demanding | 5 |  |  | 4 |
| [Prepare the Slip 2 dredging bid package](1389-demanding/) | demanding | 2 |  |  | 3 |
| [Complete the Line 2 tool list and POs](1408-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Draw a full-size bakery truck door frame](1453-demanding/) | demanding | 3 | 2 | 6 | 3 |
| [Accession and catalog the September acquisitions](1644-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Render the condo lobby refresh presentation board](1740-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Post payments and run September patient statements](2042-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Consolidate a family's child care records](2366-demanding/) | demanding | 1 | 1 | 2 | 3 |
| [Compile the December 14 Houston rental list](2468-everyday/) | everyday | 0 | 0 | 1 | 4 |
| [Reconcile the August fleet settlement bank account](2503-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Update the 2026 payroll rate and limit sheet](2522-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Issue the Selvage Hotel renovation purchase orders](2531-demanding/) | demanding | 1 |  |  | 3 |
| [Prepare export documents under a bank credit](2669-demanding/) | demanding | 0 |  |  | 3 |
| [Close out June's slot service record](2926-everyday/) | everyday | 0 | 0 | 3 | 4 |
| [Forecast the garage repair's final cost](3326-demanding/) | demanding | 7 | 6 | 3 | 2 |
| [Complete the Bay Area salary survey submission](3364-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Write the FY27 town budget instructions](3404-everyday/) | everyday | 0 | 0 | 2 | 2 |
| [Prepare June past due notices and collector placements](3426-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Link HR, training and shop systems](3468-everyday/) | everyday | 1 | 1 | 2 | 8 |
| [Link well telemetry and field records to OwnerView](3468-demanding/) | demanding | 0 | 0 | 2 | 4 |
| [Write the frac water biocide selection report](3681-everyday/) | everyday | 2 | 3 | 1 | 2 |
| [Establish the evidence for rebuilding a hotel front](3720-demanding/) | demanding | 2 |  |  | 3 |
| [Write a title opinion on farm parcels](3788-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Review the 'Four Minutes' footage before editing](4060-demanding/) | demanding | 5 |  |  | 5 |
| [Rebuild the soundtrack of a 1956 film](4068-demanding/) | demanding | 0 | 0 | 1 | 2 |
| [Write the high-dose I-131 cat treatment procedure](4163-demanding/) | demanding | 4 |  |  | 4 |
| [Propose new advertiser markets for school sports](4593-demanding/) | demanding | 6 |  |  | 7 |
| [Produce the February industrial buildings for-sale list](4604-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Build the four-day golf tee sheet](5133-demanding/) | demanding | 0 | 0 | 1 | 3 |
| [Write the revised grading policy and procedure](5223-everyday/) | everyday | 5 | 6 | 2 | 4 |
| [Revise the radiologic technology degree curriculum](5244-everyday/) | everyday | 1 | 0 | 0 | 4 |
| [Complete a contractor's business license tax audit](5299-everyday/) | everyday | 0 | 0 | 2 | 4 |
| [Redesign the potato digger head shaft kit](5326-demanding/) | demanding | 3 | 2 | 4 | 3 |
| [Design a replacement spreader head shaft](5326-everyday/) | everyday | 0 | 0 | 1 | 2 |
| [Design an eight-week Learning Lab class](5458-everyday/) | everyday | 8 | 5 | 7 | 3 |
| [Write a trades options packet for Ethan](5616-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write the coho stream research grant proposal](5728-demanding/) | demanding | 5 |  |  | 4 |
| [Order fall biological anthropology lab materials](5955-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Compile the fall health economics reading list](5999-demanding/) | demanding | 1 |  |  | 3 |
| [Close out spring attendance and final grades](6038-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Choose textbook and order spring course books](6041-everyday/) | everyday | 0 | 0 | 1 | 5 |
| [Compile an annotated outside reading bibliography](6048-everyday/) | everyday | 0 | 0 | 2 | 3 |
| [Requisition phlebotomy course supplies and textbook](6116-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Build the heart failure handout and homework packet](6125-everyday/) | everyday | 3 | 2 | 2 | 4 |
| [Write a nursing research grant proposal](6143-everyday/) | everyday | 3 | 3 | 3 | 4 |
| [Write the Simmons tapes grant resubmission](6286-demanding/) | demanding | 6 | 2 | 5 | 3 |
| [Close out two summer sections' attendance and grades](6293-demanding/) | demanding | 1 |  |  | 3 |
| [Build a family net worth homework packet](6403-everyday/) | everyday | 2 | 3 | 4 | 3 |
| [Compile an annotated outside reading list](6418-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Write the Active Aging grant application](6443-everyday/) | everyday | 2 | 1 | 4 | 5 |
| [Write a week of shop lesson plans](6626-everyday/) | everyday | 4 | 2 | 5 | 4 |
| [Report on a career lab's fall semester](6631-demanding/) | demanding | 0 |  |  | 3 |
| [Set the summer class schedule for attendance](6856-everyday/) | everyday | 1 | 1 | 1 | 3 |
| [Write a nursing home's yearly oral health review](6934-everyday/) | everyday | 2 | 2 | 2 | 4 |
| [Prepare the FY2027 aquifer science work plan](7210-everyday/) | everyday | 2 | 2 | 4 | 3 |
| [Assess the DC consumer credit cap bill](7315-demanding/) | demanding | 0 |  |  | 4 |
| [Work out drought deferrals for a farm return](7364-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Prove the index 3 theorem for a paper](7376-everyday/) | everyday | 0 | 0 | 1 | 4 |
| [Define the trade show move-in problem](7379-demanding/) | demanding | 5 | 5 | 5 | 3 |
| [Develop a theory of radio transient J1647−1912](7528-demanding/) | demanding | 1 |  |  | 3 |
| [Write the tool decontamination and release report](7612-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Program an orchestral film cue to picture](7731-demanding/) | demanding | 0 |  |  | 4 |
| [Recommend the 2026 hunting and trapping rules](7923-demanding/) | demanding | 2 |  |  | 2 |
| [Rebuild the cargo stock record after an outage](8201-demanding/) | demanding | 5 |  |  | 4 |
| [Answer a customer's open-order status request](8452-everyday/) | everyday | 1 | 1 | 1 | 3 |
| [Select tooling metals for a copper forging die](8502-demanding/) | demanding | 2 |  |  | 2 |
| [Transcribe a dock permit appeal hearing](8656-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Decide the August loan draw requests](8861-demanding/) | demanding | 1 |  |  | 4 |
| [Write a vocational assessment for an injured technician](9204-everyday/) | everyday | 2 | 2 | 1 | 3 |
| [Draw the working drawings for The Night Clerk](9286-demanding/) | demanding | 8 |  |  | 7 |
| [Plan a touring exhibit inside a working station](9292-demanding/) | demanding | 3 |  |  | 4 |
| [Research a 1924 and 1934 drugstore interior](9297-demanding/) | demanding | 1 | 3 | 6 | 4 |
| [Hire the contractors for a tunnel exhibit](9307-demanding/) | demanding | 6 |  |  | 3 |
| [Write the C-GRVK arrival incident report](9455-demanding/) | demanding | 1 |  |  | 3 |
| [Diagnose four G1000 check flight logs](9937-everyday/) | everyday | 3 | 2 | 1 | 3 |
| [Work out spot weld settings for nine joints](10283-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Design an antireflection coating for an airborne window](10911-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Update the quarterly farm service record](10980-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Compile the weekly fire weather report](11113-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Prepare the August publisher address-change notices](11360-demanding/) | demanding | 1 | 2 | 1 | 3 |
| [Prepare the produce table job packet](11376-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write up the July elevator log book](11573-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Close out a week's maintenance work orders](11822-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Trace recalled flour through the bakeshop](11927-demanding/) | demanding | 3 | 4 | 12 | 4 |
| [Figure cutting data for extruder die plates](11940-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Size replacement pumping unit counterweight patterns](12238-demanding/) | demanding | 0 | 0 | 10 | 3 |
| [Estimate February materials for a grease kettle](12353-demanding/) | demanding | 2 | 1 | 4 | 2 |
| [Estimate two weeks of kettle raw materials](12353-everyday/) | everyday | 0 | 0 | 0 | 9 |
| [Schedule summer worship leaders and reserve rooms](12979-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Set prices for the Fall 2027 line](13026-demanding/) | demanding | 3 |  |  | 4 |
| [Complete the December print center production report](13300-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Select insulation for Adeline House](13544-demanding/) | demanding | 2 | 1 | 2 | 3 |
| [Select boring rigs for six crossings](13672-demanding/) | demanding | 3 | 3 | 6 | 3 |
| [Bill a dairy's August equipment repairs](13759-demanding/) | demanding | 1 |  |  | 4 |
| [Design the computer for a vibration monitor](14633-everyday/) | everyday | 3 | 3 | 5 | 5 |
| [Run the Q4 website restore test](14738-everyday/) | everyday | 0 | 0 | 1 | 4 |
| [Connect three customers’ purchasing systems](14746-demanding/) | demanding | 1 |  |  | 3 |
| [Close the August clock repair register](14985-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Design the PL-08 planter mold and band](15121-everyday/) | everyday | 1 | 1 | 1 | 3 |
| [Design the Tide lamp bodies, molds and band](15121-demanding/) | demanding | 1 | 1 | 1 | 3 |
| [Rebuild the two-week physical therapy schedule](15251-demanding/) | demanding | 2 | 4 | 3 | 4 |
| [Update a boatyard's environmental risk register](15369-everyday/) | everyday | 4 | 4 | 4 | 3 |
| [Revise the sample receipt and custody procedure](15415-everyday/) | everyday | 3 | 3 | 3 | 2 |
| [Prepare the first-half 2026 Title V monitoring report](15437-demanding/) | demanding | 0 |  |  | 3 |
| [Write the August plant operating report](15472-everyday/) | everyday | 0 | 0 | 3 | 3 |
| [Run the June 340B contract pharmacy self-audit](15649-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Turn 48 RV parks' requests into orders and invoices](15710-demanding/) | demanding | 3 |  |  | 5 |
| [Prepare the weekly institutional video delivery run](15715-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Build the October channel profit and loss](15735-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Prepare the FY2027 wind operating budget](15821-everyday/) | everyday | 0 | 0 | 1 | 4 |
| [Write the January market and carrier watch](15882-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Revise the inbound receiving and OS&D SOP](15891-everyday/) | everyday | 0 | 1 | 0 | 3 |
| [Plan the lowest-cost winter delivery week](15892-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Classify 36 new foodservice items for import](15941-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Update quarterly network and application blueprints](15948-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Complete the claims division business impact analysis](15960-everyday/) | everyday | 5 | 3 | 3 | 6 |
| [Review refrigerant systems against federal HFC rules](15969-demanding/) | demanding | 5 |  |  | 3 |
| [Write a construction waste management plan](15975-everyday/) | everyday | 3 | 3 | 3 | 4 |
| [Set up title plant backups and recovery](16100-everyday/) | everyday | 3 | 2 | 5 | 6 |
| [Partition and reindex the shipment event table](16110-everyday/) | everyday | 1 | 1 | 1 | 5 |
| [Build the winter equipment rental search campaigns](16191-everyday/) | everyday | 3 | 1 | 2 | 3 |
| [Build the new project document type list](16232-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Build the Plant 07 document import package](16238-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Program the ferritin assay precision analysis](16249-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write the fare gate qualification test report](16464-demanding/) | demanding | 2 |  |  | 6 |
| [Reissue the tote cell's technical project file](16468-demanding/) | demanding | 4 |  |  | 3 |
| [Interpret the Dry Coulee Siphon crawler data](16517-demanding/) | demanding | 0 |  |  | 4 |
| [Write the ammonia piping thickness survey report](16625-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Write up two algal crosses in the notebook](16832-demanding/) | demanding | 1 |  |  | 4 |
| [Report five-year mine drainage treatment findings](16871-demanding/) | demanding | 5 |  |  | 3 |
| [Write the beach recreation value technical report](16902-everyday/) | everyday | 0 | 0 | 3 | 3 |
| [Write a beach advisory research grant proposal](16904-everyday/) | everyday | 2 | 1 | 5 | 3 |
| [Build a springs visitor measurement system](16906-demanding/) | demanding | 4 |  |  | 4 |
| [Process the 2026 coverage traffic counts](16941-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write the fall bus route performance report](16943-everyday/) | everyday | 0 | 2 | 0 | 3 |
| [Recommend a rapid Salmonella testing platform](16960-demanding/) | demanding | 6 |  |  | 4 |
| [Automate reclamation vegetation cover processing](16984-everyday/) | everyday | 3 | 2 | 1 | 4 |
| [Build a medication math retest booklet](17031-demanding/) | demanding | 1 |  |  | 3 |
| [Write three plan-change letters to PCPs](17108-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Answer eight PSA eConsults and order tests](17293-everyday/) | everyday | 0 | 0 | 2 | 3 |
| [Prepare karyotype charts for three metaphases](17390-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Complete the weekly carrier screening review](17500-everyday/) | everyday | 0 | 1 | 1 | 3 |
| [Bring the cargo register up to date](17690-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Write a four-port guide for a heavy-cargo buyer](17703-demanding/) | demanding | 3 |  |  | 3 |
| [Prepare six outbound recycling bills of lading](17908-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Compare proposed and final blood deviation reporting rule](18030-everyday/) | everyday | 0 | 0 | 2 | 4 |
| [Update the state pesticide registration database](18053-everyday/) | everyday | 1 | 2 | 4 | 6 |
| [Build the nurses' single wound log workbook](18093-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Report November nurse call response performance](18094-everyday/) | everyday | 3 | 2 | 3 | 3 |
| [Integrate roof survey with client and city data](18258-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Write an orthoptic report for rehab therapists](18436-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Model drawdown for an eight-well dewatering system](18617-everyday/) | everyday | 0 | 0 | 0 | 2 |
| [Reserve rooms and gear for deposition week](18651-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Write the Collier Yard crime scene supplement](18708-everyday/) | everyday | 0 | 0 | 2 | 3 |
| [Determine CDL licensing eligibility for November class](18876-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Develop alternatives to union travel-and-parking proposal](18881-everyday/) | everyday | 5 | 3 | 4 | 5 |
| [Set the spring pledge drive goals](18915-everyday/) | everyday | 1 | 1 | 2 | 3 |
| [Write a voucher holder's housing action plan](18950-everyday/) | everyday | 0 | 1 | 2 | 4 |
| [Estimate a freezer building's network installation](18974-demanding/) | demanding | 4 | 3 | 13 | 4 |
| [Plan the Unit 3 scanner disk backup](19220-demanding/) | demanding | 3 |  |  | 4 |
| [Build a screening workbook for green funds](19576-everyday/) | everyday | 2 | 2 | 3 | 6 |
| [Revise the boiler emission monitoring quality plan](20197-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Produce the November quit-smoking bulletin and poster](20236-everyday/) | everyday | 0 | 0 | 2 | 3 |
| [Allocate responsibility for a 120-day construction delay](20240-demanding/) | demanding | 2 |  |  | 3 |
| [Prepare spring carton contract and February orders](20267-everyday/) | everyday | 0 | 1 | 1 | 3 |
| [Price electronics refits for two harbor tugs](20500-everyday/) | everyday | 0 | 1 | 1 | 3 |
| [Set design criteria for amphibious aircraft floats](20726-demanding/) | demanding | 6 |  |  | 5 |
| [Write design criteria for a medical rack](20726-everyday/) | everyday | 2 | 1 | 2 | 2 |
| [Program the Geneva star wheel and driver](20924-demanding/) | demanding | 2 | 4 | 1 | 3 |
| [Preflight football program ads for the printer](20929-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Set the facilities department's 2027 goals and deadlines](21282-demanding/) | demanding | 4 |  |  | 5 |
| [Settle and pay a frozen-pipe property claim](21426-everyday/) | everyday | 0 | 0 | 0 | 5 |
| [Report on 2025 equipment use and recommend changes](21506-everyday/) | everyday | 4 | 3 | 2 | 3 |
| [Build the 2025 annual retirement plan review](21586-everyday/) | everyday | 1 | 1 | 0 | 3 |
| [Build a crude oil position and limits tool](21610-demanding/) | demanding | 4 |  |  | 3 |
| [Estimate a contribution compliance reporting project](21656-everyday/) | everyday | 3 | 2 | 2 | 4 |
| [Transfer historic aerial features onto base map](21738-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Lock down the file transfer servers](21747-demanding/) | demanding | 4 |  |  | 5 |
| [Assess threats to a live payment escrow](21806-demanding/) | demanding | 2 |  |  | 3 |
| [Automate the Waybill network node upgrade](21807-demanding/) | demanding | 6 |  |  | 6 |
| [Draw a stratified sample for a staffing survey](21825-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Render the Lynch Memorial Garden boards](21937-demanding/) | demanding | 2 |  |  | 3 |
| [Draw duct sections for two campus feeders](21945-everyday/) | everyday | 1 | 1 | 1 | 2 |
| [Check the lift station drawings and estimate](21948-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Draw the reefer plug-in row master sketch](21955-everyday/) | everyday | 1 | 1 | 1 | 2 |
| [Recommend a replacement for the main transformer](21994-demanding/) | demanding | 4 |  |  | 3 |
| [Answer a customer's leaking-pouch corrective action request](22041-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Rebuild the watershed development allocation register](22228-demanding/) | demanding | 3 |  |  | 5 |
| [Update a city's annual land use inventory](22228-everyday/) | everyday | 0 | 0 | 0 | 3 |
| [Build a Kessler Run storm flow model](22297-everyday/) | everyday | 1 | 0 | 1 | 3 |
| [Compare sewer repair and treatment costs](22298-everyday/) | everyday | 0 | 0 | 1 | 3 |
| [Plot the music for a new play](22566-everyday/) | everyday | 1 | 1 | 2 | 3 |
| [Cut a radio documentary to the clock](22635-demanding/) | demanding | 2 | 1 | 12 | 3 |
| [Prepare the 2024 mammography outcomes audit](22819-demanding/) | demanding | 2 |  |  | 4 |
| [Reconcile the August refund checking account](23251-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Estimate a whole-house repipe and drain replacement](23477-everyday/) | everyday | 2 | 2 | 1 | 4 |
| [Complete the V-214 vehicle accident report](23736-everyday/) | everyday | 0 | 0 | 0 | 4 |
| [Complete the accident report for cab 1186](23760-demanding/) | demanding | 1 | 1 | 13 | 4 |
