Evaluator: a language model separate from the writer

# Evaluation: Intuitive Multilingual AVSR with a Single-Trained Model (arxiv-2310.14946)

Checked against: target text in papers/arxiv-2310.14946/source/text.txt (Table 1, Secs. 2-4, references); MuAViC arXiv v2 and Interspeech text (Tables 1, 3, 4); mWhisper-Flamingo Table I/II (arxiv-2502.01547); XLAVS-R (arxiv-2403.14402, Table with AV fine-tuning row); Luo et al. 2020 Table 4; Afouras 2020 Sec. 3; Kim et al. prompt tuning (arxiv-2302.08102); the MoHAVE thesis table of clean MuAViC results (arxiv-2512.14083); Zero-AVSR Sec. 5.1; Crossref for all five DOIs; arXiv submission dates for 2310.14946 (23 Oct 2023), 2303.00628 (1 Mar 2023), 2405.12983 (14 Mar 2024). Gate: check_review.py 0 FAIL, 1 WARN (read budget), body 6,853 characters.

Arithmetic re-done from Table 1 and found correct: clean non-English average of the proposed model (Latt+Lctc) 315.60/8 = 39.45; baseline 316.08/8 = 39.51; with English 318.07/9 = 35.34; Latt-only clean 42.04; noisy Latt+Lctc non-English 457.43/8 = 57.18 (the paper's "47.18" is a typo; 57.18 gives a 4.30% relative gain against 59.75, the paper says 4.31%); Latt-only noisy 61.38; monolingual noisy non-English 55.85, so the 2.4% relative gap fits; German +7.91, Arabic -0.45, Greek -4.45, Russian -8.62; test speakers 7-13; MuAViC published 33.8 (clean AV, B2) and 52.7 (noisy AV). Labels prior/concurrent/later are right for every cited work (MuAViC 2023-03-01 prior; Kim 2023-02 prior; XLAVS-R 2024-03 concurrent; mWhisper-Flamingo 2025-02 later). DOIs, titles, venues, pages all match Crossref.

## Findings

1. **Major. Standing label "level with the best" should be "behind".**
   Text at fault: verdict.json `"at_publication": "level with the best"`; `short`: "One model for nine languages, level with the earlier multilingual baseline on clean MuAViC (39.45% vs 39.51% WER)".
   Evidence: the best prior result under the same task, data, split and metric is MuAViC's own published multilingual AV-HuBERT, 33.8% clean non-English average (MuAViC Table 3, identical in arXiv v2 and the Interspeech version) and 52.7% noisy (Table 4). MuAViC's published monolingual AV models are also better (35.6% clean). The target's 39.45% is 5.65 points behind 33.8%<!--calc-->; 57.18% vs 52.7% in noise. The only comparison where the target is level is against its own re-test of the released checkpoint. There is also independent evidence the writer did not use: the [later] mWhisper-Flamingo paper re-tested the same released model and got 39.1% (Table I, "AV-HuBERT [18], [45]"), and lists the target at 39.5%; so even on an independent re-test the target is 0.4 points behind, not level. Either way the headline does not reach the best prior result, and the concurrent XLAVS-R 2B (26.4% non-English) widens the gap.
   Fix: set `at_publication` to "behind the best published result (39.45% vs 33.8% clean; 57.18% vs 52.7% noisy)". Rewrite `short` to lead with that, e.g. "One model for nine languages that trails the published MuAViC multilingual baseline (39.45% vs 33.8% WER, clean, non-English average) and matches it only on the authors' own re-test (39.51%); the language prompts are not shown to help." Keep the Verdict's first sentence (it already says "worse than the 33.8% MuAViC published") but put the published comparison first and the re-test second. Add to `basis` and to the third "claims outrun" bullet that an independent re-test of the released model (mWhisper-Flamingo Table I [3]) gives 39.1%, so the published 33.8% is not reproduced with the released checkpoint by either group; the target is behind under both the published and the independent re-test values. Soften the matching question to the authors accordingly (ask which scorer/normalisation and checkpoint they used, since a third party also gets about 39%).

2. **Minor. Attribution sentence states causation the table cannot give.**
   Text: "so the gains in Table 1 arrive with the added CTC loss, not with the prompts that Sec. 4 credits".
   Evidence: Table 1 has no configuration without prompts, so it cannot show the prompts contribute nothing; it only shows that with the attention-only loss the prompted model is worse than the baseline (42.04 vs 39.51 clean, 61.38 vs 59.75 noisy) and that a gain appears only after CTC is added. The `short` wording ("not shown to help") is the correct strength.
   Fix: "so Table 1 shows no gain from the prompts on their own; the gain appears only once the CTC loss is added, while Sec. 4 credits the prompts."

3. **Minor. Hours comparison is mis-stated.**
   Text: "only the proposed model trains on the 436 h English set, 62% more hours than the 708 h of the eight scored languages".
   Evidence: 436/708 = 0.62, so English adds 62% to the training hours; it is not "62% more hours than" 708 h (MuAViC Table 1: Ar 16, De 10, El 25, Es 178, Fr 176, It 101, Pt 153, Ru 49 = 708 h).
   Fix: "only the proposed model also trains on the 436 h English set, which adds 62% to the 708 h of the eight scored languages<!--calc-->."

4. **Minor. XLAVS-R figure attributed to a source that prints a different number.**
   Text: "the [concurrent] XLAVS-R 2B (2024) at 26.4% [8]"; also verdict.json `today`.
   Evidence: XLAVS-R's own table gives 23.6% (average over nine languages including English); 26.4% is the non-English average, printed in mWhisper-Flamingo Table I [3] or computable from XLAVS-R's per-language row (210.9/8).
   Fix: append <!--calc--> or cite [3] alongside [8] for 26.4%.

5. **Minor. State-of-the-art line omits the conditions that decide the result.**
   Text: "mWhisper-Flamingo (2025) at 20.4% [3]" (Verdict, M03, M07, table).
   Evidence: the 20.4% is the 1.39B-parameter Medium model initialised from Whisper (680K hours of multilingual audio pre-training), fine-tuned on the same 1,141 h MuAViC video; in the same table audio-only fine-tuned Whisper Medium reaches 20.1%, so the lead comes mostly from multilingual audio pre-training, not from the visual stream or a language-selection design. No stronger matched AV result on all eight languages was found (Fast Conformer omits Ar/El/Ru; Zero-AVSR reports 25.2% over nine languages; MoHAVE 29.2%), so 20.4% as today's best stands.
   Fix: in the M03 State-of-the-art line add "a 1.39B model initialised from Whisper's 680K-hour multilingual audio pre-training, same 1,141 h fine-tuning set".

6. **Minor. M03 "not new" misses the closest precedent for the loss weight.**
   Text: "prompt fine-tuning with a language-balanced loss (M03) combines the same group's speaker prompts [5] with language-balanced batches [6]".
   Evidence: Afouras 2020 balances batches for a language classifier, not a recognizer. The inverse-square-root weight (Eq. 11, gamma = r^-1/2) is the loss-weight form of temperature sampling with exponent 0.5, standard in multilingual audio ASR before 2023 (e.g. Conneau et al., XLSR-53, arXiv:2006.13979; Pratap et al., massively multilingual ASR, arXiv:2007.03001). Within the declared lip-video population the count of 0 of 14 is right, so the verdict `standard` (novel element shown once, no ablation) holds, but the review's evidence for "not new" is weaker than the available precedent.
   Fix: add one clause citing the audio multilingual ASR precedent for square-root language balancing, labelled as outside the lip-video population; keep `standard`.

7. **Minor. Same-group prior rests on an abstract only.**
   Text: Appendix "Read: [6] (Sec. 3), [5] (Abstract)".
   Evidence: the M03 judgement cites [5] as the prompt-tuning precedent; Kim et al. add prompts per speaker to the encoder (including CNN padding prompts and transformer prompts), which is close to, but not identical with, prompts in every AV-HuBERT layer.
   Fix: read [5] Sec. 3 and state in one clause that it prompts each transformer layer of a lip-reading encoder for speaker adaptation (if confirmed), or narrow the claim to "prompt tuning of a lip-reading network".

8. **Minor. Component name inconsistent between section and table.**
   Text: section "### M07 Use-time auxiliary information: setting the output language" vs table row "M07 Lexicon and LM"; also "M03 Training: ..." vs table "M03 Training and adaptation".
   Evidence: spec name for M07 is "Use-time lexicon and auxiliary information".
   Fix: use the spec names in both places.

9. **Minor. One question is answered in the paper.**
   Text: "Which noise type and signal-to-noise ratio were used?"
   Evidence: Sec. 3.2: "For training and testing, we follow the same noise injection protocol as (Anwar et al., 2023)", i.e. MuAViC babble noise at 0 dB SNR for test.
   Fix: drop the question or ask instead whether training used MuAViC's mixed noise types at 0 dB on 25% of samples.

Not faults: the 0.06-point gap, the English-in-average criticism, the 47.18/57.18 inconsistency, the 2.4% concession credited to the authors, the German-only low-resource gain, the Luo et al. Table 4 numbers (86.78 to 87.32 LRW; 56.12 to 56.85 LRW-1000) and the observation that the target cites neither Luo nor Afouras are all correct. M07 `standard` is right (Luo et al. 2020 precedes with a language-identity task used at decoding). Format: English only, no pipeline words before the Appendix, `short` has no slot codes, no M12 section.

Count: 9 findings (1 major, 8 minor).
