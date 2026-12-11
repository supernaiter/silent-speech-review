# Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment

Lee J, Hwang I, Lee J, Kim E, Han D, Lee K. Interspeech 2026. [doi:10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted reading, voiced and silent, one speaker | Prompted reading |  | ● Standard (Gaddy and Klein corpus: 1,289 parallel pairs plus voiced-only utterances.) |
| M02 Teacher signal | Voiced audio and phonemes transferred to silent EMG by DTW | Wearer's own audio, DTW-transferred |  | ● Standard (Transfer recipe of Gaddy and Klein 2020-2021.) |
| M03 Train / calibrate | Silent-voiced alignment loss at output and hidden layers, after voiced-only pretraining | Target transfer by time alignment only (of 19 classified) | 10 of 24 | ● Standard (DTW-aligned silent and vocalized-EMG latents on the same corpus date from 2024 [@benster2024mona]; a silent-to-normal output KL from 2023 [@kashiwagi2023].) |
| M04 Use-time act | Silent articulation | Silent articulation |  | ● Standard (Test on silent EMG only.) |
| M05 Sensing | 8 facial and neck EMG channels | Facial sEMG montage |  | ● Standard (Corpus montage.) |
| M06 Decoding | Gaddy and Klein encoder; mel or soft-unit heads; HiFi-GAN | Encoder to spectral or unit targets |  | ● Standard (Two baselines, each with its own preprocessing.) |
| M07 Runtime aids | Open vocabulary, no language model | Open vocabulary, no LM |  | ● Standard (No use-time text guidance.) |
| M08 Output | Recorded speaker's voice | One output voice |  | ● Standard (FSD gain only for the mel target.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Gaddy test split, 98 utterances | Gaddy test split |  | ● Standard (Utterances without alphanumeric text removed.) |
| M12 Evaluation | 10 seeds per system, validation-selected checkpoints, paired t-tests, Whisper medium | One value per system (of 9 classified) | 7 of 13 | ● Standard (Test spread over 10 seeds on this corpus dates from 2024 [@benster2024mona]; no listening test.) |
| M13 Hardware & limits | Offline GPU training and inference | Offline |  | ● Standard (No latency reported.) |

</details>

## Verdict

At publication the paper's best system, 25.14% WER on speech synthesized from silent Gaddy test EMG (mean of 10 seeds, Whisper medium) [[1]](#ref-1), was level with the best earlier value, 25.74% for the released Gaddy and Klein model with Whisper medium.en [[2]](#ref-2), a 0.60-point gap inside the paper's own 1-point seed spread<!--calc-->; today the [concurrent] GETS reaches 11.89% with use-time text guidance [[3]](#ref-3), while without guidance the [concurrent] TAP-ETS scores the unchanged Gaddy and Klein model at 25.12% with Whisper-medium [[4]](#ref-4), level with the paper's best. The silent-voiced alignment loss (training) is standard: MONA aligned silent-EMG latents to the parallel vocalized-EMG latents by DTW on the same corpus in 2024 [[5]](#ref-5). The 10-seed protocol with paired tests (evaluation) is standard but the paper's most useful part: 7 of 9 classified earlier studies on this corpus give one value per system (Appendix). The 1.61-point gain over the authors' rerun passes their test<!--calc-->, but is smaller than the 1.63-point range of published values for that same baseline (25.12% to 26.75%)<!--calc--> and is not separated from the two-stage schedule only the alignment models receive.

## Against the field, component by component

### M03 Training: silent-voiced representation alignment

**Usual approach:** Of 19 classified earlier decoders trained on silent articulation with overt recordings of the same speakers, 10 use the overt side only to transfer targets by time alignment (Appendix), as in [[6]](#ref-6) and the paper's own baselines [[7]](#ref-7); 4 pool or fine-tune across modes, 2 map silent EMG spectra toward audible EMG [[8]](#ref-8), 1 is domain-adversarial [[9]](#ref-9), and 2 add an explicit silent-overt distance [[10]](#ref-10), [[5]](#ref-5). The paper adds output and per-layer hidden distances between silent and voiced EMG in one encoder, on a DTW path (Sec. 3.1).

**State of the art:** Without use-time guidance, the best value on this split is 25.12% WER for the unchanged Gaddy and Klein model (TAP-ETS, 2026, [concurrent]) [[4]](#ref-4), level with the paper's 25.14%, the only voicing result with a silent-voiced term (Appendix). With a GPT-4-refined recognizer guiding synthesis, GETS (2026) reaches 11.89% [[3]](#ref-3).

The closest prior is MONA: "we instead temporally align the silent condition with the vocalized condition in the latent space" (§4.3) [[5]](#ref-5), then trains contrastively, for EMG-to-text recognition on the same corpus; the paper does not cite it, and its novelty claim (Sec. 1) holds only for synthesis (Appendix). A direct distance between one model's silent and normal-speech outputs, a KL term, dates from Kashiwagi et al. [[10]](#ref-10). New is the hidden-layer term, the weaker part (hidden-only 26.67% against output-only 25.46%, Mel, Table 2). The authors credit knowledge distillation for the idea (Sec. 2). Verdict: standard.

### M12 Evaluation: seed spread and paired tests

**Usual approach:** Of 13 earlier studies on silent EMG of this corpus, 7 report one value per system, 1 a spread over training seeds, 1 over folds [[11]](#ref-11), 4 are unclassified (Appendix), e.g. [[7]](#ref-7), [[12]](#ref-12).

**State of the art:** MONA (2024) reported test WER for 10 seeds of one recognizer on this split, 20.72% to 22.54% (App. A.5, Table 7) [[5]](#ref-5); the paper adds paired tests, for synthesis.

Its seed SD of "approximately 1%" (Sec. 5.1) prices earlier single-value differences on this split: its Gaddy rerun, 26.75%, sits 1.01 points above the published 25.74% [[2]](#ref-2)<!--calc-->. Its Sec. 2 statement on the works it cites holds; the broader one, a protocol "not been investigated in previous studies" (Sec. 4.2), is not [[5]](#ref-5), and the group's earlier paper already repeated experiments 10 times with paired t-tests, over sampled voices, not seeds [[13]](#ref-13). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading, voiced and silent, one speaker | Prompted reading | – | standard |
| M02 Training-only supervision | Voiced audio and phonemes transferred to silent EMG by DTW | Wearer's own audio, DTW-transferred | – | standard |
| M03 Training and adaptation | Silent-voiced alignment loss at output and hidden layers, after voiced-only pretraining | Target transfer by time alignment only (of 19 classified) (10) | 25.12% WER, unguided Gaddy and Klein model (2026) [[4]](#ref-4) | standard |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | 8 facial and neck EMG channels | Facial sEMG montage | – | standard |
| M06 Processing and decoding | Gaddy and Klein encoder; mel or soft-unit heads; HiFi-GAN | Encoder to spectral or unit targets | – | standard |
| M07 Lexicon and LM | Open vocabulary, no language model | Open vocabulary, no LM | – | standard |
| M08 Output | Recorded speaker's voice | One output voice | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Gaddy test split, 98 utterances | Gaddy test split | – | standard |
| M12 Evaluation | 10 seeds per system, validation-selected checkpoints, paired t-tests, Whisper medium | One value per system (of 9 classified) (7) | 10-seed test spread, recognition (2024) [[5]](#ref-5) | standard |
| M13 Device and cost | Offline GPU training and inference | Offline | – | standard |

## Where the claims outrun the evidence

- The alignment models are pretrained on voiced EMG and then fine-tuned with the loss (Sec. 3.2); no model with that schedule but without the loss is reported (Table 2 lists only alignment variants), so the 26.75% to 25.14% gain (Table 1) mixes schedule and loss.
- "All SVA variants consistently outperform the baseline" (Sec. 5.2) rests, for hidden-only alignment, on 0.08 points (Mel) and 0.03 points (soft units) against seed SDs of 0.99 and 0.85 (Tables 1 and 2)<!--calc-->; Table 2 gives no SDs or tests.
- "Complementary benefits" (Sec. 5.2) rest on untested 0.32 and 0.45 points<!--calc-->; dropping the scheduling weight costs 0.06 (Mel)<!--calc-->.
- Lower SD as "robustness" (Sec. 5.1): 0.90 against 0.99 (Mel)<!--calc-->, untested.
- Intelligibility is one ASR model on 98 utterances of one speaker (Sec. 4.1); no listening test.

## What the field needs next

- M03: a same-schedule control without the loss, and MONA-style contrastive alignment in the same encoder.
- M12: per-seed WERs released with a fixed Whisper version, so later papers can test against the spread.

## Questions for the authors

- Was the Gaddy baseline also trained in two stages for the same total epochs?
- For SU-ETS, which parts were retrained per seed when its pretrained weights were used?
- Why Whisper medium rather than medium.en, the scorer of the SU-ETS paper?

## Appendix: literature search

- M03 silent-voiced-representation-alignment. Inclusion rule: speech decoders or synthesizers (any signal) trained on silently articulated recordings that also use overt recordings of the same speakers in training, first public before 2026-03 (target 2026-09); classified by how overt data enter: target or label transfer by time alignment, pooled or sequential training, signal-level mapping toward the overt mode, domain-adversarial invariance, or an explicit silent-overt distance; overt-only training tested on silent data, imagined speech, perception, reviews and corpora without a decoder excluded; versions count once. Slot-filled 1,526 unique studies; keyword matches 34 unique studies (main text); studies cited by the target and known priors added. Labels over 24 prior studies: target or label transfer 10, pooled or sequential 4, signal-level mapping 2, domain-adversarial 1, explicit silent-overt term 2 (lip video 2023, output KL; EMG 2024, DTW-aligned contrastive), unclassified 5 (Hou et al. 2024, two Ullah and Kim 2024 papers, Sivasubramaniam 2025, Kanagachalam and Kim 2026). Excluded cited decoders: Chen et al. 2025 (voiced EMG only), [[11]](#ref-11) (no paired voiced recordings). Read: target, [[5]](#ref-5), [[10]](#ref-10), [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 0.4 (2 of 5); the three missed studies are in the labelled set.
- M12 gaddy-silent-emg-training-run-spread. Inclusion rule: decoders (voicing or text recognition) evaluated on silent EMG of the Gaddy and Klein corpus (open- or closed-vocabulary sets), first public before 2026-03, classified by whether they report a mean or spread over repeated training runs; voiced-only results, other corpora, speech-to-EMG and reviews excluded. Slot-filled 6,960 unique studies; keyword matches 24 unique studies (main text). Labels over 13 prior studies: one value per system 7, spread over training seeds 1 ([[5]](#ref-5), 10 seeds, test; 5 seeds, validation, for ablations), spread over folds 1 ([[11]](#ref-11)), unclassified 4 (Hou et al. 2024, two Ullah and Kim 2024 papers, Kanagachalam and Kim 2026). Excluded cited decoder: Chen et al. 2025 (voiced test only); [[13]](#ref-13) repeats over sampled voices, labelled one value per system. Same-split Whisper values for the Gaddy and Klein model: 25.74% [[2]](#ref-2), 30.0% retrained [[12]](#ref-12), 26.75% over 10 seeds [[1]](#ref-1), 25.12% [[4]](#ref-4), all without use-time guidance. Read: target, [[5]](#ref-5), [[2]](#ref-2), [[12]](#ref-12), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419–5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). Target. [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
2. <a id="ref-2"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; cited by the target as SU-ETS.
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026, 5414–5418. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Same first author. [concurrent] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Han, D., Hwang, I., Lee, J., Lee, J., Lee, K. “TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis.” *Proc. Interspeech 2026*, 2026, 3610–3614. doi:[10.21437/Interspeech.2026-3485](https://doi.org/10.21437/Interspeech.2026-3485). Same group. [concurrent] [wiki: isca-han26f-tapets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-han26f-tapets/article.md)
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521–5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
7. <a id="ref-7"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; the target's mel baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
8. <a id="ref-8"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22–31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Prior. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
9. <a id="ref-9"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation by Pseudo Target Generation and Domain Adversarial Training.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10096920](https://doi.org/10.1109/ICASSP49357.2023.10096920). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Prior; ultrasound and lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
10. <a id="ref-10"></a>Kashiwagi, S., Tanaka, K., Feng, Q., Morishima, S. “Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning.” *Proc. Interspeech 2023*, 2023, 3397–3401. doi:[10.21437/Interspeech.2023-370](https://doi.org/10.21437/Interspeech.2023-370). arXiv:[2305.14203](https://arxiv.org/abs/2305.14203). Prior; lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning) [wiki: arxiv-2305.14203](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14203/article.md) [wiki: isca-kashiwagi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23_interspeech/article.md) [wiki: isca-kashiwagi23-silentvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23-silentvsr/article.md)
11. <a id="ref-11"></a>Mohapatra, P., Pandey, A., Zhang, X., Zhu, Q. “Can LLMs Understand Unvoiced Speech? Exploring EMG-to-Text Conversion with LLMs.” *Proc. 63rd Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers)*, 2025, 703–712. doi:[10.18653/v1/2025.acl-short.56](https://doi.org/10.18653/v1/2025.acl-short.56). Prior. [wiki: doi-10.18653-v1-2025.acl-short.56](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2025.acl-short.56/article.md)
12. <a id="ref-12"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2024)*, 2024, 1–4. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). Prior; cited by the target. [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
13. <a id="ref-13"></a>Lee, J., Oh, Y., Lee, K. “Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025, 1–5. doi:[10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579). arXiv:[2602.01879](https://arxiv.org/abs/2602.01879). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only) [wiki: arxiv-2602.01879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01879/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/silent-voiced-representation-alignment.csv`](../../components/M03/silent-voiced-representation-alignment.csv): M03 topic "silent-voiced-representation-alignment", every candidate paper with its decision (1526 slot-filled, 34 pattern match, usual design in 10, 7 read in full)
- [`components/M12/gaddy-silent-emg-training-run-spread.csv`](../../components/M12/gaddy-silent-emg-training-run-spread.csv): M12 topic "gaddy-silent-emg-training-run-spread", every candidate paper with its decision (6960 slot-filled, 24 pattern match, usual design in 7, 6 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish](../adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish/) (2026). First Whisper CER for silent Spanish speech synthesis on ReSSInt (27.1% lip, 61.0% sEMG); the phone-weighted loss is new, but its 1.7-3.6 point gains sit within unpaired error bars from one run.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
