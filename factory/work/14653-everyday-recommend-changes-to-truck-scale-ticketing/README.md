# Recommend changes to truck-scale ticketing software: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1253.00-software-quality-assurance-analysts-and/14653-everyday-recommend-changes-to-truck-scale-ticketing/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1253.00-software-quality-assurance-analysts-and/14653-everyday-recommend-changes-to-truck-scale-ticketing/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [YardTicket\_4.0\_Beta2\_Ticket\_Screen\_Recommendations.docx](output/YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx) · Word document, 586 KB

## The covering note the AI wrote with it

Mr. Ross,

The document for Mr. Mitchell is ready: ten pages, dated March 20. It lists nine changes for beta 3, in order of importance, using all 30 of his hours. Five more should wait for 4.1. Four operator requests are declined or changed, with reasons: typed weights, automatic fill-in of a truck's last customer, a dark screen and a touch screen. The picture of the proposed ticket screen is on page 2.

**For Ms. Hollis (Section 6)**

1. **Will practice solve it? No, the program needs to change.** The operators did get faster, from a median of 52 seconds a ticket in the first week to 45 in the second. Our requirement is 40, and the old version took 34. The mistakes that make them redo tickets barely changed.
2. **Are there tickets that should have been voided? Yes, five:** 52073, 52142, 52266, 52333 and 52444, about 111 tons in all. Four are duplicates. The fifth is an overweight load that was sent back and ticketed again.

**Before you write to her**

- **She should not wait for beta 3 to void the five tickets.** It arrives the same day her invoices go out. The demonstration shows only the current day's tickets, so Mr. Mitchell needs to tell you how to void older ones. If that cannot be done by April 1, she should leave the five off the invoices and void them later.
- **The list covers March 2 through 13 only.** Her operators will use beta 2 until April 1, so there may be more. The document asks Mr. Mitchell for the log through March 27 that day, and the rest at close on March 31. Until beta 3 arrives, her operators should check Tickets Today for doubles at the close of each day.
- **The log cannot show a wrong customer that nobody noticed.** Her staff should check the customer names on the March tickets.
- **Please ask her to confirm the weight limit on file for each truck.** The new overweight warning depends on those limits.

**Two points on Mr. Mitchell's work**

- **The hours leave nothing to spare.** One of the 30 is my own estimate, because his list has no size for that item. I also counted his four hours for adding or changing a check as including its message box. If the boxes are extra, the total is 32 hours and the ninth change moves to 4.1.
- **Testing the demonstration turned up faults not in his notes.** Pressing Enter while the overweight message is open saves the ticket again each time. Clearing the ticket of a truck taken from the In Yard list loses its empty weight. The document tells him how to correct both. A third, a ticket saved for 0 lb, did not occur in the trial; new messages in beta 3 steer operators away from it, and the check that blocks it waits for 4.1.

The document is in output/:
- YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx
