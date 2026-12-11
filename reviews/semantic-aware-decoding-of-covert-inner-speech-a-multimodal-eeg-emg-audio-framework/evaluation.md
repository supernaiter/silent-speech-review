Evaluator: a language model separate from the writer

# Evaluation: Semantic-Aware Decoding of Covert Inner Speech (doi-10.21203-rs.3.rs-9365678-v1)

Sources checked: target `source/sc_text.txt` (Research Square v1, posted 2026-04-10; the version matches the target), Tables I–III, §II-F, §III-B, §III-E, §IV, §V and the reference list; STCCA (`doi-10.3390-s25216541` article.xml, Table 8 and the publication dates); Nieto 2022 (EMG control); Sharon & Murthy 2020 (abstract and the CorrNet method); Radwan et al. 2025 (`pmc-11802819-stochovf`); Open Research Africa 16257 v3; Rastogi 2025 at the ISCA archive; Crossref for every DOI; the arXiv API for 2408.05362, 2011.02195 and 2107.07064.

Checked and correct:
- Every Table II and III value in the body: 0.416, 0.543, 0.38 (X2), 0.52 (S3-C), 0.45 (S1-C), 0.43 (S2-C), 0.46 (C1), 0.39 (P1), 0.37 (R1), 0.40 (R2), 0.55 (S2-L), top-1 0.458 on overt-validation trials. The quotes "the most robust", "small but systematic loss", "close to the baseline" and "contribute to robust and interpretable representations" are all in the paper.
- The 1/96 point: 8 of 10 per-subject covert accuracies are multiples of 1/96 (S03 0.259 and S08 0.334 are not). Table I gives 480 trials per subject. The sentence carries `<!--calc-->`.
- The standing is "no shared measure": the data are the authors' own and unreleased, so this label is right. STCCA Table 8 gives 27.50–30.37% per subject under LOSO on Thinking Out Loud. STCCA was published 2025-10-23, 5.5 months before 2026-04-10, so [concurrent] is right.
- The ablation reading is correct. S3-C is the authors' own "best performance" row, P1 is "largely preserved", and the §V conclusion still credits multimodal supervision. The review credits the authors' Table III wording in M02.
- The M03 counts match the audit: 26 + 9 + 10 + 1 = 46, with 43 studies that have records and 3 counted by citation. The target cites none of Sharon 2020, Alonso-Vázquez 2025 or Li 2025, so "The paper cites neither" holds. CorrNet takes paired phase inputs, so "follows Sharon and Murthy" is fair.
- The Li 2025 DOI 10.21437/Interspeech.2025-769 is correct (Crossref, pp. 5598–5602). The collection's manifest value 2025-2473 is wrong, and the review rightly did not use it. Bras, Sharon (SMM 2020, pp. 21–25), Alonso-Vázquez, Nieto, STCCA and the target DOIs all resolve to their titles. The arXiv ids and first-public years for MindSpeech (2024-07), Sharon (2020-11) and DAL (2021-07) are right.
- Format: English only. No banned words appear before the Appendix. `short` is 192 characters, has no slot codes and puts the standing first. There is no M12 section. Every state-of-the-art cell is "–".

## Findings

1. **Major – wrong DOI for Rastogi et al. 2025.**
   - Text: reference 5, "doi:[10.21437/Interspeech.2025-2670]". The same DOI is in the .bib, refs.json and <slug>.json.
   - Evidence: doi.org and Crossref both return 404 for this DOI. The ISCA archive page for rastogi25_interspeech and Crossref give 10.21437/Interspeech.2025-2752 ("Towards Sentence Level Imagined Speech Generation from EEG signals", pp. 5558–5562).
   - Fix: replace the DOI everywhere and add pages 5558–5562.

2. **Minor – the nearest-setting anchor skips a stronger prior result.**
   - Text: Verdict and `standing.today`, "in the nearest public setting ... a [concurrent] model reaches 27.50% to 30.37% per subject".
   - Evidence: Radwan et al., "Stochasticity as a solution for overfitting", Front. Hum. Neurosci. 2025, doi:10.3389/fnhum.2025.1484470. This prior work uses Thinking Out Loud, 4 inner-speech words, with a subject-disjoint train/test split ("no subject is common between train and test splits"). It reaches 32% (Abstract; Table 2, VAE + triplet loss + FCN), above every STCCA LOSO value. Its protocol is one split rather than full LOSO. By contrast, the 64.09% "S-Ind" figure in Open Research Africa 16257 is pooled 5-fold CV, so it is not comparable and was rightly left out.
   - Fix: name Radwan 2025 as the best prior result in the nearest setting ("32% on a subject-disjoint split") and keep STCCA as [concurrent]. The standing label stays "no shared measure".

3. **Minor – the review misses that a shared measure was available.**
   - Text: `standing.basis`, "the nearest public setting differs in corpus, channel count and calibration".
   - Evidence: Thinking Out Loud also records a pronounced-speech condition and EMG for the same 10 Spanish speakers (Nieto 2022, Methods and "Electromyography control"). The authors could therefore have run their overt-calibrated covert protocol, and strict LOSO, on a public corpus.
   - Fix: add one sentence to the Verdict or to "What the field needs next" (M12): run the same protocol on Thinking Out Loud, whose pronounced and inner-speech trials allow a shared measure. Add the matching question for the authors.

4. **Minor – the "largest earlier gain" superlative is unsupported.**
   - Text: M03 State of the art, "The largest earlier gain from overt data on a closed imagined set is DAL's, 48.41% on four words within subjects (2021)".
   - Evidence: the notes give gains only for DAL (+7.42 points, in the audit) and Li 2025 (34.95 vs 29.18, +5.77). Alonso-Vázquez 2025 and the other studies in the 10-study design group have no recorded gain, so the superlative is untested.
   - Fix: "Among the earlier gains reported, DAL's is the largest that was checked: 48.41% on four words within subjects (+7.42 points, 2021) [6]". Alternatively drop "largest".

5. **Minor – trial-paired cross-phase priors are undercounted, and the audit misstates what the target cites.**
   - Text: Appendix, "Trial-paired cross-phase alignment within the third design: 1, [[3]]". The audit key `at_target_time_<slug>` also says of WMCnet "cited by the target as its baseline" and of the SMC 2022 work "cited by the target".
   - Evidence: the third design already includes Sharon, Sur & Murthy, "Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition", IEEE OJSP 6:78–88, 2025-01 (Crossref: Sharon, Sur, Murthy). It learns a common representation across phases, as the 2020 CorrNet does. The target's reference list cites neither this work nor the SMC 2022 paper. The target text has no "phasal", "WMC" or "SMC".
   - Fix: change the Appendix to "2, [[3]] and Sharon, Sur & Murthy 2025 (counted by citation)". In the M03 text, write that the same group extended the paired multi-phase design in 2025. In this review's audit key, correct the "via" notes to "cited by earlier reviews; not cited by this target".

6. **Minor – the M02 "standard" verdict rests on the paper's ablation, not on a field comparison, and the review does not say so.**
   - Text: M02 Usual approach, "Imagined-speech EEG decoders train on cue labels". There is no count, and `matched` is null. The State-of-the-art line cites MindSpeech 2024 and Rastogi 2025.
   - Evidence: MindSpeech (prompt tuning of Llama2 on fNIRS) and Rastogi (EEG embeddings fed to BERT, mixed-subject) are language-model generation designs. Neither aligns EEG to frozen sentence-embedding class prototypes, so neither shows that prototype alignment is usual. The verdict is defensible only under the rule "difference not supported well enough to call": P1 costs 0.03 without spread, and EMG and audio lower accuracy. The authors' own earlier semantic-EEG work goes unmentioned under M02: Ahmadi & Mesin, J. Neural Eng. 22(3), 2025, the target's ref. [15], "Universal semantic feature extraction from EEG signals".
   - Fix: state the basis in one clause, for example "standard because neither addition is shown to help (Table III), not because the design is common". Present MindSpeech and Rastogi as the nearest prior language-model supervision rather than as the state of the art. Mention the same-group 2025 semantic-feature work as a prior.

7. **Minor – the baseline critique understates its own point.**
   - Text: "The baseline is not the best row of its own table (§III-E): C1 (0.46) and S3-C (0.52) both beat it."
   - Evidence: S1-C (0.45) and S2-C (0.43), in the same held-out-covert setting, also beat B0 (0.42). Every variant that removes a modality scores above the full model.
   - Fix: "Every modality-removal variant in the held-out-covert setting beats it: S1-C 0.45, S2-C 0.43, C1 0.46, S3-C 0.52."

8. **Minor – the review applies the "no spread" caveat unevenly.**
   - Text: Verdict, "Ablation gaps of 0.01 to 0.05 come as means without spread, so the ranking of the alignment terms is unsupported". The same paragraph treats the +0.10 S3-C gain as decisive.
   - Evidence: Table III reports every row, S3-C included, as one mean without spread (§III-E).
   - Fix: say why +0.10 counts while 0.05 does not. For example: it is twice the largest alignment effect, and the authors themselves call it the "best performance". Alternatively qualify it: "the largest gain in the table, also without spread".

9. **Minor – the retrieval point could mislead.**
   - Text: "The retrieval score (top-1 0.458, Table II) ranks four fixed vectors ... on overt-validation trials, not on the covert test."
   - Evidence: the statement is accurate. However, Fig. 9 shows prototype-similarity heatmaps on the covert-test set, so the paper does present covert-test semantic structure, qualitatively.
   - Fix: add "covert-test alignment appears only as heatmaps (Fig. 9), without a retrieval score".

10. **Minor – pipeline wording in the Appendix.**
    - Text: "Designs (pattern match tier, unique studies)" and "Usual design: imagined trials only, 26 of 46 (pattern match)."
    - Evidence: the writer lessons allow "pattern match" only as the rendered matched_tier label and ask for "keyword matches" elsewhere.
    - Fix: "Designs (keyword matches, unique studies)" and "(keyword matches)".

11. **Minor – the citation key does not match the first author.**
    - Text: `[@liang2025stcca]` in verdict.json `position` and `standing.today`, the row.json long take and the .bib key.
    - Evidence: Crossref lists the authors as Dong, Shao, Zhang, Li. "Liang" is the given name of the first author, Dong Liang.
    - Fix: rename the key to `dong2025stcca` everywhere.

Count: 11 findings (1 major, 10 minor).
