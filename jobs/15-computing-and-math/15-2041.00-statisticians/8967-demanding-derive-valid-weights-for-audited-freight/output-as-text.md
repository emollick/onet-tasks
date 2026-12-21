# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Audit\_weights\_methods\_note.docx

[Open the file](output/Audit_weights_methods_note.docx) · Word document, 368 KB

**We estimate that carriers overcharged \$128,000 in September, give or take \$40,000.** Every audited invoice now has a weight that reflects how it came to be audited, and the proof is in this note. ME-03 should be retired. Tested on W24, where every answer is known, it came out 26% too high for a month worked like September.

|              | **Answer**                                                                                             | **What to do**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------|--------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Donna**    | **Use \$128,000, with a range of \$89,000 to \$181,000.** Lean on the low end and not on the high end. | The formula margin is ±\$39,500, but do not call it 95%. In replays of W24 it held the true total 91% of the time, and almost every miss was a true total above the range. \$181,000 is the high end that brings that to 95%. Do not show this next to August’s \$158,220: ME-03 would have given \$151,600 for September, so most of the drop is the change of formula.                                                                                                                                                                                                                                        |
| **Otis**     | **No to closing on the margin. Yes to closing on a count**, with a limit of 160.                       | Closing on the margin stops early mainly when the number happens to be low. In replays only 6% of weeks closed by 160, and those came out 21% too low. The average week would need 287 invoices. For a count: write it in the log before the list opens, and close at the count or at 160, whichever comes first. At a count of 20 you save about 9 invoices (1.7 hours) in an average week, and the usual margin goes from 63% to 64% of the estimate. Getting to half takes a count of about 40, or some 335 invoices, twice what the desk can do. The month already does better than half: 31% in September. |
| **Svetlana** | **Change them.** Top up every client to eight, whatever turns up.                                      | The W37 results are sound and are in the estimate. But follow-ups go where something was already found. Eight for everyone costs 35 extra audits a week, not 42, and cuts the error for the eight smallest clients by 39%, not 14%. The firm’s margin is about the same. With no spare hours, close the list at 125 and top up to eight: 186 audits a week against 181 now.                                                                                                                                                                                                                                     |
| **Henry**    | **Please do not write “no overcharges in September” for Fox Valley.**                                  | The desk audited 16 of their 114 invoices. Write: “We audited 16 of your 114 September invoices by hand and found no overcharges in them.” The other 98 could hold up to \$3,100. Kankakee Valve, Lakeview Pet and St. Charles Scientific need the same wording. The workbook has a number, a margin and wording for every client. Five have too few overcharges to print a margin as if it were firm.                                                                                                                                                                                                          |

| **September by batch**          | **Audited** | **Estimate**  | **Formula margin** | **Found by the desk** |
|---------------------------------|-------------|---------------|--------------------|-----------------------|
| W36, list of 160                | 177         | \$41,400      | ±\$19,300          | \$5,457               |
| W37, list of 160 and follow-ups | 225         | \$26,800      | ±\$19,000          | \$4,030               |
| W38, list cut short at 97       | 122         | \$39,300      | ±\$25,900          | \$5,248               |
| W39, closed at 20th overcharge  | 144         | \$20,800      | ±\$12,600          | \$1,999               |
| **September**                   | **668**     | **\$128,400** | **±\$39,500**      | **\$16,734**          |

**Fatima, two decisions for you:** retire ME-03 in favor of section 2, and make the AP-114 changes in section 8. Section 9 lists what the numbers rest on.

#### 1. How an invoice comes to be audited

Take one batch. The only thing left to chance is the random number. Everything else about an invoice, including whether it was overcharged, is fixed before the numbers are drawn.

| **Symbol**       | **Meaning**                                                                  |
|------------------|------------------------------------------------------------------------------|
| *bi*             | billed amount of invoice *i*                                                 |
| *vi*             | its overcharge; zero if there is none or if it was underbilled (AP-114, 6.2) |
| *ai*             | audit base: *bi* or \$75 if larger, doubled for EXP. So *vi* ≤ *bi* ≤ *ai*   |
| *ui*             | random number, uniform on (0, 1), independent across invoices                |
| *si* = *ai*/*ui* | score                                                                        |
| *V* = Σ *vi*     | what we want: total overcharge of a batch, or of one client in it            |

Scores are treated as all different. Two-decimal rounding does give a few ties in the register, but none at a cut-off. “The others” always means every invoice in the batch except *i*, and the *r*th highest of a group with fewer than *r* members is taken as 0.

The four September batches closed in three different ways. The audit results were checked against the register line by line. Every list was worked in score order without a gap, and every top-up and follow-up was the one the procedure calls for.

| **Batch** | **List closed**                    | **Then**                                   | **Audited** |
|-----------|------------------------------------|--------------------------------------------|-------------|
| W36       | at 160                             | top-ups to four                            | 177         |
| W37       | at 160                             | top-ups to four, then follow-ups to twelve | 225         |
| W38       | at 97, when the rate system failed | top-ups to four                            | 122         |
| W39       | at the 20th overcharge, no. 127    | top-ups to four                            | 144         |

#### 2. The result

**Each audited invoice has a cut-off: the score it had to beat to be audited, given every other invoice’s score. Its weight is the cut-off divided by its audit base, and never less than 1.** In symbols, with cut-off *ci*,

(picture: p_i=\min\left(1,\frac{a_i}{c_i}\right),\qquad w_i=\frac{1}{p_i}=\max\left(1,\frac{c_i}{a_i}\right),\qquad \widehat V=\sum\_{\text{audited}} w_i v_i .)

The cut-offs are read straight off the register. *T* is the list cut-off for the batch.

| **Rule**                                                                  | **List cut-off *T***                         | **Cut-off for an invoice**                                                     |
|---------------------------------------------------------------------------|----------------------------------------------|--------------------------------------------------------------------------------|
| List of fixed length (W36, W37)                                           | score of no. 161                             | the lower of *T* and the client’s 5th highest score                            |
| List stopped by an outage (W38)                                           | score of no. 98                              | same                                                                           |
| List closed at the 20th overcharge (W39)                                  | score of the 20th overcharge itself, no. 127 | same; an invoice that does not beat its own cut-off has weight 0               |
| Follow-ups (W37), client with an overcharge on the list or in the top-ups | score of no. 161                             | the lower of *T* and the client’s 13th highest score, with one exception below |

Three points are easy to miss.

- **The client’s 5th highest score counts even when no top-up was made.** Bluff City had exactly four invoices on the W36 list. Any invoice of theirs would have been topped up if it had been in their top four, so their cut-off is their own 5th score and not no. 161.
- **The exception for follow-ups.** If a client has only one overcharge on the list or in the top-ups, that invoice set off the follow-ups itself. Nothing would have sent the desk deeper to look for it, so it keeps the standard cut-off. The client’s other invoices get the lower one.
- **The closing invoice in W39 carries no weight.** It marks where the list ended. Counting it as well would put the estimate about 4% too high on average.

Worked examples from September:

| **Invoice**    | **How audited**                                  | **Cut-off**               | **Audit base** | **Weight** |
|----------------|--------------------------------------------------|---------------------------|----------------|------------|
| KX4412062, W36 | list, Great Lakes                                | 10,143.40 (no. 161)       | \$1,920.18     | 5.2825     |
| KX4420894, W37 | list, Cicero’s only overcharge before follow-ups | 7,283.32 (Cicero’s 5th)   | \$1,241.72     | 5.8655     |
| KX4416435, W37 | follow-up, Cicero                                | 3,993.31 (Cicero’s 13th)  | \$1,789.99     | 2.2310     |
| KX4429818, W39 | top-up, DuPage, expedited                        | 6,325.84 (DuPage’s 5th)   | \$517.94       | 12.2135    |
| KX4428616, W39 | list, 20th overcharge                            | 11,928.42 (its own score) | \$386.97       | 0          |

The margin is 1.96 × the square root of the estimated variance, where

(picture: \widehat{\mathrm{Var}}=\sum\_{\text{audited}} v_i^2\\w_i(w_i-1)\\+\\F .)

*F* is zero except in a batch with follow-ups, where it is the pair term proved in section 4. Batches have independent random numbers, so their variances add. A client’s figure uses the same weights on that client’s invoices alone, so the client estimates add exactly to the firm’s.

#### 3. Proof that the estimate is right on average

##### Step 1. One invoice, given its cut-off

**Lemma 1.** Suppose that, with every other score held fixed, there is a number *ci* ≥ 0 that does not depend on *ui*, such that invoice *i* is in the weighted set *S* exactly when *si* \> *ci*. Let *wi* = 1/*pi* if *i* ∈ *S* and *wi* = 0 if not, with *pi* = min(1, *ai*/*ci*), and *pi* = 1 if *ci* = 0. Then E\[*wi* \| others\] = 1.

*Proof.* If *ci* = 0, then *si* \> 0 always, so *wi* = 1. If *ci* \> 0,

(picture: \Pr(i\in S\mid\text{others})=\Pr\left(\frac{a_i}{u_i}\>c_i\right)=\Pr\left(u_i\<\frac{a_i}{c_i}\right)=\min\left(1,\frac{a_i}{c_i}\right)=p_i ,)

because *ui* is uniform and independent of the others. Both *ci* and *pi* are fixed once the others are fixed, so E\[*wi* \| others\] = *pi* · 1/*pi* + (1 − *pi*) · 0 = 1. ∎

**Theorem 1.** If every invoice with *vi* \> 0 satisfies Lemma 1, then E\[*V̂*\] = *V*, for the batch and for any client or other group of invoices fixed in advance.

*Proof.* Averaging Lemma 1 over the others gives E\[*wi*\] = 1. The *vi* are constants, so E\[Σ *wivi*\] = Σ *vi*E\[*wi*\] = Σ *vi* = *V*. Independence between invoices is not needed. ∎

It remains to show that each desk rule has such a cut-off, and that it is the number in section 2. Invoices with *vi* = 0 add nothing to *V̂* whatever their weight.

##### Step 2. Taking one invoice out

**Lemma 2.** In any group of different scores, take a member *i* and let *x* be the *r*th highest score among the *other* members. Then

1)  if *i* ranks *r* or better in the full group, *x* is the (*r* + 1)th highest score of the full group, and *si* \> *x*;

2)  if *i* ranks below *r*, *x* is the *r*th highest score of the full group, and *si* \< *x*.

So *i* ranks *r* or better exactly when *si* \> *x*.

*Proof.* (a) Removing *i* moves everything below it up one place, so the old (*r* + 1)th becomes the *r*th. It was below *i*. (b) Removing *i* changes nothing above it, so the *r*th stays the *r*th. It was above *i*. The two cases cover everything, which gives the last line. ∎

##### Step 3. List of fixed length with top-ups (W36, W38)

Let the list have length *n* and top-ups go to *m* invoices per client. Let *s*(*r*) be the *r*th highest score in the batch and *sc*(*r*) the *r*th highest in *i*’s client.

**Proposition A.** Let *ti* be the *n*th highest score among the others in the batch, and *ki* the *m*th highest among the others in the client. Then *i* is audited exactly when *si* \> *ci* = min(*ti*, *ki*), and for every audited invoice *ci* = min(*s*(*n*+1), *sc*(*m*+1)).

*Proof.* An invoice is audited if it is in the top *n* of the batch or in the top *m* of its client. (A client with *m* or more on the list has its top *m* on the list already, so this covers clients with no top-ups.) By Lemma 2 the first happens exactly when *si* \> *ti* and the second exactly when *si* \> *ki*. One or the other holds exactly when *si* \> min(*ti*, *ki*). Neither number involves *ui*.

Now let *i* be audited. There are three cases.

1.  *On the list and in the client’s top m.* Lemma 2(a) applies twice: *ti* = *s*(*n*+1) and *ki* = *sc*(*m*+1).
2.  *On the list, not in the client’s top m.* Then *ti* = *s*(*n*+1) \< *si*. By Lemma 2(b) *ki* \> *si*, so *ci* = *s*(*n*+1). The client has at least *m* + 1 scores at or above *si*, so *sc*(*m*+1) ≥ *si* \> *s*(*n*+1), and the stated minimum is also *s*(*n*+1).
3.  *Not on the list, so in the client’s top m.* Then *ki* = *sc*(*m*+1) \< *si*. By Lemma 2(b) *ti* \> *si*, so *ci* = *sc*(*m*+1). Also *s*(*n*+1) ≥ *si* \> *sc*(*m*+1), so the stated minimum is the same. ∎

For W36, *n* = 160 and *m* = 4. For W38, *n* = 97. The outage fixed that number, and it had nothing to do with the scores or findings. So we may hold *n* = 97 fixed and apply the proposition. Nobody needs to have audited no. 98: its score is in the register.

##### Step 4. List closed at a count (W39)

The list closes at the *k*th overcharge. Let *T* be the score of that *k*th overcharge. Define the weighted set *S* as the invoices with *si* \> *T*, together with the top *m* of every client. All of them were audited. The *k*th overcharge itself is in *S* only if it is in its client’s top *m*.

**Proposition B.** For an overcharged invoice *i*, let *ti* be the (*k* − 1)th highest score among the *other overcharged* invoices, and *ki* as before. Then *i* ∈ *S* exactly when *si* \> *ci* = min(*ti*, *ki*), and for every overcharged *i* ∈ *S*, *ci* = min(*T*, *sc*(*m*+1)).

*Proof.* *si* \> *T* means that *i* ranks *k* − 1 or better among the overcharged invoices. By Lemma 2, applied to the group of overcharged invoices with *r* = *k* − 1, that is the same as *si* \> *ti*. Being in the client’s top *m* is the same as *si* \> *ki*. So *i* ∈ *S* exactly when *si* \> min(*ti*, *ki*), and neither number involves *ui*.

For the value, if *si* \> *T* then Lemma 2(a) gives *ti* = *T*, and cases 1 and 2 of Proposition A carry over with *T* in place of *s*(*n*+1). If *si* ≤ *T*, then *i* is in *S* through its client, so *ki* = *sc*(*m*+1) \< *si*. By Lemma 2(b) *ti* \> *si*, so *ci* = *sc*(*m*+1). And *T* ≥ *si* \> *sc*(*m*+1), so the stated minimum is the same. ∎

This is why the closing invoice cannot also be counted. For an overcharge, the place where the list would have ended without it is the *21st* overcharge, which the desk never reached. Giving up the 20th makes the cut-off something we can see. In W39 the closing invoice was Great Lakes’ 19th highest score, so it does not get in through its client, and its weight is 0.

**Count with a limit.** If the list closes at the *k*th overcharge or at *n*, whichever comes first, let *T* be the score of the *k*th overcharge if it was reached by position *n*, and *s*(*n*+1) if it was not. In both cases *T* is the higher of the two scores. So *si* \> *T* exactly when *i* ranks *k* − 1 or better among overcharges *and* *n* or better in the batch. By Lemma 2 that is *si* \> max of the two matching scores among the others, and Proposition B goes through with *ti* equal to that maximum.

##### Step 5. Follow-ups (W37)

Call the list and top-up invoices the *base*. If a client has an overcharge in the base, the desk takes that client down to its top *d* = 12.

**Proposition C.** Draw up the base again with *i* left out of the batch. Let *qi* = *d* if it contains an overcharge of *i*’s client, and *qi* = *m* if not. Let *ti* be as in Proposition A, and *ki* the *qi*th highest score among the others in the client. Then *i* is audited exactly when *si* \> *ci* = min(*ti*, *ki*).

*Proof.* *qi*, *ti* and *ki* depend only on the others. Let *hi* be the Proposition A cut-off. Since the *d*th highest is no more than the *m*th highest, *ci* ≤ *hi*.

- If *si* \> *hi*, then *i* is in the base and is audited, and *si* \> *hi* ≥ *ci*.
- If *si* \< *hi*, then *i* is not in the base, so the base is the same as with *i* left out. If *qi* = *m*, no follow-up is made for the client, *i* is not audited, and *si* \< *hi* = *ci*. If *qi* = *d*, the follow-up is made, and *i* is audited exactly when it is in the client’s top *d*, that is, when *si* \> *ki*. Here *si* \< *hi* ≤ *ti*, so that is the same as *si* \> min(*ti*, *ki*) = *ci*. ∎

*Reading off qi for an audited overcharge.* If the client has another overcharge in the base, it stays there when *i* is removed, because removal only moves others up. So *qi* = *d*. If *i* is a follow-up invoice, the overcharge that set off the follow-up is another one, so *qi* = *d* again. If *i* is the client’s only overcharge in the base, removing it can let in at most two invoices: no. 161 and the client’s 5th. The client’s 5th was audited in the follow-up. No. 161 matters only if it belongs to the client. If it is in the client’s top twelve it has been audited. If it is not, the client’s 13th score is at or above it, and *ci* = *s*(161) whichever value *qi* takes. So *ci* can always be worked out from what the desk has. In W37 no such invoice was an overcharge, so *qi* = *m* for the four clients concerned (Cicero, DuPage, Sangamon and Northfield).

By Lemma 2, as in Proposition A, *ci* = min(*s*(*n*+1), *sc*(*q_(i)*+1)) for an audited invoice. With Theorem 1, this proves that the September estimate is unbiased in all four batches.

#### 4. Proof of the margin

##### Single terms

**Lemma 3.** *vi*2*wi*(*wi* − 1) is an unbiased estimate of Var(*wivi*).

*Proof.* Hold the others fixed. Then *wi* is 1/*pi* with chance *pi* and otherwise 0, so

![\mathrm{Var}(w_i\mid\text{others})=\frac{1}{p_i}-1=p_i\cdot\frac{1}{p_i}\left(\frac{1}{p_i}-1\right)=\mathrm{E}\[w_i(w_i-1)\mid\text{others}\] .](media/rId37.png)

Since E\[*wi* \| others\] = 1 whatever the others are, the variance of that conditional mean is 0, so Var(*wi*) is the average of the line above. Multiply by *vi*2. ∎

##### Pairs, without follow-ups

**Lemma 4.** For the rules in steps 3 and 4 (with *n* ≥ 2, *k* ≥ 3, *m* ≥ 2), any two overcharged invoices *i* ≠ *j* have E\[*wiwj*\] = 1, so Cov(*wi*, *wj*) = 0.

*Set-up.* Hold all scores fixed except those of *i* and *j*. Write *x* for the score of *j*. By Lemma 2, the list cut-off of *i* is

(picture: \tau(x)=\min\left(A,\max(B,x)\right),\qquad A\ge B ,)

where *A* and *B* are the (*n* − 1)th and *n*th highest scores of the remaining invoices, or the (*k* − 2)th and (*k* − 1)th among the remaining overcharges. Neither involves *i* or *j*, and the cut-off of *j* is the same function *τ* of *si*. For a count with a limit, *τ* is the maximum of two such functions, and that is again of this form, with the larger *A* and the larger *B*.

*Why.* Take two functions of this form, with *A*1 ≥ *B*1 and *A*2 ≥ *B*2. Let *A* be the larger of *A*1, *A*2 and *B* the larger of *B*1, *B*2. If *x* ≤ *B*, the function that has *B* equals *B*, and the other is at most max(*B*, *x*) = *B*, so the maximum is *B*. If *x* ≥ *A*, each function equals its own *A*1 or *A*2, so the maximum is *A*. If *B* \< *x* \< *A*, the function that has *A* equals *x*, and the other is at most *x*, so the maximum is *x*. These are the three values of min(*A*, max(*B*, *x*)). The same argument with every inequality reversed shows that the *minimum* of two such functions is of this form, with the smaller *A* and the smaller *B*.

*Case 1: different clients.* Let *κi* and *κj* be the client parts of the cut-offs. Each depends only on that client’s own remaining invoices. Name the pair so that *κi* ≤ *κj*, and let *μ* = min(*A*, *κi*). The claim is that

(picture: \text{when } j\in S:\qquad i\in S \iff s_i\>\mu,\quad\text{and then } c_i=\mu. \qquad (\*))

If *κi* ≤ *B*, then *τ* ≥ *B* ≥ *κi*, so *ci* = *κi* = *μ* always and the claim holds. Now let *κi* \> *B*, with *j* ∈ *S*.

- *Suppose si \> μ.* Then *τ*(*si*) ≥ min(*A*, *si*) ≥ *μ* and *κj* ≥ *κi* ≥ *μ*, so *cj* ≥ *μ* and *sj* \> *cj* ≥ *μ*. So *τ*(*sj*) ≥ min(*A*, *sj*) ≥ *μ*, which gives *ci* = min(*κi*, *τ*(*sj*)) ≥ *μ*. Also *ci* ≤ min(*κi*, *A*) = *μ*. So *ci* = *μ* \< *si*, and *i* ∈ *S*.
- *Suppose i ∈ S but si ≤ μ.* We have *si* \> *ci* ≥ min(*κi*, *B*) = *B*. Since *ci* \< *si* ≤ *κi*, it must be that *ci* = *τ*(*sj*). As *τ*(*sj*) \< *si* ≤ *A*, we have *τ*(*sj*) = max(*B*, *sj*), and so *sj* \< *si*. But *B* \< *si* ≤ *A* gives *τ*(*si*) = *si*, and *κj* ≥ *κi* ≥ *si*, so *cj* = *si*. Then *j* ∈ *S* requires *sj* \> *si*, a contradiction. So *si* \> *μ*.

This proves (\*). Let *gi* = 1/min(1, *ai*/*μ*) if *si* \> *μ*, and 0 if not. Then *wiwj* = *giwj* always. Hold *si* fixed and average over *uj*: by Lemma 1, E\[*wj* \| *si*, rest\] = 1. So E\[*wiwj* \| rest\] = E\[*gi* \| rest\], and this is 1 by the calculation in Lemma 1, because *μ* depends only on the rest.

*Case 2: same client.* By Lemma 2 the client part of *ci* is min(*A*', max(*B*', *x*)), with *A*' and *B*' the (*m* − 1)th and *m*th highest of the client’s remaining invoices. The cut-off is the minimum of this and *τ*, so by the note above *ci* = *f*(*sj*) and *cj* = *f*(*si*) with one function *f*(*x*) = min(*A*\*, max(*B*\*, *x*)), where *A*\* = min(*A*, *A*') and *B*\* = min(*B*, *B*'). The claim is that both are in *S* exactly when both scores exceed *A*\*, and that both cut-offs are then *A*\*.

- If both exceed *A*\*, then *f*(*si*) = *f*(*sj*) = *A*\*, so both are in.
- If both are in, let *sj* \< *si* and suppose *sj* ≤ *A*\*. Then *sj* \> *f*(*si*) ≥ min(*A*\*, *si*) ≥ *sj*, a contradiction. So *sj* \> *A*\*, and *si* \> *sj* \> *A*\*.

Given the rest, *ui* and *uj* are independent, so with *p*\* for the chance of beating *A*\*, E\[*wiwj* \| rest\] = *pi*\**pj*\* · 1/(*pi*\**pj*\*) = 1. ∎

**Theorem 2.** Without follow-ups, Σ *vi*2*wi*(*wi* − 1) is an unbiased estimate of Var(*V̂*).

*Proof.* Var(*V̂*) = Σ*i*Var(*wivi*) + Σ*i* ≠ *jvivj*Cov(*wi*, *wj*). Lemma 3 covers the first sum and Lemma 4 makes the second zero. ∎

##### Pairs, with follow-ups

Two overcharges of one client are now tied together, because finding one can send the desk to the other. Hold all scores fixed except those of *i* and *j*. From the remaining invoices let

- *h* be the lower of the *n*th highest in the batch and the *m*th highest in the client;
- *l* be the lower of the (*n* − 1)th highest in the batch and the (*d* − 1)th highest in the client.

**Lemma 5.** Let *i* and *j* be overcharged invoices of the same client. If one of the client’s remaining overcharges scores *h* or more, or if *l* ≥ *h*, then Cov(*wi*, *wj*) = 0 given the rest. Otherwise, with *Hi* = min(1, *ai*/*h*), *Li* = min(1, *ai*/*l*) and the same for *j*,

(picture: \mathrm{Cov}(w_i,w_j\mid\text{rest})=\left(1-\frac{H_i}{L_i}\right)\left(1-\frac{H_j}{L_j}\right)\ge 0 .)

*Proof.* Leave *i* out. Invoice *j* is then in the base exactly when *sj* \> *h*. If *sj* ≤ *h*, the base is that of the remaining invoices, whose lowest admitted score for this client is *h* or higher. So *qi* = *d* exactly when *sj* \> *h* or a remaining overcharge of the client scores *h* or more. The same holds for *j*.

*If a remaining overcharge scores h or more*, *qi* = *qj* = *d* always, and case 2 of Lemma 4 applies with *d* in place of *m*.

*If none does*, *qi* = *d* exactly when *sj* \> *h*, and *qj* = *d* exactly when *si* \> *h*. When *sj* ≤ *h*, *ci* = *h*. Suppose first that *l* \< *h*. Then *l* is the client’s (*d* − 1)th score and is below the *n*th of the batch, so *sj* \> *h* gives *ci* = *l*. The possible outcomes are:

| **Score *si***      | **Score *sj***      | **Both audited?** | ***ci*** | ***cj*** | **Chance**        | ***wiwj*** |
|---------------------|---------------------|-------------------|----------|----------|-------------------|------------|
| above *h*           | above *h*           | yes               | *l*      | *l*      | *HiHj*            | 1/(*LiLj*) |
| above *h*           | between *l* and *h* | yes               | *h*      | *l*      | *Hi*(*Lj* − *Hj*) | 1/(*HiLj*) |
| between *l* and *h* | above *h*           | yes               | *l*      | *h*      | (*Li* − *Hi*)*Hj* | 1/(*LiHj*) |
| anything else       |                     | no                |          |          |                   | 0          |

Write *α* = *Hi*/*Li* and *β* = *Hj*/*Lj*. Multiply the last two columns and add:

![\mathrm{E}\[w_iw_j\mid\text{rest}\]=\alpha\beta+(1-\beta)+(1-\alpha)=1+(1-\alpha)(1-\beta).](media/rId51.png)

Since both conditional means are 1, subtracting 1 gives the covariance. For the same reason the overall covariance is the average of this one.

Now suppose *l* ≥ *h*. Then *h* is the *n*th highest of the batch: if *h* were the client’s *m*th score, *l* would be no more than the client’s (*d* − 1)th, which is lower. Since *l* ≥ *h*, the client’s (*d* − 1)th score is at least *h* too. If *sj* ≤ *h*, then *ci* = *h*, so *i* ∈ *S* needs *si* \> *h*. That makes *qj* = *d*, and *cj* is the lower of two numbers that are both at least *h*, so *j* ∉ *S*. The same holds with *i* and *j* exchanged. So both are in only if both scores exceed *h*, and then *qi* = *qj* = *d*. Compare this with a rule that uses depth *d* for both whatever is found. By case 2 of Lemma 4, that rule has both in exactly when both scores exceed *l* ≥ *h*. So the two rules agree on every outcome where both are in, and E\[*wiwj* \| rest\] = 1. ∎

**The pair term.** When the covariance is not zero, the chance that both are audited is *πij* = *HiLj* + *LiHj* − *HiHj*, the sum of the three chances in the table. For a pair that was audited, *vivj*(*wiwj* − 1/*πij*) has conditional mean *vivj*(E\[*wiwj* \| rest\] − 1), which is the covariance. So

(picture: F=2\sum\_{\text{such pairs, both audited}}v_iv_j\left(w_iw_j-\frac{1}{\pi\_{ij}}\right).)

A single term can be negative; only its average is the covariance. In W37 there are nine such pairs, and together they move the margin from ±\$18,907 to ±\$19,045.

**Different clients.** Case 1 of Lemma 4 still holds as long as *qi* does not depend on *sj*. It could depend on it only if the invoice at the very edge of the list were the sole base overcharge of *i*’s client, and that client had fewer than about twelve invoices on the list. In W37 the edge (nos. 160 to 162) belongs to Tri-River and Prairie Crossing, with 35 and 42 on the list. There the two values of *qi* give the same cut-off, so no such pair exists. In general the effect is too small to see: over 40,000 replays the variance estimate averaged 99% of the true variance.

#### 5. When nothing is found

If a client has no overcharge among its audited invoices, the estimate and the formula margin are both \$0. That margin means nothing. What the audit does support is an upper limit.

For such a client in batch *h*, let *qh* be the lower of the client’s 4th highest score and the score of the last invoice on the list. Let *Vh* be the client’s true overcharge in the batch.

**Proposition D.** Whatever the true *Vh* are, the chance that the desk finds nothing for the client while Σ*hVh*/*qh* \> 2.996 is at most 5%.

*Proof.* Let *D* be the client’s overcharged invoices in one batch. Hold all other scores fixed, and let *q* be the same quantity worked out with *D* left out of the batch. If nothing is found, none of *D* was audited. So the list and the client’s top four are the same as without *D*, which means *qh* = *q*, and every invoice in *D* scores below *q*. The chance of that is

(picture: \prod\_{i\in D}\left(1-\min\left(1,\frac{a_i}{q}\right)\right)\le\exp\left(-\sum\_{i\in D}\frac{a_i}{q}\right)\le\exp\left(-\frac{V_h}{q}\right),)

using 1 − *x* ≤ *e*−*x* and *vi* ≤ *ai*. Batches are independent, so over the month the chance is at most exp(−Σ *Vh*/*q*). Whenever Σ *Vh*/*q* \> 2.996 = −ln 0.05, this is below 5%. ∎

The limit in the workbook is the largest Σ *Vh* with Σ *Vh*/*qh* ≤ 2.996 and no *Vh* above the client’s unaudited billing in that batch. It is cautious, because it allows for whole bills being wrong.

| **Client**               | **Audited** | **Invoices** | **Billed** | **Upper limit (95%)** |
|--------------------------|-------------|--------------|------------|-----------------------|
| Fox Valley Dental Supply | 16          | 114          | \$13,067   | \$3,100               |
| St. Charles Scientific   | 16          | 104          | \$17,036   | \$7,300               |
| Lakeview Pet Products    | 16          | 203          | \$42,902   | \$10,900              |
| Kankakee Valve & Fitting | 17          | 264          | \$124,264  | \$36,900              |

W24 shows why this matters. Fox Valley had two overcharges that week, worth \$120. In replays of a month of such weeks, all its audits came back spotless 28% of the time.

#### 6. Why ME-03 and the margin rule fail

**ME-03** treats audited invoices as fair draws from billed dollars. That was the plan in revision 4. Under revision 7 the chance of audit is not in proportion to dollars for four groups: bills under \$75, expedited bills (doubled), clients on top-ups or follow-ups, and bills larger than the cut-off, which are certain to be audited. The first three are over-represented, and small bills tend to have high overcharge *rates*, because a \$65 accessorial is a large share of a small bill. A plain average of rates therefore runs high. How high depends on how the desk worked: 18% for a list of 160 and 36% with follow-ups. So ME-03 figures from different months cannot safely be compared with each other either.

**Closing on the margin** breaks the argument at step 1. The cut-off for an overcharge *i* is the place where the list would have closed *without* it. Take one overcharge out and the running estimate and its margin change, so the list would often have closed further down, at an invoice nobody audited. The score at that place cannot be known from the desk’s records. This happened for at least one overcharge in nearly every one of 1,500 replayed weeks. Using the score of the next invoice instead, as with a fixed list, gives a biased estimate. The running margin is also calculated from the same few overcharges as the estimate, so it looks small just when the large ones have not turned up yet. That is what ties early closing to low numbers. With a count, giving up the closing invoice repairs the problem. There is no similar repair here, short of using only the first 60.

#### 7. Testing on W24

Susan’s file gives the correct amount for all 1,986 invoices in W24: \$21,626 of overcharges on \$1,553,534 billed. For each replay, new random numbers were drawn, the desk’s procedure was run by computer, and the estimate was compared with the truth. The weights were checked to use only what the desk would have seen.

(picture)

Left: both formulas on the same replays, with the four batches worked the way September’s were. Right: Otis’s rule, steps 1 to 4, over 8,000 weeks.

**Cut-offs, one at a time.** For 360 simulated batches under six rules, each weighted overcharge’s score was moved to just above and just below its cut-off, and far above and below, and the whole procedure was rerun. It was in above the cut-off and out below it in all 33,980 checks. The same test on the September overcharges passed 294 out of 294.

**Unbiased, with the right variance.** Margins in this table are for one week.

| **Rule**                 | **Replays** | **Average error** | **Estimated ÷ true variance** | **1.96 true standard errors, % of true total** | **Usual margin, % of estimate** | **Margin held the truth** | **ME-03 average error** |
|--------------------------|-------------|-------------------|-------------------------------|------------------------------------------------|---------------------------------|---------------------------|-------------------------|
| List of 160 (W36)        | 40,000      | −0.3%             | 1.00                          | 75%                                            | 63%                             | 83%                       | +18%                    |
| 160 and follow-ups (W37) | 40,000      | +0.2%             | 0.99                          | 72%                                            | 59%                             | 84%                       | +36%                    |
| List of 97 (W38)         | 40,000      | +0.4%             | 1.00                          | 97%                                            | 75%                             | 80%                       | +28%                    |
| 20th overcharge (W39)    | 40,000      | +0.3%             | 0.99                          | 77%                                            | 62%                             | 83%                       | +22%                    |
| September, all four      | 40,000      | +0.1%             | 0.99                          | 41%                                            | 38%                             | 91%                       | +26%                    |

Average errors are within about two simulation standard errors of zero (0.2 points for each rule). “Usual” means the median. Two wrong ways of weighting also show up: giving every invoice of a followed-up client the lower cut-off runs 5% low, and giving them all the standard cut-off runs 27% high.

**The margin is right on average but too narrow in practice.** The variance formula is unbiased, as proved. But overcharges are lopsided: a few large ones on small bills carry much of the total. When the sample misses them, both the estimate and its margin come out small. So the 95% label fails, and it fails on one side. For the month, the truth was above the range in 8.9% of replays and below it in 0.4%. Stretching the high side to 2.6 standard errors brought the misses above down to 4.8%. September’s margin is 31% of its estimate, which is narrower than the usual 38%. Replays with a margin that narrow (28% to 34%) missed on the high side 27% of the time, so the high end deserves particular care.

**Clients.** Coverage depends on how many overcharges were found. These rates combine all 15 clients over 40,000 replayed months.

| **Overcharges found in the month** | **1–2** | **3–4** | **5–7** | **8–11** | **12–19** |
|------------------------------------|---------|---------|---------|----------|-----------|
| Margin held the truth              | 63%     | 72%     | 78%     | 89%      | 93%       |

This is the basis for the wording in the workbook: an estimate and margin from eight up, a rough estimate from three to seven, and only the amount found below that.

**Otis: what it takes.** One week, W24 replayed.

| **List closes at**                     | **Average off the list (middle 90%)** | **Closes before 160** | **Usual margin, % of estimate** | **Weeks at half or better** |
|----------------------------------------|---------------------------------------|-----------------------|---------------------------------|-----------------------------|
| 160 (now)                              | 160                                   | n/a                   | 63%                             | 10%                         |
| 175                                    | 175                                   | n/a                   | 62%                             | 13%                         |
| Count of 20, no limit (W39)            | 168 (119–222)                         | 42%                   | 62%                             | 9%                          |
| **Count of 20 or 160**                 | **151 (119–160)**                     | **42%**               | **64%**                         | **6%**                      |
| Count of 40                            | 335 (271–401)                         | 0%                    | 50%                             | 51%                         |
| Count of 50                            | 418 (351–486)                         | 0%                    | 44%                             | 94%                         |
| Margin at half the estimate (proposed) | 287 (155–433)                         | 6%                    | n/a                             | biased                      |

The proposed rule’s estimates average only 3.3% low over all weeks. The damage is in the early closers: 21% low in the 6% of weeks that closed by 160, with a margin that held the truth 57% of the time. Four full weeks at 160 together give a usual margin of 37% for the month.

**Svetlana: follow-ups against the alternatives.** “Small-client error” is the typical error of one week’s estimate, as a share of the true figure, across the eight smallest clients.

| **Design**                         | **Audits per week** | **Firm: usual margin** | **Small-client error** |
|------------------------------------|---------------------|------------------------|------------------------|
| List of 160, top-ups to four (now) | 181                 | 63%                    | 183%                   |
| and follow-ups to twelve (W37)     | 224                 | 59%                    | 158%                   |
| **List of 160, top-ups to eight**  | **216**             | **60%**                | **112%**               |
| List of 205, top-ups to four       | 224                 | 58%                    | 180%                   |
| List of 125, top-ups to eight      | 186                 | 65%                    | 112%                   |


… (the rest is in the original file)

## September\_2026\_overcharges\_and\_weights.xlsx

[Open the file](output/September_2026_overcharges_and_weights.xlsx) · Excel workbook, 173 KB

**Sheet: September**

| September 2026: estimated carrier overcharges |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Batches 2026-W36 to W39, as the desk worked them. Methods and proof are in the Word note. |   |   |   |   |   |   |   |   |   |   |
| Estimate | Formula margin (±) | Formula range, low | Formula range, high | Safer high end | Actually found by the desk |   |   |   |   |   |
| 128424 | 39538.1 | 88886 | 167962 | 180873 | 16734.5 |   |   |   |   |   |
| Plan on the low end to the safer high end. In replays of W24 the formula range held the true total 91% of the time; nearly all misses were above it. Out to the safer high end, 95%. |   |   |   |   |   |   |   |   |   |   |
| By batch |   |   |   |   |   |   |   |   |   |   |
| Batch | Invoices | Billed | Audited | Estimate | Formula margin (±) | Margin as % of estimate | Actually found | Overcharges found | Old ME-03 estimate | Old ME-03 margin |
| 2026-W36 | 1960 | 1,493,467.55 | 177 | 41449.9 | 19270.3 | 0.4649 | 5456.91 | 29 | 46074.3 | 21539.4 |
| 2026-W37 | 1814 | 1,345,615.49 | 225 | 26840.7 | 19045.4 | 0.7096 | 4029.91 | 32 | 33511.8 | 19148.4 |
| 2026-W38 | 2011 | 1,493,639.54 | 122 | 39313.8 | 25916.3 | 0.6592 | 5248.26 | 16 | 49131.3 | 27970.6 |
| 2026-W39 | 1937 | 1,445,088.41 | 144 | 20819.7 | 12551.1 | 0.6028 | 1999.38 | 22 | 22924.7 | 13433.3 |
| September | 7722 | 5,777,810.99 | 668 | 128424 | 39538.1 | 0.3079 | 16734.5 | 99 | 151642 | 42348.7 |
| Do not set this September total beside the published June to August figures. Those used ME-03. On replays of W24, ME-03 came out 26% too high on average. |   |   |   |   |   |   |   |   |   |   |
| By client |   |   |   |   |   |   |   |   |   |   |
| Client id | Client | Invoices | Billed | Audited | Estimate | Formula margin (±) | Low | High | Actually found | Overcharges found |
| KF-1014 | Great Lakes Fastener &amp; Supply | 1572 | 952858 | 95 | 25837 | 15887.9 | 9949.12 | 41724.9 | 3036.11 | 18 |
| KF-1022 | Prairie Crossing Foods | 1184 | 1,624,088.25 | 139 | 29455.4 | 17806.4 | 11649 | 47261.8 | 3833.17 | 19 |
| KF-1037 | Calumet Paint &amp; Coatings | 1008 | 675859 | 78 | 29409.7 | 24874 | 4535.65 | 54283.7 | 2303.93 | 11 |
| KF-1041 | Tri-River Paper | 847 | 1,303,603.13 | 114 | 8658.42 | 7604.78 | 1416.16 | 16263.2 | 1416.16 | 11 |
| KF-1058 | Rock Island Tool Rental | 676 | 295791 | 32 | 8371.81 | 7167.73 | 1291.02 | 15539.5 | 1291.02 | 7 |
| KF-1063 | Harmon Brothers Candy | 578 | 265482 | 23 | 1090.88 | 1583.64 | 145 | 2674.52 | 145 | 2 |
| KF-1070 | Cicero Auto Glass | 441 | 193153 | 26 | 12026.3 | 11819 | 2258.01 | 23845.2 | 2258.01 | 8 |
| KF-1079 | DuPage Office Interiors | 351 | 142386 | 24 | 8766.59 | 10809.2 | 452.41 | 19575.8 | 452.41 | 5 |
| KF-1086 | Kankakee Valve &amp; Fitting | 264 | 124264 | 17 | 0 | see High | 0 | 36900 | 0 | 0 |
| KF-1093 | Lakeview Pet Products | 203 | 42902 | 16 | 0 | see High | 0 | 10900 | 0 | 0 |
| KF-1102 | Bluff City Lighting | 167 | 35085.3 | 24 | 718.044 | 789.806 | 287.94 | 1507.85 | 287.94 | 5 |
| KF-1108 | Sangamon Seed &amp; Feed | 133 | 78845.3 | 24 | 2155.7 | 1881.25 | 870.29 | 4036.95 | 870.29 | 5 |
| KF-1115 | Fox Valley Dental Supply | 114 | 13067 | 16 | 0 | see High | 0 | 3100 | 0 | 0 |
| KF-1121 | St. Charles Scientific | 104 | 17035.9 | 16 | 0 | see High | 0 | 7300 | 0 | 0 |
| KF-1129 | Northfield Orthopedics | 80 | 13391.5 | 24 | 1934.27 | 1625.24 | 840.42 | 3559.51 | 840.42 | 8 |
| Total |   | 7722 | 5,777,810.99 | 668 | 128424 | 39538.1 |   |   | 16734.5 | 99 |
| Client estimates add to the September total; client margins do not add. Low is never less than what the desk actually found. Where nothing was found the formula margin would be \$0, which is not true, so High is a separate 95% upper limit (methods note, section 5). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Client pages**

| Client pages: what to print |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Estimate and range per client, how far the range can be trusted, and wording that the audit supports. |   |   |   |   |   |   |   |   |   |   |   |
| Client id | Client | Audited | Overcharges found | Actually found | Estimate | Formula margin (±) | Low | High | How often a range like this held the truth (W24 replays) | Print | Suggested wording |
| KF-1014 | Great Lakes Fastener &amp; Supply | 95 | 18 | 3036.11 | 25837 | 15887.9 | 9949.12 | 41724.9 | 0.93 | Estimate and margin | We found \$3,036 in overcharges in the 95 invoices we audited. Our estimate for all 1,572 September invoices is about \$25,800, give or take \$15,900. |
| KF-1022 | Prairie Crossing Foods | 139 | 19 | 3833.17 | 29455.4 | 17806.4 | 11649 | 47261.8 | 0.93 | Estimate and margin | We found \$3,833 in overcharges in the 139 invoices we audited. Our estimate for all 1,184 September invoices is about \$29,500, give or take \$17,800. |
| KF-1037 | Calumet Paint &amp; Coatings | 78 | 11 | 2303.93 | 29409.7 | 24874 | 4535.65 | 54283.7 | 0.89 | Estimate and margin | We found \$2,304 in overcharges in the 78 invoices we audited. Our estimate for all 1,008 September invoices is about \$29,400, give or take \$24,900. |
| KF-1041 | Tri-River Paper | 114 | 11 | 1416.16 | 8658.42 | 7604.78 | 1416.16 | 16263.2 | 0.89 | Estimate and margin | We found \$1,416 in overcharges in the 114 invoices we audited. Our estimate for all 847 September invoices is about \$8,700, give or take \$7,600. |
| KF-1058 | Rock Island Tool Rental | 32 | 7 | 1291.02 | 8371.81 | 7167.73 | 1291.02 | 15539.5 | 0.78 | Estimate, marked rough | We found \$1,291 in overcharges in the 32 invoices we audited. Our rough estimate for all 676 September invoices is about \$8,400, and the true figure could be well above or below it. |
| KF-1063 | Harmon Brothers Candy | 23 | 2 | 145 | 1090.88 | 1583.64 | 145 | 2674.52 | 0.63 | Found amount only | We audited 23 of your 578 September invoices by hand and found 2 overcharges totaling \$145. That is too few to estimate the rest. |
| KF-1070 | Cicero Auto Glass | 26 | 8 | 2258.01 | 12026.3 | 11819 | 2258.01 | 23845.2 | 0.89 | Estimate and margin | We found \$2,258 in overcharges in the 26 invoices we audited. Our estimate for all 441 September invoices is about \$12,000, give or take \$11,800. |
| KF-1079 | DuPage Office Interiors | 24 | 5 | 452.41 | 8766.59 | 10809.2 | 452.41 | 19575.8 | 0.78 | Estimate, marked rough | We found \$452 in overcharges in the 24 invoices we audited. Our rough estimate for all 351 September invoices is about \$8,800, and the true figure could be well above or below it. |
| KF-1086 | Kankakee Valve &amp; Fitting | 17 | 0 | 0 | 0 | see High | 0 | 36900 | n/a | Found none; no "±" | We audited 17 of your 264 September invoices by hand and found no overcharges in them. We did not audit the rest. |
| KF-1093 | Lakeview Pet Products | 16 | 0 | 0 | 0 | see High | 0 | 10900 | n/a | Found none; no "±" | We audited 16 of your 203 September invoices by hand and found no overcharges in them. We did not audit the rest. |
| KF-1102 | Bluff City Lighting | 24 | 5 | 287.94 | 718.044 | 789.806 | 287.94 | 1507.85 | 0.78 | Estimate, marked rough | We found \$288 in overcharges in the 24 invoices we audited. Our rough estimate for all 167 September invoices is about \$720, and the true figure could be well above or below it. |
| KF-1108 | Sangamon Seed &amp; Feed | 24 | 5 | 870.29 | 2155.7 | 1881.25 | 870.29 | 4036.95 | 0.78 | Estimate, marked rough | We found \$870 in overcharges in the 24 invoices we audited. Our rough estimate for all 133 September invoices is about \$2,200, and the true figure could be well above or below it. |
| KF-1115 | Fox Valley Dental Supply | 16 | 0 | 0 | 0 | see High | 0 | 3100 | n/a | Found none; no "±" | We audited 16 of your 114 September invoices by hand and found no overcharges in them. We did not audit the rest. |
| KF-1121 | St. Charles Scientific | 16 | 0 | 0 | 0 | see High | 0 | 7300 | n/a | Found none; no "±" | We audited 16 of your 104 September invoices by hand and found no overcharges in them. We did not audit the rest. |
| KF-1129 | Northfield Orthopedics | 24 | 8 | 840.42 | 1934.27 | 1625.24 | 840.42 | 3559.51 | 0.89 | Estimate and margin | We found \$840 in overcharges in the 24 invoices we audited. Our estimate for all 80 September invoices is about \$1,900, give or take \$1,600. |
| “None found” is not “none there”. Susan’s full re-rate of W24 found two Fox Valley overcharges (\$120). In replays of that week, a whole month of Fox Valley audits still came back spotless 28% of the time. The same wording applies to Kankakee Valve, Lakeview Pet and St. Charles Scientific. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Client by batch**

| Estimate and variance, client by batch |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Building block for the client figures. Margins are 1.96 × square root of the variance. |   |   |   |   |   |   |   |   |   |   |   |
| Client id | Client | Estimate W36 | Estimate W37 | Estimate W38 | Estimate W39 | Estimate September | Variance W36 | Variance W37 | Variance W38 | Variance W39 | Variance September |
| KF-1014 | Great Lakes Fastener &amp; Supply | 19704.3 | 1481.21 | 1416.44 | 3235.07 | 25837 | 58,308,413.94 | 453926 | 1,829,239.10 | 5,116,812.96 | 65,708,391.68 |
| KF-1022 | Prairie Crossing Foods | 6828.53 | 3367.98 | 10278.8 | 8980.09 | 29455.4 | 17,669,257.15 | 4,328,875.38 | 40,838,877.86 | 19,698,133.96 | 82,535,144.35 |
| KF-1037 | Calumet Paint &amp; Coatings | 4110.04 | 8211.75 | 15196.9 | 1891.03 | 29409.7 | 7,628,441.25 | 56,213,045.70 | 95,896,229.53 | 1,319,539.36 | 161,057,255.85 |
| KF-1041 | Tri-River Paper | 2060.62 | 1645.15 | 0 | 4952.64 | 8658.42 | 812171 | 520305 | 0 | 13,721,851.49 | 15,054,327.87 |
| KF-1058 | Rock Island Tool Rental | 3573.14 | 4367.86 | 0 | 430.81 | 8371.81 | 5,930,864.82 | 7,311,093.30 | 0 | 131746 | 13,373,704.52 |
| KF-1063 | Harmon Brothers Candy | 301.881 | 0 | 789 | 0 | 1090.88 | 57925.3 | 0 | 594907 | 0 | 652832 |
| KF-1070 | Cicero Auto Glass | 1310.68 | 1755.77 | 8959.83 | 0 | 12026.3 | 749854 | 1,173,678.74 | 34,438,352.76 | 0 | 36,361,885.88 |
| KF-1079 | DuPage Office Interiors | 2326.66 | 5176.97 | 0 | 1262.97 | 8766.59 | 5,054,305.79 | 24,343,982.37 | 0 | 1,016,090.53 | 30,414,378.70 |
| KF-1086 | Kankakee Valve &amp; Fitting | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KF-1093 | Lakeview Pet Products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KF-1102 | Bluff City Lighting | 416.395 | 234.59 | 0 | 67.059 | 718.044 | 159756 | 445.086 | 0 | 2177.34 | 162378 |
| KF-1108 | Sangamon Seed &amp; Feed | 0 | 400.378 | 1755.32 | 0 | 2155.7 | 0 | 75324.6 | 845936 | 0 | 921260 |
| KF-1115 | Fox Valley Dental Supply | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KF-1121 | St. Charles Scientific | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KF-1129 | Northfield Orthopedics | 817.646 | 199.02 | 917.606 | 0 | 1934.27 | 293344 | 0 | 394235 | 0 | 687579 |
| Total |   | 41449.9 | 26840.7 | 39313.8 | 20819.7 | 128424 | 96,664,334.26 | 94,420,675.80 | 174,837,776.81 | 41,006,352.04 | 406,929,138.91 |

**Sheet: Load weights**

| batch | invoice\_no | client\_id | step | weight | overcharge\_usd | note |
|---|---|---|---|---|---|---|
| 2026-W36 | KX4411891 | KF-1070 | LIST | 5.9218 | 0 |   |
| 2026-W36 | KX4410725 | KF-1037 | LIST | 7.1455 | 0 |   |
| 2026-W36 | KX4410916 | KF-1037 | LIST | 3.8198 | 0 |   |
| 2026-W36 | KX4412759 | KF-1079 | LIST | 98.1545 | 0 |   |
| 2026-W36 | KX4412376 | KF-1014 | LIST | 25.0176 | 125 |   |
| 2026-W36 | KX4413543 | KF-1041 | LIST | 14.3956 | 0 |   |
| 2026-W36 | KX4410438 | KF-1037 | LIST | 3.2383 | 0 |   |
| 2026-W36 | KX4416052 | KF-1086 | LIST | 3.9586 | 0 |   |
| 2026-W36 | KX4411876 | KF-1037 | LIST | 5.3637 | 0 |   |
| 2026-W36 | KX4413970 | KF-1014 | LIST | 6.1025 | 29.99 |   |
| 2026-W36 | KX4414645 | KF-1022 | LIST | 2.0876 | 0 |   |
| 2026-W36 | KX4415490 | KF-1041 | LIST | 2.0972 | 0 |   |
| 2026-W36 | KX4413319 | KF-1022 | LIST | 4.7808 | 0 |   |
| 2026-W36 | KX4410728 | KF-1086 | LIST | 4.5199 | 0 |   |
| 2026-W36 | KX4414876 | KF-1022 | LIST | 10.9131 | 0 |   |
| 2026-W36 | KX4413504 | KF-1022 | LIST | 7.7821 | 0 |   |
| 2026-W36 | KX4412959 | KF-1108 | LIST | 15.034 | 0 |   |
| 2026-W36 | KX4411332 | KF-1022 | LIST | 5.2297 | 0 |   |
| 2026-W36 | KX4412197 | KF-1037 | LIST | 6.9535 | 0 |   |
| 2026-W36 | KX4415214 | KF-1070 | LIST | 13.0665 | 51.79 |   |
| 2026-W36 | KX4411967 | KF-1037 | LIST | 30.3968 | 0 |   |
| 2026-W36 | KX4415836 | KF-1063 | LIST | 12.759 | 0 |   |
| 2026-W36 | KX4412553 | KF-1058 | LIST | 3.2839 | 0 |   |
| 2026-W36 | KX4415160 | KF-1014 | LIST | 1 | 0 |   |
| 2026-W36 | KX4413115 | KF-1022 | LIST | 4.0847 | 0 |   |
| 2026-W36 | KX4412009 | KF-1014 | LIST | 33.6008 | 15.99 |   |
| 2026-W36 | KX4413774 | KF-1037 | LIST | 2.5916 | 0 |   |
| 2026-W36 | KX4413396 | KF-1041 | LIST | 5.5313 | 0 |   |
| 2026-W36 | KX4412565 | KF-1014 | LIST | 7.4995 | 0 |   |
| 2026-W36 | KX4411620 | KF-1014 | LIST | 5.0622 | 0 |   |
| 2026-W36 | KX4411423 | KF-1037 | LIST | 18.1899 | 0 |   |
| 2026-W36 | KX4413837 | KF-1041 | LIST | 3.7054 | 0 |   |
| 2026-W36 | KX4412740 | KF-1022 | LIST | 3.9001 | 0 |   |
| 2026-W36 | KX4412056 | KF-1108 | LIST | 2.9711 | 0 |   |
| 2026-W36 | KX4415397 | KF-1041 | LIST | 5.9846 | 0 |   |
| 2026-W36 | KX4410440 | KF-1058 | LIST | 2.972 | 0 |   |
| 2026-W36 | KX4410829 | KF-1041 | LIST | 4.6457 | 0 |   |
| 2026-W36 | KX4412205 | KF-1058 | LIST | 30.0447 | 0 |   |
| 2026-W36 | KX4410268 | KF-1037 | LIST | 10.1557 | 0 |   |
| 2026-W36 | KX4414347 | KF-1022 | LIST | 2.2577 | 0 |   |
| 2026-W36 | KX4413231 | KF-1014 | LIST | 3.4183 | 144.15 |   |
| 2026-W36 | KX4414936 | KF-1058 | LIST | 6.8857 | 357.32 |   |
| 2026-W36 | KX4410241 | KF-1070 | LIST | 5.3621 | 118.23 |   |
| 2026-W36 | KX4413381 | KF-1063 | LIST | 3.9029 | 0 |   |
| 2026-W36 | KX4414390 | KF-1041 | LIST | 15.6778 | 0 |   |
| 2026-W36 | KX4414678 | KF-1014 | LIST | 4.4159 | 0 |   |
| 2026-W36 | KX4411223 | KF-1041 | LIST | 4.5637 | 0 |   |
| 2026-W36 | KX4412062 | KF-1014 | LIST | 5.2825 | 840.35 |   |
| 2026-W36 | KX4412411 | KF-1022 | LIST | 6.4552 | 0 |   |
| 2026-W36 | KX4410908 | KF-1041 | LIST | 11.8958 | 0 |   |
| 2026-W36 | KX4411098 | KF-1041 | LIST | 2.3232 | 0 |   |
| 2026-W36 | KX4416012 | KF-1014 | LIST | 5.2826 | 0 |   |
| 2026-W36 | KX4410787 | KF-1037 | LIST | 19.203 | 0 |   |
| 2026-W36 | KX4412824 | KF-1041 | LIST | 4.6468 | 0 |   |
| 2026-W36 | KX4412792 | KF-1058 | LIST | 2.5705 | 432.89 |   |
| 2026-W36 | KX4414947 | KF-1014 | LIST | 4.304 | 0 |   |
| 2026-W36 | KX4412773 | KF-1014 | LIST | 5.7797 | 0 |   |
| 2026-W36 | KX4413079 | KF-1037 | LIST | 5.0515 | 125 |   |
| 2026-W36 | KX4411848 | KF-1014 | LIST | 36.3941 | 0 |   |

… (609 more rows in the original file)

**Sheet: Invoices**

| Every audited invoice and how its weight is worked out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 668 invoices. Weight = cut-off ÷ audit base, never less than 1. Columns H, L to N and P to R are live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Invoice | Client | Step | List position | Service | Billed | Audit base | Random number | Score | Which cut-off | Cut-off score | Chance of audit | Weight | Overcharge found | Weighted overcharge |
| 2026-W36 | KX4411891 | KF-1070 | LIST | 1 | TL | 1712.88 | 1712.88 | 0 | 45,075,789.47 | Standard | 10143.4 | 0.1689 | 5.9218 | 0 | 0 |
| 2026-W36 | KX4410725 | KF-1037 | LIST | 2 | TL | 1419.55 | 1419.55 | 0.0004 | 3,324,473.07 | Standard | 10143.4 | 0.1399 | 7.1455 | 0 | 0 |
| 2026-W36 | KX4410916 | KF-1037 | LIST | 3 | TL | 2655.5 | 2655.5 | 0.0015 | 1,807,692.31 | Standard | 10143.4 | 0.2618 | 3.8198 | 0 | 0 |
| 2026-W36 | KX4412759 | KF-1079 | LIST | 4 | PCL | 37.99 | 75 | 0.0001 | 1000000 | Standard | 7361.59 | 0.0102 | 98.1545 | 0 | 0 |
| 2026-W36 | KX4412376 | KF-1014 | LIST | 5 | LTL | 405.45 | 405.45 | 0.0015 | 279043 | Standard | 10143.4 | 0.04 | 25.0176 | 125 | 3127.2 |
| 2026-W36 | KX4413543 | KF-1041 | LIST | 6 | LTL | 704.62 | 704.62 | 0.0044 | 160579 | Standard | 10143.4 | 0.0695 | 14.3956 | 0 | 0 |
| 2026-W36 | KX4410438 | KF-1037 | LIST | 7 | TL | 3132.32 | 3132.32 | 0.0225 | 139041 | Standard | 10143.4 | 0.3088 | 3.2383 | 0 | 0 |
| 2026-W36 | KX4416052 | KF-1086 | LIST | 8 | LTL | 1821.89 | 1821.89 | 0.0132 | 137959 | Standard | 7212.18 | 0.2526 | 3.9586 | 0 | 0 |
| 2026-W36 | KX4411876 | KF-1037 | LIST | 9 | TL | 1891.11 | 1891.11 | 0.0142 | 132831 | Standard | 10143.4 | 0.1864 | 5.3637 | 0 | 0 |
| 2026-W36 | KX4413970 | KF-1014 | LIST | 10 | TL | 1662.18 | 1662.18 | 0.0134 | 123794 | Standard | 10143.4 | 0.1639 | 6.1025 | 29.99 | 183.013 |
| 2026-W36 | KX4414645 | KF-1022 | LIST | 11 | IML | 4858.95 | 4858.95 | 0.0401 | 121246 | Standard | 10143.4 | 0.479 | 2.0876 | 0 | 0 |
| 2026-W36 | KX4415490 | KF-1041 | LIST | 12 | TL | 4836.66 | 4836.66 | 0.0425 | 113699 | Standard | 10143.4 | 0.4768 | 2.0972 | 0 | 0 |
| 2026-W36 | KX4413319 | KF-1022 | LIST | 13 | TL | 2121.68 | 2121.68 | 0.0201 | 105672 | Standard | 10143.4 | 0.2092 | 4.7808 | 0 | 0 |
| 2026-W36 | KX4410728 | KF-1086 | LIST | 14 | TL | 1595.66 | 1595.66 | 0.0157 | 101946 | Standard | 7212.18 | 0.2212 | 4.5199 | 0 | 0 |
| 2026-W36 | KX4414876 | KF-1022 | LIST | 15 | TL | 929.47 | 929.47 | 0.0096 | 97042.2 | Standard | 10143.4 | 0.0916 | 10.9131 | 0 | 0 |
| 2026-W36 | KX4413504 | KF-1022 | LIST | 16 | LTL | 1303.43 | 1303.43 | 0.0137 | 94912.3 | Standard | 10143.4 | 0.1285 | 7.7821 | 0 | 0 |
| 2026-W36 | KX4412959 | KF-1108 | LIST | 17 | LTL | 672.69 | 672.69 | 0.0071 | 94518.8 | Standard | 10113.2 | 0.0665 | 15.034 | 0 | 0 |
| 2026-W36 | KX4411332 | KF-1022 | LIST | 18 | IML | 1939.56 | 1939.56 | 0.0209 | 92975.4 | Standard | 10143.4 | 0.1912 | 5.2297 | 0 | 0 |
| 2026-W36 | KX4412197 | KF-1037 | LIST | 19 | TL | 1458.74 | 1458.74 | 0.0157 | 92889.7 | Standard | 10143.4 | 0.1438 | 6.9535 | 0 | 0 |
| 2026-W36 | KX4415214 | KF-1070 | LIST | 20 | LTL | 776.29 | 776.29 | 0.0085 | 91608.4 | Standard | 10143.4 | 0.0765 | 13.0665 | 51.79 | 676.715 |
| 2026-W36 | KX4411967 | KF-1037 | LIST | 21 | LTL | 333.7 | 333.7 | 0.004 | 84119 | Standard | 10143.4 | 0.0329 | 30.3968 | 0 | 0 |
| 2026-W36 | KX4415836 | KF-1063 | LIST | 22 | LTL | 795 | 795 | 0.0101 | 78853.4 | Standard | 10143.4 | 0.0784 | 12.759 | 0 | 0 |
| 2026-W36 | KX4412553 | KF-1058 | LIST | 23 | TL | 3088.78 | 3088.78 | 0.0415 | 74489.5 | Standard | 10143.4 | 0.3045 | 3.284 | 0 | 0 |
| 2026-W36 | KX4415160 | KF-1014 | LIST | 24 | EXP | 6451.99 | 12904 | 0.1864 | 69211 | Standard | 10143.4 | 1 | 1 | 0 | 0 |
| 2026-W36 | KX4413115 | KF-1022 | LIST | 25 | IML | 2483.27 | 2483.27 | 0.038 | 65430.1 | Standard | 10143.4 | 0.2448 | 4.0847 | 0 | 0 |
| 2026-W36 | KX4412009 | KF-1014 | LIST | 26 | LTL | 301.88 | 301.88 | 0.0047 | 64725.6 | Standard | 10143.4 | 0.0298 | 33.6008 | 15.99 | 537.276 |
| 2026-W36 | KX4413774 | KF-1037 | LIST | 27 | TL | 3913.88 | 3913.88 | 0.0611 | 64015.1 | Standard | 10143.4 | 0.3859 | 2.5916 | 0 | 0 |
| 2026-W36 | KX4413396 | KF-1041 | LIST | 28 | TL | 1833.82 | 1833.82 | 0.0297 | 61686.6 | Standard | 10143.4 | 0.1808 | 5.5313 | 0 | 0 |
| 2026-W36 | KX4412565 | KF-1014 | LIST | 29 | TL | 1352.54 | 1352.54 | 0.0242 | 55945.6 | Standard | 10143.4 | 0.1333 | 7.4995 | 0 | 0 |
| 2026-W36 | KX4411620 | KF-1014 | LIST | 30 | TL | 2003.77 | 2003.77 | 0.0378 | 52993 | Standard | 10143.4 | 0.1975 | 5.0622 | 0 | 0 |
| 2026-W36 | KX4411423 | KF-1037 | LIST | 31 | LTL | 557.64 | 557.64 | 0.0112 | 49940.9 | Standard | 10143.4 | 0.055 | 18.1899 | 0 | 0 |
| 2026-W36 | KX4413837 | KF-1041 | LIST | 32 | IML | 2737.43 | 2737.43 | 0.0552 | 49576.8 | Standard | 10143.4 | 0.2699 | 3.7054 | 0 | 0 |
| 2026-W36 | KX4412740 | KF-1022 | LIST | 33 | TL | 2600.79 | 2600.79 | 0.0535 | 48622.9 | Standard | 10143.4 | 0.2564 | 3.9001 | 0 | 0 |
| 2026-W36 | KX4412056 | KF-1108 | LIST | 34 | TL | 3403.9 | 3403.9 | 0.0703 | 48405.9 | Standard | 10113.2 | 0.3366 | 2.9711 | 0 | 0 |
| 2026-W36 | KX4415397 | KF-1041 | LIST | 35 | IML | 1694.93 | 1694.93 | 0.0353 | 48061.3 | Standard | 10143.4 | 0.1671 | 5.9846 | 0 | 0 |
| 2026-W36 | KX4410440 | KF-1058 | LIST | 36 | EXP | 1706.48 | 3412.96 | 0.073 | 46752.9 | Standard | 10143.4 | 0.3365 | 2.972 | 0 | 0 |
| 2026-W36 | KX4410829 | KF-1041 | LIST | 37 | EXP | 1091.69 | 2183.38 | 0.0467 | 46745.3 | Standard | 10143.4 | 0.2153 | 4.6457 | 0 | 0 |
| 2026-W36 | KX4412205 | KF-1058 | LIST | 38 | PCL | 337.61 | 337.61 | 0.0072 | 46599 | Standard | 10143.4 | 0.0333 | 30.0447 | 0 | 0 |
| 2026-W36 | KX4410268 | KF-1037 | LIST | 39 | TL | 998.79 | 998.79 | 0.0219 | 45523.7 | Standard | 10143.4 | 0.0985 | 10.1557 | 0 | 0 |
| 2026-W36 | KX4414347 | KF-1022 | LIST | 40 | IML | 4492.72 | 4492.72 | 0.1017 | 44161.9 | Standard | 10143.4 | 0.4429 | 2.2577 | 0 | 0 |
| 2026-W36 | KX4413231 | KF-1014 | LIST | 41 | TL | 2967.35 | 2967.35 | 0.0673 | 44109.1 | Standard | 10143.4 | 0.2925 | 3.4183 | 144.15 | 492.753 |
| 2026-W36 | KX4414936 | KF-1058 | LIST | 42 | EXP | 736.56 | 1473.12 | 0.0349 | 42194 | Standard | 10143.4 | 0.1452 | 6.8857 | 357.32 | 2460.38 |
| 2026-W36 | KX4410241 | KF-1070 | LIST | 43 | TL | 1891.67 | 1891.67 | 0.0481 | 39287 | Standard | 10143.4 | 0.1865 | 5.3621 | 118.23 | 633.966 |
| 2026-W36 | KX4413381 | KF-1063 | LIST | 44 | EXP | 1299.47 | 2598.94 | 0.0678 | 38354.5 | Standard | 10143.4 | 0.2562 | 3.9029 | 0 | 0 |
| 2026-W36 | KX4414390 | KF-1041 | LIST | 45 | TL | 646.99 | 646.99 | 0.0171 | 37818 | Standard | 10143.4 | 0.0638 | 15.6778 | 0 | 0 |
| 2026-W36 | KX4414678 | KF-1014 | LIST | 46 | IML | 2297.03 | 2297.03 | 0.062 | 37076.4 | Standard | 10143.4 | 0.2265 | 4.4159 | 0 | 0 |
| 2026-W36 | KX4411223 | KF-1041 | LIST | 47 | TL | 2222.62 | 2222.62 | 0.0625 | 35574.4 | Standard | 10143.4 | 0.2191 | 4.5637 | 0 | 0 |
| 2026-W36 | KX4412062 | KF-1014 | LIST | 48 | IML | 1920.18 | 1920.18 | 0.0544 | 35292.2 | Standard | 10143.4 | 0.1893 | 5.2825 | 840.35 | 4439.17 |
| 2026-W36 | KX4412411 | KF-1022 | LIST | 49 | TL | 1571.35 | 1571.35 | 0.046 | 34173.2 | Standard | 10143.4 | 0.1549 | 6.4552 | 0 | 0 |
| 2026-W36 | KX4410908 | KF-1041 | LIST | 50 | LTL | 852.69 | 852.69 | 0.025 | 34057.2 | Standard | 10143.4 | 0.0841 | 11.8958 | 0 | 0 |
| 2026-W36 | KX4411098 | KF-1041 | LIST | 51 | TL | 4366.15 | 4366.15 | 0.1292 | 33797.9 | Standard | 10143.4 | 0.4304 | 2.3232 | 0 | 0 |
| 2026-W36 | KX4416012 | KF-1014 | LIST | 52 | TL | 1920.14 | 1920.14 | 0.0616 | 31158.5 | Standard | 10143.4 | 0.1893 | 5.2826 | 0 | 0 |
| 2026-W36 | KX4410787 | KF-1037 | LIST | 53 | LTL | 528.22 | 528.22 | 0.0175 | 30171.9 | Standard | 10143.4 | 0.0521 | 19.203 | 0 | 0 |
| 2026-W36 | KX4412824 | KF-1041 | LIST | 54 | TL | 2182.9 | 2182.9 | 0.0729 | 29939.2 | Standard | 10143.4 | 0.2152 | 4.6468 | 0 | 0 |
| 2026-W36 | KX4412792 | KF-1058 | LIST | 55 | TL | 3946.04 | 3946.04 | 0.14 | 28179.2 | Standard | 10143.4 | 0.389 | 2.5705 | 432.89 | 1112.76 |
| 2026-W36 | KX4414947 | KF-1014 | LIST | 56 | TL | 2356.74 | 2356.74 | 0.0886 | 26606.7 | Standard | 10143.4 | 0.2323 | 4.304 | 0 | 0 |
| 2026-W36 | KX4412773 | KF-1014 | LIST | 57 | TL | 1755 | 1755 | 0.0661 | 26560.7 | Standard | 10143.4 | 0.173 | 5.7797 | 0 | 0 |

… (611 more rows and more columns in the original file)

**Sheet: Cut-offs**

| Cut-off scores by batch and client |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The score an audited invoice had to beat. Lower of the list cut-off and the client’s own next score. |   |   |   |   |   |   |   |   |
| List cut-off |   |   |   |   |   |   |   |   |
| Batch | List closed after | Why closed | Position that sets the cut-off | List cut-off score |   |   |   |   |
| 2026-W36 | 160 | 160 reached | 161 (first not audited) | 10143.4 |   |   |   |   |
| 2026-W37 | 160 | 160 reached | 161 (first not audited) | 8013.76 |   |   |   |   |
| 2026-W38 | 97 | Rate system down | 98 (first not audited) | 14800.5 |   |   |   |   |
| 2026-W39 | 127 | 20th overcharge | 127 (the 20th overcharge itself) | 11928.4 |   |   |   |   |
| Cut-off by client |   |   |   |   |   |   |   |   |
| Batch | Client | Invoices in batch | Audited | Client’s 5th highest score | Standard cut-off | Taken to twelve? | Client’s 13th highest score | Follow-up cut-off |
| 2026-W36 | KF-1014 | 417 | 34 | 55945.6 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1022 | 298 | 32 | 92975.4 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1037 | 258 | 22 | 92889.7 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1041 | 219 | 33 | 48061.3 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1058 | 169 | 10 | 28179.2 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1063 | 139 | 8 | 13501.4 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1070 | 108 | 6 | 15034.1 | 10143.4 | No |   | 10143.4 |
| 2026-W36 | KF-1079 | 83 | 4 | 7361.59 | 7361.59 | No |   | 7361.59 |
| 2026-W36 | KF-1086 | 67 | 4 | 7212.18 | 7212.18 | No |   | 7212.18 |
| 2026-W36 | KF-1093 | 49 | 4 | 2111.81 | 2111.81 | No |   | 2111.81 |
| 2026-W36 | KF-1102 | 43 | 4 | 7867.1 | 7867.1 | No |   | 7867.1 |
| 2026-W36 | KF-1108 | 35 | 4 | 10113.2 | 10113.2 | No |   | 10113.2 |
| 2026-W36 | KF-1115 | 28 | 4 | 825.65 | 825.65 | No |   | 825.65 |
| 2026-W36 | KF-1121 | 26 | 4 | 667 | 667 | No |   | 667 |
| 2026-W36 | KF-1129 | 21 | 4 | 984.88 | 984.88 | No |   | 984.88 |
| 2026-W37 | KF-1014 | 355 | 28 | 19477.2 | 8013.76 | Yes | 13846.7 | 8013.76 |
| 2026-W37 | KF-1022 | 291 | 42 | 97338.9 | 8013.76 | Yes | 24288.5 | 8013.76 |
| 2026-W37 | KF-1037 | 240 | 28 | 44912.9 | 8013.76 | Yes | 16677.7 | 8013.76 |
| 2026-W37 | KF-1041 | 203 | 35 | 82248.9 | 8013.76 | Yes | 24039.4 | 8013.76 |
| 2026-W37 | KF-1058 | 158 | 12 | 13501.6 | 8013.76 | Yes | 5387.52 | 5387.52 |
| 2026-W37 | KF-1063 | 127 | 4 | 7848.25 | 7848.25 | No | 3220.69 | 7848.25 |
| 2026-W37 | KF-1070 | 109 | 12 | 7283.32 | 7283.32 | Yes | 3993.31 | 3993.31 |
| 2026-W37 | KF-1079 | 85 | 12 | 8433.04 | 8013.76 | Yes | 2744.44 | 2744.44 |
| 2026-W37 | KF-1086 | 59 | 4 | 4317.19 | 4317.19 | No | 1846.4 | 4317.19 |
| 2026-W37 | KF-1093 | 48 | 4 | 2426.88 | 2426.88 | No | 772.87 | 2426.88 |
| 2026-W37 | KF-1102 | 38 | 12 | 760.52 | 760.52 | Yes | 473.84 | 473.84 |
| 2026-W37 | KF-1108 | 31 | 12 | 3686.05 | 3686.05 | Yes | 1402.4 | 1402.4 |
| 2026-W37 | KF-1115 | 28 | 4 | 990.01 | 990.01 | No | 374.81 | 990.01 |
| 2026-W37 | KF-1121 | 24 | 4 | 1091.34 | 1091.34 | No | 427.44 | 1091.34 |
| 2026-W37 | KF-1129 | 18 | 12 | 604.61 | 604.61 | Yes | 116.89 | 116.89 |
| 2026-W38 | KF-1014 | 417 | 14 | 40916.2 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1022 | 301 | 26 | 173427 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1037 | 249 | 14 | 77229 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1041 | 217 | 20 | 204793 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1058 | 178 | 5 | 15476.6 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1063 | 158 | 7 | 46914.7 | 14800.5 | No |   | 14800.5 |
| 2026-W38 | KF-1070 | 116 | 4 | 14752.1 | 14752.1 | No |   | 14752.1 |
| 2026-W38 | KF-1079 | 94 | 4 | 14111.9 | 14111.9 | No |   | 14111.9 |
| 2026-W38 | KF-1086 | 69 | 4 | 7491.79 | 7491.79 | No |   | 7491.79 |
| 2026-W38 | KF-1093 | 56 | 4 | 3351.05 | 3351.05 | No |   | 3351.05 |
| 2026-W38 | KF-1102 | 43 | 4 | 1318.09 | 1318.09 | No |   | 1318.09 |
| 2026-W38 | KF-1108 | 34 | 4 | 2775.38 | 2775.38 | No |   | 2775.38 |
| 2026-W38 | KF-1115 | 30 | 4 | 670.48 | 670.48 | No |   | 670.48 |
| 2026-W38 | KF-1121 | 28 | 4 | 1292.66 | 1292.66 | No |   | 1292.66 |
| 2026-W38 | KF-1129 | 21 | 4 | 1211.27 | 1211.27 | No |   | 1211.27 |
| 2026-W39 | KF-1014 | 383 | 19 | 31905.2 | 11928.4 | No |   | 11928.4 |
| 2026-W39 | KF-1022 | 294 | 39 | 126399 | 11928.4 | No |   | 11928.4 |
| 2026-W39 | KF-1037 | 261 | 14 | 70402.3 | 11928.4 | No |   | 11928.4 |
| 2026-W39 | KF-1041 | 208 | 26 | 74430.3 | 11928.4 | No |   | 11928.4 |
| 2026-W39 | KF-1058 | 171 | 5 | 12276.4 | 11928.4 | No |   | 11928.4 |

… (11 more rows in the original file)

**Sheet: W37 follow-up pairs**

| W37: extra margin from the follow-up rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| When one overcharge sends the desk to another in the same client, the two are not independent. Each pair adds (or subtracts) a term. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Client | Invoice A (set off the follow-ups) | Invoice B | Overcharge A | Overcharge B | Weight A | Weight B | Standard cut-off without the pair | Follow-up cut-off without the pair | Chance A (std) | Chance A (f-up) | Chance B (std) | Chance B (f-up) | Chance both audited | Term added to variance |
| KF-1058 | KX4420540 | KX4418266 | 147.44 | 160.18 | 18.2702 | 5.017 | 8011.57 | 5387.52 | 0.0368 | 0.0547 | 0.134 | 0.1993 | 0.0097 | -520277 |
| KF-1070 | KX4420894 | KX4419398 | 125 | 27.84 | 5.8655 | 4.9128 | 7283.32 | 3993.31 | 0.1705 | 0.311 | 0.1116 | 0.2035 | 0.0504 | 62407.1 |
| KF-1070 | KX4420894 | KX4416435 | 125 | 262.4 | 5.8655 | 2.2309 | 7283.32 | 3993.31 | 0.1705 | 0.311 | 0.2458 | 0.4482 | 0.1109 | 267102 |
| KF-1070 | KX4420894 | KX4421664 | 125 | 110 | 5.8655 | 2.731 | 7283.32 | 3993.31 | 0.1705 | 0.311 | 0.2008 | 0.3662 | 0.0906 | 137073 |
| KF-1079 | KX4421623 | KX4418445 | 62.93 | 43.61 | 76.4088 | 8.4512 | 8013.76 | 2744.44 | 0.0131 | 0.0382 | 0.0405 | 0.1183 | 0.0026 | 1,406,019.06 |
| KF-1108 | KX4420687 | KX4418573 | 150 | 43.38 | 2.1883 | 1.6629 | 3686.05 | 1402.4 | 0.457 | 1 | 0.2288 | 0.6014 | 0.3991 | 14743.7 |
| KF-1129 | KX4417722 | KX4417656 | 87.45 | 31.29 | 1 | 1 | 604.61 | 116.89 | 1 | 1 | 0.2342 | 1 | 1 | 0 |
| KF-1129 | KX4417722 | KX4417831 | 87.45 | 29.05 | 1 | 1 | 604.61 | 116.89 | 1 | 1 | 0.2581 | 1 | 1 | 0 |
| KF-1129 | KX4417722 | KX4417029 | 87.45 | 51.23 | 1 | 1 | 604.61 | 116.89 | 1 | 1 | 0.4328 | 1 | 1 | 0 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   | 1,367,067.97 |
| KF-1058 had two overcharges on the list, so A and B set off the follow-ups for each other. Formula and proof: methods note, section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Notes**

| Notes |   |
|---|---|
| Sheets |   |
| September | Total, batches and clients. Start here. |
| Client pages | What to print for each client and how to word it. |
| Client by batch | The sums behind the batch and client figures. |
| Load weights | For loading: plain values, one header row, 668 rows, one weight per invoice. The weight is exact to six decimals. |
| Invoices | The same weights as live formulas, with the score, cut-off and chance of audit. |
| Cut-offs | Where each cut-off score comes from. |
| W37 follow-up pairs | The extra variance terms the follow-up rule needs. |
| Using the weights |   |
| Estimate | Sum of weight × overcharge over any set of invoices: a batch, a client, a carrier, a service. |
| Formula margin | 1.96 × square root of the sum of overcharge² × weight × (weight − 1). For sets that include W37, add the follow-up pair terms that fall in the set. |
| Underbilled invoices | Code UND counts as an overcharge of zero (AP-114, 6.2). There were ten. |
| The zero weight | KX4428616 in W39 closed the list as the 20th overcharge. Its score is the cut-off, so it carries no weight. Load the zero; do not drop or replace it. |
| What the weights are for | They are proved for overcharges. Do not use the W37 weights to total anything that is not zero on correct invoices, such as billed dollars. |
| Checks |   |
| Loaded weights equal the worked weights | OK |
| Invoice order is the same on both sheets | OK |
| Loaded weights reproduce the total | OK |
| Clients add to batches | OK |
| Client billed totals add to the register | OK |
