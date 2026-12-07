# Evaluator: a language model separate from the writer

Review: towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation (Wand & Schultz, Interspeech 2014, doi:10.21437/Interspeech.2014-301). Date: 2026-12-07.
Checked against the target text (isca-wand14_interspeech source), Maier-Hein et al. 2005, Wand & Schultz 2011, Wand et al. 2018, Benster et al. 2024, Janke et al. 2010, Wand & Schultz 2009, both audits, notes.json, slots/verdict/extra/refs/bib/JSON, and the published Wand & Schultz 2011 review.

Totals: 1 critical, 7 major, 10 minor. Body is at about 6,800 of 7,000 characters, so each fix below names what to cut.

---

## 1. Critical: Ref 5 has the wrong DOI and links to the wrong review

- **Location:** References item 5; `<slug>.bib` (janke2010impact); `refs.json`; `<slug>.refs.json`; `<slug>.json` references; `extra.json` verification_status.dois_registered.
- **Evidence:** The Janke, Wand & Schultz 2010 paper prints `10.21437/Interspeech.2010-712` on its first page (isca-janke10_interspeech source text, line 109; the version isca-janke10-emgfeedback has the same DOI in its manifest). The review gives `10.21437/Interspeech.2010-102`, which belongs to Hofe et al., "Evaluation of a Silent Speech Interface Based on Magnetic Sensing" (Interspeech 2010, pp. 246-249). Because of that wrong DOI, the "[review]" link on ref 5 goes to the published review of the magnetic-sensing paper (`reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing`). The wiki manifest of isca-janke10_interspeech carries the wrong DOI, and the reference was built from it.
- **Fix:** Set the DOI to 10.21437/Interspeech.2010-712 in every file listed above. Remove the "[review]" link, because Janke et al. 2010 has no published review. Add isca-janke10-emgfeedback to the ref's `pid` list as a version. Rebuild the references.

## 2. Major: the comparison with the 2011 study does not use the same design, and "unexplained" overstates it

- **Location:** Verdict, sentence 4 ("At the same 7-session, 280-utterance design the WERs exceed the group's 2011 figures [3], unexplained."); "Where the claims outrun the evidence", bullet 3; Questions, item 3.
- **Evidence:** The 2011 study and the target share three things: 7 source sessions, 280 utterances and a 108-word list. Four things differ:
  - **Session set.** The 2011 subset has 32 sessions (24 by speaker 1 and 8 by speaker 2; 2011 Table 1 and Sec. 3). The target uses 48 sessions (32 and 16; corpus table and Sec. 4), and the authors say so themselves: "Our corpus follows our prior study [3], but has been substantially enlarged since then" (Sec. 3).
  - **LDA dimensions.** The 2011 study reduces to 32 LDA dimensions ("In all cases, we apply LDA on the TD15 feature to reduce it to 32 dimensions", 2011 Sec. 4). The target uses 24 for session-independent and session-adaptive systems (Sec. 4).
  - **Lattice rescoring.** The 2011 study applies lattice rescoring to weight the language model against the acoustic model (2011 Sec. 4). The target does not mention it.
  - **Session-dependent baseline.** The two baselines are almost equal (19.96% in 2011, 20.5% here), while the session-independent numbers differ widely. This points to the added sessions or the changed recipe rather than an unexplained gap (inference).
  
  The published Wand & Schultz 2011 review describes the same numbers correctly as "the group's later 7-session systems on an enlarged set give 34.9%".
- **Fix:** Rewrite Verdict sentence 4 to about this length: "With the same 7-session, 280-utterance recipe on an enlarged 48-session set (Sec. 3) and 24 rather than 32 LDA dimensions, the WERs exceed the group's 2011 figures [3], a gap the paper does not discuss." Apply the same wording to bullet 3. Change Question 3 to ask which change (added sessions, LDA dimension, rescoring) causes 34.9% against 21.93%.

## 3. Major: the claim to improve "upon" [3] is quoted out of scope

- **Location:** "Where the claims outrun the evidence", bullet 3 ("The paper claims to improve 'upon' [3] (Sec. 1), but ... WERs are higher").
- **Evidence:** The full sentence is: "This means that in a real-world application, the adaptation data can be accrued during normal usage of the system, substantially extending and improving upon our previous study [3], where initial results on session adaptation using a supervised approach are reported: That method requires the user to speak a set of specific enrollment sentences whenever the recording electrodes are reattached." (Sec. 1). The claimed improvement is that no enrollment sentences are needed. It is not an accuracy claim. The rules require claims to be quoted in full and not stretched beyond what they say.
- **Fix:** Reframe the bullet so it criticises what the paper omits: "The paper presents itself as extending [3] (Sec. 1) but never compares WERs with it; at the shared 7-session recipe its session-independent (34.9% against 21.93%) and supervised (21.3% against 15.66%) WERs are higher, on an enlarged session set (Sec. 3)." This also absorbs finding 2 and adds no length.

## 4. Major: the M03 state-of-the-art line does not measure the adaptation step itself

- **Location:** M03, **State of the art**; table row M03, State of the art cell; extra.json `state_of_the_art`.
- **Evidence:**
  - **Most of the 2018 gain comes from the DNN frontend (an M06 change).** In Wand et al. 2018 Table 2, the DNN frontend reaches 29.9% on the evaluation blocks without adversarial training. Domain-adversarial training then moves it to 28.5%, which the authors put at "4.7% relative improvement" (2018 Sec. 5.3). On the development blocks it moves 18.8% to 15.6%, "17.0% relative" (2018 Sec. 5.2).
  - **On the adaptation step alone, the target is competitive.** Its gains are 13.5% and 13.7% relative (Sec. 6). Comparing 28.5% with 30.2% therefore credits a frontend change to M03.
  - **Each 2018 value covers 24 sessions, not 48.** The 48 sessions are split into development and evaluation halves of 24 each (2018 Sec. 3, Table 1). The phrase "On the same 48 EMG-UKA sessions" is therefore inaccurate.
  - **2018 adds per-session feature normalization.** It normalizes features independently for each session, "which greatly improves the accuracy of the session-independent systems" (2018 Sec. 4.1). This is another unlabelled session step that the target does not have.
  - **The 2018 authors' own caveats are missing from the review.** They write that "for different training session combinations, the effect of the method varies drastically" (2018 Sec. 6), and that on speaker 2 they "frequently see no improvement at all" (2018 Sec. 5.3).
- **Fix:** Rewrite the line at about its current length: "Domain-adversarial DNN training without target transcripts cuts WER 4.7% relative on 24 held-out EMG-UKA sessions (29.9% to 28.5%; 17.0% on 24 development sessions), from six source sessions [6] [later] (2018), against 13.5% relative here from seven; most of its lower absolute WER comes from the DNN frontend (M06), and its authors report that the gain varies drastically across session sets." Change the table cell to "[6] (2018): 4.7% relative, 28.5% WER, no target transcripts".

## 5. Major: the deciding prior (Maier-Hein et al. 2005) is described too narrowly, and its strongest points are missing

- **Location:** M03 evidence paragraph ("The deciding prior adapted on the test data itself ... 47.9% to 50.5% ... a 5.0% relative error reduction"); Verdict sentence 1.
- **Evidence:** All of the following were checked in the 2005 source text. The unsupervised adaptation is real: "Like SC&FSA sup but unsupervised adaptation is performed on the test data using hypothesis from the computed classifier" (Sec. 4.2, item 6). The 47.9% to 50.5% numbers and the 5.0% relative figure check out (Table 4). What the review leaves out:
  - **Silent rather than audible speech.** The 2005 adaptation sessions are silently mouthed: "The data set for the experiments on session independence consists of the four non-audible sessions from each speaker" (Sec. 4.2). The target adapts only on audible speech (Sec. 3). So the prior already did unlabelled re-attachment adaptation in the speaking mode that the target's "real-life" framing needs.
  - **Unlabelled normalization across all channels.** Variance normalization computed on the unlabelled test data raises accuracy from 84.1% to 87.1% (Table 3). That is the all-channel unlabelled step, and it is a closer analogue to the target's five-channel setup than the single-channel FSA figures.
  - **An incremental variant.** "SC&FSA enr it" recomputes the adaptation matrix "after each hypothesis computation for a test signal" (Sec. 4.2, item 8; 50.6%, Table 4). That is adaptation accrued during use, which is the target's framing, while the target itself adapts offline in one batch of 40 sentences.
  - **An opposite finding on supervised versus unsupervised adaptation.** The 2005 paper reports "supervised adaptation performs equally well as unsupervised adaptation" (Sec. 4.2; notes m5). Here supervised MLLR is much better (21.3% against 30.2%, Sec. 6). This contrast is the comparison that matters for the field, and the review does not draw it.
- **Fix:** Replace the 47.9%/50.5% sentence with: "The deciding prior adapted without labels on silently mouthed sessions, including an incremental variant updated after each hypothesis (Sec. 4.2 there), and found supervised and unsupervised adaptation equal (Sec. 4.2 there); here supervised MLLR wins clearly (21.3% against 30.2%, Sec. 6)." In Verdict sentence 1, add "silently mouthed" before "ten digits". To pay for the added length, cut "a 5.0% relative error reduction (inference), ... on a different task and metric" and the speaker-label clause (finding 13).

## 6. Major: the M03 Appendix states one inclusion rule but counts a different population

- **Location:** Appendix, M03 entry; M03 **Usual approach** ("Of 32 earlier sEMG speech decoders ... 15 train and test within one recording").
- **Evidence:**
  - **What the stated rule admits.** The inclusion rule quoted in the Appendix covers decoders "tested on a recording session or day not used for training (electrodes re-attached)" and excludes "same-session random splits".
  - **What the counted population contains.** The population at the target's time counts 15 within-recording designs, 4 splits not made by session and 2 pooled random splits as members. The audit's own population setting reads "decoders ... of the same speaker across a re-attachment of the electrodes", yet its members include single-session studies.
  - **Why it matters.** The rules ask for one setting definition, stated explicitly when it is narrower or broader. Under the stated rule, the population before 2014-03 is 3 studies (Maier-Hein 2005, Wand & Schultz 2011, Raugas 2010). Of those, 2 adapt and 1 adapts without labels.
- **Fix:** In the Appendix, state the boundary for the target's time as its own rule ("all sEMG speech decoders first public before 2014-03, classified by session handling"), separate from the topic's table rule. Then add one plain sentence: "Of the 3 that test on a held-out re-attached session, 2 adapt and 1 without labels." The Appendix does not count toward the body length.

## 7. Major: the M07 state-of-the-art comparisons mismatch on training size and on speaking mode

- **Location:** M07, **State of the art**; table row M07, State of the art cell; extra.json M07 `state_of_the_art` and `same_list_prior`.
- **Evidence:**
  - **(a) Training size.** The 2011 value of 50.48% comes from "the best speaker-dependent and speaker-independent systems with 280 training sentences" (2011 Sec. 5.4), which means 7 sessions. The review sets it against 62.3% and 56.3% from 15 sessions. The matched 7-session figures are 67.1% before and 61.1% after adaptation (Sec. 6: "the 7-session and 15-session SI systems achieve WERs of 67.1% and 62.3%, respectively, which are improved by using unsupervised MLLR to 61.1% resp. 56.3%"). The rules forbid comparing different protocols as if they were like for like.
  - **(b) Speaking mode.** The target scores audible EMG only (Sec. 3). Benster et al. 2024 report 3.7% WER on vocal (audible) EMG and 12.2% on silent EMG (Abstract: "For vocal EMG recordings, our method improves the state-of-the-art from 23.3% to 3.7% WER"; Table 3). The review cites the silent figure. The matching condition is the vocal one: one speaker, open vocabulary, LLM rescoring, offline.
  - **(c) Text and table disagree.** The table cell names the 2011 work as the state of the art, while the text names the 2024 work.
- **Fix:** Rewrite the line to the same length: "On the 2,102-word list, 7-session systems give 67.1% before and 61.1% after adaptation here, against 50.48% session-independent in 2011 [3]; LLM rescoring reaches 3.7% WER on one speaker's audible EMG with an open vocabulary [7] [later] (2024), on a different corpus, so no gap is drawn." Make the table cell "[7] (2024): 3.7% WER, audible EMG, open vocabulary", or keep [3] in the cell and drop [7] from the text. Either way, the cell and the text must name the same work.

## 8. Major: the "standard" verdict for M03 does not say which branch of the rule applies, and it mixes denominators

- **Location:** M03 closing "Verdict: standard: the design leaves the within-recording default (15 of 24), but unlabelled re-attached-session adaptation is in 1 of 32 priors [2] (Appendix) ..."; slots.json M03 note.
- **Evidence:**
  - **The rule branch is implicit.** Only 2 of the 24 classified priors adapt to a re-attached session, so the paper is not "typical of the field". The verdict is standard only because the "ahead" rule fails: a read prior ([2]) has the same design (unlabelled adaptation to a re-attached session), and the new part, confidence weighting, is not ablated. A reader can take "standard" to mean the usual approach, so the text should name the branch.
  - **The denominators are mixed.** "15 of 24" counts classified studies, while "1 of 32" counts all studies. Maier-Hein 2005 is among the classified ones, so the consistent figure is 1 of 24.
- **Fix:** Rewrite at the same length: "Verdict: standard, not ahead: 2 of 24 classified priors adapt to a re-attached session, one of them without labels [2] (Appendix), and the added confidence weighting is not ablated."

## 9. Minor: two quotations are not exact

- **Location:** Verdict, sentence 3 ("Without any transcribed data"); "Where the claims outrun the evidence", bullet 1 ("Convincing evidence for the robustness of the confidence computation").
- **Evidence:** The source reads "without using any transcribed data from the target session at all" (Sec. 6), so the Verdict drops "using". It also reads "This is convincing evidence for the robustness of the confidence computation" (Sec. 6), so the bullet's capital "C" alters the text.
- **Fix:** In the Verdict, write "'Without using any transcribed data' overstates ...". In bullet 1, write "'convincing evidence for the robustness of the confidence computation' (Sec. 6)" in lower case.

## 10. Minor: the authors' own caveats are presented as findings, or not credited

- **Location:**
  - Verdict, sentence 3, and bullet 2 (the Spec vocabulary).
  - Bullet 4 ("the authors exclude silent speech (Sec. 3)").
  - Bullet 5 ("Every session is scored on the same 10 BASE sentences").
- **Evidence:**
  - **Spec vocabulary.** The authors raise the problem themselves: "this means that a speaker would be constrained to using this vocabulary if adaptation data is to be collected" (Sec. 6). They then rerun with the Full list. The M07 section credits this, but the Verdict presents it as the reviewer's finding.
  - **Silent speech.** The authors do not exclude it by choice. They write "we are constrained to using EMG recordings of normally spoken speech since the subset of the EMG-UKA corpus which is used in this study does not contain a full set of recordings of silently mouthed speech" (Sec. 3).
  - **Same test sentences.** "The BASE set is identical across all sessions" is the authors' own statement (Sec. 3).
- **Fix:** In the Verdict, add "although the authors name the constraint and rerun with the Full list (Sec. 6)", or trim the Verdict claim to the residual point: the Full list also holds every test and adaptation word. In bullet 4, change "exclude" to "state that their subset lacks silent recordings". Bullet 5 can stay as a finding about generality, but should open with "As the authors state, ...". Net length is about zero if bullet 5 loses its speaker-label clause (finding 13).

## 11. Minor: the authors' own account of what confidence weighting costs is not reported

- **Location:** Verdict, sentence 2; bullet 1.
- **Evidence:** The authors write that weighting reduces the data used: "Unsupervised MLLR on the 7-session/15-session background systems uses 8155 resp. 8244 frames on average, which is around 25% less and clearly makes a lot of difference [3]" (Sec. 6, against 10700 frames for supervised MLLR). The authors therefore concede a cost of weighting without testing its benefit. That strengthens the review's ablation point and belongs to them.
- **Fix:** Add one clause to bullet 1: "the authors themselves attribute part of the gap to supervised MLLR to weighting discarding about 25% of frames (Sec. 6)".

## 12. Minor: the M07 population note says "0 unresolved", and "10 of 12 ... 1 adds" can be misread as 11

- **Location:** Appendix, M07 ("the 12 WER-scored members of the M03 population (0 unresolved)"); M07 **Usual approach**.
- **Evidence:** The M03 population has 8 unresolved members. They include Wand, Janke & Schultz 2012 (Biosignals; target ref [14]), a WER-scored recognizer from the same group, which the M07 subset leaves out. The 2011 study that "adds the 2,102-word list" is one of the 10.
- **Fix:** In the Appendix, say "12 classified WER-scored members; unresolved M03 members not counted". In the text, write "1 of these 10 also decodes with the 2,102-word corpus list [3]".

## 13. Minor: the speaker-label point is weak and spends characters

- **Location:** Bullet 5 ("speaker labels differ between the corpus table and Sec. 4"); notes question 4.
- **Evidence:** The labelling mismatch is real: the corpus table says speakers 1 and 2, while Sec. 4 and the Fig. 3 discussion say speakers 2 and 8. But Wand et al. 2018 Sec. 3 shows that 2 and 8 are the EMG-UKA speaker IDs ("sessions 1 - 32 by speaker 2, and sessions 1 - 16 by speaker 8"), so the table numbers are ordinal. Nothing in the results depends on it.
- **Fix:** Delete the clause (about 70 characters). That funds part of findings 5 and 10. Keep "one speaker supplies 32 of 48 sessions" and the M12 request for per-speaker results.

## 14. Minor: the concurrent work is inconsistent and unnamed

- **Location:** Appendix M03 ("Concurrent: 4"); extra.json verification_status.sources.concurrent, which lists 3.
- **Evidence:** The audit lists 4 concurrent works: Wand, Janke & Schultz 2014 (the EMG-UKA corpus paper, which the target cites as [19]), Deng et al. 2014, Telaar et al. 2014, and Freitas et al. 2014 (first public 2014-03). The verification list leaves out Freitas et al. The corpus paper describes the very data the target uses, yet appears nowhere by name.
- **Fix:** Name the four concurrent works in the Appendix (this does not count toward the body length) and add Freitas et al. 2014 to verification_status.

## 15. Minor: the caller's banned word "pattern" appears in the published text

- **Location:** Appendix, M03 ("41 pattern match (unique studies)") and M07 ("64 pattern match (unique studies)", "(pattern match, mention count)"); JSON key `pattern_match_unique` in extra.json and `<slug>.json`.
- **Evidence:** "pattern match" is a fixed tier term in the review glossary and SKILL.md, but the caller's list bans "pattern" in published text and JSON values. The JSON instance is a schema key, comparable to `wiki_commit`.
- **Fix:** If the ban applies, replace the tier term with "text match" in the three Appendix places, and leave the schema key. Otherwise record it as an accepted glossary term. No other banned word was found: none of the caller's list or rules.txt, no Japanese, no model or tool names, and no process notes in the body, slots, verdict, extra or row JSON values. The `open_items` text describes gaps in the paper and the priors, not process.

## 16. Minor: the M13 cell says "Wired", but the paper calls the recorder portable

- **Location:** 13-components table, M13 ("Wired, offline" in both columns).
- **Evidence:** "Recordings were performed with the portable Varioport EMG data acquisition system" (Sec. 3).
- **Fix:** Change the cell to "Portable recorder, offline". The table is generated from slots.json, so change it there.

## 17. Minor: "acoustic-ASR practice" leaves out that MLLR was already used on EMG

- **Location:** Verdict, sentence 1.
- **Evidence:** Wand & Schultz 2009 (Biosignals; doi-10.5220-0001549601550162, already a member of the M03 population) report "MLLR-based speaker adaptation" on EMG. Wand & Schultz 2011 used MLLR across sessions. The published 2011 review says "MLLR, used on EMG for speakers before". The new parts in the target are only the hypothesis-derived transcripts and the lattice confidence weights.
- **Fix:** Optional, and only if characters allow: "carry lattice confidence weighting (Kemp and Schaaf 1997, Sec. 5) over to the group's MLLR". Otherwise leave it.

## 18. Minor: "On the same 48 EMG-UKA sessions" in the M03 state-of-the-art line

- **Location:** M03, **State of the art**, first clause.
- **Evidence:** See finding 4. The 15.6% and 28.5% values each cover 24 sessions (2018 Sec. 3, Table 1).
- **Fix:** Covered by the rewrite in finding 4.

---

## Verified as correct

- **Target numbers (all Sec. 6, condition words inside the source sentences):**
  - Session-independent to unsupervised: 34.9% to 30.2% (13.5% relative); 27.0% to 23.3% (13.7% relative).
  - Paired one-tailed t-tests: p = 5 × 10^-5 and 1 × 10^-4.
  - Supervised MLLR: 21.3% and 17.5%. Session-dependent: 20.5%.
  - Adaptation-data WER: 44.4% and 40.2%; with the Full list, 53.0% and 50.6%.
  - Full-list evaluation: 67.1%, 62.3%, 61.1%, 56.3%. Full-list adaptation decoding: 30.2% to 31.0%.
- **Inferences check out:** 4.7 of 13.6 points.
- **Corpus and setup (Secs. 3-4):** 10 BASE and 40 SPEC sentences; 32 and 16 sessions; 48 target sessions; 280 and 600 utterances; Spec list of 259-311 words; 108 and 2,102 words; trigram Broadcast News LM, perplexity 24.24. The Full list "covers the entire EMG-UKA corpus" (Sec. 4).
- **No ablation of the weighting:** Secs. 5-6 compare only the SI, UnsupMLLR, SupMLLR and SD conditions.
- **Maier-Hein et al. 2005:** the adaptation is truly unsupervised (item 6, hypothesis-based); "require the whole set of test data" (Sec. 4.2); Table 4 values 47.9 and 50.5; the target cites [2] only in Secs. 1 and 3.
- **Wand & Schultz 2011:** 21.93% (Abstract), 15.66% and 19.96% (Abstract), 50.48% (Sec. 5.4).
- **Wand et al. 2018:** Table 2 values; six source sessions; 108-word list.
- **Benster et al. 2024:** 12.2% silent and 3.7% vocal.
- **Population counts match the audit:** 32 prior, 24 classified, 8 unresolved, 15 within one recording, 2 held-out sessions with adaptation, 1 unlabelled; M07 10 of 12.
- **DOIs of refs 1, 2, 3, 4, 6 and 7 are correct.** Ref 4 matches the 2006-212 printed in the paper.
- **Date window:** first public 2014-09 (Interspeech, 14-18 September 2014); prior before 2014-03; [concurrent] 2014-03 to 2015-03. Refs 6 and 7 are correctly labelled [later]. No [concurrent] or [later] work is counted as prior.
- **Mechanical checks:** the Verdict has 5 sentences; verdict.json "short" is under 200 characters; no Japanese.
