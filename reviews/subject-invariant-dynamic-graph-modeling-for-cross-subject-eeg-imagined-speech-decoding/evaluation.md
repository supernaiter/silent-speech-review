Evaluator: a language model separate from the writer

# Evaluation: Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding (isca-duraisamy26_interspeech)

Checked: the review .md, verdict.json (the same as the slug copy), slots.json, the slug .json, the three topic audits, claims.md and notes.json, against the target text (ISCA PDF, sha256 9d1cf420..., which matches the proceedings version, DOI 10.21437/Interspeech.2026-2884), the 2025 Interspeech paper by the same authors (Table 3), Khanday et al. 2026 (Table 3) and the M12 concurrent candidates. I also checked Crossref for every DOI and arXiv for every arXiv id.

Things that hold:
- Every number from the target checks out against Tables 2-5, Sec. 3.4, Eq. 5/6/9 and Fig. 1.
- All `<!--calc-->` arithmetic is correct: 5.58/3.21, 4.70/3.80, 3.80/3.10, 2.68/0.45, and "about 10" (9.83 to 11.0).
- The 2025 BiLSTM (25.62 ± 4.85 / 27.15 ± 3.92) is a genuine leave-one-subject-out result on the same two datasets: 2025 Sec. 3, "15-fold validation, where in each fold the data from one subject is used for testing". It is the right prior anchor. The 2025 paper's 56.22%/59.14% (Table 2) comes from pooled 10-fold "subject-independent" testing and is correctly left out.
- The prior, [concurrent] and [later] labels are right. Selcuk 2025-12-30 online, CAT-Net 2025-11 and NeuroTTT 2025-09 are prior. Belfrouh 2026-06 and Khanday 2026-07 are [concurrent].
- All 11 DOIs and 6 arXiv ids match their titles.
- No banned wording appears before the Appendix, and `short` has no slot codes.

## Findings

1. **Major. Standing: "new best at publication" survives, but the "today" part and the basis leave out the strongest counter-evidence.**
   - **Text at fault:** Verdict: "were a new best at publication ... and remain the highest reported, while two [concurrent] studies by other groups find every model at chance". verdict.json `standing.today` and `basis`.
   - **Evidence:**
     - The label itself is allowed. The only earlier held-out-subject result is the authors' own 25.62%/27.15%, and [concurrent] work cannot take the label away.
     - Two [concurrent] results are missing, and they bear directly on whether the number is plausible.
       - Khanday et al. reach only 25.7-30.2% balanced accuracy on the same recordings when training and testing within each subject (best: EEGConformer, 30.2 ± 4.4; Table 3, Sec. 3.1).
       - Adeika and Osuagwu (arXiv 2610.20954, first public 2026-10-14, [concurrent]) also report a leakage-controlled within-subject result: 0.3147 on BCI Competition 2020 Track 3. Their cross-subject transfer over 482 subject pairs stays within 0.006 of chance on every corpus.
     - The target's held-out-subject 31.20% therefore equals the best leakage-controlled within-subject figures on the same data. That is the sharpest reason the unstated test-time subject inputs (finding 6) matter.
     - The Verdict is also internally tense as written. It calls the result a "new best" and in the same paragraph says the "strict" protocol "is not established".
   - **Fix:**
     - Keep `at_publication: "new best"`, but word it as "a new best as reported, not reproduced by any other group".
     - In `today` and `basis`, add the within-subject comparison: "[concurrent] leakage-controlled within-subject results on the same recordings reach 30.2% [@khanday2026foundation] and 31.47% [Adeika and Osuagwu 2026, concurrent], no higher than this held-out-subject figure".
     - Add Adeika and Osuagwu as a [concurrent] reference, and move the "two [concurrent] studies" count to three.
     - Add a clause tying the standing to the M12 question, for example "...a new best, provided the held-out subject contributes no test-time statistics".

2. **Major. M06 `ahead` rests on a deciding prior that was read only at its abstract, and that prior is left out of the denominator although it meets the inclusion rule.**
   - **Text at fault:**
     - Verdict: "none of the 3 earlier imagined-speech EEG graph decoders learns graph attention".
     - Appendix: "Prior designs (of 3 ...) ... time-resolved graphs 0. Outside this collection: [8]" and "[8] at its abstract".
     - Table cell: "Graph features to a classifier (of 3 prior) (3)".
   - **Evidence:**
     - Selcuk and Boulgouris (J. Neural Eng. 22(6) 066043, online 2025-12-30, prior) is an imagined-speech, scalp-EEG decoder whose classifier uses electrode graphs, so it meets the Appendix inclusion rule word for word.
     - It is the closest design to the target: dynamic multi-graph priors from time-varying channel correlations, followed by an attention network.
     - The rules say a verdict may not rest on an unread paper, and that the deciding priors for an `ahead` by design must be read in full.
     - Whether its attention acts over electrodes, or only over time on LSTM states, is exactly the question that decides "none learns graph attention". The abstract does not settle it.
     - The review itself (notes s2) has the abstract saying the graph features "are fed into an attention-based long short-term memory network". That points to a features-to-classifier design, but it is not established.
     - The full text is openly posted in Brunel's repository (bura.brunel.ac.uk, handle 2438/32729). It was unreachable (HTTP 503) at the time of this evaluation, and should be retried.
   - **Fix:**
     - Read the full text.
     - Put it in the population. Prior designs become "of 4: graph-derived features to a conventional or recurrent classifier 4 (time-resolved 1); learned graph attention or bias 0".
     - If the full text confirms there is no electrode-level attention bias, `ahead` (a) stands with "none of the 4". Otherwise change M06 to `standard`.
     - Until the read is done, M06 should not be published as `ahead`.
     - The concession that the attention prior alone does not beat the 2025 BiLSTM beyond the spread (2.68/0.45 points) is correct. Rule (b) is therefore not available as a fallback.

3. **Minor. The M06 `ahead` leaves out of the Verdict that the attention-bias idea is shared with the same authors' own concurrent paper.**
   - **Text at fault:** Verdict: "The connectivity-biased attention is ahead". The fact appears only at the end of the M06 section: "their own ICASSP 2026 graph-biased EEG Transformer is cited but not compared".
   - **Evidence:**
     - Ref. [27] of the target, "Graph-biased EEG transformers for silent speech decoding" (ICASSP 2026, pp. 8297-8301), is [concurrent] and does not remove `ahead`.
     - However, it carries the same core design. The target's own increment over it is the windowed multi-view priors plus the subject adversary, and the paper never isolates that increment.
   - **Fix:** Add one clause to the Verdict: "an idea the same group published concurrently at ICASSP 2026 [ref. 27 of the target]; this paper's increment over it, windowed multi-view priors, is not separated".

4. **Minor. M06 setting boundary.**
   - **Text at fault:** The inclusion rule: "intracranial, MEG and fMRI work ... excluded".
   - **Evidence:** The procedure compares components across all signals, and any narrower boundary has to be justified. None is given.
   - **Fix:** Add one sentence justifying the scalp-EEG imagined-speech boundary, for example that held-out-subject scalp-EEG classification is the matched condition. Or widen the rule to graph-attention speech decoders from any neural signal and report what that finds.

5. **Minor. The M03 "7 of 16" denominator contradicts its own inclusion rule and is selected by keywords.**
   - **Text at fault:**
     - Verdict: "7 of 16 earlier identity-aware non-acoustic speech decoders use it".
     - M03: "Of 16 earlier non-acoustic speech decoders that address speaker or subject identity".
     - Appendix: the inclusion rule ("...trained against a speaker, subject or session classifier, or that otherwise remove identity; ... plain multi-speaker training ... excluded") set against "neither 6".
   - **Evidence:**
     - The audit tally lists 6 of the 16 as "no identity removal (pooled training, adaptation or conditioning)". Under the stated rule these are excluded, or else the rule is broader than written.
     - The 16 also come from 18 keyword matches on adversarial and disentanglement terms. The share is therefore inflated by how the population was selected, and it is not a population of decoders that "address identity". Speaker adaptation alone in EMG and lipreading would add many more.
     - The `standard` verdict is still right on design grounds. Earlier gradient-reversal identity adversaries exist in Wand and Schmidhuber 2017 (lip video), Wand et al. 2018 (EMG sessions) and CAT-Net 2025-11 (cross-subject EEG-EMG), so the component predates the target.
     - The GRL-only arm (27.40/26.90) does not beat 25.62/27.15 on both datasets, so rule (b) does not apply.
   - **Fix:** Either restate the count as "7 of the 10 earlier decoders that remove identity use an adversary (3 use a variational split or a mutual-information penalty)" and keep the 6 others out of the denominator, or broaden the inclusion rule to match and label the 16 as keyword-matched. Make the same change in the table cell and in the slug .json `usual_design`.

6. **Minor. The M12 held-out-subject point is valid, but the leak path is mis-aimed and should be sharpened.**
   - **Text at fault:** "which holds no trial of the test subject, and Fig. 1 sets the mixture weights from a subject embedding. If the held-out subject's trials fill these slots, the protocol is not subject-independent."
   - **Evidence:**
     - The real problem is a contradiction inside the paper. A "subject-specific mean prior B̄u computed from the training split of the corresponding LOSO fold" (Sec. 2.3.2) cannot exist for the held-out subject u, because the training split holds none of u's trials.
     - Table 1 (ρ = 0.2) and Sec. 3.3 show the shrinkage was used.
     - That leaves three readings: (i) an average over training subjects, which is harmless; (ii) a mean over the test subject's unlabelled trials, which is transductive adaptation and breaks zero-shot LOSO but leaks no labels; (iii) a mean over labelled test trials, which is leakage.
     - A subject embedding for an unseen ID is simply an untrained vector. It carries no test-subject information unless it is fitted at test time, so it is a weaker leak path than the mean prior.
     - The static arm of Table 4 ("per subject and class in the training set") is a possible label path, but it scores lower (24.86/24.33), so it cannot explain the headline.
     - The M12 section is warranted. It undoes a named conclusion ("improves strict LOSO accuracy", Sec. 5).
   - **Fix:** Rewrite as: "Eq. 5 shrinks each window prior toward 'a subject-specific mean prior' 'from the training split of the corresponding LOSO fold' (Sec. 2.3.2), which cannot exist for the held-out subject; if it is computed from that subject's test trials, the protocol is transductive rather than strictly subject-independent." Then add the within-subject comparison from finding 1. In the "needs next" item and the question, give the mean prior priority over the embedding.

7. **Minor. The M12 state-of-the-art cell does not name the deciding conditions.**
   - **Text at fault:** "25.62%, held-out subject [[2]]".
   - **Fix:** Use "25.62%, five words, leave-one-subject-out, 15 subjects, BCI Competition 2020 (2025, same authors) [@duraisamy2025functional]". Say in the cell that it is the prior best, because the target's own 31.20% is higher.

8. **Minor. Citation error.**
   - **Text at fault:** Ref. 8, "Selcuk, S., Boulgouris, N. V." and the bib entry `author = {Selcuk, Sebahattin and ...}`.
   - **Evidence:** Crossref (10.1088/1741-2552/ae2ccb) gives the first author as Cengiz Selcuk.
   - **Fix:** Change to "Selcuk, C." and "Selcuk, Cengiz".
   - **Optional:** CAT-Net (ref. 10) appeared at AAAI 2026, so the venue can be added beside the arXiv id.

9. **Minor. Process notes in JSON and the Appendix.**
   - **Text at fault:**
     - Slug .json `verification_status.open_items`: "...has no public text; its overlap with the attention-bias design is open." and "Selcuk and Boulgouris 2025 (J. Neural Eng.) design taken from its abstract."
     - Appendix: "Outside this collection" and "[8] at its abstract".
   - **Evidence:** These describe our own process, which the rules bar from JSON fields and from Appendix parentheticals.
   - **Fix:** Drop the open_items (finding 2 resolves the second). Replace "Outside this collection" with the population change from finding 2.

10. **Minor. Length and `short`.**
    - **Text at fault:** The body from Verdict to Appendix is 7,113 characters including the rendered 13-component table (5,722 without it). `short` does not mention that other groups find chance under the same protocol.
    - **Fix:**
      - If the cap counts the table, trim about 150 characters, for example the second "claims outrun" bullet, which overlaps the Questions section.
      - Change `short` to: "A new best reported for imagined-word EEG on unseen subjects (31.20% vs 25.62%), but other groups find chance on the same data and the test-time subject inputs are unstated." (Under 200 characters.)

Findings: 10 (2 major, 8 minor).
