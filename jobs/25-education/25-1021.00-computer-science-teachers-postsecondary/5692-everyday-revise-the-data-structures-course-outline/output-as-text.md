# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CSC2313\_Master\_Course\_Outline\_2027\_Proposed.docx

[Open the file](output/CSC2313_Master_Course_Outline_2027_Proposed.docx) · Word document, 47 KB

#### 1. Course identification

| **Course**              | CSC 2313 Data Structures                                                |
|-------------------------|-------------------------------------------------------------------------|
| **Credit hours**        | 3 (2 lecture, 1 laboratory)                                             |
| **Weekly contact**      | 2 lecture hours and one 2-hour lab, for 15 weeks; final exam in week 16 |
| **Total contact hours** | 60 (30 lecture, 30 lab)                                                 |
| **Offered at**          | Enid (day, evening), Woodward Center, online                            |
| **Course lead**         | Jordan Jimenez                                                          |
| **Required by**         | A.S. and B.S. in Computer Science; B.S. in Information Systems          |
| **Prerequisite to**     | CSC 3313 Design and Analysis of Algorithms; CSC 3423 Database Systems   |
| **Effective**           | Spring 2027 (proposed)                                                  |

#### 2. Catalog description

The design, implementation, and use of data structures in Java. Topics include generic abstract data types, algorithm analysis, linked lists, stacks, queues, recursion, sorting, binary search trees, heaps, hash tables, graph traversal, and choosing a data structure for a given problem. Two hours of lecture and two hours of laboratory per week.

#### 3. Prerequisites

CSC 1313 Programming I with a grade of C or better.

#### 4. Course learning outcomes

On completing the course the student will:

| **No.** | **Outcome**                                                                                                                        |
|---------|------------------------------------------------------------------------------------------------------------------------------------|
| CLO 1   | Implement classes, interfaces, and generic abstract data types in Java.                                                            |
| CLO 2   | Determine the Big-O time and space cost of code that uses loops, nested loops, or simple recursion.                                |
| CLO 3   | Implement and apply lists, stacks, and queues using arrays and linked nodes.                                                       |
| CLO 4   | Write and trace recursive methods.                                                                                                 |
| CLO 5   | Implement binary search trees and heaps and carry out their standard operations.                                                   |
| CLO 6   | Implement a hash table with chaining and explain how collisions and load factor affect its cost.                                   |
| CLO 7   | Represent a graph as an adjacency list and as an adjacency matrix, and implement breadth-first and depth-first search.             |
| CLO 9   | Select a data structure for a stated problem and justify the choice by comparing its costs with those of at least one alternative. |

CLO 8 (Swing) is retired and its number is not reused. CLO 9 is new.

#### 5. Unit plan

Topics are listed by lecture hour. Each lab is one 2-hour session. The outcome in bold is the unit's main one. \*Chapter 12: overview only.

[TABLE]

##### Week-by-week schedule

“U3-2” means Unit 3, lecture hour 2. All four sections, on campus and online, keep this schedule.

| **Week** | **Lecture hour 1**                    | **Lecture hour 2**                    | **Lab (2 hours)**              | **Due or given this week**                                  |
|----------|---------------------------------------|---------------------------------------|--------------------------------|-------------------------------------------------------------|
| 1        | U1-1 Java review                      | U1-2 Java review                      | Lab 1 Contact array            |                                                             |
| 2        | U2-1 Abstract data types and generics | U2-2 Abstract data types and generics | Lab 2 Generic bag              |                                                             |
| 3        | U3-1 Algorithm analysis               | U3-2 Algorithm analysis               | Lab 3 Timing                   |                                                             |
| 4        | U3-3 Algorithm analysis               | U4-1 Linked lists                     | Lab 4 Singly linked list       | Homework 1 due (Units 2–3)                                  |
| 5        | U4-2 Linked lists                     | U4-3 Linked lists                     | Lab 5 Doubly linked list       |                                                             |
| 6        | U5-1 Stacks and queues                | U5-2 Stacks and queues                | Lab 6 Print queue              | Project 1 assigned                                          |
| 7        | U6-1 Recursion                        | U6-2 Recursion                        | Lab 7 Recursive methods        | Homework 2 due (Units 4–5)                                  |
| 8        | U6-3 Recursion                        | U7-1 Sorting                          | Lab 8 Insertion and merge sort | Midterm (Units 1–5)                                         |
| 9        | U7-2 Sorting                          | U7-3 Sorting                          | Lab 9 Quick sort               | Project 1 due                                               |
| 10       | U8-1 Binary trees                     | U8-2 Binary trees                     | Lab 10 BST 1                   | Homework 3 due (Units 6–7)                                  |
| 11       | U8-3 Binary trees                     | U9-1 Heaps and priority queues        | Lab 11 BST 2                   | Project 2 assigned                                          |
| 12       | U9-2 Heaps and priority queues        | U10-1 Hashing                         | Lab 12 Array heap              |                                                             |
| 13       | U10-2 Hashing                         | U10-3 Hashing                         | Lab 13 Word count              | Homework 4 due (Units 8–9); Project 2 choice memo draft due |
| 14       | U11-1 Graphs                          | U11-2 Graphs                          | Lab 14 Campus map 1            | Project 2 code and final memo due                           |
| 15       | U11-3 Graphs                          | U12-1 Choosing a data structure       | Lab 15 Campus map 2            | Homework 5 due (Units 10–11); Project 2 defense in U12-1    |
| 16       | None                                  | None                                  | None                           | Common final exam                                           |

##### Rules for every section

- **Online equivalence.** Online sections carry the same hours, labs, and due dates. One online lecture hour is about 30 minutes of recorded segments with stop-point questions, plus about 30 minutes of paired posts. Every paired post gets a reply from a partner in the same week. Online students do the same labs from the same starter code and handouts and turn in the same work.

- **Big-O in every unit.** Every unit from Unit 4 on asks “What does it cost?” for each operation it teaches.

- **Choice memos.** Labs 5, 6, 12, and 13 each end with 30 minutes for a half-page choice memo: name the structure, name one alternative, compare their costs, and decide.

- **Review limit.** Unit 1 is one week and does not reteach CSC 1313: variables, loops, methods, class syntax, inheritance, exceptions, text files, or how to write a JUnit test. Students who lack these, such as some transfers, are assigned text Chapters 1–2 and office hours, outside contact hours.

- **Pacing.** No unit runs past its hours. A section that falls behind shortens topics inside the current unit; it does not take time from Units 9–12. If a meeting is lost, post the online section's recordings and paired work for it, and have students complete the lab that week.

- **Left to CSC 3313.** Weighted graphs, Dijkstra's algorithm, minimum spanning trees, topological sort, AVL and red-black rotations, the master theorem, dynamic programming, and proofs. Students hear only that balanced trees exist and that TreeMap is one.

- **No longer taught.** Swing, Shell sort, bubble sort, selection sort.

- **Exams.** The midterm (week 8) and the final (week 16) are taken in the campus testing center or by online proctoring and do not use contact hours.

#### 6. Outcome alignment

| **Outcome** | **U1** | **U2** | **U3** | **U4** | **U5** | **U6** | **U7** | **U8** | **U9** | **U10** | **U11** | **U12** | **Labs** | **HW** | **Proj 1** | **Mid** | **Proj 2** | **Final** |
|-------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|---------|---------|----------|--------|------------|---------|------------|-----------|
| CLO 1       | I/P    | P      |        | P      | P      |        | P      | P      | P      | P       |         |         | A        | A      | A          | A       |            | A         |
| CLO 2       |        |        | I/P    | P      | P      | P      | P      | P      | P      | P       | P       | P       | A        | A      | A          | A       | A          | A         |
| CLO 3       |        |        |        | I/P    | P      | P      |        |        |        | P       | P       | P       | A        | A      | A          | A       |            | A         |
| CLO 4       |        |        |        |        |        | I/P    | P      | P      |        |         | P       |         | A        | A      |            |         |            | A         |
| CLO 5       |        |        |        |        |        |        |        | I/P    | P      |         |         | P       | A        | A      |            |         | A          | A         |
| CLO 6       |        |        |        |        |        |        |        |        |        | I/P     | P       | P       | A        | A      |            |         | A          | A         |
| CLO 7       |        |        |        |        |        |        |        |        |        |         | I/P     |         | A        | A      |            |         |            | A         |
| CLO 9       |        |        |        | I/P    | P      |        |        |        | P      | P       |         | P       | A        |        |            |         | A          | A         |

I introduced, P practiced, I/P introduced and practiced in the same unit, A assessed. HW homework, Proj project, Mid midterm. Labs assess every outcome practiced in the unit; Unit 12 has no lab and is assessed by Project 2.

#### 7. Assessment and grading

[TABLE]

#### 8. Common final exam blueprint

| **Outcome** | **Contact hours** | **Items** | **Items needed to meet (70%)** | **What the items cover**                                                        |
|-------------|-------------------|-----------|--------------------------------|---------------------------------------------------------------------------------|
| CLO 1       | 8.0               | 4         | 3                              | Interfaces and generic classes; using an iterator                               |
| CLO 2       | 8.5               | 5         | 4                              | Ordering growth rates; single, nested, and halving loops; a recursive method    |
| CLO 3       | 10.0              | 6         | 5                              | Three on linked lists; three on stacks and queues, including the circular array |
| CLO 4       | 8.5               | 5         | 4                              | Base case; tracing; number of calls                                             |
| CLO 5       | 10.5              | 7         | 5                              | Four on binary search trees; three on heaps (insert, remove, cost)              |
| CLO 6       | 4.5               | 4         | 3                              | Bucket index; chaining; linear probing; load factor and cost                    |
| CLO 7       | 7.0               | 5         | 4                              | Adjacency list; adjacency matrix; BFS order; DFS order; queue or stack          |
| CLO 9       | 3.0               | 4         | 3                              | Best structure, and best reason for it, for a stated problem                    |
| **Total**   | **60.0**          | **40**    |                                |                                                                                 |

Contact hours are the hours of the unit that leads on each outcome. Unit 7 is split evenly between CLO 2 and CLO 4, and the four half-hour choice memos count toward CLO 9. Items follow the hours, with two adjustments: CLO 6 and CLO 9 are raised to the four-item minimum, and CLO 1, which builds on CSC 1313, is held to four.

#### 9. Text and software

Data Structures with Java, 4th ed., Prairie Academic Press (adopted through Spring 2028). Chapters: 1 Java Essentials; 2 Objects and Interfaces; 3 Generics and Collections; 4 Analyzing Algorithms; 5 Arrays and Linked Lists; 6 Stacks, Queues, and Deques; 7 Recursion; 8 Sorting and Searching; 9 Binary Trees; 10 Heaps and Priority Queues; 11 Hash Tables and Maps; 12 Sets and Balanced Trees (overview only); 13 Graphs: Representation and Traversal. Chapter 14 Weighted Graphs and Appendix C Swing are not assigned.

JDK 21; IntelliJ IDEA Community (no cost). Use ArrayList, ArrayDeque, and HashMap. Do not teach the older Vector, java.util.Stack, and Hashtable classes.

#### 10. Revision history

| **Date**               | **Change**                                                                                                                                                                                                                                                                                                                                 |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| March 2014             | New course outline (language changed from C++ to Java)                                                                                                                                                                                                                                                                                     |
| April 2017             | Swing unit added at request of Information Systems                                                                                                                                                                                                                                                                                         |
| April 9, 2021          | Common final adopted for all sites; unit hours set                                                                                                                                                                                                                                                                                         |
| August 2026 (proposed) | Swing unit and CLO 8 retired; CLO 2, 6, and 7 reworded; CLO 9 added. Java review cut to one week; algorithm analysis moved ahead of linked lists; more hours for analysis, heaps, hashing, and graphs. Homework 10%, two projects 20%. Final exam rebalanced. JDK 21. Outline moved to the 2024 format. Effective Spring 2027 if approved. |

## CSC2313\_UCC\_Form2\_Course\_Change\_Request.docx

[Open the file](output/CSC2313_UCC_Form2_Course_Change_Request.docx) · Word document, 43 KB

Attach the proposed Master Course Outline. See the Master Course Outline Standards for the rules behind each section. Add or delete table rows as needed.

#### A. Course and request

| **Course number and title**  | CSC 2313 Data Structures                                          |
|------------------------------|-------------------------------------------------------------------|
| **Department and campus**    | Computer Science, Enid Campus                                     |
| **Submitted by**             | Jordan Jimenez, course lead                                       |
| **Date submitted**           | August 19, 2026                                                   |
| **Category of change**       | ☐ A Editorial ☒ B Revision ☐ C Structural                         |
| **Requested effective term** | Spring 2027                                                       |
| **Sites and modes affected** | All sections: Enid day, Enid evening, Woodward Center, and online |

#### B. Catalog description

| **Current**                                                                                                                                                                                                                                                                                     | **Proposed (60 words or fewer)**                                                                                                                                                                                                                                                                                                                          |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A second course in programming. Topics include Java review, abstract data types, linked lists, stacks, queues, recursion, sorting and searching, binary trees, hashing, and an introduction to graphical user interfaces with Swing. Two hours of lecture and two hours of laboratory per week. | The design, implementation, and use of data structures in Java. Topics include generic abstract data types, algorithm analysis, linked lists, stacks, queues, recursion, sorting, binary search trees, heaps, hash tables, graph traversal, and choosing a data structure for a given problem. Two hours of lecture and two hours of laboratory per week. |

#### C. Learning outcomes

| **No.** | **Current wording**                                                              | **Proposed wording**                                                                                                               | **Change and reason**                                                                                              |
|---------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| CLO 1   | Implement classes, interfaces, and generic abstract data types in Java.          | Implement classes, interfaces, and generic abstract data types in Java.                                                            | No change.                                                                                                         |
| CLO 2   | Understand Big-O notation.                                                       | Determine the Big-O time and space cost of code that uses loops, nested loops, or simple recursion.                                | Reworded. “Understand” cannot be scored. The new wording matches what CSC 3313 expects on entry.                   |
| CLO 3   | Implement and apply lists, stacks, and queues using arrays and linked nodes.     | Implement and apply lists, stacks, and queues using arrays and linked nodes.                                                       | No change.                                                                                                         |
| CLO 4   | Write and trace recursive methods.                                               | Write and trace recursive methods.                                                                                                 | No change.                                                                                                         |
| CLO 5   | Implement binary search trees and heaps and carry out their standard operations. | Implement binary search trees and heaps and carry out their standard operations.                                                   | No change.                                                                                                         |
| CLO 6   | Know how hash tables work.                                                       | Implement a hash table with chaining and explain how collisions and load factor affect its cost.                                   | Reworded. “Know” cannot be scored. Students now build a table and explain its cost.                                |
| CLO 7   | Be familiar with graphs and their uses.                                          | Represent a graph as an adjacency list and as an adjacency matrix, and implement breadth-first and depth-first search.             | Reworded. “Be familiar with” cannot be scored. Students now code both searches.                                    |
| CLO 8   | Build a simple graphical user interface with Swing.                              | Retired                                                                                                                            | Retired; the number is not reused. CSC 2533 Event-Driven Programming covers this content.                          |
| CLO 9   | None (new outcome)                                                               | Select a data structure for a stated problem and justify the choice by comparing its costs with those of at least one alternative. | New. The March 2026 advisory board asked for it: new hires can code a structure but cannot say why they picked it. |

#### D. Outcome results

Most recent term. Term: Spring 2026 Instrument: CSC 2313 common final exam, Form A, May 4–8, 2026

D1. All sections combined

| **Outcome** | **Items scored** | **Students tested** | **Students meeting** | **Percent meeting** | **Target met?** | **What this request does about it**                                                                                                      |
|-------------|------------------|---------------------|----------------------|---------------------|-----------------|------------------------------------------------------------------------------------------------------------------------------------------|
| CLO 1       | 8                | 85                  | 71                   | 83.5%               | Yes             | Cuts the Java review to one week. Keeps the generics unit at 4 hours.                                                                    |
| CLO 2       | 5                | 85                  | 42                   | 49.4%               | No              | Moves analysis from week 9 to weeks 3–4, with 3 lecture hours and its own timing lab. Later units keep asking what each operation costs. |
| CLO 3       | 8                | 85                  | 68                   | 80.0%               | Yes             | Cuts linked lists and stacks and queues from 15 hours to 11.                                                                             |
| CLO 4       | 5                | 85                  | 63                   | 74.1%               | Yes             | Keeps 5 hours. Adds the cost of recursive methods. Students use recursion again in sorting, trees, and graph search.                     |
| CLO 5       | 5                | 85                  | 41                   | 48.2%               | No              | Students averaged 86% on the three tree items and 40% on the two heap items. Heaps go from 1 hour to 4, with a lab. Tree hours stay.     |
| CLO 6       | 3                | 85                  | 27                   | 31.8%               | No              | Lecture goes from 1 hour to 3, adding load factor and open addressing. Students write the table in lab.                                  |
| CLO 7       | 2                | 85                  | 18                   | 21.2%               | No              | Goes from 1 hour with no lab to 3 lecture hours and two labs. Students code BFS in one and DFS in the other.                             |
| CLO 8       | 3                | 85                  | 72                   | 84.7%               | Yes             | Retires the outcome and drops the Swing unit.                                                                                            |

A student meets an outcome with at least 70% of the points on its items; the target is 70% of students tested. Five of the 90 students listed did not sit the exam and are left out. Item Q17 (CLO 3) was voided and is left out. With so few items, meeting CLO 6 took 3 of 3 correct and meeting CLO 7 took 2 of 2. The new blueprint has at least 4 items for every outcome.

D2. Percent of students meeting, by section

| **Outcome** | **Section: 01 Enid day (25 tested)** | **Section: 02 Enid evening (17 tested)** | **Section: 41 Woodward (14 tested)** | **Section: 80 online (29 tested)** |
|-------------|--------------------------------------|------------------------------------------|--------------------------------------|------------------------------------|
| CLO 1       | 88.0%                                | 94.1%                                    | 64.3%                                | 82.8%                              |
| CLO 2       | 32.0%                                | 29.4%                                    | 21.4%                                | 89.7%                              |
| CLO 3       | 84.0%                                | 82.4%                                    | 71.4%                                | 79.3%                              |
| CLO 4       | 80.0%                                | 64.7%                                    | 50.0%                                | 86.2%                              |
| CLO 5       | 52.0%                                | 47.1%                                    | 14.3%                                | 62.1%                              |
| CLO 6       | 20.0%                                | 17.6%                                    | 14.3%                                | 58.6%                              |
| CLO 7       | 12.0%                                | 11.8%                                    | 0.0%                                 | 44.8%                              |
| CLO 8       | 88.0%                                | 88.2%                                    | 57.1%                                | 93.1%                              |

All four sections tested at least 10 students. CLO 4 met the target overall, but the Enid evening and Woodward sections were below 70%. Woodward was also below 70% on CLO 1.

#### E. Contact hours by unit

Match each proposed unit to the current unit it comes from. Show new and dropped units on their own rows.

| **Unit (proposed title)**                             | **Current lec** | **Current lab** | **Proposed lec** | **Proposed lab** | **Change (total)** |
|-------------------------------------------------------|-----------------|-----------------|------------------|------------------|--------------------|
| 1\. Java review (current Unit 1)                      | 4               | 4               | 2                | 2                | −4                 |
| 2\. Abstract data types and generics (current Unit 2) | 2               | 2               | 2                | 2                | 0                  |
| 3\. Algorithm analysis (current Unit 6)               | 2               | 0               | 3                | 2                | +3                 |
| 4\. Linked lists (current Unit 3)                     | 4               | 4               | 3                | 4                | −1                 |
| 5\. Stacks and queues (current Unit 4)                | 3               | 4               | 2                | 2                | −3                 |
| 6\. Recursion (current Unit 5)                        | 3               | 2               | 3                | 2                | 0                  |
| 7\. Sorting (current Unit 7)                          | 4               | 6               | 3                | 4                | −3                 |
| 8\. Binary trees (current Unit 8)                     | 3               | 4               | 3                | 4                | 0                  |
| 9\. Heaps and priority queues (current Unit 10)       | 1               | 0               | 2                | 2                | +3                 |
| 10\. Hashing (current Unit 11)                        | 1               | 2               | 3                | 2                | +2                 |
| 11\. Graphs (current Unit 12)                         | 1               | 0               | 3                | 4                | +6                 |
| 12\. Choosing a data structure (new)                  | 0               | 0               | 1                | 0                | +1                 |
| Dropped: Graphical user interfaces (current Unit 9)   | 2               | 2               | 0                | 0                | −4                 |
| **Total**                                             | **30**          | **30**          | **30**           | **30**           | **0**              |

#### F. Grading

| **Component**                                    | **Current weight** | **Proposed weight** |
|--------------------------------------------------|--------------------|---------------------|
| Labs                                             | 25%                | 25%                 |
| Homework                                         | 20%                | 10%                 |
| Projects (current: one; proposed: two, 10% each) | 10%                | 20%                 |
| Midterm exam                                     | 20%                | 20%                 |
| Common final exam                                | 25%                | 25%                 |
| **Total**                                        | **100%**           | **100%**            |

#### G. Effect on other courses and on resources

[TABLE]

#### H. Justification (250 words or fewer)

[TABLE]

#### I. Approvals

| **Role**         | **Name**       | **Signature** | **Date** |
|------------------|----------------|---------------|----------|
| Course lead      | Jordan Jimenez |               |          |
| Department chair | Linda Powell   |               |          |
| UCC chair        | Robert Moore   |               |          |
