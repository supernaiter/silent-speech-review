Evaluator: a language model separate from the writer

# Evaluation: decoding-chinese-speech-across-multiple-neural-conditions-via-eeg (pid pmc-13453738-chineseds)

Date: 2026-12-11. Target text checked: wiki `papers/pmc-13453738-chineseds/source/text.txt` (PMC13453738.1, Frontiers in Psychology 17:1833448, version of record 27 July 2026; matches the article). Comparators checked at source: T-MSPD (pmc-12686446-mandataset), Liu 2026 (pmc-13165879-mandarinverbs), 3M-CPSEED (pmc-12808263-3mcpseed), Schippers 2025, Rekrut 2025, Alba Diaz 2026, ChineseEEG, Xiong 2025 (pmc-12043648-eegsynth). DOIs were resolved against Crossref / doi.org, and the arXiv id against arXiv.

What holds: every target number in the body matches Tables 7, 8, 10, 11 and 12 and the quoted sections (69.83, 61.46, 57.29, 32.29, 29.17, 31.67, 25.62, p = 0.067/0.112/0.617/0.584, 98.60/99.38, 43-51 channels, +11.46/-7.29). The calc lines are right: the 18% relative drop, the 34-40% of channels kept, and 9-17 shared electrodes (60 minus the union size). All 11 DOIs and arXiv 2511.10935 match their titles, venues and years. The period labels are right for the ±6-month window around 2026-07: T-MSPD (8 Dec 2025), 3M-CPSEED (online 8 Dec 2025), Schippers (Oct 2025), Rekrut (Jul 2025) and CAT-Net (arXiv v1 14 Nov 2025) are prior; Liu (29 Apr 2026) and Alba Diaz (23 Sep 2026) are concurrent. Liu reuses an OSF dataset, but no earlier public result from it was found. The M04 count of 5 of 18 is reproducible from the audit: 13 single-condition studies (overt only 7, imagined only 5, silent only 1) and 5 multi-condition studies. The body has 6,345 characters, is in English only, and has no pipeline words before the Appendix. check_review gives 0 FAIL and 1 WARN, the read-budget warning (16 papers read besides the target, against a budget of 8).

## Findings

1. **Major. The standing is called "level" on a measure the review itself says is not shared.**
   - Text at fault:
     - Verdict: "had no earlier result on a shared measure; ... a [concurrent] study reaches 69.93% for six overt verbs over 30 participants [3], so the paper is level with the field, not ahead".
     - verdict.json: `basis` "the standing is level with the closest today"; `today` "69.93% ... [@liu2026verbs]".
     - `short` and en.summary: "level with a 30-person study".
     - linkedin.txt: "so the result is level with the field rather than ahead".
   - Evidence: neither comparator matches the task or condition.
     - Liu 2026 uses six single-character verbs (Chi, He, Chuan, Na, Kan, Dai), eight electrodes over Broca and Wernicke areas (F5, FT7, FC5, FC3, TP7, CP5, CP3, P5), subject-specific models with about 171 training trials per participant, and visually cued reading aloud (Methods 5.2 and 6).
     - The target uses six two-character words, 128 channels and one participant, with the EEG-Conformer partition unstated (notes t38).
     - T-MSPD's 45.73% is EEGNet on ten overt characters, chance 10%, with a 6:2:2 split and 5-fold CV (Technical validation, Fig. 8b). The target's chance level is 16.7%.
     - Two numbers 0.1 point apart on different items, montages and protocols do not establish "level". The rules forbid comparing across protocols as if like-for-like. The `at_publication` value "no shared measure" contradicts the `basis` and the `short`.
   - Fix:
     - Verdict: "...had no earlier result on a shared measure. The nearest earlier figure is 45.73% for ten overt characters (chance 10%) over 30 participants [2]. A [concurrent] study reports 69.93% for six overt single-character verbs from eight electrodes over 30 participants [3]. Neither shares the items, montage or protocol, so the result is neither ahead of nor level with a matched result."
     - verdict.json: set `today` to null (or "no matched result; nearest [concurrent] 69.93% on different items and montage").
     - `short`: "No earlier result on the same measure; a concurrent 30-person study reports a similar figure on different verbs ...".
     - linkedin.txt: make the same change.

2. **Major. The state-of-the-art cells are not on the same task and condition.**
   - Text at fault:
     - M12 row: "85.8% vs 62.1%, MEG (2026) [10]".
     - M05 row: "64 channels halved (2025) [6]".
   - Evidence:
     - Alba Diaz 2026 is MEG forward sensor selection for intended and spontaneous speech, with 203 gradiometers and a chronological 70/30 hold-out. It is a different signal and task, and its value is a decoding accuracy, not an evaluation-practice result.
     - Rekrut 2025 reduces electrodes on three English imagined-speech datasets of 64 channels.
     - Neither is a result on the target's task (Mandarin words or tone vowels, scalp EEG, 128 channels). Format rule: a state-of-the-art cell must be on the same task and condition, otherwise "–".
   - Fix: set both `sota` cells to "–". Keep the comparisons in the prose, where the differing conditions are stated.

3. **Minor. The M12 session-confound argument is stated as fact; it is an inference.**
   - Text at fault:
     - "Each condition set was recorded as its own dataset, two re-acquired whole (Sec. 2.4), so condition is confounded with session and with overt-speech artifacts".
     - `short`: "the 97% condition result is confounded with sessions".
     - linkedin.txt: "so condition is confounded with session".
   - Evidence:
     - The paper never states the recording order or the session assignment (notes t39; en.session = "Not stated"). The support is indirect:
       - The Overt-noisy tonal-vowel set and the Imagined vocabulary set were "re-acquired" as wholes (Sec. 2.4).
       - Recording hours are given per condition (Table 3).
       - Sessions were "interrupted every 100 trials".
     - The evidence supports blocked recording, but not proof that condition and session coincide.
     - The 3M-CPSEED contrast is not matched:
       - It uses binary pairs (chance 50%), not four classes (chance 25%), for one participant, with EEGNet and 10-fold CV.
       - Its modes follow a fixed Speak, Silently articulated, Imagined order inside each trial, so they are confounded with within-trial time. "Alternating inside trials" is accurate, but "randomly interleaved" would not be.
     - The authors' own artifact measures are not credited: the 0.1-30 Hz band-pass, ICA removal of "ocular, myogenic, and cardiac" components (Sec. 3.2.1), and the instruction to "minimize ocular and myogenic activities" (Sec. 2.4).
     - The conclusion still holds: separating overt from imagined states does not validate the dataset. The wording overstates what is known.
   - Fix:
     - Body: "Conditions appear to have been recorded in separate blocks (two condition sets re-acquired whole, Sec. 2.4; order not stated), so condition is likely confounded with recording block and with articulation artifacts that ICA and the 0.1-30 Hz band only partly remove. Where the modes follow each other inside every trial, EEGNet separates mode pairs at only 60.33% to 72.67% (chance 50%, one participant) [4]."
     - `short` and LinkedIn: "likely confounded with recording block".

4. **Minor. The M04 population has an undecided candidate, and the counterexamples to "first" are incomplete.**
   - Text at fault:
     - "five of 18 earlier Mandarin production studies".
     - "Section 1 claims the first multi-condition Mandarin EEG dataset; earlier scalp-EEG sets with three modes contradict it".
   - Evidence:
     - pmc-12038182-logo / doi-10.1101-2023.11.05.562313 ("Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language"; overt Mandarin sentences, sEEG; preprint 2023-11) is in the wiki but has no decision in the audit.
       - If it is a separate recording from doi-10.1101-2023.11.12.566678, the counts become 14 of 19 single-condition (overt only 8) and 5 of 19 multi-condition.
       - The direction of the conclusion is unchanged.
     - The arXiv version of the MEG study (arxiv-2506.12817) is also undecided. It should be merged with doi-10.1088-1741-2552-ae1ea2.
     - The counterexamples T-MSPD and 3M-CPSEED are valid priors: both were published 8 December 2025, and the target was received 18 March 2026.
     - The review's own five also include Xiong et al. 2025 (Front. Neurosci., April 2025): overt and imagined Mandarin EEG from 13 participants. It is an earlier multi-condition Mandarin EEG set and should be named alongside them.
     - The claim should be quoted in full with its hedge: "To the best of our knowledge, we were the first to develop multi-condition Chinese Mandarin EEG dataset".
     - The authors should be credited for the narrower point that holds. No Mandarin study masked feedback (0 of 18), and they say masked attempted articulation "remains unaddressed in existing datasets".
   - Fix: decide the two candidates and update the counts if needed. Cite the Xiong 2025 study in the "claims outrun" bullet. Quote the claim in full.

5. **Minor. The M05 state-of-the-art comparison is wrong.**
   - Text at fault: "the paper's 34% to 40% kept<!--calc--> is in that range".
   - Evidence: Rekrut kept 50% (32 of 64) without significant loss. The target keeps a smaller fraction (34-40%) but more electrodes in absolute terms (43-51 against 32). The starting arrays differ (128 against 64).
   - Fix: "the paper keeps a smaller share (34% to 40%<!--calc-->) but more electrodes (43 to 51 against 32) from a montage twice as dense."

6. **Minor. The M12 usual-approach line misstates one prior and gives no count.**
   - Text at fault: "Subsets fixed in advance [8] or chosen inside training data; recent EEG reports leave this open [6] [9]."
   - Evidence:
     - Rekrut scored its reduction curves on the test set ("We initially calculated the mean classification accuracy on the test set", Results; notes c7c). That is selection on scored data, not "left open".
     - The Appendix count (5 of 9 earlier EEG studies keep selection off scored trials or fix it in advance) is absent from the text.
   - Fix: "Five of nine earlier EEG channel-subset studies fix the subset in advance or choose it inside training data [8]; Rekrut et al. score reduction curves on the test set [6], and CAT-Net does not say [9]." Confirm CAT-Net against its text before stating it.

7. **Minor. The Sec. 5.1 inconsistency is reported incompletely.**
   - Text at fault: "Sec. 5.1 gives 69.83% against 31.67% for Intend words; Tables 7 and 8 give 61.46% and 25.62%."
   - Evidence: 69.83% is the Vocabulary-Overt result for EEG-Conformer (Table 8). 31.67% is the Vocabulary-Overt-noisy result for STFT-SVM (Table 7). The sentence pairs values from two different conditions, neither of which is Intend.
   - Fix: "... Tables 7 and 8 give 61.46% and 25.62% for Intend; the quoted pair comes from Overt (EEG-Conformer) and Overt-noisy (STFT-SVM)."

8. **Minor. The M04 section does not say why a design unlike the usual approach is "standard".**
   - Text at fault: table row M04, "One condition (13)", verdict standard.
   - Evidence: the paper departs from the usual approach (13 of 18 record one condition). It is standard because the design has precedents (5 of 18 multi-condition; masked feedback in ECoG [5]), not because it matches the usual design. The section implies this but never says it.
   - Fix: end the M04 section with: "Verdict: standard. The paper departs from the single-condition norm, but each element has an earlier precedent ([2], [4], [7] for several modes; [5] for masked feedback)."

9. **Minor. The Appendix and JSON contain near-banned and process wording.**
   - Text at fault:
     - Appendix: "Inclusion rule: published rule" (twice) and "the masked-feedback ECoG study is outside the Mandarin keyword set".
     - <slug>.json verification_status: "reading": "Target read in full from PMC ... Comparators read at the passages that carry the cited design or value."
   - Evidence:
     - The writer lessons ban "published table", "outside the count" and process notes in JSON. "Published rule" and "outside the ... set" are the same pattern, and the "reading" field is a process note.
   - Fix:
     - Write "Inclusion rule: topic-table rule, ..." and "excluded from the Mandarin keyword set".
     - Drop the "reading" field, or reduce it to the fixed version and SHA-256.

## linkedin.txt

The post is consistent with the review apart from findings 1 and 3. Its statement of the standing ("level with the field") and the session confound stated as fact carry the same problems. All its numbers (128 channels, 69.83%, 69.93%, 43-51, 9 to 17 of 30, 97%) match the paper or the review.

Count: 9 findings (2 major, 7 minor).
