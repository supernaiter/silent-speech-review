# Evaluator: a language model separate from the writer

Review: "Improving Speaker-Independent Lipreading with Domain-Adversarial Training" (Wand and Schmidhuber, Interspeech 2017; arXiv 1708.01565, 2017-08). Date of evaluation: 2026-12-06.

Checked against the target text (all sections, Tables 1-4, reference list), the passages of the named works that carry numbers (Luo et al. 2023 Sec. 4.1, 4.3, Tables 5-6 and supplementary Tables 1-2; Li et al. 2025 Sec. 4.1.1, Table 1, Sec. 5; Wand and Schultz 2014 Secs. 1, 6; Kandala et al. 2019 split), the Shinohara 2016 proceedings paper (abstract, Sec. 3.2, Sec. 4, page range, DOI), the three reused topic tables against the published versions, and the published reviews that share these tables.

Confirmed without change: every Table 3 and Table 4 value and relative improvement the review uses (recomputed: 25.4/18.7 = +35.8%, 24.1/18.7 = +28.9%, 43.6/39.4 = +10.7%, 49.3/46.5 = +6.0%, 41.5/39.4 = +5.3%, 47.0/46.5 = +1.1%); the p-values 0.0030, 0.0045, 0.0261, 0.0266, 0.1367, 0.3555; the Bonferroni reading (0.05/6 = 0.0083, so only the one-source results survive), correctly labelled as inference; the three quoted phrases ("around 40%, which is highly significant", "smaller but still substantial", "continuously"), exact; the authors' own concession on 50 sequences (Sec. 5.4) and pair dependence (Sec. 5.3), credited; Luo et al. 9.59% to 6.99% WER (unsupervised, Sec. 4.3) and 3.59% with 5 minutes (Table 6), LipNet split, 29 training speakers; the Li et al. CER/WER label conflict (Table 1 header vs Sec. 4.1.1), reported faithfully and marked [later]; Shinohara 2016 entries (quote on purging domain information, 17 noise conditions, 7.84% vs 7.68% WER, 2.04% relative, pp. 2369-2372, doi:10.21437/Interspeech.2016-879), all supported by the paper; all DOIs in the reference list; the three reused tables are append-only (0 published keys changed or removed); no CJK characters.

Counts: 1 high, 7 medium, 8 low.

---

## 1. High: per-speaker normalisation is in both arms, so the Verdict's last sentence and the unlabelled-data novelty are misstated

- **Location:** Verdict, sentence 5 ("With no baseline but no adaptation ... not that it beats normalisation or fine-tuning on the same data"); M03 Usual approach ("0 name adversarial speaker removal or unlabelled target data"); Verdict sentence 2; notes entry t88.
- **Evidence:** Sec. 3: "The frames were contrast-normalized and z-normalized over the training set, independently for each speaker." The target speaker's frames are therefore normalised with statistics from its own untranscribed training set in the "None" baseline and in every adversarial condition. Per-speaker normalisation is the field's most-named adaptation design (35 of 161 in the review's own tally), and per-speaker mean removal (e.g. Lucey et al. 2005, cited as [5]) already uses unlabelled target-speaker frames. Notes entry t88 ("no feature normalisation ... baseline") conflicts with t14. The paper does not say whether the normalisation statistics are recomputed from only 50 sequences in the reduced condition, so the "15 to 20 seconds" figure may understate the target data the pipeline uses (inference).
- **Fix:** Rewrite Verdict sentence 5: both arms already use per-speaker z-normalisation over the target's training set (Sec. 3), so the comparison shows the adversary adds to normalisation. What is missing is labelled fine-tuning or MLLR-style adaptation on the same target data. In the M03 section, state that the novelty is the adversarial mechanism: unsupervised use of target-speaker data is not new, because speaker mean normalisation already does it. Narrow "or adaptation from unlabelled target data" in Verdict sentence 2 to match. Add to "Where the claims outrun the evidence" that the 15-20 s figure excludes the normalisation statistics, which Sec. 3 computes over the target's training set (inference). Add a question: were the target statistics computed from all training data in the 50-sequence condition? Correct t88.

## 2. Medium: "ahead" holds, but the boundary and the acoustic precedents must be stated in the M03 section

- **Location:** M03, paragraph after State of the art ("The deciding priors are ... [11], not cited ... Verdict ahead for non-acoustic decoders"); Appendix M03 topic 1 ("outside the population [11]").
- **Evidence:** The "non-acoustic speech decoders" boundary is the published inclusion rule of the reused table. It matches the wiki's scope, and the published reviews that use this table treat this paper as the earliest identity-adversary design (Oneata et al. 2021 review: "Removal device from 2017 lipreading"). The verdict is therefore principled and consistent, not chosen to make the paper look ahead. The full-text check over all signals finds 0 prior hits, so no EMG, EEG or ultrasound precedent exists before 2017-02. The repetition requirement is met: 10 evaluation target speakers with paired tests, the one-source result surviving correction (p = 0.0030 and 0.0045), and 8 of 9 development pairs. Two problems remain. (a) [11] is called a "deciding prior" in the text but placed "outside the population" in the Appendix: one role, two labels. (b) Adversarial domain removal already existed in acoustic recognition, which the reader needs to place the claim: Shinohara 2016 (labelled noise domains, read) and Serdyuk et al. 2016, "Invariant Representations for Noisy Speech Recognition" (arXiv 1612.01928, adversarial noise-condition invariance, labelled domains), both prior. Sun et al., "An Unsupervised Deep Domain Adaptation Approach for Robust Speech Recognition" (Neurocomputing 257, 2017) is a gradient-reversal domain classifier trained with unlabelled target-domain audio. Its online date is unresolved and probably falls in the [concurrent] window. Adversarial speaker-invariant training of acoustic models (Meng et al., ICASSP 2018) is [later].
- **Fix:** Keep "ahead". Add one sentence that the boundary follows the published inclusion rule for non-acoustic decoders. In acoustic recognition, adversarial domain removal precedes the paper with labelled noise domains [11] (and Serdyuk et al. 2016), and unlabelled-target-domain adversarial training is [concurrent] or date unresolved (Sun et al. 2017). What is new is the identity adversary on a non-acoustic decoder, fed with target-speaker video. Give [11] one role: either "deciding prior outside the non-acoustic population" in both places, or "context" in both. Add Serdyuk et al. 2016 to the references with its arXiv id. Cite Sun et al. 2017 only with a resolved date and label.

## 3. Medium: the cross-signal sentence says the 17 studies have the design, then says 3 of them lack it

- **Location:** M03, "Across signals, 17 unique studies train an encoder against an identity classifier (pattern match, Appendix): 3 prior, none with an adversary"; Appendix M03 topic 1.
- **Evidence:** The appended usual-approach note says "the 3 prior pattern matches use multi-speaker training data or feature normalisation". The 17 are pattern matches, not designs. The Appendix split (3 prior + 0 [concurrent] + 13 [later]) sums to 16, and the 17th study is the target, which the body does not say.
- **Fix:** "Across signals, 17 unique studies match the pattern (Appendix), the target included: the 3 prior matches use no adversary; 13 are [later], 9 of them naming gradient reversal." Add "plus the target" in the Appendix.

## 4. Medium: two gradient-reversal counts for one table, and one counted study is outside the inclusion rule

- **Location:** M03 ("9 [later] naming gradient reversal"); appended usual-approach and recount entries of the M03 adversarial table.
- **Evidence:** The published usual approach of the same table reads "gradient-reversal speaker or subject classifier on the signal encoder", 6 of 18 unique studies, "the target is one of the 6". The appended recount gives target + 9 [later] = 10, with no reconciliation. One of the 9, arXiv 1807.07860 (Zhou et al., talking-face generation by adversarially disentangled audio-visual representation), decodes no speech or text from a non-acoustic signal, so it fails the table's own inclusion rule.
- **Fix:** Drop arXiv 1807.07860 from the list (8 [later]), or justify its inclusion. Add one clause to the appended note explaining why the dated recount differs from the published 6 of 18 (pattern widened to "domain-adversarial", "inverted gradient"), so the table does not carry two unexplained values for one quantity.

## 5. Medium: the M12 state-of-the-art line wrongly says Luo et al. report no spread, and "stronger design" is overstated

- **Location:** M12 State of the art ("with no spread reported ... the paper's ten evaluation speakers and paired tests remain the stronger design"); appended M12 state_of_the_art metric ("no spread reported").
- **Evidence:** The supplementary material of Luo et al. 2023 reports per-speaker WER for S1, S2, S20 and S22, without adaptation (Table 1: e.g. 17.96, 9.20, 6.46, 4.72, mean 9.59) and with 0-5 minutes of adaptation (Table 2). The target's Table 4 gives only means, relative changes and p-values, with no SD and no per-speaker values (notes t87). The target has more test speakers and a significance test; Luo et al. have per-speaker values. Neither design dominates.
- **Fix:** "[Later] Luo et al. (2023) hold out four GRID speakers (LipNet split, 29 training speakers) and report per-speaker WER but no test; the paper has ten evaluation speakers and paired tests but no per-speaker values or spread (Table 4)." Correct the appended metric text the same way. Appending a corrected entry is allowed; do not edit the published key.

## 6. Medium: the headline gap has no absolute change and no starting point

- **Location:** Verdict sentence 4; "Where the claims outrun the evidence", bullet 1.
- **Evidence:** The procedure requires relative and absolute change with the starting point. The +28.9% relative on evaluation speakers is 18.7% to 24.1% word accuracy, +5.4 points. The +35.8% is +6.7 points (18.7% to 25.4%). The development 40.0% is 13.5% to 18.9%, +5.4 points. All are on a 51-word closed set, from a low base.
- **Fix:** Add the absolute changes once, marked "(inference)" where computed, e.g. "28.9% relative, 18.7% to 24.1% word accuracy (+5.4 points, inference), on evaluation speakers (Table 4)".

## 7. Medium: priors in the target's own reference list are not named

- **Location:** M03 section and Appendix.
- **Evidence:** The rules require checking the target's reference list for priors and naming them. The target cites, for speaker dependence: [18] Wang and Hahn, Interspeech 2015, speaker-independent silent speech recognition from EMA with across-speaker articulatory normalisation and speaker adaptive training (in the wiki as isca-wang15g_interspeech). This is a prior non-acoustic speaker-independence design, closer than the lip-reading HMM examples. It also cites [28] Cox et al. 2008 and [29] Lan et al. 2010, which the authors themselves name as the prior "scaling and normalization techniques" for speaker dependency (Sec. 2). It cites [41] Wand and Schultz 2011, session-independent EMG, which has a published review. And it cites [39] Schmidhuber 1992, predictability minimisation, which the authors credit as the origin of the adversarial idea (Sec. 4). None is named in the review.
- **Fix:** Name [18] in the M03 usual approach as the cross-signal speaker-adaptation precedent (no adversary). Credit the authors' own Sec. 2 framing of normalisation as the prior approach ([28], [29]). Mention [41] as a same-group prior, and [39] as the credited origin of the adversarial objective, in one clause.

## 8. Medium: process notes and hash values in the writer JSON

- **Location:** three hash fields in component_review; `fixed_version` ("checked as the same text"); `population` (a list-based exclusion phrase); verification_status `quotes` (a statement about our own quote matching); verification_status `open_items` (mentions "the 1.96% chance level", which appears nowhere in the review body).
- **Evidence:** Hash values and statements about what was checked are process notes and must not be published. The chance-level open item is stale.
- **Fix:** Remove the three hash fields. Rewrite `fixed_version` as "Interspeech 2017 proceedings version, pp. 3662-3666; arXiv 1708.01565 v1 is the same text". Replace the exclusion phrase with the plain rule (perception, neuroimaging, synthesis, voice-activity detection, enhancement and survey records excluded). Drop the `quotes` line. Drop the chance-level clause from `open_items`, or add the chance level (1/51 = 1.96%, inference) to the M12 paragraph, where it does belong.

## 9. Low: process wording in the appended published-table entries

- **Location:** appended full-text-check result of the M03 adversarial table (a storage-unit word in "no prior ... names the design"); appended dated-count and inclusion-rule entries of the M03 adaptation and M12 tables (phrases narrating how dates, version merges and exclusions were decided).
- **Evidence:** The storage-unit word is banned wording, and the other phrases narrate process. These entries are published.
- **Fix:** "no prior study names the design"; "dates from the venue month or arXiv id, else year"; "versions merged"; "non-decoders (perception, neuroimaging, synthesis, voice-activity detection, enhancement, surveys) excluded". Edit only the newly appended keys.

## 10. Low: process narration in the Appendix

- **Location:** Appendix, M03 topic 1 ("after merging the target's records by title (published table: 18 by key)", "Full-text check over every study, bibliographies removed", "[9] (published table)") and M03 topic 2 ("published table: [4], [5], [12], [13]").
- **Evidence:** The Appendix is meant to give the counts and the papers read as plain data. These phrases describe how the tables were built and reused.
- **Fix:** "17 unique studies by pattern match, the target included"; "Full-text pattern over all signals: 123 matching records (91 unique studies), 0 prior"; "Read: [10] (prior), [11] (prior, acoustic), [7] (state of the art). Also in the table: [9]"; "Also in the table: [4], [5], [12], [13]".

## 11. Low: M13 verdict is inconsistent with the lineage review

- **Location:** 13-components table, M13 (`not_reported`); "Where the claims outrun the evidence", bullet 4.
- **Evidence:** The published review of the same group's 2016 lipreader, with the same offline setup, gives M13 `not_applicable` ("Offline"). The published user-dependent-padding review gives `standard`. Here, "could be improved continuously" (Sec. 5.4) is a suggestion, not a tested use case. An offline isolated-word study does not need to report device cost.
- **Fix:** Set M13 to `not_applicable` (offline), or justify `not_reported` explicitly by the Sec. 5.4 deployment claim. Keep the retraining-cost point as a claim outrunning the evidence, and add it as a question.

## 12. Low: Potamianos and Neti 2001 adapted audio-visual HMMs, not visual HMMs

- **Location:** M03 Usual approach ("adaptation of speaker-independent visual HMMs to one subject [4]"); reference note 4.
- **Evidence:** The wiki ledger of that paper records "MAP then MLLR adaptation of SI AV HMMs" on an impaired subject.
- **Fix:** "MAP then MLLR adaptation of speaker-independent audio-visual HMMs to one subject [4]".

## 13. Low: the Li et al. 2025 result comes from more than the gradient-reversal branch

- **Location:** M03 State of the art ("reports 6.23 with a gradient-reversal speaker branch and no target data"); reference note 7.
- **Evidence:** SIFLip combines implicit disentanglement (visual-text feature alignment) with explicit gradient reversal (Sec. 5), and the 6.23 is the full model.
- **Fix:** "with a gradient-reversal speaker branch plus visual-text alignment and no target data".

## 14. Low: the paired tests treat overlapping configurations as independent

- **Location:** M12 paragraph.
- **Evidence:** Sources are chosen consecutively (Sec. 3), so with four or eight source speakers the 10 evaluation configurations share most source speakers. Each configuration appears to come from one training run (seeds not stated, notes t27), so training variance and speaker variance are mixed in the paired t-test (inference).
- **Fix:** Add one clause: "the ten configurations share source speakers and seeds are not stated, so the paired tests mix training and speaker variance (inference)". This also supports the existing Questions item.

## 15. Low: the target read note is a process note and overstates the figure reading

- **Location:** notes target read field ("read in the supplied full-text rendering"); verification_status target_read ("Figs. 3-4 values taken from the text").
- **Evidence:** Process wording. The figure values used (8 of 9 pairs; 39.1%, 39.5%, below 22%) come from the text, not from the figures.
- **Fix:** "Tables 1-4; Fig. 3 and Fig. 4 values as given in Secs. 5.3 and 6".

## 16. Low: the venue for Oneata et al. 2021 should be checked

- **Location:** reference 9 ("arXiv preprint, 2021").
- **Evidence:** "Speaker disentanglement in video-to-speech conversion" also appeared at EUSIPCO 2021. If that is confirmed, the proceedings version is the citable venue.
- **Fix:** Confirm the venue. If it is EUSIPCO 2021, cite it with its DOI and keep the arXiv id.
