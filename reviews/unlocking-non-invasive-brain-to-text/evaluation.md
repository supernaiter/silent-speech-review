# Evaluator: a language model separate from the writer

Review: unlocking-non-invasive-brain-to-text (target arXiv:2505.13446v1, 2025-05-19). Date: 2026-12-10.
Sources checked: target text (wiki copy, v1), NeuGPT 2410.20916, NeuSpeech 2403.01748 (v3), MAD 2406.01512, Wang 2023 2309.07701, Ridge and Parker Jones 2410.19986 (aux copy), Jayalath and Parker Jones 2609.40359, MEG-MASC data descriptor, the published M12 topic table and the MEG2Text review.

## Claims checked

| Claim | Where checked | Result | Note |
|---|---|---|---|
| BLEU-1 .18, CER .71, BERTScore .79/.80 (Gwilliams) | Target Table 2 | correct | Beam+fill row alone gives .18/.71/.79, so the Verdict does not mix configurations. |
| NeuGPT BLEU-1 .13, NeuSpeech CER .77, priors' BERTScore .83–.84 | NeuGPT Table 3 (12.92; 77.02; 83.98/83.39/83.62) | correct | The .77 is CER (NeuGPT column "CER↓"), so the CER/WER column reading is right. |
| "NeuGPT splits" | NeuGPT Sec. 3.1; target Table 6 | contradicted inside the target | See F2. |
| Table 3: +.06 BLEU-1 on real vs +.08 on noise; .19→.25, .07→.15 | Target Table 3 | correct | Greedy→+fill on both input types. |
| +.18 over random selection, .10 over noise | Table 1 delta; Table 3 (.25−.07; .25−.15) | correct | But this .18 is LibriBrain (Table 1); the Verdict's first .18 is Gwilliams (Table 2). See F11. |
| Wang 2023 BERTScore 0.816 vs 0.812 LM-only null; word timing given | Wang Sec. 3.4.2, 4.2 | correct | Armeni data, not Gwilliams: not a better earlier result on a matched condition. |
| NeuSpeech pooling −5 to −7 BLEU-1 | NeuSpeech Sec. 3.5.3, Table 6 | correct number | Starting point ~55–60 BLEU-1 on a sentence-level 8:1:1 split. See F4. |
| Ridge 69.8% → 71.0% top-10, 3 seeds, p = 0.012 | Ridge Table 2, Sec. 4.1 | correct | The official-repo single-dataset value is 70.7%, so the gain over the original model is 0.3 points. |
| 2.1–2.3-fold gain; Gwilliams and Broderick targets | Abstract; Fig. 3B caption | correct | "five seeds" comes from App. G ("unless otherwise stated"), not from Fig. 3. |
| r = .95, p = .048 | Sec. 4.2 | correct | The correlation uses 4 datasets. See F9. |
| Table 4 .119–.127, no significant difference | Table 4 | correct | |
| "have not shown the ability to improve overall performance across all datasets" | App. J | exact | |
| 22.0% vs 22.3%; 65.6% / 36.6% WER; 73.8% LM alone; 92 words; "close to or worse than the LM-only baseline" | 2609.40359 Abstract, Sec. 1, 3.3, 3.4 | correct | 22.0/22.3 is balanced top-1 among 50 words. See F10. |
| "Current evaluations lack noise baselines" contradicted by NeuSpeech and MAD noise inputs | Target Sec. 2; NeuSpeech Table 1 "Noise NeuSpeech"; MAD Sec. 4.3 | correct | Holds for 2 of the 3 preprints the sentence names. NeuGPT has only random selection. |
| Table 1 "Ours (best)" mixes rows (WER .88 greedy, CER .68 beam+fill) | Table 1 | correct | |
| Quotes | Source texts | 2 capitalised | See F13. |
| DOIs (Jo et al. 10.1038/s41598-025-29587-x; d'Ascoli 10.1038/s41467-025-65499-0) | Wiki manifests | correct | Jo et al. was published online on 2025-12-01 in vol. 16 (2026). The year 2026 is the volume year. |
| M12 published-key preservation | Published vs local M12 table | correct | All published keys, list entries and per-candidate values are kept. Only slug-suffixed keys and 4 new candidates are added. All candidate pids are non-null in both audits. |
| Body length | check_review.py rule | 6,924 characters | At the 7,000 cap. See F14. |

## Findings

### F1. Major. The standing's "matched comparison" leaves out oracle word timing and word count
- Location: Verdict, first sentence; verdict.json `standing.task`/`basis`; `short`.
- Evidence: The target decodes segments that start at known word onsets and emits a sequence of known length (Sec. 3.1). Appendix B states that evenly spaced inputs still require "knowing the length of the target sequence". Without alignment, CTC decoding gives BLEU .07–.08 against .07 for random selection (Table 5, LibriBrain). NeuGPT instead decodes 4-s windows that slide every second with ±0.5 s jitter (NeuGPT Sec. 3.1), with no word onsets or counts. The two systems share stories, so the data are matched, but the inputs and the test units are not. The review's only mentions of this condition are the M08 table cell and "word positions known" in the M07 state-of-the-art line.
- Fix: In the first Verdict sentence, keep the numbers and add the condition: "with word onsets and sentence length given, which NeuGPT does not receive; without alignment the same pipeline is at random selection on BLEU (App. B, Table 5)". Change `standing.task` to match. Make `short` read "with known word timing".

### F2. Major. The NeuGPT split is internally contradicted in the target, and the review calls it matched
- Location: Verdict, first sentence ("NeuGPT splits"); standing.task; notes t29/t30.
- Evidence: The Table 6 caption says "we instead validate on Gwilliams task 1 and test on Gwilliams task 0 to match … Yang et al. [14]". The Table 6 row gives "Gwilliams: train Task 2-3, validation Task 0, test Task 1". NeuGPT tests on "cable spool fort" and validates on "lw1" (NeuGPT Sec. 3.1). In MEG-MASC the stories are listed as LW1, Cable Spool Boy, Easy Money, The Black Willow (data descriptor), which corresponds to task 0 = lw1 and task 1 = cable spool. The task-index mapping comes from the descriptor's order and the BIDS release (medium confidence). Under that mapping the Table 6 row matches NeuGPT, and the caption's "instead" swap would test on lw1, which is not NeuGPT's test story. Either way, the target contradicts itself on which split produced Table 2. Notes t29/t30 take the caption as the override without flagging the conflict.
- Fix: Replace "NeuGPT splits" with "the NeuGPT story split as stated in Table 6 (the caption gives the reverse assignment)". Add a bullet to "Where the claims outrun the evidence" and a question for the authors on which story was the test set in Table 2.

### F3. Major. The BERTScore comparison crosses implementations with different chance levels
- Location: Verdict, first sentence ("its BERTScore (.79–.80) stays below theirs (.83–.84)"); standing.prior_best.
- Evidence: In NeuGPT's setup, random selection scores BERTScore .84 (83.73) and NeuGPT .8362, which is below its own random baseline (NeuGPT Table 3). In the target's setup, random selection scores .77 and the target .79–.80 (Table 2). The two scales differ by .07 at chance, so the raw values cannot be compared. Rule: "Don't compare numbers across different metrics or protocols as if like-for-like."
- Fix: State that BERTScore is not comparable across the two setups, because the chance levels are .84 and .77. Give the deltas over each setup's own random baseline for all three metrics <!--calc-->: BLEU-1 +.14 vs +.07 (NeuGPT); CER −.20 vs −.10 (NeuSpeech); BERTScore +.02/+.03 vs ≤0 for all three priors. This makes "new best" honest on all three metrics, under the F1 condition.

### F4. Major. M03 "ahead" does not meet the verdict rules, and the review itself disproves the "first"
- Location: Verdict sentence 2; M03 section ("Verdict: ahead, as the first demonstration…"); extra.json rule "c"; claims bullet 3; `short` ("the first large gain from pooling").
- Evidence:
  - Rule (c) requires "a capability no prior system showed at any accuracy". Ridge and Parker Jones 2024 showed a significant supervised cross-scanner pooling gain on Gwilliams: 69.8 → 71.0 top-10, 3 seeds, p = 0.012 (Ridge Table 2). The review's own bullet uses this to refute the target's "for the first time". The capability therefore existed, and what remains is magnitude, which is rule (b).
  - Rule (b) needs a matched task and condition. None of the comparisons is matched:
    - NeuSpeech: −5 to −7 BLEU-1 from about 60 BLEU-1 on an 8:1:1 sentence-recording split (NeuSpeech Sec. 2.2/Table 1). Its no-overlap splits fall to random (NeuSpeech App. B), and NeuGPT reproduces it at 5.49 BLEU-1.
    - Ridge: segment matching starting from 70% top-10.
    - Target: word classification from a near-chance base.
  - "dwarfs those effects" sets a relative ratio (2.1–2.3×) against absolute points (1.2; 5–7). From Table 4 (.122 pooled) and 2.3×, the standalone Gwilliams value is about .053 against 4% chance at 250 words (Fig. 5), so the absolute gain is about 7 points <!--calc-->. The ratio comes from a near-chance starting point.
- Fix: Either (i) re-ground `ahead` under rule (a) on the selection rule: rank sources by standalone accuracy, count how many of the 26 prior decoders select pooling sources by any quality criterion, and put that count in the Appendix with Ridge and NeuSpeech named as deciding priors; or (ii) change M03 to `standard`, with the magnitude as a supported but unmatched result. In both cases, give the starting points (≈60 BLEU-1 on a leaky split; 70% top-10; ≈5% top-10 near 4% chance <!--calc-->) and absolute and relative change for each. Drop "first" from `short`.

### F5. Major. The pooling gain does not reach the headline sentence task (internal evidence the review leaves out)
- Location: M03 section; Verdict sentence 2.
- Evidence: Table 2, Gwilliams, unpooled vs pooled with LibriBrain and Armeni:
  - Beam+fill: BLEU .18 vs .18; CER .71 vs .72; BERTScore .79 vs .78.
  - Beam+IC fill: CER .78 vs .82; BLEU .18 vs .17.
  - Only WER improves (.97/.98 vs .95). The authors claim "This also improves WER on B2T" (Sec. 4.2).
- The "2.1–2.3×" therefore holds for top-10 word classification only. On the standing's own task, pooling leaves BLEU-1 unchanged and worsens CER for one decoder.
- Fix: Add one sentence to M03 with these Table 2 numbers. If M03 stays `ahead`, limit it to word classification.

### F6. Major. The standing has no component credited with carrying the gain
- Location: Verdict; slots M06/M07/M08.
- Evidence: Table 3 (LibriBrain) shows greedy word decoding alone at BLEU-1 .19 vs .07 random selection. This is the inherited word-aligned joint decoder (d'Ascoli, [concurrent]) with known onsets. Language-model rescoring adds +.06, and the same +.08 on noise. Pooling adds nothing to BLEU (F5). So the component that carries the "new best" is the word-aligned joint decoder with oracle timing (M06/M08), which the later paper shows exploits a timing shortcut (22.0% vs 22.3%). M03 does not carry it. SKILL.md step 4 says to "find which one carries the gain".
- Fix: Name the carrier in the Verdict, and say that its advantage is exactly what the later overlap control puts in doubt. Decide M06/M08 explicitly. d'Ascoli is [concurrent], so it cannot remove an `ahead` against prior work, but the design is inherited and Wang 2023 already decoded with given word timing. Say which rule applies.

### F7. Moderate. The shared author of the standing's prior best is not disclosed
- Location: Verdict sentence 1; Reference 2 annotation.
- Evidence: Oiwi Parker Jones is a co-author of NeuGPT (NeuGPT first page; target ref. [14]). The target says "As no code is available to reproduce NeuGPT" (Table 2 caption) and quotes its numbers. The review marks Ridge, MEG-XL and the shortcuts paper as "same group" but not NeuGPT. Rules: count the same group's earlier papers as priors and label them.
- Fix: Annotate Reference 2 "Prior; same senior author as the target". Optionally add one clause: the target quotes rather than re-runs a co-authored baseline.

### F8. Moderate. "Today" is not like-for-like, and the Verdict does not say so
- Location: Verdict sentence 1 ("today the same group reports 65.6% WER…").
- Evidence: 2609.40359 builds 100 clinical sentences from isolated held-out word occurrences with a 92-word vocabulary and a constrained-domain language-model prior (Sec. 3.3). The target's Table 2 is open-domain Gwilliams stories with in-filling. The same later paper finds that jointly decoded words with LM rescoring perform "close to or worse than the LM-only baseline" (Sec. 3.4). That finding is the most relevant "today" fact for this paper's method, and it appears only in the M07 section. standing.basis says "no later result on the same split", but the Verdict text does not.
- Fix: "Today: no later result on this split. On a narrower 92-word clinical benchmark the same group reports 65.6% WER, and finds the joint-window decoding used here close to or worse than a language model alone [3]."

### F9. Minor. The correlation's denominator is missing
- Location: M03 section, "(r = .95, p = .048, Sec. 4.2)".
- Evidence: The correlation is across the four datasets (LibriBrain, Armeni, Gwilliams, Broderick, Fig. 3A). With n = 4, r = .95 gives p ≈ .05 <!--calc-->. The count is not stated.
- Fix: "(r = .95 across 4 datasets, p = .048, Sec. 4.2)".

### F10. Minor. The M12 state-of-the-art line omits its metric conditions
- Location: M12 State of the art; slots M12 `sota`.
- Evidence: 22.0%/22.3% is balanced top-1 among the 50 most frequent words on LibriBrain100 subject 0 (2609.40359 Sec. 2; the published MEG2Text review states the same). The target reports top-10 among 250 words.
- Fix: Add "balanced top-1 among 50 words".

### F11. Minor. Two different ".18" numbers in one Verdict
- Location: Verdict sentences 1 and 4.
- Evidence: Sentence 1's BLEU-1 .18 is Gwilliams (Table 2). Sentence 4's "+.18" is the LibriBrain delta to random (Table 1).
- Fix: Name the dataset in sentence 4: "On LibriBrain the headline +.18…".

### F12. Minor. Window overlap is stated as fact, but the target never gives a window length
- Location: Verdict sentence 5; M12 section.
- Evidence: The target gives no segment length or overlap (Sec. 3.1; Table 8 lists "Batch size / seq. length 64" only). The overlap rests on the d'Ascoli lineage and on 2609.40359 listing the target among extensions of that setup (notes s2).
- Fix: Attribute it: "The decoder follows d'Ascoli's joint word windows, which overlap [11], [3]". Add the window length to the Questions.

### F13. Minor. Two quotes have changed capitalisation
- Location: Claims outrun, bullets 1–2.
- Evidence: Abstract: "we present the first non-invasive B2T result that significantly exceeds these critical baselines". Sec. 2: "current evaluations lack noise baselines". The review capitalises "The" and "Current".
- Fix: Quote exactly in lower case, or start the quote mid-sentence with lower case. Also note that the Sec. 2 sentence is about the three MEG preprints [12–14], and that NeuGPT indeed lacks a noise control.

### F14. Minor. Body length is at the cap
- Location: Whole body.
- Evidence: 6,924 characters measured by the check_review.py rule (cap 7,000). Rule 11 says "the cap is not a target". The fixes above add text.
- Fix: Cut in the same pass. Candidates: the M07 Usual-approach restatement of the method ("The paper rescores … fills out-of-vocabulary words from it"); the Table 4 clause in M03; the duplicated Wang description in the M07 body.

### F15. Minor. Appendix counts lack denominators or reconciliation
- Location: Appendix, M03.
- Evidence:
  - "Known-item recall 1.0" has no n (the M12 entry gives "7 of 7").
  - "keyword matches 20 unique studies", but 55 decisions (26+8+1+15+5): the source of the other candidates is not said.
  - NeuGPT is listed as "unclassified" for the training pool, although its Sec. 3.1 shows MEG-MASC only. That would make one dataset 19 of 26.
  - The same-group pooling priors the target cites (Jayalath 2024 Brain's Bitter Lesson; Gideoni 2024) are excluded as speech-detection-only, and the Appendix does not name them.
- Fix: Give the recall n. Explain that the 55 come from the 20 keyword matches plus the shared perception population and the target's references. Reclassify NeuGPT or say why not. Name the two same-group exclusions.

### F16. Minor. Process notes in JSON
- Location: extra.json `verification_status`.
- Evidence: "the target's extracted text loses the empty cells" and "Ridge and Parker Jones 2024 read from arXiv v1 (not in the collection)" describe our process. They are not open items.
- Fix: Keep only open items, e.g. "Figure 3 values are graphical; only the stated ratio is used." Drop or reword the other two.

### F17. Minor. M12 `standard` has no stated reason
- Location: M12 section, final line.
- Evidence: The paper runs two no-brain controls that 20 of 26 earlier decoders lack. 5 of 26 had one. Neither the rule for "standard" (not the usual approach, not novel) nor the reason is stated.
- Fix: One clause: "standard: a minority practice with 5 earlier precedents, and its noise form leaves the overlap question open".

Checked and found clean: no Japanese in the review or review JSON. Chinese characters appear only in a ledger-supplied candidate title inside the audits, and that title is already in the published M12 table. No model names. No pipeline vocabulary before the Appendix. `<!--calc-->` marks are present on the reviewer's own arithmetic. `short` has no slot codes and is 190 characters. verdict.json and <slug>.verdict.json are identical. plan.json keys are clean. All audit candidates have pids. Every published M12 key and value is preserved.

## Required fixes, by impact
1. F1, F3, F2: restate the standing with the oracle-timing condition, deltas over each setup's own chance level instead of raw BERTScore, and the split contradiction.
2. F4, F5, F6: re-ground or downgrade M03 `ahead`; report that pooling leaves BLEU-1 unchanged; name the component that carries the gain.
3. F7, F8: disclose the NeuGPT co-authorship; state "today" as not like-for-like, and the later finding against joint decoding.
4. F9–F17: denominators, conditions, quote case, length cut, JSON process notes.

## Scores
- Procedure: 7/10. The population, audits, append-only table, quotes and arithmetic are sound. The M03 verdict-rule application and the standing condition are not.
- Final text: 6/10. The numbers are accurate, but the standing and the M03 position overstate what the matched evidence supports.
