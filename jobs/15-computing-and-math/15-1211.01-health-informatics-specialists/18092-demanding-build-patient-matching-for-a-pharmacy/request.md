**From:** Keisha Martinez, Director, Pharmacy Informatics
**To:** Emma Weaver, Health Informatics Specialist
**Cc:** Oscar Pena
**Date:** Monday, January 12, 2026
**Subject:** Patient matching for the Camas Drug conversion

Emma,

Owyhee Fresh Markets takes over the eleven Camas Drug pharmacies on Sunday, February 8. Their 2,428 patient profiles must move from ScriptLine into RxCentral, where many of the same people already have a profile. I would like you to design and build the matching that decides what happens to each Camas profile.

Northgate, our conversion vendor, has offered its standard rule. I am not prepared to accept or decline it without our own work. Your design will go to the Pharmacy Patient Safety Committee, chaired by Stephen Perry, on Wednesday, January 21. If approved, the load file goes to Northgate on January 23.

Please prepare the following:

1. **camas_patient_load.csv**: the complete load file in Northgate's layout, one row for every Camas profile, ready to run.
2. **review_worklist.xlsx**: the held profiles for Danielle Wells and Thuy Green, in the order they should be worked. Please include a second sheet listing any possible duplicates you have chosen to load without review, so that we can follow them up after opening.
3. **The matching program** (Python or SQL), with brief instructions. Oscar will run it again on the final extracts of February 5, when there will be new and changed profiles.
4. **A memorandum to the Committee** (Word, no more than three pages). It should explain the design in terms the members can follow, compare its results with the Northgate rule on our own data, state what accuracy the Committee may rely on, and set out anything the members must decide or arrange before opening day. Dr. Perry and most of the members are pharmacists or operations leaders, not informatics staff.

The extracts from both systems are attached, along with Northgate's load specification, our patient identity policy, and the recent messages from Carlos Estrada and Danielle. Please work from these. The stores cannot look up individual patients for you this week.

Thank you for your care with this. Once the load has run, it will be very hard to undo.

Keisha Martinez
Director, Pharmacy Informatics
Owyhee Fresh Markets, Pharmacy & Health Services, Boise
