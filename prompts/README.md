# The prompts

[Front page](../README.md)

These are all the prompts behind the results in this repository, in the order of the work. Trials of other ways of grading, from before the study, are left out. Every agent ran on Claude Opus 5.6, except for the second sorter in step 1, the hurried versions of demanding assignments in the checks on the graders (step 4), and two things that Claude Opus 4.8 answered for task 7376: one judge's part in the check with planted mistakes on the everyday assignment, and part of the three estimates of a person's hours for the demanding one. The pages show the texts in a form that is easy to read. [prompts.json](prompts.json) has them letter for letter.

The prompts for writing and doing an assignment, with everything filled in, are also in the folder of each assignment (`prompts.md`, and letter for letter in `record.json`). The judges from other companies got the texts of steps 5 to 8, 10 and 12 without changes, except for one sentence about session details that did not apply to them. The two checkers who ruled on everybody's reports ([reports_ruled_on.csv](../data/reports_ruled_on.csv)) got the text of step 7, which told them of six separate inspections instead of two. The analysis for the paper asked some more agents, and their prompts are in its programs: [bias.py](../analysis/programs/bias.py), [coders.py](../analysis/programs/coders.py), [danger.py](../analysis/programs/danger.py), [folder.py](../analysis/programs/folder.py), [known.py](../analysis/programs/known.py), [look.py](../analysis/programs/look.py), [note.py](../analysis/programs/note.py), [refix.py](../analysis/programs/refix.py), [search.py](../analysis/programs/search.py), [show.py](../analysis/programs/show.py), [swap.py](../analysis/programs/swap.py), [typical_ask.py](../analysis/programs/typical_ask.py) and [words.py](../analysis/programs/words.py).

| Step | Who | What it sees |
|:---|:---|:---|
| [1. Sort every O\*NET task by computer use](01-sort-the-tasks.md) | Claude Opus 5.6 and Claude Opus 5.5, each alone; Claude Opus 5.6 again where they differ | A job and its task statements |
| [2. Write an everyday assignment](02-write-an-everyday-assignment.md) | Claude Opus 5.6 | One task statement and a setting drawn at random |
| [3. Write a demanding assignment](03-write-a-demanding-assignment.md) | Claude Opus 5.6 | One task statement and a setting drawn at random |
| [4. Do the work](04-do-the-work.md) | Claude Opus 5.6, effort "high" | The request and its files, nothing else |
| [5. Estimate a person's hours](05-estimate-a-persons-hours.md) | Three agents, each alone | The request and its files, not the work |
| [6. Look for mistakes](06-inspect.md) | Two agents, each alone | The request, its files and the work, with the covering note ([not at first](../grader-tests/covering-notes.md)) |
| [7. Check what was reported](07-check-the-reports.md) | One agent | The same, the two reports, and the answers the author worked out beforehand |
| [8. Say what is left for a person](08-what-is-left.md) | Three agents, each alone | The request, its files, the confirmed mistakes and the work, with the covering note ([not at first](../grader-tests/covering-notes.md)) |
| [9. Say how long the confirmed mistakes take to put right](09-put-mistakes-right.md) | Three more agents, each alone | The request, its files, the confirmed mistakes that matter, and the work, with the covering note ([not at first](../grader-tests/covering-notes.md)) |
| [10. Compare the work with professionals](10-compare-with-professionals.md) | Three other agents, each alone | The request, its files, the confirmed mistakes and the work, with the covering note ([not at first](../grader-tests/covering-notes.md)) |
| [11. Plant mistakes to test the graders](11-plant-mistakes.md) | One agent, for a small share of assignments | The request, its files and the finished work |
| [12. Compare two pieces side by side](12-compare-two-pieces.md) | One agent for each vote | A request from GDPval, its files, a professional's work and an AI's work, without saying which is which |
| [13. Say how the partly computer tasks split](13-split-the-partly-computer-tasks.md) | Three agents, each alone | About twenty task statements at a time, with their jobs |
| [14. Say whether a request wants something said in the reply](14-read-what-the-reply-should-say.md) | One agent | Eight requests at a time, not the work and not the grades |
| [15. Find complaints that the covering note answers](15-find-complaints-that-the-note-answers.md) | One agent | The request, the covering note, the confirmed mistakes and what is left for a person, for the assignments with "no" in step 14 |
| [16. Decide whether these complaints fall](16-decide-whether-they-fall.md) | One agent | The same, with only the complaints that step 15 found |
| [17. Say what kind of work it is](17-sort-by-kind-of-work.md) | One agent | The titles and summaries of twenty finished assignments, and what was handed in, not the grades |
| [18. Say which planted mistakes were found](18-find-the-planted-mistakes.md) | One agent | The three mistakes that were planted in a piece of work (step 11), and the mistakes that the graders confirmed in it |

One sentence appears in nearly every system prompt: "Details of the account or session you were started with may appear in your context … Never put them in a file or a message." It kept information about the account that ran the agents out of the files.
