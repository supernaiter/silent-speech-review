Evaluator: a language model separate from the writer

# Evaluation: Style Modeling for Multi-Speaker Articulation-to-Speech (arxiv-2312.13603)

Checked: target text (wiki source text.txt, arXiv v1, same as the ICASSP 2023 paper), Cao et al. 2022 (Sensors, wiki text), Katsurada and Richmond 2020 (ISCA archive PDF), Wu et al. 2022 (arXiv 2209.06337), Oneata et al. 2021 (arXiv 2105.09652), Wu et al. 2024 (arXiv 2412.13387), Liu et al. 2024 (arXiv 2409.02451), both audit files, slots.json, verdict.json, check_review.py (0 FAIL, 1 read-budget WARN, body 6,819 characters), all nine DOIs against Crossref.

Confirmed correct: the paper states neither its MCD definition nor its split (Sec. 4.1-4.3 only mention "the test dataset" in Sec. 5.1), so "no shared measure" holds; `standing.today = null` holds (Wu et al. 2024 uses HPRC EMA only for pre-training and evaluates MRI/EMG; Liu et al. 2024 is MNGU0; no later EMA-to-speech result on HPRC found in the collection or by web search); every Table 1/2 number quoted; the arithmetic (0.373 = 0.296 + 0.039 + 0.038 dB; 4.52/5.13 = 88%; 0.296/0.373 = 79%; 0.039/0.19 ≈ 0.2) and its `<!--calc-->` marks; the 11-of-14 parametric list and the three neural-vocoder priors with dates; Katsurada's 0.19 dB closed-speaker gain and no gain on open speakers; the quotes "definitely effective" (Sec. 5.2) and "exactly captures" (Sec. 5.3); all DOIs, venues and years.

## Findings

1. **major** — M03 usual approach and Appendix: "none used a bare speaker label" / "speaker label 0".
   Evidence: Oneata et al. 2021 (arxiv-2105.09652-spkdisent, first public 2021-05, in the prior population and classified "reference audio") states: "The speaker information is either: (i) a learned speaker-specific vector based on the discrete identity of each speaker (SI) or (ii) an utterance-level embedding obtained from a pre-trained speaker recognition network (SE)." The SI variant is a speaker-label input to a shared video-to-speech decoder, i.e. the target's one-hot design existed before.
   Fix: count Oneata 2021 as testing both designs (e.g. "7 of 9 took the input from reference audio, 1 of them also tested a learned per-speaker label vector [Oneata 2021], 2 derived it from the signal"), drop "none used a bare speaker label", update audit tally (`speaker_label_prior`), slots note and Appendix counts; cite Oneata in M03. This strengthens the `standard` verdict for the label part.

2. **major** — M06 "State of the art" line and table cell "18.5% listener WER, one MNGU0 speaker [8]".
   Evidence: (a) the review itself says this result "does not rank against" the target (different corpus, single speaker, listener WER, F0 input); the format rule allows a state-of-the-art cell only for the same task and condition, else "–". (b) It is not the best today: Liu et al. 2024 (arXiv 2409.02451, [later], already in the M06 audit as "later; EMA synthesis") reports 6.67% Whisper WER on MNGU0 test from EMA+F0+loudness, improving the HiFi-CAR baseline by 1.63 points.
   Fix: set the M06 table cell and slots `sota` to "–"; reword the bold line as "No multi-speaker EMA result shares a measure; the best single-speaker EMA intelligibility is 6.67% ASR WER on MNGU0 with F0 and loudness input (Liu et al. 2024, [later]), a different corpus, speaker setting and metric." Add the reference with [later] label.

3. **minor** — Verdict and `standing.prior_best`: "the one earlier result on this corpus, 6.56 dB MCD".
   Evidence: Cao et al. 2022 Fig. 4/Table 3 report several Haskins results: SD 6.59, SA-P 6.56, SA-VC-P 6.52 dB (best); the models are per target speaker and take 54-dimensional EMA, not the target's 18 dimensions.
   Fix: "the earlier results on this corpus, best 6.52 dB MCD (13 MFCCs, 50 test sentences per speaker, one model per target speaker trained with all speakers' data, 54-dim EMA) [2]".

4. **minor** — M03 State of the art: "lowered the best MCD by 0.19 dB on speakers seen in training (32 speakers)" and "each about a fifth of that".
   Evidence: Katsurada and Richmond use 32 EMA-MAE speakers, 28 in training and closed-speaker test, 4 in the open-speaker set. The ratio compares MCD steps across corpora and unstated MCD definitions.
   Fix: "on the 28 training speakers of 32 (EMA-MAE)"; add "on a different corpus, so indicative only" to the ratio sentence.

5. **minor** — M06: "the conformer alone moves CER ... The rows are label-matched".
   Evidence: whether the baseline receives a speaker input is not stated (the review asks this itself in Questions), and the "Mel generator" row also contains the new integration block (CNN + GRU, Sec. 3) in front of the 8 conformer blocks, so the step is the whole new generator, not the conformer alone. Arithmetic itself is correct.
   Fix: "the new generator (integration block plus 8 conformer blocks), with no speaker or style input, moves ..."; delete "The rows are label-matched" or word it as an inference.

6. **minor** — M06 usual approach: "HiFi-GAN pre-trained on LJSpeech".
   Evidence: Sec. 4.2: "we first pre-train the hifi-GAN with LJspeech dataset and then fine-tune the model with haskins."
   Fix: "HiFi-GAN pre-trained on LJSpeech and fine-tuned on Haskins (Sec. 4.2)".

7. **minor** — Verdict and claims section: "one trained model per row".
   Evidence: the paper does not state the number of training runs; it reports single values without spread (Table 2).
   Fix: "rows without repeated runs or spread reported".

7 findings (2 major, 5 minor).
