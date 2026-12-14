# Linz, "An Introduction to Formal Languages and Automata", Section 2.4: DFA minimization (procedures mark and reduce)

Source note (read this first). I could not get the book text directly: the O'Reilly copy of the 7th-edition chapter returned 403, and I did not use the full-book PDFs that turned up on a university portal (they look like unauthorized copies). The main source is Oleg Gutik's Lecture 7 Beamer slides for "Formal Languages, Automata and Codes" (Ivan Franko National University of Lviv). They follow Linz Section 2.4 almost word for word and use Linz's numbering: Example 2.14, Definition 2.8, procedure mark, Theorem 2.3, Example 2.15, procedure reduce, Example 2.16, Theorem 2.4. I pulled the text out of the PDF's compressed streams. The diagrams arrived as label fragments only, so the transition tables below are partly reconstructed. Each reconstruction is flagged where it appears.
- Main source: [Gutik, Lecture 7 slides (PDF)](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- Second source: [johngrib wiki, Korean study notes on Linz 2.4](https://johngrib.github.io/wiki/f-l-a-02-04). It gives the same Definition 2.8, mark, reduce and Theorems 2.3/2.4, but has no examples and never names the edition.
- The [Cunningham (Ole Miss) notes on Linz Ch. 2, 5th ed.](https://john.cs.olemiss.edu/~hcc/csci311/notes/chap02/ch02.pdf) list section 2.4 in their contents and then say only that the section is not covered in that course. They do confirm that the 5th edition has the section, under the title "Reduction of the Number of States in Finite Automata".
- Edition consistency: the slides and the wiki agree on all the numbering (Definition 2.8, Theorems 2.3/2.4, Examples 2.14–2.16). The section title appears in both the 5th-edition contents and the 7th-edition O'Reilly listing ([O'Reilly 7th ed. 2.4 page](https://www.oreilly.com/library/view/an-introduction-to/9781284231618/xhtml/9781284231601_CH02_04.xhtml)). I could not check page by page that the 3rd, 5th and 6th editions use identical wording. Every source agrees on the numbering and the procedures.

## Q1. How does Linz define indistinguishable and distinguishable states (Definition 2.8)?

### Takeaway
Linz defines the two terms through the extended transition function δ* and the final states F, quantified over every string w in Σ*. He notes that every pair is one or the other, and that indistinguishability behaves like an equivalence relation.

### Cited Findings
- Definition 2.8 (paraphrase). States p and q of a DFA are **indistinguishable** if, for every w in Σ*, δ*(p,w) ∈ F implies δ*(q,w) ∈ F, and δ*(p,w) ∉ F implies δ*(q,w) ∉ F. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)
- If some string w sends one of p, q to a final state and the other to a non-final state, then p and q are **distinguishable by the string w**. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- Linz then says every pair is either indistinguishable or distinguishable. He says indistinguishability has the properties of an equivalence relation, using transitivity as the example: if p ~ q and q ~ r, then p ~ r. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- The section's strategy is stated explicitly: reduce states by finding and combining indistinguishable states, starting with a method that finds the *distinguishable* pairs. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- The section opens with Example 2.14. It shows two equivalent DFAs: (a) with six states q0–q5 and (b) with three states. Linz points out that q5 in (a) is **inaccessible** (unreachable from q0) and can be deleted together with its transitions. Even after that, (a) is redundant: the part reached after δ(q0,0) mirrors the part reached after δ(q0,1), and (b) merges the two. He motivates minimization by storage: representing an automaton takes space proportional to its number of states. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)

### Inferences
- Read literally, the wording for "distinguishable" is a little odd: it says "δ*(p,w) ∈ F implies δ*(q,w) ∉ F, or vice versa". The intended meaning is the usual one, exactly one of δ*(p,w), δ*(q,w) is in F. Students should read it that way.
- Linz states the equivalence-relation property without proof. Proving it appears to be left to the reader, possibly as an exercise; I did not confirm the exercise list.

### Gaps
- I could not confirm the exact page numbers, or whether the 3rd-edition wording matches the 5th/6th word for word.

## Q2. What are the exact steps of procedure mark?

### Takeaway
Procedure mark has three steps. (1) Remove inaccessible states by enumerating simple paths from the initial state. (2) Mark every pair with one final and one non-final state. (3) Repeat a pass over all pairs and all symbols, marking (p,q) whenever (δ(p,a), δ(q,a)) is already marked, until a whole pass marks nothing new.

### Cited Findings
- **Step 1.** Remove all inaccessible states. Linz says this can be done by enumerating all simple paths of the DFA's graph that start at the initial state; any state not on some such path is inaccessible. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)
- **Step 2.** Consider all pairs of states (p,q). If p ∈ F and q ∉ F, or the reverse, mark (p,q) as distinguishable. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- **Step 3.** Repeat the following until no previously unmarked pair gets marked. For all pairs (p,q) and all a ∈ Σ, compute δ(p,a) = p_a and δ(q,a) = q_a. If (p_a, q_a) is marked as distinguishable, mark (p,q) as distinguishable. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)
- Linz claims this is an algorithm that marks *all* distinguishable pairs, and proves it in Theorem 2.3 (see Q5). — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)

### Inferences
Implementation notes for comparing with a table-filling version:
- Pass structure. Step 3 is a fixpoint loop made of whole passes: "repeat until a pass marks nothing new". Linz's proof relies on passes. After pass n, every pair distinguishable by a string of length ≤ n is marked. An instructor's version may mark in place within a pass, so a pair marked early in a pass can trigger marks later in the same pass. That only speeds convergence. The final set of marked pairs is the same, though the number of passes, and any per-pass intermediate table, can differ from Linz's pass-by-pass account.
- Linz's text says "for all pairs (p,q)". In practice only unmarked pairs need checking, because marked pairs stay marked. Marks are never removed.
- If p_a = q_a, the pair (p_a, q_a) is the same state twice. It is never marked, so it never causes a mark. A table usually has no diagonal cells, so the implementer must handle this case explicitly.
- Step 3 only ever looks up whether (p_a, q_a) is marked. Linz does not record a dependency list or a witness string. Some instructors write the distinguishing symbol or string into each cell; that is an extension, not Linz.
- Step 1, "enumerate all simple paths", gives the same set of states as an ordinary BFS/DFS reachability search from q0. Enumerating simple paths can take exponential time, so an implementation should just compute reachability. That is a substitution, not Linz's wording.
- Step 1 matters for correctness, not only tidiness. Theorem 2.4's minimality proof needs every state of the reduced machine to be reachable (Q5). Without step 1, reduce can produce a DFA that accepts the right language but is not minimal.

### Gaps
- None of my sources say whether the text explicitly orders pairs or symbols. The procedure as given has no order.

## Q3. Does Linz use a triangular table, a pairwise list, or a partition?

### Takeaway
No triangular table. Linz states mark abstractly over "all pairs (p,q)". He then says it can be implemented by **partitioning the states into equivalence classes**, splitting a class whenever two of its states are found distinguishable. His worked Example 2.15 uses this partition-splitting style, not pair marking.

### Cited Findings
- After Theorem 2.3, Linz notes that mark can be implemented by partitioning the states into equivalence classes. Whenever two states are found distinguishable, they are immediately put into separate classes. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- Example 2.15 starts from the final/non-final partition {q0,q1,q3} | {q2,q4} and splits classes from there (details in Q7). — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- The johngrib wiki's summary of the section also works only with pairs in prose and never mentions a table. — [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)

### Inferences
- For students: Linz's *procedure* is pair marking, logically the same as table filling. His *example* is closer to Moore-style partition refinement. An instructor's triangular table is one concrete data structure for Linz's "all pairs" set. Both give the same final equivalence classes. The intermediate states look different: crossed cells versus a sequence of partitions.
- Linz's informal description of the partition version, "put them into separate classes", does not say how a class like {q0,q1,q3} splits when several states differ. The example shows the result ({q0} and {q1,q3}) without a stated rule.

### Gaps
- No triangular or staircase table appears anywhere in the sources I could access. I cannot fully rule out a table in an exercise or figure of some edition.

## Q4. What are the steps of procedure reduce?

### Takeaway
reduce takes the equivalence classes from mark and makes one new state per class, labelled by concatenating the indices of its members (e.g. "13" for {q1,q3}). Each original transition δ(q_r,a) = q_p becomes a transition between the classes of q_r and q_p. The start state is the state whose label contains 0. The final states are those whose labels contain the index of an original final state.

### Cited Findings
Given M = (Q, Σ, δ, q0, F), reduce builds M̂ = (Q̂, Σ, δ̂, q̂0, F̂) in five steps (paraphrased), per [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf) and [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04):
  1. Use procedure mark to generate the equivalence classes, say {q_i, q_j, ..., q_k}.
  2. For each class {q_i, q_j, ..., q_k} of indistinguishable states, create a state of M̂ labelled i j ... k (indices concatenated).
  3. For each transition rule δ(q_r, a) = q_p of M, find the classes containing q_r and q_p. If q_r ∈ {q_i,...,q_k} and q_p ∈ {q_l,...,q_n}, add the rule δ̂(ij...k, a) = lm...n.
  4. The initial state q̂0 is the state of M̂ whose label includes the symbol 0.
  5. F̂ is the set of all states whose label contains some i with q_i ∈ F.
- Linz says that once the classes are known, building the minimal DFA is straightforward. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)

### Inferences
- Naming convention: in the figures merged states are written with concatenated subscripts ("0", "13", "2", "4"), not {q1,q3}. Concatenation breaks down once indices reach two digits (q1,q2 vs q12). An implementation should use sets or separated labels.
- Step 3 loops over every original transition, so many rules come out identical (q1 and q3 both give 13 → 2 on 0). They agree precisely because mark has finished: members of one class must go to the same class on each symbol. In an implementation, any one representative per class is enough.
- Step 5 says "contains some i with q_i ∈ F". After mark, a class is either all-final or all-non-final (step 2 split them), so "some" and "all" give the same answer.
- Step 4 relies on the initial state being named q0. A general implementation should use "the class containing q0".

### Gaps
- None of the sources show Linz discussing what happens if mark was run without step 1 before reduce. That would leave unreachable classes in M̂.

## Q5. Theorems 2.3 and 2.4: termination, correctness, minimality

### Takeaway
Theorem 2.3: mark terminates and finds exactly the distinguishable pairs. The proof is by induction on the length of the distinguishing string, with one pass per length. Theorem 2.4: reduce yields an equivalent DFA that is minimal. The equivalence part is left as an exercise. Minimality is a pigeonhole contradiction that uses the facts that all states of M̂ are reachable and pairwise distinguishable.

### Cited Findings
- **Theorem 2.3.** Applied to any DFA M = (Q, Σ, δ, q0, F), mark terminates and determines all pairs of distinguishable states. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04) (the wiki states it without proof)
- Proof outline (paraphrase), from the [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf):
  - Termination: there are only finitely many pairs to mark. Soundness, meaning every marked pair really is distinguishable, is called easy.
  - Key lemma: q_i and q_j are distinguishable by a string of length n iff for some a, δ(q_i,a) = q_k and δ(q_j,a) = q_l with q_k, q_l distinguishable by a string of length n−1.
  - Induction: step 2 marks the pairs distinguished by λ (length 0, the base case). After the n-th pass of step 3, all pairs distinguishable by strings of length ≤ n are marked.
  - Completeness: if a pass marks nothing, no pair is distinguishable *only* by strings of that length, so none is distinguishable only by longer strings either. Hence every distinguishable pair is marked when the loop stops.
- **Theorem 2.4.** For any DFA M, reduce yields a DFA M̂ with L(M) = L(M̂). Moreover M̂ is minimal: no DFA with fewer states accepts L(M). — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)
- Proof outline (paraphrase), from the [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf):
  - Equivalence is "relatively easy", by induction like the DFA/NFA equivalence proof. One shows δ*(q_i,w) = q_j iff the label of δ̂*(q_i,w) has the form ...j.... Linz leaves this as an exercise.
  - Minimality: suppose M̂ has states p0..pm and an equivalent M1 has fewer. M̂ has no inaccessible states, so there are distinct strings w1..wm with δ̂*(p0,wi) = pi. By pigeonhole, two of them, wk and wl, lead M1 to the same state. pk and pl are distinguishable by some x, so M̂ accepts exactly one of wk·x and wl·x. M1 accepts both or rejects both, a contradiction.

### Inferences
- The proof of Theorem 2.3 gives a bound on the number of passes: each pass that marks something extends the length of the longest needed distinguishing string by one. In the worst case the pass count is about the number of states, which gives a polynomial running time overall. Linz does not state a complexity bound in the material I saw.
- The minimality proof explicitly uses "no inaccessible states in M̂". This is why step 1 of mark is part of the algorithm.

### Gaps
- I could not see whether Linz gives any running-time analysis or mentions faster algorithms such as Hopcroft's.

## Q6. Does Linz assume δ is total (complete DFA with a trap state)? How are trap states treated?

### Takeaway
Yes. Linz's DFA definition makes δ: Q × Σ → Q a total function, and mark step 3 computes δ(p,a) for every a, which only works if δ is total. Section 2.4 says nothing specific about trap states: a trap state is just another state and is marked and merged like any other. Example 2.15 contains a final trap state (q4, looping on 0 and 1).

### Cited Findings
- Cunningham's notes on Linz's DFA definition (5th ed.) say δ: Q × Σ → Q is a total function, and that δ and δ* are total. — [Cunningham notes, Linz Ch. 2 (HTML)](https://john.cs.olemiss.edu/~hcc/csci311/notes/chap02/ch02.html)
- The same notes caption Linz Fig. 2.2 (Example 2.2, accepting a^n b) as a "DFA Transition Graph with Trap State". Linz brings in trap states in Section 2.1 as ordinary states, so that δ is total. — [Cunningham notes, Linz Ch. 2 (HTML)](https://john.cs.olemiss.edu/~hcc/csci311/notes/chap02/ch02.html)
- Mark step 3 is defined "for all a ∈ Σ" and computes δ(p,a) and δ(q,a). — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- General background: under the standard definition a DFA is complete, and incomplete machines are usually completed by adding a trap state. — [OpenDSA FL slides](https://opendsa-server.cs.vt.edu/ODSA/Books/FLslides/html/DFA.html); [Wikipedia: DFA](https://en.wikipedia.com/wiki/DFSA)

### Inferences
- Before running mark on an instructor's example that leaves out dead-state edges, add an explicit non-final trap state and send every missing transition to it. That trap state is then compared like any other state. All non-final, non-accepting "dead" states become one class, so several dead states merge into one.
- In Example 2.15 the trap state q4 is *final*. It forms its own class {q4} because on 0 it stays in F while q2 goes to the non-final q3.
- Linz's minimal DFA always contains the trap state when one is needed for totality. Textbooks that allow partial DFAs may report one state fewer.

### Gaps
- I did not find any explicit statement in 2.4 about removing or keeping dead (non-final trap) states.

## Q7. Linz's worked examples (2.14, 2.15, 2.16; Figures around 2.17–2.19)

### Takeaway
Example 2.14 motivates the section with a 6-state DFA, which has an inaccessible state, and an equivalent 3-state DFA. Example 2.15 runs mark on a 5-state DFA with final states {q2,q4} by splitting partitions, ending with the classes {q0}, {q1,q3}, {q2}, {q4}. Example 2.16 applies reduce to get the 4-state minimal DFA with states 0, 13, 2, 4.

### Cited Findings
- **Example 2.14:** (a) has states q0–q5, with q5 unreachable from q0; (b) has three states q0, q1, q2. The two are equivalent. Linz uses the example to introduce inaccessible states and the "mirror image" redundancy. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- **Example 2.15**, from the [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf). Input: a DFA with states q0..q4 over {0,1}.
  - Step 2 of mark gives the classes {q0,q1,q3} (non-final) and {q2,q4} (final).
  - δ(q0,0) = q1 and δ(q1,0) = q2, which lie in different classes. So q0 and q1 are distinguishable, and {q0,q1,q3} splits into {q0} and {q1,q3}.
  - δ(q2,0) = q3 and δ(q4,0) = q4. So {q2,q4} splits into {q2} and {q4}.
  - "The rest of the computations show that no further splitting is needed."
- **Example 2.16**, from the [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf). Continuing 2.15, reduce creates states 0, 13, 2, 4. Linz's sample derivation: δ(q1,0) = q2, so there is an edge labelled 0 from state 13 to state 2. The other transitions follow the same way and give the minimal DFA.
- **Reconstruction (verify against the book).** The slide's figure arrived as label fragments only. This is the transition table most consistent with the fragments, with the stated transitions δ(q0,0)=q1, δ(q1,0)=q2, δ(q2,0)=q3, δ(q4,0)=q4, and with the reduced figure's edges (0 →0,1→ 13; 13 →0→ 2; 13 →1→ 4; 2 →0→ 13; 2 →1→ 4; 4 →0,1→ 4). Finals are {q2, q4}.

  | state | 0 | 1 |
  |---|---|---|
  | →q0 | q1 | q3 |
  | q1 | q2 | q4 |
  | *q2 | q3 | q4 |
  | q3 | q2 | q4 |
  | *q4 | q4 | q4 |

  Reduced: →0 (0,1 → 13); 13 (0 → 2, 1 → 4); *2 (0 → 13, 1 → 4); *4 (0,1 → 4).

### Inferences
- With the reconstructed table, a triangular table-filling run gives the same classes:
  - Marked by finality: (q0,q2), (q0,q4), (q1,q2), (q1,q4), (q3,q2), (q3,q4).
  - Then (q0,q1) and (q0,q3), via symbol 0 → (q1,q2) and (q3,q2), and (q2,q4), via 0 → (q3,q4).
  - (q1,q3) stays unmarked, because both go to q2 on 0 and q4 on 1.
  This lines up with Linz's partition trace, so it is a good side-by-side check case.
- Figure numbers: the user's "Fig. 2.17–2.19" fits the order Example 2.14 → 2.15 → 2.16 (one figure each). The slides drop figure numbers, so I could not confirm the exact figure-to-example mapping or whether it shifts between editions.

### Gaps
- I could not see the exact Example 2.14 transitions or the original figure numbers. The Example 2.15 table above is a reconstruction (see the note above the table).

## Q8. Does Linz discuss testing DFA equivalence with this procedure?

### Takeaway
Not in Section 2.4, as far as the sources show. Example 2.14 says the two DFAs are equivalent "as a few test strings will quickly reveal", which is informal. Linz treats language equality as a decision problem in Chapter 4 (Section 4.2, Theorem 4.7 in one edition's numbering). The method described there, as summarized in a course page and by general sources, is the symmetric-difference/emptiness approach, not minimization.

### Cited Findings
- Example 2.14 asserts equivalence informally, by trying test strings. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf)
- Neither my slide source nor the wiki's account of 2.4 says anything about using mark/reduce to test whether two DFAs are equivalent. — [Gutik slides](https://new.mmf.lnu.edu.ua/wp-content/uploads/2017/11/Lang-Aut-Gutik-Lect-07.pdf); [johngrib wiki](https://johngrib.github.io/wiki/f-l-a-02-04)
- A course page on Linz Ch. 4 lists "language equality: given regular L1, L2, decide whether L1 = L2" as Theorem 4.7 (p. 115 in that edition). I saw this only in a search-result snippet; the page itself would not load. — [Scranton CMPS 260, Ch. 4 of Linz](https://www.cs.scranton.edu/~mccloske/courses/cmps260/chap4_Linz.html)
- The standard decision method for equality is emptiness of the symmetric difference (or of a product DFA). — [Educative: equality decision algorithm](https://www.educative.io/courses/theory-of-computation/decision-algorithms-for-equality-of-two-languages)

### Inferences
- mark could test equivalence: take the disjoint union of the two DFAs and check whether their start states end up unmarked. That follows from Theorems 2.3/2.4. Another way is to minimize both and compare up to renaming. I found no source showing Linz presents either method, so for students these are extensions, not Linz.

### Gaps
- I could not read Linz's proof of the Chapter 4 equality theorem, or confirm its number in the 3rd edition. The Ole Miss Ch. 4 notes were truncated before section 4.2.3, and the Scranton page would not resolve. I also could not check the Section 2.4 exercise list for an equivalence-testing exercise.
