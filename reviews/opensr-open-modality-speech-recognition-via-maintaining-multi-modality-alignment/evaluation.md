Evaluator: a language model separate from the writer

# Evaluation: OpenSR (arxiv-2306.06410, ACL 2023)

Checked against: target text (wiki papers/arxiv-2306.06410/source/text.txt, Tables 2-6, 10, Sec. 1, 4.1-4.9, App. A, D); Ma et al. 2022 (arxiv-2202.13084, Table 1, AVSpeech passage); Pan et al. 2022 (arxiv-2203.07996, Sec. 5, Table 2 ablation); u-HuBERT (arxiv-2207.07036, Sec. 4.3, Tables 2, 3, 7, 11, 12, 13, App. B.1); Afouras et al. 2020 (Sec. 5); user-dependent padding (arxiv-2208.04498); AudioVSR (Tables 1-2); USR 2.0 (arxiv-2602.19316, Table 8); RAVEn (arxiv-2212.06246 v2, App. B Table 9); arXiv submission dates of 2306.06410 (v1 10 Jun 2023) and 2212.06246 (v1 12 Dec 2022, v2 4 Apr 2023); DOIs via the DOI registry.

Gate rerun: check_review.py 0 FAIL, 1 WARN (read budget only), body 6,815 characters. No banned or pipeline words in the JSON files. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/opensr-open-modality-speech-recognition-via-maintaining-multi-modality-alignment (correct).

Points verified as correct (no finding):
- Ma et al. 2022 LRS2: 25.5% best of ten, 25.8 ± 0.4 mean, 1,459 h, LM used (Ma Table 1; LM described in Methods). Prior (arXiv Feb 2022). Not label-matched to OpenSR, and the review says so ("parity with fewer labels").
- Pan et al. 2022 LRS2 AV 2.6% without external LM (Pan Sec. 5); OpenSR AV 2.7% (Table 6); 0.4 over AV-HuBERT's 3.1 (Sec. 4.9). Prior. Not label-matched (60,000 h unlabelled audio); the review gives it as context only.
- USR 2.0: 12.6% V, 1.3% AV, 656 labelled + 2,649 unlabelled hours (Table 8). Labelled [later]. Correct.
- u-HuBERT did train a randomly initialised 9-layer Transformer decoder on labelled audio only over frozen encoder layers: Lfrz = 24 (every Transformer layer frozen throughout) gives 30.60% V-WER on LRS3 (Table 11, App. B.1). 39.4% with LibriSpeech labels (Table 3). u-HuBERT is absent from OpenSR's reference list, so the "first to achieve zero-shot lip-reading" rebuttal (Sec. 1) holds. "Eleven months earlier" (Jul 2022 to Jun 2023) is correct.
- Table 4 arithmetic: 68.8-32.7 = 36.1 and 49.6-30.5 = 19.1, so the paper's "19.1% to 36.1%" (Sec. 1) is Cluster Prompt against AV-HuBERT tuned on common-word video alone. Cluster Prompt against OpenSR + Finetune: +1.8, +1.1, +1.3, -0.2. The overreach finding is right.
- Sec. 4.3 "improved by 2.1%" against Table 2 28.6 to 25.0 (3.6): an inconsistency correctly flagged.
- Sec. 4.4 range 2.8 to 8.9 and Table 3 IDs 16/19 (38.8 vs 36.0) are correct. AudioVSR 37.6% (Table 1, VI) is correct.
- DOIs/pages match titles: OpenSR 6592-6607; Ma NMI 4, 930-939; AudioVSR 15352-15361; Afouras 2143-2147; Auto-AVSR 1-5; UDP DOI resolves to the Springer chapter.

## Findings

1. **Major: a label-matched [concurrent] result that beats the headline is missing.**
   Text: "was level with the best earlier public-data result, 25.5% from Ma et al." (Verdict) and "parity with fewer labels, not a new best" (Where the claims outrun the evidence); verdict.json `standing.basis`.
   Evidence: RAVEn (Haliassos et al., ICLR 2023, arXiv:2212.06246; v2 of 4 Apr 2023, two months before OpenSR v1) reports LRS2 lip reading at **23.2%** WER, with 223 labelled LRS2 hours and 1,759 unlabelled LRS3+VoxCeleb2-en hours and no language model (App. B, Table 9). These are exactly OpenSR's labelled and unlabelled budgets (OpenSR uses AV-HuBERT Large pre-trained on the same 1,759 h). With self-training RAVEn reaches 19.3% without an LM and 17.9% with one. The population file holds RAVEn as [concurrent], but the review never names it. Auto-AVSR (3,448 h) is the only concurrent result it names, and that result is not matched. So the review's best evidence that the paper's "state-of-the-art" claim fails at equal labels goes unused. Today's matched figure is also absent: USR (2024) gives 15.4% with the same 223/1,759 h (USR 2.0 Table 8).
   Fix: Keep "level with the best" against priors. Add to the first Verdict sentence or to `standing.basis`: "[concurrent] RAVEn reached 23.2% with the same 223 labelled and 1,759 unlabelled hours and no language model". Add a sentence to the first "claims outrun" bullet. Put RAVEn (and optionally USR 2024 at 15.4%) in the references with the correct label.

2. **Minor: Ma et al.'s 1,459 hours are not all labelled.**
   Text: "1,459 labelled hours" (claims bullet; verdict.json `prior_best`).
   Evidence: Ma et al. add 641 h of AVSpeech "together with the automatically generated English transcriptions". RAVEn's Table 9 lists them as 818 labelled plus 641 pseudo-labelled hours.
   Fix: "818 labelled and 641 ASR-transcribed hours (1,459 h)".

3. **Minor: the u-HuBERT "no layer frozen" control still had the whole model frozen at the start.**
   Text: "reaches 35.68% with no layer frozen ... freezing is worth about five points there, not sixty".
   Evidence: u-HuBERT has a second freezing knob, Nfrz, the number of initial updates during which the whole model is frozen. Its speech-recognition default is 30,000 of 60,000 updates (Table 7). With no initial freeze (Nfrz = 0), V-WER is 39.90% (Table 12). The 35.68% row is therefore not a fully unfrozen control. The conclusion still holds: no u-HuBERT setting collapses to 97-98%. The magnitude is 5 to 9 points, though, not "about five". u-HuBERT's own collapse case is the model pre-trained without modality dropout (96.8%, Table 2), which matches OpenSR's unfrozen 97.4-98.5% more closely. Separately, the Verdict's "with every encoder layer frozen and 39.4% with LibriSpeech labels alone" reads as if 39.4% also had every layer frozen. It used the default freezing schedule.
   Fix: "35.68% with no layer frozen throughout and 39.90% with no initial freeze (Tables 11-12); freezing is worth 5 to 9 points there, not sixty<!--calc-->". In the Verdict: "...30.60% ... with every encoder layer frozen, and 39.4% with LibriSpeech labels alone under its default schedule".

4. **Minor: state-of-the-art cells do not match their slot's condition.**
   Text: M03 cell "[[8]] zero-shot LRS2 37.6% with synthesised video (2024); the target's 36.0% is lower". M03 **State of the art:** line built on u-HuBERT (2022, LRS3). M12 cell "[[4]] LRS2 12.6% ...".
   Evidence: AudioVSR's 37.6% uses 433 h of labelled LRS3 video plus 224 h of synthesised video (Table 1, VI). OpenSR's zero-shot uses no labelled video. The cell also ends up naming the target as the best. A 2022 prior on LRS3 is not "the best work now" on the slot's test set. For M12, USR 2.0 uses 656 labelled hours against OpenSR's 224.
   Fix: Use "–" in the M03 cell, or state AudioVSR's condition without ranking the target. In the M03 line, say there is no later zero-shot LRS2 result without labelled video, or name one. For M12, use the matched later USR 15.4% (223/1,759 h), or keep USR 2.0 with its hours stated.

5. **Minor: a [concurrent] prompt-tuning lip reader is missing, and the padding comparator lacks its task.**
   Text: "No main text among the 211 earlier decoders with source text names adapters or prompt tuning ... the closest earlier design, user-dependent padding".
   Evidence: The audit records Kim et al., "Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition" (arXiv:2302.08102, Feb 2023, the same group as user-dependent padding) as [concurrent]. The body never names it. User-dependent padding is speaker adaptation of a word-level lip reader (LRW-ID), not sentence recognition.
   Fix: Add "[concurrent] prompt tuning for speaker-adaptive lip reading by the same group [n]" and "word-level" before "lip reader". Also drop "with source text", which is process wording before the Appendix (see 7).

6. **Minor: the `short` misdates the comparator and omits today's standing.**
   Text: "Level with the best 2023 LRS2 lip reading (25.0% vs 25.5% WER)".
   Evidence: The 25.5% is Ma et al. 2022. Rule 6 wants standing at publication and today.
   Fix: "Level with the best earlier LRS2 lip reading (25.0% vs 25.5% WER, Ma et al. 2022; 12.6% today); its zero-shot lip reading ...".

7. **Minor: the M03 counts use mixed denominators and process wording.**
   Text: "of 336 earlier decoders only u-HuBERT trains the decoder on audio alone" against "No main text among the 211 earlier decoders with source text"; Appendix "335 of 336 (pattern match, upper bound)".
   Evidence: 123 of the 336 priors were decided by title only. The same slot then uses 336 in one sentence and 211 in the next, and "upper bound" is the wrong direction for a count that includes undecided studies. "With source text" is process vocabulary in the body.
   Fix: One denominator in the body, for example "of 213 earlier decoders whose methods were checked (336 in the population), only u-HuBERT...". Use the same base for the prompt and freezing counts. In the Appendix, state the 123 decided by title as unclassified instead of "upper bound".

8. **Minor: a question contradicts an asserted fact.**
   Text: claims bullet "OpenSR rows whose decoder was first trained on labelled LRS2 audio", and Question 1 "Which labelled audio trained the decoder behind the OpenSR rows of Table 4?"
   Evidence: Sec. 4.6 says only that OpenSR learns "the word distribution and specific syntax in the target domain from audio". The domain (LRS2) is stated. The hours are not.
   Fix: In the bullet, "first trained on LRS2 audio (hours not stated)". In the question, "How many hours of LRS2 audio trained the decoder behind the Table 4 rows?"

Count: 8 findings (1 major, 7 minor).
