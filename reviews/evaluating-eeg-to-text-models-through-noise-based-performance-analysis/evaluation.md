Evaluator: a language model separate from the writer

# Evaluation: Evaluating EEG-to-text models through noise-based performance analysis (doi-10.1038-s41598-025-29587-x)

Scope checked: review .md, verdict.json, slots.json, .json, M12 audit, claims.md, notes-backed claims, extra.json. Source version: the wiki folder holds the Scientific Reports article (PMC12770527 JATS, sha256 43c214...), which is the target; arXiv:2405.06459v1 (2024-05-10) was also checked and its Tables 2-3 match journal Tables 1-2 to rounding. Both versions cite NeuSpeech in the Introduction. No linkedin.txt exists in the work dir, so none was checked.

What holds (checked against the sources):
- Every Table 1, 2 and 4 number quoted (13.7/13.9/14.2, 39.3/39.7, Pegasus 8.5 with ROUGE-1 0.0, T5 16.6/43.5 and 16.8/46.0) matches the journal tables. The <!--calc--> ratios 2.9, 2.6 and 2.7 are correct.
- Quotes match: Abstract "a novel methodology that compares model performance on EEG data with that on noise inputs"; Conclusion "current approaches fail to extract meaningful information from brain signals"; Results "at least three times higher"; Methods "for each reading task"; single training run, seed 42, beam 5 and repetition penalty 5; Table 4 is BART only.
- Makin 2020 retrain-on-noise control is confirmed: "we replace each sample of ECoG data with (Gaussian) noise, retrain encoder–decoder networks and retest", with WER near 100%. Free-running test is also confirmed ("During testing, the previous predicted word is used instead").
- Wang & Ji's teacher-forced evaluation is confirmed: the v3 footnote reports an "unintentional bug in the original evaluation code". The GitHub README note is dated 2024-06-29, after the target, and points to arXiv 2405.06459.
- The NeuSpeech [concurrent] label is correct. arXiv v1 is dated 2024-03-04, about 2 months before the target's v1. v1 already contains the Gaussian-noise row (0.0 BLEU-1), Wang & Ji on MEG at 9.21 without teacher forcing, and teacher-forced rows. This means the figures quoted from v3 are also in v1. Under the prior-only rule it does not remove `ahead`.
- [2] (arXiv 2603.03312) supports these facts: 2.71% vs 0.04% content recall, the pooled prior-model row at 2.04% vs 2.04%, a split on unique stimulus texts that accounts for cross-paradigm overlap, and 7 seeds. Labelling it [later] is correct.
- M12 `ahead` by design, the pairing of a noise-input control with a teacher-forced versus free-running comparison on one decoder: no prior counterexample found. Makin has no teacher-forced arm. Wang & Ji, DeWave and the other teacher-forced ZuCo priors have no noise arm. Tang 2023 (finding 2) has no teacher-forced arm. Repetition (3 decoders × 2 task sets × 4 pairings) is stated. The verdict survives, but its framing needs findings 1 and 2.
- DOIs and arXiv ids match their titles: Makin 10.1038/s41593-020-0608-8, Wang & Ji 10.1609/aaai.v36i5.20472, Brain2Char 10.1088/1741-2552/abc742, Willett 10.1038/s41586-021-03506-2, 1908.05743, 2001.00501, 2309.14030, 2403.01748, 2603.03312. Venue and year are right. The target is Sci Rep 16, 350 (2026), online 2025-12-01.
- Format: English only, with no pipeline words before the Appendix. The body is about 5,500 characters without the table. `short` has no slot codes. The M12 section undoes named conclusions: the novelty wording and the scope of "current approaches". State-of-the-art cells are "–" except M12.

## Findings

1. **Major: the authors' own attribution of the noise baseline is not credited, so the priority criticism is misframed.**
   - Text at fault (Verdict): "it calls the noise baseline novel without citing a 2020 retrain-on-noise control [[3]]".
   - Text at fault (claims section): "The Abstract presents 'a novel methodology …' but a retrain-on-noise control … appeared in 2020 [[3]] and is not cited. What is new is the crossover with teacher forcing on ZuCo."
   - Text at fault (M12 section): "this paper brings the design to the EEG benchmark".
   - Evidence: the Introduction states "Building upon Yang et al.'s pioneering work comparing noise and magnetoencephalography (MEG) inputs, we extend this noise baseline methodology to systematically evaluate mainstream EEG-to-text models". arXiv v1 has the same attribution ("Yang et al. [5] compared their model with noise and MEG inputs, but their analysis did not encompass mainstream EEG-to-Text models").
   - Why it matters: the authors do not claim to have invented the noise comparison. They claim to extend it to ZuCo. The overreach is narrower: the Abstract and the contribution list ("We introduce a noise-baseline diagnostic methodology") call it novel even though the Introduction attributes it to a concurrent same-group MEG paper, and the earlier Makin control (and Tang, finding 2) goes uncited.
   - Fix (claims bullet): "The Abstract calls the noise comparison 'a novel methodology', while the Introduction presents it as an extension of the same group's MEG work [[8]]. Neither cites the earlier brain-to-text no-signal controls [[3]] (2020) and Tang et al. 2023."
   - Fix (M12 paragraph): credit "as the authors state (Introduction)" for the extension from NeuSpeech to EEG.
   - Fix (Verdict): "calls the noise baseline novel, crediting only the same group's concurrent MEG work and not a 2020 retrain-on-noise control".

2. **Major: the noise-control design count misses a read-checkable prior in the population.**
   - Text at fault: "one of 36 adds a noise-input control" (Usual approach). In the Appendix: "noise-input control 1 ([3], read; absent in 33, unclassified 2)".
   - Evidence: Tang et al. 2023 is included in the prior population as doi-10.1101-2022.09.29.509744, with the Nat Neurosci version merged. It runs a "null model" with the same beam search, in which "instead of ranking the continuations by the likelihood of the fMRI data, the null model randomly assigns a likelihood to each continuation". It does this 200 times and states that "our test isolates the ability of the decoder to extract semantic information from the brain data" (wiki pmc-11304553-fmri-semrec, Methods).
   - Why it matters: this is a no-brain-signal control with the same purpose as a noise input, and it predates the target. The count should be 2 (absent in 32), or the Appendix must state explicitly why random-likelihood null decoding is excluded from "noise-input control". The `ahead` pairing count (0 of 36) is unaffected, because Tang has no teacher-forced arm.
   - Further consequence: the "What the field needs next" item "M07: a constant-input baseline giving what the pretrained decoder's language prior yields alone" was in substance done by Tang for fMRI.
   - Fix: change the count to 2 of 36 (Makin, Tang). Cite Tang in the Usual approach line and in the priority bullet. Reword the M07 item to "the language-prior-only null decoding of Tang et al. applied to ZuCo seq2seq decoders". Add Tang to references (Nat Neurosci 2023, doi:10.1038/s41593-023-01304-9; first public bioRxiv 2022-09).

3. **Minor: "no earlier ZuCo noise baseline" is broader than the population supports.**
   - Text at fault: Verdict, "with no earlier ZuCo noise baseline (Appendix)".
   - Evidence: Hollenstein et al. 2021 (Front. Hum. Neurosci., doi:10.3389/fnhum.2021.659410; wiki pmc8314009_eegnlp) compare ZuCo EEG against "a random noise-augmented baseline" of same-dimension random vectors. That work is classification, which is outside this topic's multi-word-output population.
   - Fix: "with no earlier noise baseline for a ZuCo text decoder".

4. **Minor: the later confirmation is overstated.**
   - Text at fault: "later confirmed on three ZuCo models, which perform identically once teacher forcing is removed [[2]]".
   - Evidence: [2] reports a single pooled row, "PRIORMODEL (W/O TF) [41, 5, 26]", with REAL 2.04% = NOISE 2.04%. It also cites the target itself ([15]) for the noise result.
   - Fix: "later confirmed: a 2026 study reports the three earlier ZuCo decoders, pooled, scoring identically on EEG and noise without teacher forcing [[2]]".

5. **Minor: the Verdict overgeneralises the threefold-inflation point.**
   - Text at fault: "states a threefold teacher-forcing inflation that BLEU-1 does not show for BART and T5".
   - Evidence: BART on the second task set gives 41.2/11.6 = 3.6 <!--calc-->, which does show it. Across metrics the ratio ranges from about 2.4 (ROUGE-1 F, BART set 1: 28.6/11.9) to more than 20 (BLEU-4). The body bullet is accurate; the Verdict is not.
   - Fix: "a threefold inflation that BLEU-1 does not reach for BART on the first task set or for T5".

6. **Minor: the description of the split omits SR v1.0.**
   - Text at fault: "the task sets combine NR v1.0 with TSR v1.0 or NR v2.0".
   - Evidence: Methods give "SR v1.0 + NR v1.0 + TSR v1.0 and SR v1.0 + NR v1.0 + NR v2.0".
   - Fix: "the task sets combine SR v1.0 and NR v1.0 with TSR v1.0 or NR v2.0".

7. **Minor: a confusing count in the Appendix.**
   - Text at fault: "include 31, merged 36, exclude 283 … Prior population: … 36".
   - Problem: the 36 merged records and the 36-study prior population are unrelated numbers.
   - Fix: write "merged as versions 36".

8. **Minor: the standing's "today" value is on a different metric with no flag.**
   - Text at fault (verdict.json `standing.today` and the first Verdict sentence): "2.71% content recall on EEG vs 0.04% on noise".
   - Problem: this is set beside 13.7% BLEU-1 with no note that the metric, the encoder input (raw waves rather than 840 word-level features) and the split differ.
   - Fix: add to `basis` and to the sentence "on content recall, a different measure from the paper's BLEU-1, with a sentence-disjoint split".

Count: 8 findings (2 major, 6 minor).
