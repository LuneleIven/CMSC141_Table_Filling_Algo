# Pettorossi, "Automata Theory and Formal Languages": DFA minimization and DFA equivalence

**Source access note.** The primary text used here is the 3rd edition of Pettorossi's Aracne lecture-notes book. Its preface carries the dates "Roma, June 2008" (1st ed.), "July 2009" (2nd ed.) and "July 2011" (3rd ed.: "a few minor improvements in various chapters"). I read it in full from a public mirror posted as course reading by Brown CS181 (Fall 2022): [Pettorossi, ATFL, Aracne, 3rd ed. (Brown mirror)](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf). The official Tor Vergata repository copies ([art.torvergata.it 2108/32781](https://art.torvergata.it/bitstream/2108/32781/1/LectureNotesATFL.pdf), [art.torvergata.it 2108/104271](https://art.torvergata.it/bitstream/2108/104271/1/LectureNotesATFL.pdf)) sit behind a Cloudflare bot check and could not be fetched. The mirror's pages are a subset of the book (253 PDF pages). Page numbers below are the **book's printed page numbers**, which are about 3 more than the mirror's PDF page index. The Springer 2022 book ([Springer, DOI 10.1007/978-3-031-11965-1](https://link.springer.com/book/10.1007/978-3-031-11965-1)) is paywalled. I could only see its Chapter 2 abstract ([SpringerProfessional ch. 2 page](https://www.springerprofessional.de/finite-automata-and-regular-grammars/23362302)). Wherever these notes say what "Pettorossi" does, the claim is verified against the 2011 3rd edition only.

All quotations are kept short. Everything else is paraphrase.

## Which method does Pettorossi use (table of pairs, partition refinement, or both), and in what order?

### Takeaway
Both. Section 2.8 "Minimization of Finite Automata" (p. 59 ff.) first gives an equivalence test for two DFAs (the "Moore Theorem", using a table of synchronized state pairs). It then presents **two** minimization algorithms. Algorithm 1 is a **triangular table of state pairs** whose non-equivalent pairs are crossed out (Example 2.8.11). Algorithm 2 is **partition refinement through the relations ∼0, ∼1, ∼2, …** (Moore-style k-equivalence, Def. 2.8.12, Example 2.8.13), carried out as a series of tables T0, T1, T2, …

### Cited Findings
- Section order in 2.8: the refinement and right-invariance definitions come first (2.8.1–2.8.3), then the Myhill–Nerode Theorem (2.8.4), the Myhill Theorem (2.8.7) and the Moore Theorem (2.8.8, decidability of DFA equivalence) with Examples 2.8.9–2.8.10. Next comes a remark that brute-force "generate and test" minimization is exponential, then the pair-table algorithm (Example 2.8.11), and then "a second algorithm" built on ∼i (Def. 2.8.12, Example 2.8.13). The section closes with Exercise 2.8.14, which uses minimization plus isomorphism to prove two regular expressions equal. — [Pettorossi 3rd ed., pp. 59–72](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- The section's opening states that it presents the Myhill–Nerode Theorem, the Moore Theorem, and "two algorithms for the minimization" of the number of states. — [Pettorossi 3rd ed., p. 59](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- **Algorithm 1 (table of pairs, Example 2.8.11, pp. 63–65), steps as written:**
  1. Write a triangular table of all unordered pairs of states. Each column shares the first component and each row shares the second. For states A–E the rows are labelled B, C, D, E, the columns A, B, C, D, and the cells are named `AB`, `AC`, `BC`, …, `DE`.
  2. Cross out pair XY exactly when X is not equivalent to Y. The working rule given is that X is not equivalent to Y iff some symbol v makes δ(X,v) not equivalent to δ(Y,v). The base case (one state final, the other not) is used implicitly in the justification, for example "B is not a final state while C is a final state". A crossed cell is written `AB×`.
  3. The text shows one intermediate table (AB and AC crossed) and then jumps to "At the end of this procedure" with the final table. Every pair is crossed except `CD`, which gets a check mark (`CD✓`) because C and D agree on every transition (δ(C,a)=δ(D,a)=C and δ(C,b)=δ(D,b)=D).
  4. Build the minimal DFA by **repeatedly** merging any two equivalent states X, Y into one state Z and redirecting edges: edges into X or Y now go into Z, and edges out of X or Y now leave Z, with the same labels.
  — [Pettorossi 3rd ed., pp. 63–65](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- The text gives **no explicit round-by-round loop, dependency list, or fixpoint condition** for Algorithm 1. It shows the rule, one partial table, and the final table. — [Pettorossi 3rd ed., p. 64](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- There is an apparent typo in Example 2.8.11. When justifying that AC is crossed, the text says δ(A,b)=E and δ(C,b)=D, then explains that "E is not a final state while C is a final state". The argument needs D there, not C. — [Pettorossi 3rd ed., p. 64](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- **Algorithm 2 (partition refinement, Def. 2.8.12 and Example 2.8.13, pp. 65–69), steps as written:**
  1. Define ∼0: p ∼0 q iff both states are final or both are non-final.
  2. Define p ∼i+1 q iff p ∼i q and, for every symbol v, the v-successors are ∼i-related. The definition spells this out with two symmetric clauses so that it also covers partial δ.
  3. ∼ is the intersection of all ∼i. Each ∼i+1 refines ∼i, and if ∼k+1 = ∼k for some k then ∼ is already reached.
  4. To compute it, write Table T0 with two blocks (non-final states and final states). Rewrite every transition entry as the **block** containing the target state. Any block whose rows differ is split by grouping states with identical rows (for example `[A B B]` vs `[A A B]`), giving T1. Repeat until every block's rows are identical. The last table is the transition table of the minimal DFA.
  — [Pettorossi 3rd ed., pp. 65–69](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- The worked run of Example 2.8.13: R has 8 states, Σ={a,b,c}, start state 1, finals {2,4,6}. T0 has blocks A={1,3,5,7,8} and B={2,4,6}. T1 splits B into B1={2,4} and B2={6}. T2 splits A into A1={1,3,8} and A2={5,7}. In T2 all rows within each block agree, so ∼3 = ∼2 and the minimal DFA has 4 states: A1, A2, B1, B2. — [Pettorossi 3rd ed., pp. 66–69](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Pettorossi justifies Algorithm 2 by Myhill–Nerode: ∼ partitions Q into the minimal number of blocks such that states in the same block have ∼-equivalent successors, "Thus, we may minimize a given automaton by constructing the relation ∼". — [Pettorossi 3rd ed., p. 66](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)

### Inferences
- Algorithm 1 is the classic table-filling / pair-marking method in spirit. However, Pettorossi presents it **declaratively**, through the recursive non-equivalence rule. He gives no explicit "repeat passes until no new marks" loop and no Hopcroft–Ullman-style dependency lists. An instructor's version with an explicit base pass (final vs non-final) followed by iterated passes is a faithful operationalization, but those steps are not written out in Pettorossi.
- His wording "X is not equivalent to Y iff there exists v such that δ(X,v) is not equivalent to δ(Y,v)" is literally incomplete as an "iff", because it omits the base case where one state is final and the other is not. The example uses that base case, though. An implementer should treat the rule as: mark if (X∈F) ≠ (Y∈F), **or** some successor pair is already marked.
- Algorithm 2 is Moore's partition refinement in all but name: rows are signatures over the current blocks, and blocks are split by identical signatures. Pettorossi attributes to Moore only the equivalence-decision theorem (2.8.8), not this algorithm.
- Because Algorithm 1 merges pairs "repeatedly" two at a time, it yields the same quotient as taking the equivalence classes of unmarked pairs, since ∼ is transitive.

### Gaps
- No step-by-step trace of how the remaining pairs in Example 2.8.11 get crossed (for example in which pass `DE` or `BD` is crossed) is given in the text.
- The full transition table of the Figure 2.8.4 automaton could not be reliably recovered from the text extraction, because the figure is garbled in the PDF text. Only the transitions quoted in the prose (δ(A,a)=B, δ(B,a)=C, δ(A,b)=E, δ(C,b)=D, δ(C,a)=δ(D,a)=C, δ(D,b)=D) are verified.
- Whether the Springer 2022 edition keeps both algorithms, the same examples and the same typo could not be verified (paywalled).

## How does Pettorossi define equivalent states, and equivalence between automata?

### Takeaway
State equivalence (Def. 2.1.3) is language-based: q1 is equivalent to q2 iff, for every word w, δ*(q1,w)∈F exactly when δ*(q2,w)∈F. Section 2.8 restates it inductively as ∼ = ⋂ ∼i and says the two notions coincide. Two automata are equivalent (Def. 2.1.5) iff they accept the same language.

### Cited Findings
- Def. 2.1.3 [Equivalence Between States of Finite Automata]: for a DFA ⟨Q,Σ,q0,F,δ⟩, q1 is equivalent to q2 iff for all w∈Σ*, δ*(q1,w)∈F iff δ*(q2,w)∈F. A follow-up remark says equivalent states have equivalent successors on every symbol, and that this statement is not an "iff". — [Pettorossi 3rd ed., p. 30](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Def. 2.8.12 [Equivalence ∼ Between States]: ∼0 relates states that are both final or both non-final. ∼i+1 adds the condition that successors on every symbol are ∼i-related (two symmetric clauses). ∼ = ⋂i≥0 ∼i. Each ∼i and ∼ itself is an equivalence relation, and the text says this ∼ "is equal to" the notion of Def. 2.1.3. — [Pettorossi 3rd ed., pp. 65–66](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Def. 2.1.5 [Equivalence Between Finite Automata]: two finite automata are equivalent iff they accept the same language. — [Pettorossi 3rd ed., p. 30](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Language-level relations: R_A relates x and y iff δ*(q0,x)=δ*(q0,y). R_L relates x and y iff for all z, xz∈L ⇔ yz∈L. Myhill–Nerode (Thm 2.8.4) shows R_A refines R_L and builds the quotient automaton with states [w], start [ε], finals {[w] | w∈L}, and δ([w],v)=[wv]. — [Pettorossi 3rd ed., pp. 59–61](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Def. 2.7.4 [Isomorphism Between Finite Automata]: two automata are isomorphic iff they differ only by a bijective relabelling of states, and by adding or removing sink states and the edges to and from them. — [Pettorossi 3rd ed., p. 59](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)

### Inferences
- Pettorossi's "equivalent" is the same notion that table-filling texts call "indistinguishable". He never uses the word "distinguishable" in Section 2.8. His vocabulary is "not equivalent" and "cross out".
- His isomorphism is deliberately **loose**: it works up to sink states. This lets him compare minimal DFAs with partial transition functions, but it is not plain graph isomorphism. An implementation should either complete both DFAs with a sink first or strip sink states from both before checking.

### Gaps
- None for the definitions themselves. The proof that Def. 2.8.12 equals Def. 2.1.3 is only asserted ("One can show…").

## Does Pettorossi remove unreachable states first? Does he require a total δ or add a sink state?

### Takeaway
Neither minimization algorithm in Section 2.8 includes a step that removes unreachable states. Reachability only comes up with the powerset construction, where the subset DFA should keep only states reachable from the start. Officially δ is **total** (Def. 2.1.1), and a non-final sink state is the standard way to complete a partial δ (Remark 2.1.7, Example 2.1.8). In practice his worked minimization examples still contain partial transitions (shown as "−"), and his notion of isomorphism ignores sink states.

### Cited Findings
- Def. 2.1.1 [Deterministic Finite Automaton]: a quintuple ⟨Q, Σ, q0, F, δ⟩ with δ "a total function" from Q×Σ to Q. — [Pettorossi 3rd ed., p. 29](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Remark 2.1.7 and Example 2.1.8: partial-δ automata are equally expressive. The proof technique adds a sink state q_s (in the example, δ(A,1)=q_s and δ(q_s,0)=δ(q_s,1)=q_s). — [Pettorossi 3rd ed., pp. 31–32](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- In proofs of the Myhill–Nerode Theorem, Pettorossi explicitly assumes a DFA "with initial state q0 and total transition function δ". — [Pettorossi 3rd ed., p. 59](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- The minimal DFA is stated to be unique up to (i) renaming of states and (ii) adding or removing sink states and the edges to them. — [Pettorossi 3rd ed., p. 65](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- In Exercise 2.8.14 the subset-construction DFAs are minimized directly with "−" (undefined) entries, for example state B has no 1-transition and state J has no 1-transition. Equivalent states are then merged without first adding a sink. — [Pettorossi 3rd ed., pp. 69–72](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Reachability appears only in the powerset construction: D "can be kept to its smallest size" by taking only the states reachable from the initial state. — [Pettorossi 3rd ed., pp. 37–38](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Def. 2.8.12's two-clause form, "if δ(p,v)=p′ then there is q′ with δ(q,v)=q′ and p′∼i q′" plus its mirror, makes ∼i+1 meaningful when δ is partial: a defined transition cannot be matched by an undefined one. — [Pettorossi 3rd ed., p. 65](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)

### Inferences
- Since no unreachable-state removal step exists, running Pettorossi's algorithms on a DFA with unreachable states yields a DFA that is minimal **among equivalent-state merges**, but not necessarily the minimum. Unreachable states may survive. His uniqueness claim tacitly assumes all states are reachable. An instructor's procedure that prunes unreachable states first is a strict improvement and agrees with Pettorossi on every DFA whose states are all reachable.
- With partial δ, Def. 2.8.12 treats "undefined on v" as different from "defined on v", so the result matches what you get by adding an explicit dead state. The one exception is that a dead sink would be merged with any other dead non-final state. That difference disappears under his "up to sink states" isomorphism.
- For an implementation: complete δ with a non-final sink (Remark 2.1.7) before running the pair table. Pettorossi's pair-table rule "δ(X,v) not equivalent to δ(Y,v)" is not defined for missing transitions.

### Gaps
- No passage in Section 2.8 discusses "inaccessible" or "unreachable" states. The 3rd-edition contents list such an elimination only for grammars (§3.5.2, symbols unreachable from the start symbol). I found no statement either requiring or forbidding a reachability pre-pass for DFA minimization.

## How does Pettorossi decide equivalence of two finite automata?

### Takeaway
He gives two methods. (1) The **Moore Theorem** method: build, from the pair of start states, a table of reachable *pairs* ⟨S1,S2⟩ (his "synchronized superposition" of the two transition functions, which is a product construction). The automata are equivalent iff every reachable pair is both-final or both-non-final, and the search can stop early at the first mixed pair. (2) **Minimize both and check isomorphism** (Def. 2.7.4). He uses this for regular-expression equality (Exercise 2.8.14) and as the stated basis for deciding L1 = L2 (§2.13). He does **not** use the "disjoint union, then run table-filling and compare the start states" method.

### Cited Findings
- Thm 2.8.8 [Moore Theorem]: there is an algorithm that, for any two finite automata, always terminates and decides whether they are equivalent. — [Pettorossi 3rd ed., p. 61](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Example 2.8.9 (F1 with states A,B,C and F2 with states M,N,P,Q): rows and entries are pairs ⟨S1,S2⟩ and columns are input symbols 0 and 1. Start from ⟨A,M⟩ and add a row for each newly appearing pair until every entry already labels a row. The final table has rows ⟨A,M⟩, ⟨B,N⟩, ⟨C,P⟩, ⟨B,Q⟩. Every pair agrees on finality, so the automata are equivalent. — [Pettorossi 3rd ed., p. 62](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Example 2.8.10 (F1 vs F3): from ⟨A,M⟩ the table reaches ⟨B,N⟩ and then ⟨A,P⟩, where A is final and P is not. Construction stops there and the automata are not equivalent. — [Pettorossi 3rd ed., p. 63](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Before Section 2.8, the text says two regular expressions can be compared by constructing their minimal finite automata and checking whether those are isomorphic per Def. 2.7.4. — [Pettorossi 3rd ed., p. 58](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Exercise 2.8.14 proves (0+01+10)* = (10+0*01)*0* this way: ε-NFA, then powerset construction, then merging equivalent states, giving M1 and M2, which are then found isomorphic. — [Pettorossi 3rd ed., pp. 69–72](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- §2.13 (Decidability): L1 = L2 is decidable because the minimal DFA of a regular language is unique up to isomorphism, so L1 = L2 iff the minimal automata M1 and M2 are isomorphic. — [Pettorossi 3rd ed., pp. 96–97](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Using Moore's theorem as an enumeration method for minimization (try every smaller automaton) is described as exponential, which motivates the faster algorithms. — [Pettorossi 3rd ed., p. 63](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)

### Inferences
- The synchronized-pair table is a BFS over the reachable part of the product automaton. It differs from a "union + table-filling" equivalence check: it explores only pairs reachable from ⟨q01,q02⟩ and builds no triangular table. Both methods decide the same thing. A student comparing with an instructor who unions the automata and checks whether the two start states end up unmarked should present these as alternative, equally valid decision procedures.
- In the examples both automata are total, so every reachable pair has successors. With partial automata, a pair whose components disagree on definedness needs a sink; Pettorossi does not discuss this case.

### Gaps
- No pseudocode or complexity analysis is given for either equivalence method, and no isomorphism-checking algorithm is described. Isomorphism is judged by inspection in Exercise 2.8.14.

## Notation and output conventions in worked examples

### Takeaway
States are capital letters or numerals, and final states are **underlined** (Notation 2.3.10). In the pair table a pair is written `XY` without brackets, a crossed pair `XY×`, and a surviving pair `XY✓`. In the equivalence test pairs are written ⟨S1, S2⟩. In partition refinement the blocks are named A (non-final) and B (final) and then split with numeric suffixes (B1, B2, A1, A2), and the minimal DFA's states keep those block names. In merge-based minimization, merged states are named either by one representative (Example 2.8.11, apparently) or by slash-joined names such as `ACE/BCE/CE` (Exercise 2.8.14).

### Cited Findings
- Notation 2.3.10: final-state names are underlined to stress that they are final. Subset states {q1,…,qk} are named by juxtaposition q1…qk (for example `123`). — [Pettorossi 3rd ed., p. 38](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Pair table layout: row labels B, C, D, E; column labels A, B, C, D; cells `AB`, `AC`, `BC`, …. The text instructs to write `AB×` instead of `AB` when crossing, and the uncrossed equivalent pair is shown with a check mark (`CD✓`). — [Pettorossi 3rd ed., p. 64](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- The merge rule names the merged state Z ("replaced by a unique state, say Z"). In the resulting Figure 2.8.5 the extracted node labels are A, B, C, E, which suggests the merged {C,D} is drawn as C. — [Pettorossi 3rd ed., pp. 64–65](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf) (figure read from PDF text extraction, not visually confirmed)
- Partition tables: each table T i lists the blocks in the left margin, the member states, and per-symbol entries given as **block names**. The initial state of the quotient is the block containing the original initial state, and the final states are the blocks of final states. Block names evolve A, B → A, B1, B2 → A1, A2, B1, B2. Row signatures are quoted in brackets, for example `[B B A]` or `[B1 B1 A]`. — [Pettorossi 3rd ed., pp. 66–68](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- In Exercise 2.8.14, the equivalent states of the subset DFA are tagged `(∗)` in the transition table. The merged state is named by slash-joining, `ACE/BCE/CE` in M1 and `ABCDEFG/BCDEFG` in M2. Undefined transitions are shown as `−`. — [Pettorossi 3rd ed., pp. 70–72](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)
- Equivalence-test tables: columns are the input symbols, and the rows and entries are ordered pairs ⟨state of F1, state of F2⟩, listed in order of discovery from the start pair. — [Pettorossi 3rd ed., p. 62](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)

### Inferences
- Compared with Hopcroft–Ullman-style table filling, which usually marks distinguishable pairs with X, sometimes records the round number, and leaves equivalent cells blank: Pettorossi uses × the same way but adds an explicit ✓ on equivalent pairs. He writes pairs as concatenated names in the cells rather than marking an empty grid. His triangle has the columns as the first component and the rows as the second component, with the first state as the column header and the last state as the row header.
- Pettorossi has no single fixed naming convention for merged states. Choosing block names (A1, B2, …), one representative, or slash-joined/set names is a presentational choice. A tool comparing with an instructor's output should normalize names, for example to sets of original states, before comparing.

### Gaps
- No visual check of Figures 2.8.4, 2.8.5 and 2.8.7 was possible (the figures could not be rendered). Edge labels in those figures are not verified.
- Whether the Springer 2022 edition keeps the underline, ×/✓ and block-naming conventions is unverified. Its Chapter 2 abstract matches the 2011 chapter introduction in scope: DFA/NFA equivalence, minimizing the number of states, a parser for type-3 languages ([SpringerProfessional ch. 2 abstract](https://www.springerprofessional.de/finite-automata-and-regular-grammars/23362302); [Pettorossi 3rd ed., p. 29 intro](https://brown-cs181-fall22.github.io/resources/ch2_readings/automata_theory_and_formal_languages.pdf)), so carry-over is likely but not confirmed.
