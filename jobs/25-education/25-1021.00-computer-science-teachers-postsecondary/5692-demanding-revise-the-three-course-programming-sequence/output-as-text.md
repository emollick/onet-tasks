# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Committee\_Packet\_CSC\_111\_112\_211.docx

[Open the file](output/Committee_Packet_CSC_111_112_211.docx) · Word document, 91 KB

Proposal from the Computing Department to the Curriculum Committee, meeting of September 24, 2026

[TABLE]

#### 1. The problem

Computer science students take three programming courses in order. CSC 111 teaches the basics. CSC 112 teaches students to build larger programs. CSC 211, Data Structures, teaches the standard ways to organize information so that a program can find it quickly, and it is the course their transfer colleges look at hardest. Network Technology and Mechatronics students take CSC 111 only.

Too many students do not get through CSC 211. We count D and F grades and withdrawals together as the DFW rate. Before Fall 2024 it was 27 percent (64 of 241 attempts). Since then it has been 42 percent (81 of 195), and in the last two terms close to half.

Fall 2024 was also when the first students who had learned Python, not Java, in CSC 111 arrived in CSC 211. The natural conclusion is that CSC 111 should go back to Java. We tested that, and the records do not support it.

#### 2. The evidence

##### The first language is not the cause

A second thing changed at the same time. CSC 112, the middle course, gained an online section in Spring 2024, and its students also first reached CSC 211 in Fall 2024. They are now more than half of the class. If we sort students by both facts, the language makes no difference and the way they took CSC 112 makes a very large one.

Figure 1. CSC 211 DFW rate since Fall 2024, by CSC 112 format and first language (11 attempts with no CSC 111 record left out)

(picture: Bar chart. In person: Java first 20 percent, Python first 19 percent. Online: Java first 65 percent, Python first 66 percent.)

Students from in-person CSC 112 now do better in CSC 211 than students did before Fall 2024 (19 percent DFW against 27). The online students were not weaker to begin with: their average on the CSC 111 final was 76, against 77 for the in-person group.

##### The middle course is not the same course in every section

The topic that matters most is **recursion**. It means solving a problem by applying the same procedure to a smaller piece of it, the way you would search a building by searching each floor, and each floor by searching each room. Much of Data Structures is built on it. The outline gives it six hours, in the last two weeks of term, where it is the first thing to go when time runs short. Every section takes the same supervised final, so we can compare.

Table 1. Three versions of CSC 112, Fall 2024 to Spring 2026

|                                                            | **In person, full recursion unit**     | **In person, little or no recursion** | **Online** |
|------------------------------------------------------------|----------------------------------------|---------------------------------------|------------|
| Hours of recursion taught (outline: 6)                     | 9                                      | 0 to 2                                | 0 to 1     |
| Recursion questions correct on the common final            | 71%                                    | 46%                                   | 35%        |
| All other questions correct on the common final            | 78%                                    | 81%                                   | 62%        |
| Share of the grade earned under supervision (outline: 60%) | 60%                                    | 60%                                   | 15%        |
| DFW rate later in CSC 211                                  | 19% for both in-person groups together |                                       | 66%        |

The online students are behind on every topic, not only recursion, yet they earn the best course grades in the department. Most of that grade comes from work done at home, where nobody can see who, or what, did it. A grade of B in CSC 112 has not meant that a student is ready for CSC 211.

##### CSC 211 then pays for it

CSC 211 plans eight hours of review. Instructors have needed 14 to 20 to re-teach Java and recursion. The time comes out of the end of the course. Graphs, the model behind maps and networks, are planned at six hours and have had two at most, and none in five of the last eight sections. Balanced trees, planned at four hours, have had two at most.

##### What we are less sure of

Students choose their section, so this is not an experiment. The section with the full recursion unit also did well before 2024, so some of its success is the teaching and not only the hours. And the Java proposal is right on one point: students who start in Python find the first weeks of CSC 112 harder. At the midterm they score 72 percent on basic Java against 80 for students who started in Java. By the final they are level, 85 against 84. We have planned the time for that change of language honestly, at ten hours and not eight.

#### 3. What we propose

Teach each topic once, in the right course, for long enough. Then check in person that the student can do it before the next course begins.

##### What is taught where

| **Course**           | **Gains**                                                                                                                                                                                             | **Gives up**                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **CSC 111** (Python) | Functions 9 to 12 hours, strings and lists 8 to 10, loops and dictionaries one hour each. New: testing (2), checking code from an AI assistant (3).                                                   | History of computing and office applications (4), turtle graphics (3), first look at classes (4), number formats that CSC 205 also teaches (1).   |
| **CSC 112** (Java)   | Recursion 6 to 9 hours, and moved from weeks 13 and 14 to weeks 7 to 9. Moving from Python to Java 8 to 10. New: testing (2), checking AI code (2).                                                   | Simple sorting, which CSC 211 also teaches (5 hours with searching). Two hours of inheritance, one of file handling, one of graphical interfaces. |
| **CSC 211** (Java)   | Graphs 6 to 7 and hash tables 5 to 6. Trees, graphs and hashing all taught by week 12. New: Git, the standard tool for tracking and reviewing changes to code (2), testing (1), checking AI code (1). | Review of earlier courses (3). One hour each from linked lists, stacks and queues, and sorting.                                                   |

Each course stays at 70 contact hours. The week-by-week plans are complete and were used to set these hours.

##### How it is taught

- **Read and trace before writing.** Every class opens with a short program worked through by hand on paper, the skill students most lack when they reach CSC 211.

- **Recursion the way our best results were got.** Students draw each step of the procedure by hand, then act it out in pairs with trace cards, and only then write code.

- **From what they know.** In the first two weeks of CSC 112, pairs translate their own Python programs into Java.

- **The topics that slipped no longer come last.** Where an hour can be lost at the end of term, it is in a topic with time to spare. A cancelled class is made up on a date named in the syllabus.

##### How it is graded

Each course gains three **skill checks**. They work like a check-off in a nursing skills lab or a weld test: the student performs in front of someone. In about 50 minutes, without notes or outside help, the student traces a short program, changes a line in one like their own homework, writes a few lines, and explains them. A shared bank of checks is used in every section. In-person students take them in their own lab, online students in the Testing Center.

|                      | **CSC 111 old** | **CSC 111 new** | **CSC 112 old** | **CSC 112 new** | **CSC 211 old** | **CSC 211 new** |
|----------------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| Homework             | 30%             | 15%             | 15%             | 15%             | 20%             | 15%             |
| Labs                 | 20%             | 20%             | 25%             | 20%             | 15%             | 15%             |
| Skill checks (3)     | 0%              | 15%             | 0%              | 15%             | 0%              | 15%             |
| Midterm              | 20%             | 20%             | 25%             | 20%             | 25%             | 20%             |
| Final                | 30%             | 30%             | 35%             | 30%             | 40%             | 35%             |
| **Supervised share** | **50%**         | **65%**         | **60%**         | **65%**         | **65%**         | **70%**         |

These weights, and the topic hours, apply in every section, in person or online. The online section stays. It fills in two days and working students need it.

#### 4. Alternatives set aside

| **Alternative**                                                      | **Why not**                                                                                                                                                                                                                                                                                                                        |
|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Return CSC 111 to Java                                               | Figure 1 shows no benefit. It would take Python away from Network Technology and Mechatronics, whose later courses depend on it (section 5). It also could not start in Spring 2027: the state university needs 120 days' notice of an approved change, which falls on September 21, three days before this committee first meets. |
| Offer both a Python and a Java CSC 111                               | Every section must follow one outline, and there is no budget for more sections. Students would have to choose a program before they have tried one.                                                                                                                                                                               |
| Make MAT 140 a prerequisite for CSC 211 again                        | Students taking it alongside do have a higher DFW rate, 49 percent against 38. About half of that gap is because more of them came from online CSC 112. What is left, about 5 points, is too small to tell from chance. The change would hold back nearly a third of CSC 211 students by a term, most of them part-time.           |
| Use the online CSC 112 as the model for all sections                 | Its grades are the highest, but its students average 58 on the common final, against 77 in person.                                                                                                                                                                                                                                 |
| Expand graphical interfaces (JavaFX) to 14 hours                     | Students enjoy it, and it keeps its project. Six more hours could only come from topics CSC 211 needs. The online section already spends 12 or 13 hours on it, and its students do no better on those exam questions.                                                                                                              |
| Add dynamic programming, an advanced technique, to CSC 211 (6 hours) | Neither transfer agreement asks for it, and CSC 211 has not been reaching topics that the state university does ask for.                                                                                                                                                                                                           |
| Add a course or a credit                                             | The AS is already at the 60-credit limit, and there are no new faculty lines.                                                                                                                                                                                                                                                      |

#### 5. Other programs and partner colleges

| **Course**                     | **What it needs from CSC 111 or 112**                             | **What we have done**                                                                                    |
|--------------------------------|-------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| NET 120 Networking             | Converting between binary, decimal and hexadecimal without help   | Kept, and all four hours go to these conversions. The harder number formats it does not use are removed. |
| NET 250 Network Automation     | Reading and editing Python with functions, dictionaries and files | Python kept. Functions up three hours, dictionaries and files up one.                                    |
| MEC 215 Robot Cell Programming | Writing and debugging Python with loops and functions             | Python kept. Both topics gain hours, and debugging is now taught.                                        |
| CSC 205 Computer Organization  | A short program with loops and functions                          | No effect. It already teaches all the number formats removed from CSC 111.                               |
| CSC 230 Database Systems       | A program that reads a file and uses functions                    | Both strengthened.                                                                                       |
| CSC 240, 250, 260 (electives)  | CSC 112                                                           | Prerequisite unchanged. The only topic removed is simple sorting, which moves to CSC 211.                |
| MAT 140 Discrete Mathematics   | Nothing. Taken before or with CSC 211                             | No change.                                                                                               |

No Network Technology or Mechatronics student in five years of records has gone on to CSC 112 after passing CSC 111 (none of 234). For them CSC 111 is the whole of their programming, and it should be in the language their later courses use. The consultation forms for both programs go with this packet (Appendix E).

**Wingohocking State University** takes most of our transfer students. Its agreement sets minimum hours for each topic, as taught, and requires at least half the grade in every section to come from supervised work. The new outlines meet every one of its minimums with at least an hour to spare, and put 65 to 70 percent of the grade under supervision.

**Ashbourne University** requires eight hours of graphical interface work with a project in CSC 112. We have kept exactly that.

Sections have not all kept to the current outline. Putting that right needs no vote, and every section returns to the current outline this fall. The chair is taking up any past shortfall with the partner colleges separately.

##### What the Advisory Board asked for

| **Request**              | **Asked** | **Given** | **Answer**                                                               |
|--------------------------|-----------|-----------|--------------------------------------------------------------------------|
| Unit testing             | 5 h       | 5 h       | Yes. Across all three courses.                                           |
| Using AI assistants well | 6 h       | 6 h       | Yes. Across all three courses: read it, test it, correct it, explain it. |
| Git and code review      | 4 h       | 2 h       | In part. Taught in CSC 211, then used for every program in that course.  |
| SQL                      | 8 h       | 0 h       | Already covered. CSC 230 is required and has 24 hours of SQL.            |
| Cloud deployment         | 6 h       | 0 h       | No. It would displace something the transfer agreements require.         |

The Board said it would take testing and AI first if time was short, then Git. That is the order we followed.

#### 6. Putting it in place

| **When**               | **What happens**                                                                                                                                                                                  |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| August 31, 2026        | Every section teaches and grades to the current outline. Lab assistants begin recursion help for CSC 211.                                                                                         |
| September 24, 2026     | Committee votes. The Registrar then sends notices to both partner colleges, with the approved outlines.                                                                                           |
| November 20, 2026      | Last day for Ashbourne to have 60 days' notice of the Spring 2027 step.                                                                                                                           |
| January 19, 2027       | **First step.** CSC 112 gives recursion nine hours, taught before graphical interfaces (Appendix D). Wingohocking State needs no notice of a change in topic hours that stays above its minimums. |
| Spring 2027            | New skill checks, common exams and labs are written and tried out, ungraded.                                                                                                                      |
| May 2 and July 1, 2027 | Last days for notice of the full change to Wingohocking State and Ashbourne.                                                                                                                      |
| August 30, 2027        | **Full change.** All three new outlines in every section.                                                                                                                                         |
| January 2028           | First students from the fully revised CSC 112 reach CSC 211.                                                                                                                                      |

The full change cannot start sooner. New outcomes and weights need 120 days' notice to Wingohocking State after a committee vote. If notice is late, students' courses transfer only as electives. Students part-way through lose nothing: nobody will meet a gap, because the sorting that leaves CSC 112 is taught in full in the new CSC 211.

#### 7. What it costs

Course development stipends are \$1,500 for each of the three courses, \$4,500 in all. A further \$1,500 may be used to rebuild the online CSC 112, if the stipend rules allow it. The most we would spend is \$6,000, the amount already budgeted for 2026-27. There are no new faculty, sections, credits, software or textbooks. The 12 weekly hours of lab assistance now all spent in CSC 111 would be shared among the three courses. The Testing Center has open seats for a full online section of 28 in every week we need.

#### 8. How we will know

| **What we will measure**                                         | **Now**                                                                        | **Goal**                                | **First read**                 |
|------------------------------------------------------------------|--------------------------------------------------------------------------------|-----------------------------------------|--------------------------------|
| Topic hours taught, from weekly logs                             | Recursion short in 8 of 12 CSC 112 sections, graphs in 8 of 8 CSC 211 sections | Every section meets its outline         | December 2026, then every term |
| Recursion questions on the CSC 112 final                         | 35% to 71%, by section                                                         | 70% or better in every section          | May 2027                       |
| CSC 112 final, online against in person                          | 58 against 77                                                                  | Within 5 points                         | December 2027                  |
| CSC 211 DFW rate                                                 | 42% since Fall 2024                                                            | 27% or lower, the rate before Fall 2024 | May 2028                       |
| CSC 211 DFW rate, students from online against in-person CSC 112 | 66% against 19%                                                                | Within 10 points                        | May 2028                       |
| Graph questions on the CSC 211 final                             | 46% when last scored, Fall 2024                                                | Scored every term, 65% or better        | May 2028                       |

Two warnings. The CSC 112 DFW rate will probably rise, because the course will now stop some students who used to pass it and then fail CSC 211. And CSC 211 will not improve this fall, because its students took CSC 112 before anything changed.

We will report to the committee in Fall 2027 and Fall 2028. If students taught the full ten hours of Java still score below 80 percent on basic Java in the CSC 112 final (in person they score 87 now), we will reopen the question of the first language. If the online section is still more than 10 points behind after two terms, we will bring a proposal to add in-person meetings.

#### Appendix A. CSC 111 Introduction to Programming

4 credits (3 lecture, 2 lab). Proposed revision, effective Fall 2027. Replaces the outline revised May 2023. Language of instruction unchanged (Python).

##### Catalog description

A first course in programming for students with no experience. Students learn to solve problems by writing, tracing, testing and correcting programs that use variables, decisions, loops, functions, lists, dictionaries and files. Required in AS Computer Science, AAS Network Technology and AAS Mechatronics. Taught in Python.

Prerequisites: placement into MAT 105 or MAT 115. (No change.)

##### Learning outcomes

On completing the course the student will:

> 1\. Convert whole numbers between binary, decimal and hexadecimal without a calculator.
>
> 2\. Trace a short program by hand and state the value of each variable and the output.
>
> 3\. Write programs that use variables, expressions, selection and repetition to solve a stated problem.
>
> 4\. Break a problem into functions with parameters and return values, and draw the calls in the order they happen.
>
> 5\. Write programs that store and process data in strings, lists and dictionaries and that read and write text files.
>
> 6\. Write tests for a function and use them, with error messages, to find and correct faults.
>
> 7\. Explain, test and correct a short program written by someone else or by an AI assistant.

##### Topics and contact hours

| **Code** | **Topic**                                                                                                | **Old hours** | **New hours** | **Planned weeks** |
|----------|----------------------------------------------------------------------------------------------------------|---------------|---------------|-------------------|
| A1       | History of computing, careers, office applications and file management                                   | 4             | Deleted       |                   |
| A2       | Number systems: binary, decimal and hexadecimal conversion (two's complement and floating point removed) | 5             | 4             | 6                 |
| A3       | Variables, types, expressions, console I/O                                                               | 7             | 7             | 1-2               |
| A4       | Selection                                                                                                | 7             | 7             | 2-3               |
| A5       | Repetition                                                                                               | 9             | 10            | 3-5               |
| A6       | Functions and decomposition, with hand tracing of calls                                                  | 9             | 12            | 6-9               |
| A7       | Strings and lists                                                                                        | 8             | 10            | 10-12             |
| A8       | Dictionaries and text files                                                                              | 5             | 6             | 12-13             |
| A9       | End-of-term project (turtle graphics removed)                                                            | 6             | 3             | 14                |
| A10      | Introduction to classes and objects                                                                      | 4             | Deleted       |                   |
| A11      | Review, skill checks and in-term examination                                                             | 6             | 6             | 4, 7, 10, 13, 14  |
| A12      | Testing and debugging                                                                                    | New           | 2             | 9                 |
| A13      | Working with an AI assistant: reading, checking and correcting its code                                  | New           | 3             | 13-14             |
|          | **Total**                                                                                                | **70**        | **70**        |                   |

##### Assessment

| **Component**            | **Old weight** | **New weight** | **How it is taken**                                      |
|--------------------------|----------------|----------------|----------------------------------------------------------|
| Homework (8) and project | 30%            | 15%            | Outside class                                            |
| Labs (12)                | 20%            | 20%            | In lab                                                   |
| Skill checks (3)         | New            | 15%            | Supervised, weeks 4, 10 and 13, closed book, common bank |
| Midterm                  | 20%            | 20%            | Supervised, week 7                                       |
| Final examination        | 30%            | 30%            | Supervised, week 15, common form                         |
| **Total**                | **100%**       | **100%**       |                                                          |

##### Methods of instruction

Every class opens with a short program traced on paper. New ideas are met by reading and changing a working program before writing one. Labs are done in pairs from short, structured tasks. Function calls are drawn by hand as they are taught.

AI assistants: not used for graded work before week 13, when they are taught. From then on students say what they used. Students may be asked to explain or change anything they hand in.

The syllabus of every in-person section names a make-up date. If a class is cancelled, its hours are made up.

Textbook: Open text, "Programs and Problems in Python", with zyBook optional. (No change.)

#### Appendix B. CSC 112 Object-Oriented Programming

4 credits (3 lecture, 2 lab). Proposed revision, effective Fall 2027. Replaces the outline revised March 2022. Language of instruction unchanged (Java).

##### Catalog description

A second course in programming. Students move from Python to Java, then design, write and test programs using classes, inheritance, interfaces and recursion, and build a program with a graphical user interface. Taught in Java.

Prerequisites: CSC 111 with C or better. (No change.)

##### Learning outcomes

On completing the course the student will:

> 1\. Write Java programs that use declared types, control structures, methods and arrays.
>
> 2\. Design and write classes with constructors, fields and methods.
>
> 3\. Use inheritance, polymorphism and interfaces so that one piece of code works with several kinds of object.
>
> 4\. Trace a recursive method by drawing its calls, and write recursive methods with a correct base case.
>
> 5\. Store and process data with ArrayList and generic types.
>
> 6\. Handle exceptions and read and write text files.
>
> 7\. Build a program with a graphical user interface that responds to events.
>
> 8\. Write unit tests for a class and use them to check and correct code, including code from an AI assistant.

##### Topics and contact hours

| **Code** | **Topic**                                                                                     | **Old hours** | **New hours** | **Planned weeks** |
|----------|-----------------------------------------------------------------------------------------------|---------------|---------------|-------------------|
| B1       | Java for Python programmers: types, declarations, control, methods                            | 8             | 10            | 1-2               |
| B2       | One- and two-dimensional arrays                                                               | 7             | 7             | 3-4               |
| B3       | Classes, objects, encapsulation                                                               | 10            | 10            | 4-6               |
| B4       | Inheritance, polymorphism, interfaces                                                         | 10            | 8             | 9-10              |
| B5       | Exceptions and file I/O                                                                       | 5             | 4             | 13-14             |
| B6       | Graphical user interfaces and event handling (JavaFX), with project                           | 9             | 8             | 11-12             |
| B7       | ArrayList and generics                                                                        | 4             | 4             | 12-13             |
| B8       | Searching and simple sorting (linear, binary; selection, insertion) (moved to B9 and CSC 211) | 5             | Deleted       |                   |
| B9       | Recursion, including recursive binary search                                                  | 6             | 9             | 7-9               |
| B10      | Review, skill checks and in-term examination                                                  | 6             | 6             | 4, 6, 9, 12, 14   |
| B11      | Unit testing                                                                                  | New           | 2             | 7                 |
| B12      | Checking and correcting AI-generated code                                                     | New           | 2             | 14                |
|          | **Total**                                                                                     | **70**        | **70**        |                   |

##### Assessment

| **Component**                                   | **Old weight** | **New weight** | **How it is taken**                                     |
|-------------------------------------------------|----------------|----------------|---------------------------------------------------------|
| Homework (6) and JavaFX project (counts as two) | 15%            | 15%            | Outside class                                           |
| Labs (12)                                       | 25%            | 20%            | In lab (online section: in the learning system)         |
| Skill checks (3)                                | New            | 15%            | Supervised, weeks 4, 9 and 12, closed book, common bank |
| Midterm                                         | 25%            | 20%            | Supervised, week 6                                      |
| Final examination                               | 35%            | 30%            | Supervised, week 15, common form                        |
| **Total**                                       | **100%**       | **100%**       |                                                         |

##### Methods of instruction

In weeks 1 and 2 pairs translate their own CSC 111 programs into Java from a side-by-side sheet. Recursion is taught in a fixed order: draw the calls by hand, trace with cards in pairs, then write methods on strings, lists and binary search. Unit tests are written from week 7 on.

Online section: same topic hours, weights, skill checks and exams. Skill checks, midterm and final are taken in the Testing Center. The recursion unit is required.

AI assistants: allowed for homework and the project from week 10, with a note of what was used. Never in skill checks or exams. Students may be asked to explain or change anything they hand in.

The syllabus of every in-person section names a make-up date. If a class is cancelled, its hours are made up.

Textbook: Horstmann-style Java text chosen by the instructor. (No change.)

#### Appendix C. CSC 211 Data Structures

4 credits (3 lecture, 2 lab). Proposed revision, effective Fall 2027. Replaces the outline revised March 2024. Language of instruction unchanged (Java).

##### Catalog description

Design, use and analysis of the standard data structures: lists, stacks, queues, trees, heaps, hash tables and graphs. Students implement and test each structure, compare its costs, and keep their work under version control. Taught in Java.

Prerequisites: CSC 112 with C or better. Corequisite: MAT 140. (No change.)

##### Learning outcomes

On completing the course the student will:

> 1\. State the running time of an algorithm in Big-O notation and justify it by counting steps.
>
> 2\. Implement linked lists, stacks and queues, and draw the effect of each operation.
>
> 3\. Implement and traverse binary search trees, and carry out the rotations that keep a tree balanced.
>
> 4\. Implement a heap and a hash table, and show how collisions are resolved.
>
> 5\. Represent a graph and carry out breadth-first search, depth-first search and a shortest path search.
>
> 6\. Write and compare sorting algorithms, including merge sort and quicksort.
>
> 7\. Choose a data structure for a given problem and defend the choice with its costs.
>
> 8\. Track changes with Git, review another student's change, and test a data structure, including one from an AI assistant.

##### Topics and contact hours

| **Code** | **Topic**                                                            | **Old hours** | **New hours** | **Planned weeks** |
|----------|----------------------------------------------------------------------|---------------|---------------|-------------------|
| C1       | Review of Java and object-oriented programming, with readiness check | 5             | 3             | 1                 |
| C2       | Algorithm analysis and Big-O notation                                | 5             | 5             | 2-3               |
| C3       | Linked lists                                                         | 8             | 7             | 3-4               |
| C4       | Stacks and queues                                                    | 7             | 6             | 5-6               |
| C5       | Recursion review                                                     | 3             | 2             | 1                 |
| C6       | Sorting and searching: simple sorts, merge sort, quicksort           | 8             | 7             | 13-14             |
| C7       | Binary trees, traversal, binary search trees                         | 9             | 9             | 6-8               |
| C8       | Balanced trees (AVL)                                                 | 4             | 4             | 8-9               |
| C9       | Heaps and priority queues                                            | 4             | 4             | 9-10              |
| C10      | Hash tables                                                          | 5             | 6             | 11-12             |
| C11      | Graphs: representation, BFS, DFS, shortest path                      | 6             | 7             | 10-11             |
| C12      | Review, skill checks and in-term examination                         | 6             | 6             | 4, 7, 9, 13, 14   |
| C13      | Git and code review                                                  | New           | 2             | 2, 11             |
| C14      | Unit testing of data structures                                      | New           | 1             | 4                 |
| C15      | Checking and correcting AI-generated code                            | New           | 1             | 14                |
|          | **Total**                                                            | **70**        | **70**        |                   |

##### Assessment

| **Component**         | **Old weight** | **New weight** | **How it is taken**                                     |
|-----------------------|----------------|----------------|---------------------------------------------------------|
| Homework (5 programs) | 20%            | 15%            | Outside class                                           |
| Labs (12)             | 15%            | 15%            | In lab                                                  |
| Skill checks (3)      | New            | 15%            | Supervised, weeks 4, 9 and 13, closed book, common bank |
| Midterm               | 25%            | 20%            | Supervised, week 7                                      |
| Final examination     | 40%            | 35%            | Supervised, week 15, common form                        |
| **Total**             | **100%**       | **100%**       |                                                         |

##### Methods of instruction

An ungraded readiness check in week 1 sends students who need it to a recursion clinic run by lab assistants outside class hours, so that class time goes to new material. Each structure is drawn, then traced, then coded, then tested. Trees are taught as recursion made visible.

AI assistants: allowed for homework, with a note of what was used. Never in skill checks or exams. Students may be asked to explain or change anything they hand in.

The syllabus of every in-person section names a make-up date. If a class is cancelled, its hours are made up.

Textbook: Open text, "Data Structures in Java, 3rd revision". (No change.)

#### Appendix D. CSC 112, first step for Spring 2027


… (the rest is in the original file)

## Cover\_Note\_to\_Chair.docx

[Open the file](output/Cover_Note_to_Chair.docx) · Word document, 38 KB

**To:** Adaeze Payne **From:** Linh Bergstrom **Date:** July 31, 2026

**Subject:** Programming sequence, CSC 111 / 112 / 211

##### What I decided

**Keep Python in CSC 111 and fix CSC 112.** Wayne is right that students reach us unable to trace a loop or write recursion. He is wrong about why. Since Fall 2024, students from online 112 have failed or withdrawn from 211 at 66 percent, and students from in-person 112 at 19 percent. Inside each group, Java or Python first makes no difference. Students choose their section, so this is not an experiment, but the online students came out of 111 as well prepared as the rest. The packet revises all three courses around that. Ruben's MAT 140 gap is about half explained by W1, so I left the corequisite alone. George's 14 hours of JavaFX do not fit, and Ashbourne needs 8, so it gets 8.

**Spring 2027 works only in part.** Wingohocking State needs 120 days' notice of an approved change. That is September 21, and the committee first meets on the 24th. This stops Wayne's plan for spring too. In January you can have 112 with nine hours of recursion instead of six. Everything else starts in Fall 2027.

##### Not for the whole committee

- **We are in breach of the Wingohocking State agreement.** In every section, half the grade must be supervised and topic minimums must be met as taught. George's W1 is at 15 percent supervised. Ruben's and George's sections have been short on recursion every logged term. Wayne's and mine have been short on hash tables and graphs every term. The University reviews us in February, looking at Fall 2025 to Fall 2026. If it finds against us, 112 and 211 transfer as electives for everyone. If we report first and show it is fixed, it will ordinarily close the matter. The packet says only that you are taking up past shortfalls separately, so that has to be true by September 10.

- **W1 grades.** All 120 students who finished W1 had a C before they sat the final. Under the outline's weights and a supervised midterm, I estimate about 50 would not have. Please talk to George, and to Wayne, before the packet circulates.

- **Tuan and JavaFX.** He teaches 3 or 4 hours and Ashbourne requires 8. This fall the outline costs him three of his nine recursion hours, which are the best thing we do. January gives them back.

- **Unscored questions.** The graph questions on the 211 final have gone unscored for three terms at the instructors' request, mine included. We should score them this fall.

- **This fall will look bad.** Half of the spring's 112 passers came from W1, so expect 211 DFW near 45 percent again. The 112 rate should rise too. Neither is a verdict on the plan.

##### What I need from you

| **By**      | **What**                                                                                                                                                                                                                                    |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Aug 14**  | Brief the Vice President for Academic Affairs and the Registrar on Wingohocking State, and settle who writes. The report itself should go in early January, with this fall's logs and syllabi.                                              |
| **Aug 14**  | Tell George that W1 posts 15/25/25/35 this fall with a supervised midterm. Book 28 Testing Center seats in week 6 and week 15. It is closed to us in weeks 7 and 8.                                                                         |
| **Aug 21**  | Remind all CSC instructors in writing: outline hours, weekly logs, a make-up date in the syllabus.                                                                                                                                          |
| **Aug 21**  | Approve lab assistant hours of 5, 3 and 4 for 111, 112 and 211. Approve stipends (\$1,500 each): I suggest Ruben for 111, Tuan for 112, Wayne for 211. Rule on whether a fourth can pay George to rebuild W1. The limit reads "per course". |
| **Sept 8**  | Signed consultation forms from the heads of Network Technology and Mechatronics (Appendix E is blank). Someone should also check the outlines for CSC 240, 250 and 260, which were not in the folder.                                       |
| **Sept 10** | Packet to the Registrar's Office. If we miss it, October 8 still works for both dates.                                                                                                                                                      |
| **Oct 14**  | Give Roger the Board table in section 5: testing and AI in full, Git in part, SQL already in CSC 230, cloud no.                                                                                                                             |

The workbook names sections and shows the shortfalls. Please read its Partner minimums sheet before you pass it to Wayne, and keep it out of the packet. Both transfer agreements end in summer 2028, so renewal talks should start next year.

## Week\_Maps\_and\_Evidence.xlsx

[Open the file](output/Week_Maps_and_Evidence.xlsx) · Excel workbook, 121 KB

**Sheet: Read me**

| Programming sequence: week maps and evidence |   |
|---|---|
| Companion to the committee packet on CSC 111, CSC 112 and CSC 211. |   |
| Sheet | What it holds |
| At a glance | All three courses, week by week, on one page |
| CSC 111, 112 and 211 map | Every week: topic, lecture and lab hours, what students do. The CSC 112 map has a column for the online section |
| Hours by topic | Old and new hours for each topic and the reason for each change. The Spring 2027 stage for CSC 112 is at the bottom |
| Partner minimums | Each transfer minimum against the current outline, the hours actually taught, and the new plan |
| Grading weights | Old and new weights and the supervised share |
| CSC 211 results | DFW by term, by CSC 112 route, by first language and by MAT 140 timing |
| CSC 112 results | Common final by section, grades against exam scores, and the regrading estimate |
| As taught | Coverage logs summed by section and term |
| Testing Center | Seats for the online section |
| Dates | Notice periods and the committee calendar |
| Board and budget | Advisory Board requests, stipends, lab assistant hours |
| Data 211, Data 112 | The rows behind the formulas. Student IDs are the masked ones in the file from Institutional Research |
| How to check it |   |
| DFW counts and grade recalculations are live formulas on the two data sheets. Filter a data sheet and count to check any figure. |   |
| Week maps drive the hours. Change a blue hour in a map and the topic totals, partner minimums and Board totals move with it. |   |
| Two things are not live: the exam percentages by topic (pooled from file 07) and the statistical tests quoted on "CSC 211 results". |   |
| Terms: 2024FA is Fall 2024, 2025SP is Spring 2025. W1 is the online section of CSC 112, first offered in Spring 2024, so its students first reach CSC 211 in Fall 2024, the same term as the first Python students. |   |
| Some sheets show results by section. Keep the workbook within the department: the packet carries only what the committee needs. |   |

**Sheet: At a glance**

| The three courses side by side, week by week |   |   |   |
|---|---|---|---|
| Fall 2027 plan. Hours in brackets are lecture + lab. Every week is 3 lecture and 2 lab hours. Week 15 is finals, outside the 70 hours. |   |   |   |
| Orange marks a week with supervised work. |   |   |   |
| Week | CSC 111 Introduction to Programming (Python) | CSC 112 Object-Oriented Programming (Java) | CSC 211 Data Structures (Java) |
| 1 | Variables, types, I/O (3+2) | Java for Python programmers (3+2) | Review of Java, readiness check (2+1)<br>Recursion review (1+1) |
| 2 | Variables, types, I/O (2+0)<br>Selection (1+2) | Java for Python programmers (3+2) | Analysis, Big-O (3+1)<br>Git, code review (0+1) |
| 3 | Selection (3+1)<br>Repetition (0+1) | Arrays (3+2) | Analysis, Big-O (1+0)<br>Linked lists (2+2) |
| 4 | Repetition (3+1)<br>Skill check 1 (0+1) | Arrays (1+1)<br>Classes and objects (2+0)<br>Skill check 1 (0+1) | Linked lists (3+0)<br>Unit testing (0+1)<br>Skill check 1 (0+1) |
| 5 | Repetition (3+2) | Classes and objects (3+2) | Stacks and queues (3+2) |
| 6 | Number systems (2+2)<br>Functions (1+0) | Classes and objects (1+2)<br>Midterm (2+0) | Stacks and queues (1+0)<br>Binary search trees (2+2) |
| 7 | Functions (1+2)<br>Midterm (2+0) | Unit testing (1+1)<br>RECURSION (2+1) | Binary search trees (1+2)<br>Midterm (2+0) |
| 8 | Functions (3+2) | RECURSION (3+2) | Binary search trees (2+0)<br>Balanced trees (AVL) (1+2) |
| 9 | Functions (2+1)<br>Testing, debugging (1+1) | RECURSION (1+0)<br>Inheritance, interfaces (2+1)<br>Skill check 2 (0+1) | Balanced trees (AVL) (1+0)<br>Heaps (2+1)<br>Skill check 2 (0+1) |
| 10 | Strings and lists (3+1)<br>Skill check 2 (0+1) | Inheritance, interfaces (3+2) | Heaps (1+0)<br>Graphs (2+2) |
| 11 | Strings and lists (3+2) | JavaFX and project (3+2) | Graphs (2+1)<br>Hash tables (1+0)<br>Git, code review (0+1) |
| 12 | Strings and lists (1+0)<br>Dictionaries, files (2+2) | JavaFX and project (2+1)<br>ArrayList, generics (1+0)<br>Skill check 3 (0+1) | Hash tables (3+2) |
| 13 | Dictionaries, files (2+0)<br>AI assistant: check its code (1+1)<br>Skill check 3 (0+1) | ArrayList, generics (1+2)<br>Exceptions, files (2+0) | Sorting and searching (3+1)<br>Skill check 3 (0+1) |
| 14 | AI assistant: check its code (1+0)<br>Project (1+2)<br>Review (1+0) | Exceptions, files (1+1)<br>AI-generated code (1+1)<br>Review (1+0) | Sorting and searching (2+1)<br>AI-generated code (0+1)<br>Review (1+0) |
| 15 | Final examination, common form | Final examination, common form | Final examination, common form |

**Sheet: CSC 111 map**

| CSC 111: week-by-week map, Fall 2027 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue hours are the inputs. Totals and the "Hours by topic" sheet read from here, so change an hour here and everything follows. |   |   |   |   |   |   |   |   |   |   |
| Week | Code | Topic | Lecture h | Lab h | Total h | What students do | Week | Lecture | Lab | Check |
| 1 | A3 | Variables, types, expressions, console I/O | 3 | 2 | 5 | Set up the editor and folders. First working program in the first lab. Predict, run, then change a short program. | 1 | 3 | 2 | OK |
| 2 | A3 | Variables, types, expressions, console I/O | 2 | 0 | 2 | Read input, convert types, format output. Five-minute trace on paper opens every class from here on. | 2 | 3 | 2 | OK |
| 2 | A4 | Selection | 1 | 2 | 3 | If and else. Pairs sort shuffled lines into a working program, then write one of their own. | 3 | 3 | 2 | OK |
| 3 | A4 | Selection | 3 | 1 | 4 | Nested and combined conditions. Boundary cases worked on the board. | 4 | 3 | 2 | OK |
| 3 | A5 | Repetition | 0 | 1 | 1 | First while loop, traced in a table before it is run. | 5 | 3 | 2 | OK |
| 4 | A5 | Repetition | 3 | 1 | 4 | For loops and ranges. Counting and totals. | 6 | 3 | 2 | OK |
| 4 | A11 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 1: variables and selection. | 7 | 3 | 2 | OK |
| 5 | A5 | Repetition | 3 | 2 | 5 | Nested loops, stopping conditions, off-by-one faults. Trace tables in pairs. | 8 | 3 | 2 | OK |
| 6 | A2 | Number systems: binary, decimal and hexadecimal conversion | 2 | 2 | 4 | Binary, decimal and hexadecimal by hand, then a loop that converts. Address examples supplied for Network Technology students. | 9 | 3 | 2 | OK |
| 6 | A6 | Functions and decomposition, with hand tracing of calls | 1 | 0 | 1 | Why functions. Read and call functions before writing them. | 10 | 3 | 2 | OK |
| 7 | A6 | Functions and decomposition, with hand tracing of calls | 1 | 2 | 3 | Parameters and return values. Draw each call as a box on paper. | 11 | 3 | 2 | OK |
| 7 | A11 | Review, skill checks and in-term examination | 2 | 0 | 2 | MIDTERM, supervised. | 12 | 3 | 2 | OK |
| 8 | A6 | Functions and decomposition, with hand tracing of calls | 3 | 2 | 5 | Functions that call functions, drawn as a stack of boxes. Split a problem into parts before coding. | 13 | 3 | 2 | OK |
| 9 | A6 | Functions and decomposition, with hand tracing of calls | 2 | 1 | 3 | Scope, and a full worked problem in functions. | 14 | 3 | 2 | OK |
| 9 | A12 | Testing and debugging | 1 | 1 | 2 | Read an error message. Write three tests for a function, then find the planted fault. |   |   |   |   |
| 10 | A7 | Strings and lists | 3 | 1 | 4 | Strings and indexing. Trace a loop over a list. |   |   |   |   |
| 10 | A11 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 2: loops and functions. |   |   |   |   |
| 11 | A7 | Strings and lists | 3 | 2 | 5 | List methods, searching and building lists. Function that takes and returns a list. |   |   |   |   |
| 12 | A7 | Strings and lists | 1 | 0 | 1 | Lists of lists, read and traced. |   |   |   |   |
| 12 | A8 | Dictionaries and text files | 2 | 2 | 4 | Dictionaries. Count words, look up prices, look up device names. Project brief goes out. |   |   |   |   |
| 13 | A8 | Dictionaries and text files | 2 | 0 | 2 | Read a text file into a dictionary and write a report. |   |   |   |   |
| 13 | A13 | Working with an AI assistant: reading, checking and correcting its code | 1 | 1 | 2 | Read an assistant's program, predict what it does, test it, correct it. |   |   |   |   |
| 13 | A11 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 3: lists, dictionaries and files. |   |   |   |   |
| 14 | A13 | Working with an AI assistant: reading, checking and correcting its code | 1 | 0 | 1 | What to disclose, and what the assistant got wrong this week. |   |   |   |   |
| 14 | A9 | End-of-term project | 1 | 2 | 3 | Finish the project. Each student runs tests and explains one function to a partner. |   |   |   |   |
| 14 | A11 | Review, skill checks and in-term examination | 1 | 0 | 1 | Review for the final. |   |   |   |   |
|   |   | Total | 42 | 28 | 70 | Should read 42, 28 and 70 |   |   |   |   |

**Sheet: CSC 112 map**

| CSC 112: week-by-week map, Fall 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue hours are the inputs. Totals and the "Hours by topic" sheet read from here, so change an hour here and everything follows. |   |   |   |   |   |   |   |   |   |   |   |
| In-person sections sit skill checks and exams in their own lab. The online section sits the same ones in the Testing Center. |   |   |   |   |   |   |   |   |   |   |   |
| Week | Code | Topic | Lecture h | Lab h | Total h | What students do | Online section (W1) | Week | Lecture | Lab | Check |
| 1 | B1 | Java for Python programmers: types, declarations, control, methods | 3 | 2 | 5 | Python and Java side by side. Pairs translate their own CSC 111 programs into Java. | Same programs. Pairs matched in the LMS. | 1 | 3 | 2 | OK |
| 2 | B1 | Java for Python programmers: types, declarations, control, methods | 3 | 2 | 5 | Declared types, methods, string comparison. Trace a Java loop on paper at the start of every class. | Trace sheet uploaded as a photo each week from here on. | 2 | 3 | 2 | OK |
| 3 | B2 | One- and two-dimensional arrays | 3 | 2 | 5 | One-dimensional arrays. Trace index and value in a table, then write. | Worked example video with stop points, then the lab. | 3 | 3 | 2 | OK |
| 4 | B2 | One- and two-dimensional arrays | 1 | 1 | 2 | Two-dimensional arrays: row and column totals. | Skill check 1 in the Testing Center (36 seats open, 28 needed). | 4 | 3 | 2 | OK |
| 4 | B3 | Classes, objects, encapsulation | 2 | 0 | 2 | First class. Draw objects and references before coding. |   | 5 | 3 | 2 | OK |
| 4 | B10 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 1: Java basics and arrays. |   | 6 | 3 | 2 | OK |
| 5 | B3 | Classes, objects, encapsulation | 3 | 2 | 5 | Constructors, fields, methods. Build a class from a written description. | Object drawings uploaded and swapped with a partner. | 7 | 3 | 2 | OK |
| 6 | B3 | Classes, objects, encapsulation | 1 | 2 | 3 | Static fields, null references, objects that hold objects. | Midterm in the Testing Center (36 seats open, 28 needed). | 8 | 3 | 2 | OK |
| 6 | B10 | Review, skill checks and in-term examination | 2 | 0 | 2 | MIDTERM, supervised. Week 6 in every section because the Testing Center is closed to courses in weeks 7 and 8. |   | 9 | 3 | 2 | OK |
| 7 | B11 | Unit testing | 1 | 1 | 2 | Write unit tests for last week's class. Break the class and watch a test fail. | Recursion is a required module. Call-stack drawing uploaded before any code. | 10 | 3 | 2 | OK |
| 7 | B9 | Recursion, including recursive binary search | 2 | 1 | 3 | Draw the call stack by hand before writing any code. Base case first. |   | 11 | 3 | 2 | OK |
| 8 | B9 | Recursion, including recursive binary search | 3 | 2 | 5 | Recursion on strings and lists. Trace cards in pairs: one student plays each call. | Trace cards done in small groups in the LMS. | 12 | 3 | 2 | OK |
| 9 | B9 | Recursion, including recursive binary search | 1 | 0 | 1 | Recursive binary search, worked together. | Skill check 2 in the Testing Center (36 seats open, 28 needed). | 13 | 3 | 2 | OK |
| 9 | B4 | Inheritance, polymorphism, interfaces | 2 | 1 | 3 | Extend a class. Which version of the method runs? |   | 14 | 3 | 2 | OK |
| 9 | B10 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 2: recursion and classes. |   |   |   |   |   |
| 10 | B4 | Inheritance, polymorphism, interfaces | 3 | 2 | 5 | Abstract classes and interfaces. One method that accepts several kinds of object. | Discussion task: predict which method runs, then test. |   |   |   |   |
| 11 | B6 | Graphical user interfaces and event handling (JavaFX), with project | 3 | 2 | 5 | Buttons, labels, event handlers, and how interfaces make them work. Project brief goes out. | Project brief, with a check-in message to each student. |   |   |   |   |
| 12 | B6 | Graphical user interfaces and event handling (JavaFX), with project | 2 | 1 | 3 | Layout and input checking. Project work. | Skill check 3 in the Testing Center (32 seats open, 28 needed). |   |   |   |   |
| 12 | B7 | ArrayList and generics | 1 | 0 | 1 | ArrayList and type parameters. |   |   |   |   |   |
| 12 | B10 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 3: inheritance, interfaces and event handling. |   |   |   |   |   |
| 13 | B7 | ArrayList and generics | 1 | 2 | 3 | Lists of objects. Removing while looping. | Same lab. Missed skill checks are booked for week 14 (16 seats). |   |   |   |   |
| 13 | B5 | Exceptions and file I/O | 2 | 0 | 2 | Try and catch. Read a file to the end. |   |   |   |   |   |
| 14 | B5 | Exceptions and file I/O | 1 | 1 | 2 | Save and load the project's data. | Project uploaded with version history. Final in week 15 in the Testing Center (48 seats open, 28 needed). |   |   |   |   |
| 14 | B12 | Checking and correcting AI-generated code | 1 | 1 | 2 | Test an assistant's Java class, find the fault, correct it, and say why. |   |   |   |   |   |
| 14 | B10 | Review, skill checks and in-term examination | 1 | 0 | 1 | Review for the final. JavaFX project due. |   |   |   |   |   |
|   |   | Total | 42 | 28 | 70 | Should read 42, 28 and 70 |   |   |   |   |   |

**Sheet: CSC 211 map**

| CSC 211: week-by-week map, Fall 2027 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue hours are the inputs. Totals and the "Hours by topic" sheet read from here, so change an hour here and everything follows. |   |   |   |   |   |   |   |   |   |   |
| Week | Code | Topic | Lecture h | Lab h | Total h | What students do | Week | Lecture | Lab | Check |
| 1 | C1 | Review of Java and object-oriented programming, with readiness check | 2 | 1 | 3 | Ungraded readiness check on arrays, classes and recursion. Students who need it are sent to the recursion clinic. | 1 | 3 | 2 | OK |
| 1 | C5 | Recursion review | 1 | 1 | 2 | Trace two recursive calls by hand. Write one recursive method in lab. | 2 | 3 | 2 | OK |
| 2 | C2 | Algorithm analysis and Big-O notation | 3 | 1 | 4 | Count steps in real code, then name the pattern. Time two methods in lab. | 3 | 3 | 2 | OK |
| 2 | C13 | Git and code review | 0 | 1 | 1 | Put a program under Git: save, describe, go back. | 4 | 3 | 2 | OK |
| 3 | C2 | Algorithm analysis and Big-O notation | 1 | 0 | 1 | Best case, worst case, comparing two methods. | 5 | 3 | 2 | OK |
| 3 | C3 | Linked lists | 2 | 2 | 4 | Draw the boxes and arrows, then code insert and delete. | 6 | 3 | 2 | OK |
| 4 | C3 | Linked lists | 3 | 0 | 3 | Reverse a list, with a loop and with recursion. | 7 | 3 | 2 | OK |
| 4 | C14 | Unit testing of data structures | 0 | 1 | 1 | Unit tests for the linked list. | 8 | 3 | 2 | OK |
| 4 | C12 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 1: analysis and linked lists. | 9 | 3 | 2 | OK |
| 5 | C4 | Stacks and queues | 3 | 2 | 5 | Build a stack and a queue two ways and compare the cost. | 10 | 3 | 2 | OK |
| 6 | C4 | Stacks and queues | 1 | 0 | 1 | Choosing between stack, queue and list. | 11 | 3 | 2 | OK |
| 6 | C7 | Binary trees, traversal, binary search trees | 2 | 2 | 4 | Binary trees as recursion made visible. Traversals traced with cards. | 12 | 3 | 2 | OK |
| 7 | C7 | Binary trees, traversal, binary search trees | 1 | 2 | 3 | Search trees: find and insert. | 13 | 3 | 2 | OK |
| 7 | C12 | Review, skill checks and in-term examination | 2 | 0 | 2 | MIDTERM, supervised. | 14 | 3 | 2 | OK |
| 8 | C7 | Binary trees, traversal, binary search trees | 2 | 0 | 2 | Height, counting leaves, and deleting a node with two children. |   |   |   |   |
| 8 | C8 | Balanced trees (AVL) | 1 | 2 | 3 | What goes wrong when a tree leans. Balance factors and the first two rotations on paper. |   |   |   |   |
| 9 | C8 | Balanced trees (AVL) | 1 | 0 | 1 | Double rotations, drawn first and then read in code. |   |   |   |   |
| 9 | C9 | Heaps and priority queues | 2 | 1 | 3 | Heap as a picture and as an array. Insert and remove. |   |   |   |   |
| 9 | C12 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 2: trees and recursion. |   |   |   |   |
| 10 | C9 | Heaps and priority queues | 1 | 0 | 1 | A priority queue built on the heap. |   |   |   |   |
| 10 | C11 | Graphs: representation, BFS, DFS, shortest path | 2 | 2 | 4 | Represent a graph two ways. Breadth-first search with a queue. |   |   |   |   |
| 11 | C11 | Graphs: representation, BFS, DFS, shortest path | 2 | 1 | 3 | Depth-first search, then shortest path using the week 10 priority queue. |   |   |   |   |
| 11 | C10 | Hash tables | 1 | 0 | 1 | Why hash? Functions and buckets. |   |   |   |   |
| 11 | C13 | Git and code review | 0 | 1 | 1 | Review a partner's change before it is merged. |   |   |   |   |
| 12 | C10 | Hash tables | 3 | 2 | 5 | Collisions: chaining and probing. Load factor. When a hash table beats a tree. |   |   |   |   |
| 13 | C6 | Sorting and searching: simple sorts, merge sort, quicksort | 3 | 1 | 4 | Simple sorts and binary search traced and costed, then merge sort. |   |   |   |   |
| 13 | C12 | Review, skill checks and in-term examination | 0 | 1 | 1 | SKILL CHECK 3: graphs and hash tables. |   |   |   |   |
| 14 | C6 | Sorting and searching: simple sorts, merge sort, quicksort | 2 | 1 | 3 | Quicksort. Time all the sorts and choose between them. |   |   |   |   |
| 14 | C15 | Checking and correcting AI-generated code | 0 | 1 | 1 | Test and correct an assistant's version of a structure students have built themselves. |   |   |   |   |
| 14 | C12 | Review, skill checks and in-term examination | 1 | 0 | 1 | Review for the final. |   |   |   |   |
|   |   | Total | 42 | 28 | 70 | Should read 42, 28 and 70 |   |   |   |   |

**Sheet: Hours by topic**

| Old and new hours for every topic |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Old hours are the outline in force for 2026-27. New hours are added up from the week maps. "Taught" is the lowest and highest in any logged section. |   |   |   |   |   |   |   |   |
| CSC 111 |   |   |   |   |   |   |   |   |
| Code | Topic | Old h | New h | Change | Taught, low | Taught, high | Weeks | Why |
| A1 | History of computing, careers, office applications and file management | 4 | 0 | -4 | 3 | 6 | - | Deleted. No later course needs it, and editor and file set-up is done in the week 1 lab. |
| A2 | Number systems: binary, decimal and hexadecimal conversion | 5 | 4 | -1 | 5 | 5 | 6 | Two's complement and floating point stop here (CSC 205 teaches both). All remaining time goes to the conversions NET 120 needs. |
| A3 | Variables, types, expressions, console I/O | 7 | 7 | 0 | 6 | 9 | 1-2 | No change. |
| A4 | Selection | 7 | 7 | 0 | 6 | 9 | 2-3 | No change. |
| A5 | Repetition | 9 | 10 | 1 | 7 | 10 | 3-5 | One more hour for tracing loops by hand. |
| A6 | Functions and decomposition, with hand tracing of calls | 9 | 12 | 3 | 9 | 9 | 6-9 | The biggest increase. Call tracing here is what recursion in CSC 112 builds on. |
| A7 | Strings and lists | 8 | 10 | 2 | 7 | 10 | 10-12 | More practice indexing and looping over lists, the skill students are missing at the start of CSC 211. |
| A8 | Dictionaries and text files | 5 | 6 | 1 | 5 | 5 | 12-13 | NET 250 and CSC 230 both start from dictionaries and files. |
| A9 | End-of-term project | 6 | 3 | -3 | 4 | 8 | 14 | Turtle graphics dropped. The project stays, and is tested and explained. |
| A10 | Introduction to classes and objects | 4 | 0 | -4 | 4 | 4 | - | Deleted. CSC 112 teaches classes from the beginning in ten hours. No Network Technology or Mechatronics entry expectation mentions classes. |
| A11 | Review, skill checks and in-term examination | 6 | 6 | 0 | 6 | 6 | 4, 7, 10, 13, 14 | Same hours, now with three short supervised skill checks. |
| A12 | Testing and debugging | 0 | 2 | 2 | - | - | 9 | New. Advisory Board request. MEC 215 also expects debugging. |
| A13 | Working with an AI assistant: reading, checking and correcting its code | 0 | 3 | 3 | - | - | 13-14 | New. Advisory Board request. |
|   | Total | 70 | 70 | 0 |   |   |   |   |
| CSC 112 |   |   |   |   |   |   |   |   |
| Code | Topic | Old h | New h | Change | Taught, low | Taught, high | Weeks | Why |
| B1 | Java for Python programmers: types, declarations, control, methods | 8 | 10 | 2 | 11 | 14 | 1-2 | Planned at 8 but taught in 11 to 14 in every section. Ten is honest, using the side-by-side Python and Java method. |
| B2 | One- and two-dimensional arrays | 7 | 7 | 0 | 7 | 8 | 3-4 | No change. |
| B3 | Classes, objects, encapsulation | 10 | 10 | 0 | 10 | 11 | 4-6 | No change. |
| B4 | Inheritance, polymorphism, interfaces | 10 | 8 | -2 | 9 | 10 | 9-10 | Two hours released. Classes and inheritance together stay at 18 (minimum 16). |
| B5 | Exceptions and file I/O | 5 | 4 | -1 | 3 | 5 | 13-14 | One hour released (minimum 3). |
| B6 | Graphical user interfaces and event handling (JavaFX), with project | 9 | 8 | -1 | 3 | 13 | 11-12 | One hour released. Eight is the Ashbourne minimum, so it cannot go lower. |
| B7 | ArrayList and generics | 4 | 4 | 0 | 3 | 4 | 12-13 | No change. |
| B8 | Searching and simple sorting (linear, binary; selection, insertion) | 5 | 0 | -5 | 3 | 5 | - | Deleted here. Binary search moves into B9 and simple sorting into CSC 211, which already teaches it. |
| B9 | Recursion, including recursive binary search | 6 | 9 | 3 | 0 | 9 | 7-9 | Up by half, and moved from the last two weeks to weeks 7 to 9. |
| B10 | Review, skill checks and in-term examination | 6 | 6 | 0 | 4 | 7 | 4, 6, 9, 12, 14 | Same hours, now with three short supervised skill checks. |
| B11 | Unit testing | 0 | 2 | 2 | - | - | 7 | New. Advisory Board request. |
| B12 | Checking and correcting AI-generated code | 0 | 2 | 2 | - | - | 14 | New. Advisory Board request. |
|   | Total | 70 | 70 | 0 |   |   |   |   |
| CSC 211 |   |   |   |   |   |   |   |   |
| Code | Topic | Old h | New h | Change | Taught, low | Taught, high | Weeks | Why |
| C1 | Review of Java and object-oriented programming, with readiness check | 5 | 3 | -2 | 8 | 11 | 1 | Students will have had ten hours of Java basics and three supervised checks. Week 1 shows who needs the recursion clinic. |
| C2 | Algorithm analysis and Big-O notation | 5 | 5 | 0 | 5 | 5 | 2-3 | No change. |
| C3 | Linked lists | 8 | 7 | -1 | 8 | 9 | 3-4 | One hour released. Lists, stacks and queues total 13 (minimum 12). |
| C4 | Stacks and queues | 7 | 6 | -1 | 7 | 7 | 5-6 | One hour released, as above. |
| C5 | Recursion review | 3 | 2 | -1 | 6 | 9 | 1 | One hour released, because recursion is taught in full in CSC 112. |
| C6 | Sorting and searching: simple sorts, merge sort, quicksort | 8 | 7 | -1 | 8 | 8 | 13-14 | One hour released. Simple sorts and search now taught only here. Placed last because it has room to spare. |
| C7 | Binary trees, traversal, binary search trees | 9 | 9 | 0 | 9 | 10 | 6-8 | No change in hours. Now follows straight after the recursion work. |
| C8 | Balanced trees (AVL) | 4 | 4 | 0 | 0 | 2 | 8-9 | No change on paper. It has been taught in 0 to 2 hours. |
| C9 | Heaps and priority queues | 4 | 4 | 0 | 3 | 4 | 9-10 | No change. |
| C10 | Hash tables | 5 | 6 | 1 | 3 | 4 | 11-12 | One more hour (minimum 5, taught in 3 to 4). |
| C11 | Graphs: representation, BFS, DFS, shortest path | 6 | 7 | 1 | 0 | 2 | 10-11 | One more hour, and moved from the last week to weeks 10 and 11 so it cannot fall off the end. |
| C12 | Review, skill checks and in-term examination | 6 | 6 | 0 | 4 | 6 | 4, 7, 9, 13, 14 | Same hours, now with three short supervised skill checks. |
| C13 | Git and code review | 0 | 2 | 2 | - | - | 2, 11 | New. Advisory Board request. |
| C14 | Unit testing of data structures | 0 | 1 | 1 | - | - | 4 | New. Advisory Board request. |
| C15 | Checking and correcting AI-generated code | 0 | 1 | 1 | - | - | 14 | New. Advisory Board request. |
|   | Total | 70 | 70 | 0 |   |   |   |   |
| CSC 112, Spring 2027 stage (current topics, outcomes and weights) |   |   |   |   |   |   |   |   |
| Code | Topic (old outline wording) | Old h | Spring 2027 h | Change |   |   | Weeks | Note |
| B1 | Java syntax: types, declarations, control, methods | 8 | 8 | 0 |   |   | 1-2 |   |
| B2 | One- and two-dimensional arrays | 7 | 7 | 0 |   |   | 2-3 |   |
| B3 | Classes, objects, encapsulation | 10 | 10 | 0 |   |   | 4-5 |   |
| B4 | Inheritance, polymorphism, interfaces | 10 | 10 | 0 |   |   | 6-8 |   |
| B5 | Exceptions and file I/O | 5 | 5 | 0 |   |   | 10-11 |   |
| B6 | Graphical user interfaces and event handling (JavaFX) | 9 | 8 | -1 |   |   | 11-12 | At the Ashbourne minimum |
| B7 | ArrayList and generics | 4 | 4 | 0 |   |   | 13 |   |

… (4 more rows in the original file)

**Sheet: Partner minimums**

| Partner minimum hours: current outline, as taught, and new plan |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Wingohocking State: Attachment A of TA-2022-017, hours as taught in every section. Ashbourne: condition 2 of memorandum 24-061. |   |   |   |   |   |   |   |   |   |
| Working document for the department. It shows past shortfalls that the packet mentions only briefly. |   |   |   |   |   |   |   |   |   |
| Course | Topic | Partner | Minimum | Current outline | New plan | New plan spare | Lowest as taught | Section-terms below minimum | Section-terms logged |
| CSC 111 | Selection and repetition | Wingohocking | 12 | 16 | 17 | 5 | 14 | 0 | 10 |
| CSC 111 | Functions and decomposition | Wingohocking | 8 | 9 | 12 | 4 | 9 | 0 | 10 |
| CSC 111 | Strings, lists and other collections | Wingohocking | 8 | 13 | 16 | 8 | 12 | 0 | 10 |
| CSC 112 | Classes, inheritance, polymorphism and interfaces | Wingohocking | 16 | 20 | 18 | 2 | 19 | 0 | 12 |
| CSC 112 | Arrays and collection classes | Wingohocking | 8 | 11 | 11 | 3 | 10 | 0 | 12 |
| CSC 112 | Recursion | Wingohocking | 6 | 6 | 9 | 3 | 0 | 8 | 12 |
| CSC 112 | Exceptions and files | Wingohocking | 3 | 5 | 4 | 1 | 3 | 0 | 12 |
| CSC 112 | Event-driven programming and graphical interfaces | Ashbourne | 8 | 9 | 8 | 0 | 3 | 4 | 12 |
| CSC 211 | Algorithm analysis | Wingohocking | 4 | 5 | 5 | 1 | 5 | 0 | 8 |
| CSC 211 | Linked lists, stacks and queues | Wingohocking | 12 | 15 | 13 | 1 | 15 | 0 | 8 |
| CSC 211 | Trees, including balanced trees | Wingohocking | 11 | 13 | 13 | 2 | 9 | 2 | 8 |
| CSC 211 | Heaps | Wingohocking | 3 | 4 | 4 | 1 | 3 | 0 | 8 |
| CSC 211 | Hash tables | Wingohocking | 5 | 5 | 6 | 1 | 3 | 8 | 8 |
| CSC 211 | Graphs | Wingohocking | 6 | 6 | 7 | 1 | 0 | 8 | 8 |
| CSC 211 | Sorting, including merge sort and quicksort | Wingohocking | 5 | 8 | 7 | 2 | 8 | 0 | 8 |
| A lost evening is three hours, more than the spare in most rows. The outlines therefore require a cancelled class to be made up on a make-up date named in the syllabus. |   |   |   |   |   |   |   |   |   |

**Sheet: Grading weights**

| What counts toward the grade, old and new |   |   |   |   |   |
|---|---|---|---|---|---|
| Wingohocking section 3.2: at least 50% of the grade in every section must come from supervised work. Supervised here means skill checks, midterm and final. |   |   |   |   |   |
| CSC 111 |   |   |   |   |   |
| Component | Old weight | New weight | Change | Supervised? | Change of outline |
| Homework | 0.3 | 0.15 | -0.15 | No | Changed |
| Labs | 0.2 | 0.2 | 0 | No | None |
| Skill checks | 0 | 0.15 | 0.15 | Yes | Changed |
| Midterm | 0.2 | 0.2 | 0 | Yes | None |
| Final examination | 0.3 | 0.3 | 0 | Yes | None |
| Total | 1 | 1 |   |   |   |
| Supervised share | 0.5 | 0.65 | 0.15 | Minimum 50% |   |
| CSC 112 |   |   |   |   |   |
| Component | Old weight | New weight | Change | Supervised? | Change of outline |
| Homework and project | 0.15 | 0.15 | 0 | No | None |
| Labs | 0.25 | 0.2 | -0.05 | No | Changed |
| Skill checks | 0 | 0.15 | 0.15 | Yes | Changed |
| Midterm | 0.25 | 0.2 | -0.05 | Yes | Changed |
| Final examination | 0.35 | 0.3 | -0.05 | Yes | Changed |
| Total | 1 | 1 |   |   |   |
| Supervised share | 0.6 | 0.65 | 0.05 | Minimum 50% |   |
| CSC 211 |   |   |   |   |   |
| Component | Old weight | New weight | Change | Supervised? | Change of outline |
| Homework | 0.2 | 0.15 | -0.05 | No | Changed |
| Labs | 0.15 | 0.15 | 0 | No | None |
| Skill checks | 0 | 0.15 | 0.15 | Yes | Changed |
| Midterm | 0.25 | 0.2 | -0.05 | Yes | Changed |
| Final examination | 0.4 | 0.35 | -0.05 | Yes | Changed |
| Total | 1 | 1 |   |   |   |
| Supervised share | 0.65 | 0.7 | 0.05 | Minimum 50% |   |
| As posted to CSC 112 students, Spring 2024 to Spring 2026 (the same every term) |   |   |   |   |   |
| Component | In person | Online (W1) | Difference | W1: how taken |   |
| Homework | 0.15 | 0.45 | 0.3 | At home |   |
| Labs | 0.25 | 0.25 | 0 | At home |   |
| Midterm | 0.25 | 0.15 | -0.1 | Take-home, open book |   |
| Final examination | 0.35 | 0.15 | -0.2 | Testing Center, common form |   |
| Supervised share | 0.6 | 0.15 | -0.45 | Minimum 50% |   |

**Sheet: CSC 211 results**

| Who fails CSC 211, and what they have in common |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| DFW = grades D, F and W as a share of attempts, the way the Institute reports it. All attempts unless a row says first attempts. Every count is a live formula on the "Data 211" sheet. |   |   |   |   |   |   |   |   |   |
| 1. By term (matches the table circulated on June 25), with the online route split out |   |   |   |   |   |   |   |   |   |
|   | Attempts | DFW | DFW rate | Mean final exam | From online 112 | Online route DFW | In-person and other DFW | Chart data |   |
| 2021FA | 35 | 12 | 0.3429 | 67.4857 | 0 | - | 0.3429 | In person, Java first | 0.2 |
| 2022SP | 44 | 8 | 0.1818 | 71.9762 | 0 | - | 0.1818 | In person, Python first | 0.1875 |
| 2022FA | 44 | 13 | 0.2955 | 67.25 | 0 | - | 0.2955 | Online, Java first | 0.65 |
| 2023SP | 37 | 11 | 0.2973 | 68.9429 | 0 | - | 0.2973 | Online, Python first | 0.662 |
| 2023FA | 37 | 7 | 0.1892 | 68.2222 | 0 | - | 0.1892 |   |   |
| 2024SP | 44 | 13 | 0.2955 | 69.3902 | 0 | - | 0.2955 |   |   |
| 2024FA | 40 | 12 | 0.3 | 63.641 | 0.375 | 0.5333 | 0.16 |   |   |
| 2025SP | 53 | 20 | 0.3774 | 66.5 | 0.4151 | 0.6818 | 0.1613 |   |   |
| 2025FA | 44 | 22 | 0.5 | 62.8537 | 0.5455 | 0.7083 | 0.25 |   |   |
| 2026SP | 58 | 27 | 0.4655 | 65.32 | 0.569 | 0.6667 | 0.2 |   |   |
| Before Fall 2024 | 241 | 64 | 0.2656 | 68.9185 |   |   |   |   |   |
| Fall 2024 on | 195 | 81 | 0.4154 | 64.7222 |   |   |   |   |   |
| 2. Since Fall 2024: by how the student took CSC 112 |   |   |   |   |   |   |   |   |   |
|   | Attempts | DFW | DFW rate | Mean final exam |   |   |   |   |   |
| In person, all sections | 101 | 19 | 0.1881 | 71.8866 |   |   |   |   |   |
| Section 01 | 41 | 12 | 0.2927 | 70.1053 |   |   |   |   |   |
| Section 02 | 43 | 5 | 0.1163 | 74.093 |   |   |   |   |   |
| Section 03 (last offered Fall 2023) | 17 | 2 | 0.1176 | 70.1875 |   |   |   |   |   |
| Online (W1) | 94 | 62 | 0.6596 | 56.3494 |   |   |   |   |   |
| In person, first attempts only | 88 | 14 | 0.1591 | 72.8118 |   |   |   |   |   |
| Online (W1), first attempts only | 75 | 49 | 0.6533 | 56 |   |   |   |   |   |
| 3. Since Fall 2024: first language within each route (the test of the Java proposal) |   |   |   |   |   |   |   |   |   |
|   | Attempts | DFW | DFW rate | Mean final exam |   |   |   |   |   |
| In person, Java in CSC 111 | 45 | 9 | 0.2 | 71.5227 |   |   |   |   |   |
| In person, Python in CSC 111 | 48 | 9 | 0.1875 | 73.5556 |   |   |   |   |   |
| In person, no CSC 111 record | 8 | 1 | 0.125 | 64.5 |   |   |   |   |   |
| Online, Java in CSC 111 | 20 | 13 | 0.65 | 56.4706 |   |   |   |   |   |
| Online, Python in CSC 111 | 71 | 47 | 0.662 | 56.8413 |   |   |   |   |   |
| Online, no CSC 111 record | 3 | 2 | 0.6667 | 45.3333 |   |   |   |   |   |
| All routes, Java in CSC 111 | 65 | 22 | 0.3385 | 67.3279 |   |   |   |   |   |
| All routes, Python in CSC 111 | 119 | 56 | 0.4706 | 63.8056 |   |   |   |   |   |
| Share of Java attempts that came from online 112 | 65 | 20 | 0.3077 |   |   |   |   |   |   |
| Share of Python attempts that came from online 112 | 119 | 71 | 0.5966 |   |   |   |   |   |   |
| The last two rows count attempts from online 112 in the third column, not DFW. They show why Python looks worse overall: more of those students came through W1. |   |   |   |   |   |   |   |   |   |
| 4. Since Fall 2024: MAT 140 before or alongside, within each route |   |   |   |   |   |   |   |   |   |
|   | Attempts | DFW | DFW rate | Mean final exam |   |   |   |   |   |
| All routes, prior | 134 | 51 | 0.3806 | 66.8455 |   |   |   |   |   |
| All routes, concurrent | 61 | 30 | 0.4918 | 60.1404 |   |   |   |   |   |
| In person, prior | 75 | 13 | 0.1733 | 73.2778 |   |   |   |   |   |
| In person, concurrent | 26 | 6 | 0.2308 | 67.88 |   |   |   |   |   |
| Online, prior | 59 | 38 | 0.6441 | 57.7647 |   |   |   |   |   |
| Online, concurrent | 35 | 24 | 0.6857 | 54.0938 |   |   |   |   |   |
| Gap, all routes (points) | 11.1206 |   |   |   |   |   |   |   |   |
| Gap with the mix of routes held equal (points) | 4.9825 |   |   |   |   |   |   |   |   |
| 5. How sure are we? |   |   |   |   |   |   |   |   |   |
| Online against in person, since Fall 2024, counting each student once (first attempts, 49 of 75 against 14 of 88): the chance of a gap this size by luck alone is far below 1 in a million (Fisher exact test). |   |   |   |   |   |   |   |   |   |
| Python against Java within the in-person route: no detectable difference (Fisher exact p = 1.0). With 45 and 48 attempts a difference of a few points could be hidden, a large one could not. |   |   |   |   |   |   |   |   |   |
| First attempts, allowing for CSC 111 final score, language, MAT 140 timing and part-time status together (logistic regression, n = 154): online route odds ratio 5.8 (p &lt; 0.001), Python 1.5 (p = 0.38), concurrent MAT 140 1.5 (p = 0.36). |   |   |   |   |   |   |   |   |   |
| Students choose their section, so this is not an experiment. They did enter CSC 112 equally prepared: see table 4 on the "CSC 112 results" sheet. |   |   |   |   |   |   |   |   |   |
| Section 02 students also did better before Fall 2024, when no coverage was logged. Its advantage is the teaching as a whole, not only the extra recursion hours. |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: CSC 112 results**

| CSC 112: same exam, different results |   |   |   |   |
|---|---|---|---|---|
| The final is one common form, proctored for every section. Section 01 and 02 are in person, W1 is online. Fall 2024 to Spring 2026 pooled (four terms). |   |   |   |   |
| 1. Final exam, percent correct by topic |   |   |   |   |
| Topic | Items | Section 01 | Section 02 | Online (W1) |
| B1  Java syntax: types, declarations, control, methods | 4 | 0.8774 | 0.8564 | 0.6868 |
| B2  One- and two-dimensional arrays | 4 | 0.8443 | 0.7872 | 0.6605 |
| B3  Classes, objects, encapsulation | 5 | 0.8113 | 0.7957 | 0.6105 |
| B4  Inheritance, polymorphism, interfaces | 5 | 0.7698 | 0.7532 | 0.5768 |
| B5  Exceptions and file I/O | 2 | 0.7453 | 0.7553 | 0.5632 |
| B6  Graphical user interfaces and event handling (JavaFX) | 2 | 0.7547 | 0.6064 | 0.5842 |
| B7  ArrayList and generics | 2 | 0.783 | 0.734 | 0.5158 |
| B8  Searching and simple sorting (linear, binary; selection, insertion) | 2 | 0.8774 | 0.8617 | 0.7053 |
| B9  Recursion | 4 | 0.4623 | 0.7128 | 0.3526 |
| Hours of recursion taught (outline 6) |   | 0 to 2 | 9 | 0 to 1 |
| Hours of JavaFX taught (outline 9) |   | 9 to 10 | 3 to 4 | 12 to 13 |
| Source: pooled correct answers over pooled students tested, file 07. Hours from the "As taught" sheet. |   |   |   |   |
| 2. Grades and the common final, Spring 2024 to Spring 2026 |   |   |   |   |
|   | In person | Online (W1) | Difference |   |
| Attempts | 124 | 123 | -1 |   |
| Completed (not withdrawn) | 117 | 120 | 3 |   |
| A or B, share of attempts | 0.4597 | 0.9268 | 0.4672 |   |
| DFW, share of attempts | 0.121 | 0.0244 | -0.0966 |   |
| Homework average, completers | 89.8974 | 94.3333 | 4.4359 |   |
| Lab average, completers | 87.0513 | 92.4083 | 5.3571 |   |
| Midterm (online form is take-home, open book), completers | 71.6923 | 85.8917 | 14.1994 |   |
| Common final examination, completers | 77.1795 | 57.9833 | -19.1962 |   |
| Already at 70 (a C) before sitting the final | 0 | 120 | 120 |   |
| as a share of completers | 0 | 1 | 1 |   |
| 3. If online students had been graded like everyone else |   |   |   |   |
| Online completers | Number | Below 70 (no C) | Share |   |
| Weights as posted (45/25/15/15) | 120 | 0 | 0 |   |
| Outline weights (15/25/25/35), take-home midterm kept | 120 | 8 | 0.0667 |   |
| Outline weights, supervised final standing in for the take-home midterm | 120 | 50 | 0.4167 |   |
| The last row is the best estimate of what a supervised midterm would show. It is an estimate: students would also have studied differently. |   |   |   |   |
| 4. Were online students weaker to begin with? CSC 111 final exam score of first-time CSC 112 students |   |   |   |   |
|   | In person | Online (W1) | Difference |   |
| Mean CSC 111 final | 76.9823 | 76.1207 | -0.8616 |   |
| Students with a CSC 111 record | 113 | 116 | 3 |   |
| 5. Does Java in CSC 111 help in CSC 112? In-person sections, Spring 2024 to Spring 2026 (Institutional Research, May 2026) |   |   |   |   |
| Exam and topic | Java first, % correct (n = 16) | Python first, % correct (n = 95) | Python minus Java |   |
| Midterm: Java syntax: types, declarations, control, methods | 80.1 | 71.5 | -8.6 |   |
| Midterm: One- and two-dimensional arrays | 75 | 73.1 | -1.9 |   |
| Midterm: Classes, objects, encapsulation | 68.5 | 68.4 | -0.1 |   |
| Midterm: Mean score, whole exam | 74.2 | 71.1 | -3.1 |   |
| Final: Java syntax: types, declarations, control, methods | 84.3 | 84.8 | 0.5 |   |
| Final: One- and two-dimensional arrays | 79.9 | 79.3 | -0.6 |   |
| Final: Classes, objects, encapsulation | 79.4 | 80.6 | 1.2 |   |
| Final: Inheritance, polymorphism, interfaces | 73.4 | 76.2 | 2.8 |   |
| Final: ArrayList, searching and sorting | 77.2 | 78.6 | 1.4 |   |
| Final: Recursion | 61.7 | 63 | 1.3 |   |
| Final: Mean score, whole exam | 76.1 | 77.2 | 1.1 |   |
| Java-first students are 8.6 points ahead on Java syntax at the midterm. By the final they are level. |   |   |   |   |

**Sheet: As taught**

| Hours as taught, from the weekly coverage logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lecture plus lab, summed by topic code. Section totals of 67 are terms with a cancelled evening that was not made up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSC 111 logging began in Fall 2025. There are no logs before Fall 2024 for the other two courses. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSC 111 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Topic (old outline wording) | Outline | 2025FA 01 | 2025FA 02 | 2025FA 03 | 2025FA 04 | 2025FA 05 | 2026SP 01 | 2026SP 02 | 2026SP 03 | 2026SP 04 | 2026SP 05 |   |   |
| A1 | History of computing, careers, office applications and file management | 4 | 3 | 3 | 4 | 4 | 4 | 3 | 4 | 4 | 6 | 3 |   |   |
| A2 | Number systems: binary, hexadecimal, two's complement, floating point | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |
| A3 | Variables, types, expressions, console I/O | 7 | 7 | 8 | 7 | 7 | 6 | 7 | 6 | 9 | 6 | 9 |   |   |
| A4 | Selection | 7 | 6 | 7 | 7 | 9 | 7 | 8 | 6 | 7 | 7 | 6 |   |   |
| A5 | Repetition | 9 | 8 | 7 | 8 | 8 | 9 | 8 | 10 | 9 | 10 | 9 |   |   |
| A6 | Functions and decomposition | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |   |   |
| A7 | Strings and lists | 8 | 9 | 10 | 8 | 8 | 8 | 8 | 8 | 7 | 8 | 9 |   |   |
| A8 | Dictionaries and text files | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |
| A9 | Turtle graphics and end-of-term project | 6 | 8 | 6 | 7 | 5 | 7 | 7 | 7 | 5 | 4 | 5 |   |   |
| A10 | Introduction to classes and objects | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |   |
| A11 | Review and in-term examinations | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |   |   |
|   | Total | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 |   |   |
| CSC 112 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Topic (old outline wording) | Outline | 2024FA 01 | 2024FA 02 | 2024FA W1 | 2025SP 01 | 2025SP 02 | 2025SP W1 | 2025FA 01 | 2025FA 02 | 2025FA W1 | 2026SP 01 | 2026SP 02 | 2026SP W1 |
| B1 | Java syntax: types, declarations, control, methods | 8 | 13 | 12 | 12 | 12 | 12 | 12 | 13 | 12 | 11 | 14 | 11 | 11 |
| B2 | One- and two-dimensional arrays | 7 | 8 | 7 | 8 | 8 | 7 | 8 | 7 | 7 | 8 | 8 | 7 | 8 |
| B3 | Classes, objects, encapsulation | 10 | 11 | 10 | 11 | 11 | 10 | 11 | 11 | 10 | 11 | 10 | 10 | 11 |
| B4 | Inheritance, polymorphism, interfaces | 10 | 10 | 10 | 9 | 10 | 9 | 9 | 10 | 10 | 9 | 10 | 9 | 9 |
| B5 | Exceptions and file I/O | 5 | 4 | 3 | 5 | 4 | 3 | 5 | 4 | 3 | 5 | 4 | 3 | 5 |
| B6 | Graphical user interfaces and event handling (JavaFX) | 9 | 9 | 3 | 12 | 9 | 4 | 12 | 10 | 3 | 13 | 9 | 3 | 13 |
| B7 | ArrayList and generics | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 4 |
| B8 | Searching and simple sorting (linear, binary; selection, insertion) | 5 | 4 | 5 | 4 | 4 | 5 | 4 | 4 | 5 | 4 | 3 | 5 | 4 |
| B9 | Recursion | 6 | 2 | 9 | 0 | 0 | 9 | 1 | 2 | 9 | 0 | 1 | 9 | 1 |
| B10 | Review and in-term examinations | 6 | 6 | 7 | 5 | 5 | 7 | 4 | 6 | 7 | 5 | 5 | 6 | 4 |
|   | Total | 70 | 70 | 70 | 70 | 67 | 70 | 70 | 70 | 70 | 70 | 67 | 67 | 70 |
| CSC 211 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Topic (old outline wording) | Outline | 2024FA 01 | 2024FA 02 | 2025SP 01 | 2025SP 02 | 2025FA 01 | 2025FA 02 | 2026SP 01 | 2026SP 02 |   |   |   |   |
| C1 | Review of Java and object-oriented programming | 5 | 9 | 8 | 10 | 8 | 10 | 8 | 11 | 9 |   |   |   |   |
| C2 | Algorithm analysis and Big-O notation | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |   |   |
| C3 | Linked lists | 8 | 9 | 8 | 9 | 8 | 9 | 8 | 9 | 8 |   |   |   |   |
| C4 | Stacks and queues | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |   |   |   |   |
| C5 | Recursion review | 3 | 7 | 6 | 8 | 7 | 8 | 7 | 9 | 8 |   |   |   |   |
| C6 | Sorting: selection, insertion, merge, quick | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |   |   |   |
| C7 | Binary trees, traversal, binary search trees | 9 | 10 | 10 | 10 | 10 | 10 | 10 | 9 | 10 |   |   |   |   |
| C8 | Balanced trees (AVL) | 4 | 1 | 2 | 0 | 1 | 1 | 2 | 0 | 1 |   |   |   |   |
| C9 | Heaps and priority queues | 4 | 3 | 4 | 3 | 4 | 3 | 4 | 3 | 4 |   |   |   |   |
| C10 | Hash tables | 5 | 3 | 4 | 3 | 4 | 3 | 4 | 3 | 4 |   |   |   |   |
| C11 | Graphs: representation, BFS, DFS, shortest path | 6 | 2 | 2 | 0 | 0 | 0 | 1 | 0 | 0 |   |   |   |   |
| C12 | Review and in-term examinations | 6 | 6 | 6 | 4 | 5 | 6 | 6 | 6 | 6 |   |   |   |   |
|   | Total | 70 | 70 | 70 | 67 | 67 | 70 | 70 | 70 | 70 |   |   |   |   |
|   | Hours spent re-teaching CSC 112 material (C1 + C5) | 8 | 16 | 14 | 18 | 15 | 18 | 15 | 20 | 17 |   |   |   |   |
| Partner topic groups, as taught (used by the Partner minimums sheet) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | CSC 111: Selection and repetition | 12 | 14 | 14 | 15 | 17 | 16 | 16 | 16 | 16 | 17 | 15 |   |   |
|   | CSC 111: Functions and decomposition | 8 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |   |   |
|   | CSC 111: Strings, lists and other collections | 8 | 14 | 15 | 13 | 13 | 13 | 13 | 13 | 12 | 13 | 14 |   |   |
|   | CSC 112: Classes, inheritance, polymorphism and interfaces | 16 | 21 | 20 | 20 | 21 | 19 | 20 | 21 | 20 | 20 | 20 | 19 | 20 |
|   | CSC 112: Arrays and collection classes | 8 | 11 | 11 | 12 | 12 | 11 | 12 | 10 | 11 | 12 | 11 | 11 | 12 |
|   | CSC 112: Recursion | 6 | 2 | 9 | 0 | 0 | 9 | 1 | 2 | 9 | 0 | 1 | 9 | 1 |
|   | CSC 112: Exceptions and files | 3 | 4 | 3 | 5 | 4 | 3 | 5 | 4 | 3 | 5 | 4 | 3 | 5 |
|   | CSC 112: Event-driven programming and graphical interfaces | 8 | 9 | 3 | 12 | 9 | 4 | 12 | 10 | 3 | 13 | 9 | 3 | 13 |
|   | CSC 211: Algorithm analysis | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |   |   |   |
|   | CSC 211: Linked lists, stacks and queues | 12 | 16 | 15 | 16 | 15 | 16 | 15 | 16 | 15 |   |   |   |   |
|   | CSC 211: Trees, including balanced trees | 11 | 11 | 12 | 10 | 11 | 11 | 12 | 9 | 11 |   |   |   |   |
|   | CSC 211: Heaps | 3 | 3 | 4 | 3 | 4 | 3 | 4 | 3 | 4 |   |   |   |   |
|   | CSC 211: Hash tables | 5 | 3 | 4 | 3 | 4 | 3 | 4 | 3 | 4 |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Testing Center**

| Online CSC 112: does every student have a seat? |   |   |   |   |   |
|---|---|---|---|---|---|
| One online section, cap 28. Two-hour seats open to the department in Fall 2026 and Spring 2027, and expected for 2027-28. In-person sections test in their own lab. |   |   |   |   |   |
| Week | Seats open | New plan (Fall 2027) | Seats needed | Seats left | Note |
| 1 | 60 |   | 0 | 60 |   |
| 2 | 60 |   | 0 | 60 |   |
| 3 | 48 |   | 0 | 48 |   |
| 4 | 36 | Skill check 1 | 28 | 8 |   |
| 5 | 36 |   | 0 | 36 |   |
| 6 | 36 | Midterm | 28 | 8 |   |
| 7 | 0 |   | 0 | 0 | Closed: practical nursing |
| 8 | 0 |   | 0 | 0 | Closed: practical nursing |
| 9 | 36 | Skill check 2 | 28 | 8 |   |
| 10 | 20 |   | 0 | 20 | Accounting midterms: too few for a whole section |
| 11 | 36 |   | 0 | 36 |   |
| 12 | 32 | Skill check 3 | 28 | 4 |   |
| 13 | 0 |   | 0 | 0 | Closed: refrigerant certification |
| 14 | 16 |   | 0 | 16 | Make-up seats only |
| 15 | 48 | Final | 28 | 20 |   |
| Fall 2026 and Spring 2027 under the current outline: midterm in week 6, final in week 15, 28 seats each. |   |   |   |   |   |

… (4 more sheets in the original file: Dates, Board and budget, Data 211, Data 112)
