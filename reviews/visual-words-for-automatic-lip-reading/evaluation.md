Evaluator: a language model separate from the writer

# Evaluation: visual-words-for-automatic-lip-reading (wiki pid arxiv-1409.6689)

Sources checked: thesis text in the wiki (arxiv-1409.6689/source/text.txt; title page "December 2009"), SyncVSR text (arxiv-2406.12233, Table 1), Yu et al. 2006 (w1496682132-dcu), Barker & Shao 2007, Wiggers et al. 2002, Gan 2007, JSALT 2000 report, both audit files, Crossref for the three DOIs. check_review.py: 0 FAIL, 1 WARN (read budget only), body 6,874 characters.

Points confirmed without finding:
- Dating: first public is the December 2009 thesis; window prior < 2009-06, concurrent 2009-06 to 2010-06, later after; arXiv 2014 noted as a later posting. SyncVSR 2024 correctly [later]. Consistent.
- Standing numbers: 76.38% (Table 6.6, look-alike groups merged, Max column), 68% (Table 6.5 WKNN ED interpolation, all 30 words), 32.51% (Table 6.8 DTW), 45% (Table 6.7 SD2) all match the text. "No shared measure" with prior_best null is justified (own corpus; the thesis says so itself in Sec. 6.6). Using LRW as "today" while stating it is another corpus is acceptable framing (but see finding 3).
- "More than twice" quote (Sec. 6.7), Table 6.14 SD1 taken from Table 6.6, viseme rate 21% (Sec. 6.7.1), leave-one-viseme-example-out scoring, 33% (Table 6.14) vs 30% (Sec. 6.9) inconsistency, 16/20-point gains (Sec. 8.3), 5- or 10-way groups (Table 6.3), human 53% from 4 subjects on 9 digits (Table 6.9): all correct.
- The category rule does use the test word's own group: "if the predicted word did not belong to the test word's group, then discard that word, and check the second nearest word" (Sec. 6.4). Oracle description correct.
- Tallies: M08 26 whole-word + 18 sub-word = 44 (viseme 4); M06 HMM 34 + hybrid NN/HMM 4 + SVM/HMM 1 = 39 of 44, nearest neighbour 1, other 4. Audit and slots agree (matched ints, n=44). M07 7 of 44 fixed constraints; Barker 2007 (grammar), Wiggers 2002 (1050-word bigram), Gan 2007 ("simple grammar"), JSALT 2000 (lattice grammar) confirmed in text, so the 3-earlier count is met numerically.
- DOIs 10.21437/ICSLP.1996-15, 10.21437/Interspeech.2008-664, 10.21437/ICSLP.2002-433 match titles and years.
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/visual-words-for-automatic-lip-reading and its numbers and reservations match the review.

## Findings

1. **Major — M07 verdict misstates the authors' caveat and rests on non-comparable priors.**
   Text: "The authors call it a simulation (Sec. 6.4), yet the conclusions cite the gains as support for a language model (Sec. 8.3). Verdict behind: at least 3 earlier systems used constraints that never use the test label (Appendix), the closest example being the GRID grammar decoder [8]."
   Evidence: Sec. 8.3 repeats the caveat: "The overall results of the SD and SI experiments were increased by 16% and 20% respectively using just one rule, which was used for simulation reasons only." The uncaveated statements are in the Sec. 6.9 summary ("The average word recognition rate was 45% increased to 61% after using a simple language model"; "32.51%-DTW increased to 52.82% after using a simple language model"). The 7 constraint systems are continuous or connected-speech decoders (GRID grammar, 1050-word bigram, JSALT lattice grammar), not 30-word isolated-word classifiers; among isolated-word lip readers the usual design is no use-time constraint beyond the closed vocabulary (27 of 44 "none"). The headline numbers do not use the rule. So "behind" compares an explicitly flagged side simulation with continuous-speech grammars.
   Fix: credit the Sec. 8.3 caveat to the authors and move the overreach to Sec. 6.9 ("the Sec. 6.9 summary reports the gains as language-model results without the caveat"). Either set M07 to standard (the evaluated system uses the closed vocabulary only, like 27 of 44) and keep the oracle critique in "Where the claims outrun the evidence", or, if behind is kept, name at least 3 earlier isolated-word systems with a fixed constraint and state that the comparison is on the simulation, not on the headline system.

2. **Minor — session effect compares across distance measures.**
   Text: "What stands is the session effect: 68% within a session against 45% across sessions (Tables 6.5, 6.7)" (Verdict, verdict.json `position`, linkedin.txt); also "the score drops by about a third, to 45%".
   Evidence: SD2 (Table 6.7) uses WKNN with DTW; the matched within-session value is WKNN DTW with interpolation, 66% (Table 6.5); 68% is WKNN ED. SD2 also omits Female_06 (25 speakers; Table 6.14 footnote).
   Fix: "66% within a session against 45% across sessions with the same DTW matcher (Tables 6.5, 6.7)"; "about a third" still holds (45/66 ≈ 0.68<!--calc-->).

3. **Minor — state-of-the-art line omits the boundary condition closest to the target.**
   Text: "93.2% top-1 over 500 LRW words in 2024 [2]".
   Evidence: SyncVSR Table 1 gives 93.2 ± 0.1 on LRW and 95.0 ± 0.0 on LRW with word boundaries; the thesis classifies clips cut to the word with audio-derived boundaries (Sec. 6.1), so the word-boundary condition is the nearer one.
   Fix: "93.2% top-1 (95.0% with word boundaries, the nearer condition to pre-segmented words)" in M06/M08 State of the art and table cells; keep "another corpus".

4. **Minor — a further internal inconsistency is missed.**
   Evidence: Sec. 6.9 item 3 says "32.51%-DTW increased to 52.82%", but 52.82% is the ED column with the rule; DTW with the rule is 52.41% (Table 6.8).
   Fix: add to the "Inconsistency" bullet: "and the Sec. 6.9 summary pairs the DTW baseline (32.51%) with the ED result under the category rule (52.82%; DTW gives 52.41%, Table 6.8)".

5. **Minor — question already answered by the thesis.**
   Text: "Were the 10 weight-setting subjects among the test subjects?"
   Evidence: Sec. 5.1.2: weights came from "a random sample of 10 subjects chosen from the in-house database", and all 26 database subjects are test subjects; the review itself asserts "tuned on test speakers".
   Fix: replace with "Are the speaker-independent results unchanged when the SI weights are recomputed without the held-out speaker?"

6. **Minor — M06 count wording.**
   Text: "39 of the same 44 recognisers score words with HMMs".
   Evidence: the 39 are HMM 34, hybrid neural-network/HMM 4, SVM/HMM 1 (Appendix).
   Fix: "39 of the same 44 recognisers score words with HMMs or HMM hybrids (34 plain HMMs)".

7. **Minor — Yu et al. 2006 described slightly loosely.**
   Text: "a nearest-neighbour rule separates visual word groups but not the words inside a group [7]".
   Evidence: Yu et al. assign each test word "to the nearest group based on the Euclidean distance between the data point and the centre of each group" and conclude the method "is feasible to group the words into distinct classes but is not able to robustly discriminate between words from the same group".
   Fix: "a nearest-group-centre rule separates ...".

8. **Minor — banned wording in the Appendix.**
   Text: "(pattern match, merged by real title)", "(612 unique studies, pattern match)", "101 of 120, pattern match".
   Evidence: "pattern match" is allowed only as the rendered matched_tier label.
   Fix: replace with "keyword matches".

Count: 8 findings (1 major, 7 minor).
