# VisG AV-HuBERT: Viseme-Guided AV-HuBERT

Aristeidis Papadopoulos, Rishabh Jain, Naomi Harte. Pattern Recognition, ICPR 2026, LNCS 16812, pp. 667-682, 2026. [doi:10.1007/978-3-032-31335-5_45](https://doi.org/10.1007/978-3-032-31335-5_45) [arXiv:2604.00982](https://arxiv.org/abs/2604.00982)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Fine-tuning noise-pretrained AV-HuBERT Base (30 h) and Large (433 h) on LRS3 | Fine-tuning a self-supervised audio-visual encoder |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Frame-level viseme CTC head on the fused encoder | No articulatory or viseme-structured training target, 231 of 237 earlier AVSR decoders | 231 of 8,995 | ● Standard (UniVPM [@hu2023univpm], viseme-target fine-tuning [@peymanfard2023visemes], subword-label pre-training [@dai2023lipsubword] and a same-group action-unit loss [@sterpu2020teach] predate it; matched effect 4% (Large), nil (Base).) |
| M03 Train / calibrate | Noise probability 0.3 at -2.5 dB instead of 0.25 at 0 dB | AV-HuBERT noise recipe [@shi2022robust] |  | ● Standard (Alone takes the -10 dB speech cell from 13.59% to 6.29% (Large); tuned on test averages.) |
| M04 Use-time act | Voiced speech, face visible | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and face video, LRS3 and LRS2 | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | AV-HuBERT encoder with Transformer decoder | Self-supervised encoder with attention decoder |  | ● Standard (Unchanged.) |
| M07 Runtime aids | No language model, beam 50 (released configuration) | Varies |  | ● Standard (Settings only in the released code.) |
| M08 Output | 1,000 unigram subwords | Subword units |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 and LRS2 transcripts; viseme labels from forced alignment | Corpus transcripts |  | ● Standard (LRS2 noise files drawn without a fixed seed (released code).) |
| M12 Evaluation | Four noise types at five SNRs on LRS3; per-utterance paired t-tests | Stated-SNR additive noise, one value per condition |  | ● Standard (One model per side; selection on test averages; Table 7 untested.) |
| M13 Hardware & limits | 162M (Base) and 484M (Large) parameters | Reported parameter count |  | ● Standard (Few added parameters (Table 2).) |

</details>

## Verdict

On the LRS3 noisy benchmark of four noise types at five SNRs, VisG AV-HuBERT Large [[1]](#ref-1) averages 5.49% WER against 6.00% for AV-HuBERT Large on the authors' own noise mixing, an 8.5% relative cut (3.9% against a baseline retrained with VisG's noise recipe; absolute values differ by test-noise draw, the original paper reporting 5.8% [[2]](#ref-2)); earlier systems on the same encoder cut more against their own AV-HuBERT rows, UniVPM 5.7% to 5.2% and MoHAVE 5.7% to 4.5% [[3]](#ref-3), and cross-attention with temporal losses 5.8% to 4.9% [[4]](#ref-4), so VisG was below the best at publication and still is <!--calc-->. The one changed component, a frame-level viseme CTC head on the audio-visual encoder (M02), is standard: viseme-phoneme mapping objectives while fine-tuning AV-HuBERT for noisy AVSR [[5]](#ref-5), viseme-target AV-HuBERT fine-tuning [[6]](#ref-6), frame-level subword labels for the visual front end [[7]](#ref-7) and the same lab's articulatory loss [[8]](#ref-8) predate it. The headline 51.4% gain at -10 dB speech noise belongs to the noise recipe: the authors' baseline retrained with it reaches 6.29% in that cell, better than VisG's 6.60% (Table 7). With the recipe matched the viseme head moves average noisy WER by 4% relative for Large and not at all for Base, and α, head depth and recipe were chosen on test-set averages (Tables 5, 8, 9), so the claimed benefit of viseme guidance is not established <!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: viseme CTC head on the audio-visual encoder

**Usual approach:** 231 of 237 earlier AVSR decoders train on the text loss alone, with no articulatory or viseme-structured target (Appendix). VisG adds a 14-class viseme CTC head to the fused encoder output (Sec. 3.2).

**State of the art:** Temporal-dynamics losses with added cross-modal attention modules, fine-tuned from the same noise-pretrained AV-HuBERT Large, reached 4.9% average noisy WER in 2024, 16% below their AV-HuBERT row [[4]](#ref-4); VisG gains half that against its own baseline <!--calc-->.

The closest of the six exceptions is UniVPM, which fine-tunes AV-HuBERT Large with viseme and phoneme banks from online clustering and an adversarial viseme-to-phoneme mapping term added to the ASR loss [[5]](#ref-5); the target cites it (Sec. 1) but does not compare with it. Three carry the target group's action-unit loss, trained jointly with the character loss (7% to 30% improvements) [[8]](#ref-8); the target cites that paper only for its sentence-complexity analysis (Sec. 6.2). One fine-tunes AV-HuBERT's visual stream on viseme sequences for Persian AVSR (45.12% to 42.63% WER) [[6]](#ref-6); one pre-trains the visual front end on frame-level subword labels from audio forced alignment [[7]](#ref-7), the labelling route VisG uses. Sec. 2.2's claim that earlier multi-task AVSR "again supervises only word/character outputs" is therefore wrong for the field. What is new is a supervised viseme loss on the fused encoder, used by none of the 237 earlier and 40 [concurrent] AVSR decoders (Appendix). Verdict: standard.

### M03 Training: noise-augmentation recipe

**Usual approach:** AV-HuBERT fine-tuning mixes noise at 0 dB with probability 0.25 [[2]](#ref-2); VisG uses 0.3 at -2.5 dB (Sec. 4.2).

**State of the art:** No study isolates the recipe; stronger systems add noise always at 0 dB (2024) [[4]](#ref-4) or to 25% of utterances (2025) [[3]](#ref-3).

This change carries the headline. The Table 3 baseline keeps the original recipe and scores 13.59% at -10 dB speech noise (Large); retrained with VisG's recipe (Table 7) it scores 6.29%, a 54% relative cut from the recipe alone <!--calc-->. Over the 20 noisy cells the matched Large baseline averages 5.72% and VisG 5.49%, VisG better in 11 cells and worse in 9; for Base the averages are 10.29% and 10.27% <!--calc-->. The authors concede this (Sec. 9.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Fine-tuning noise-pretrained AV-HuBERT Base (30 h) and Large (433 h) on LRS3 | Fine-tuning a self-supervised audio-visual encoder | – | standard |
| M02 Training-only supervision | Frame-level viseme CTC head on the fused encoder | No articulatory or viseme-structured training target, 231 of 237 earlier AVSR decoders (231) | [[4]](#ref-4) 4.9% average noisy WER, AV-HuBERT Large (2024) | standard |
| M03 Training and adaptation | Noise probability 0.3 at -2.5 dB instead of 0.25 at 0 dB | AV-HuBERT noise recipe [[2]](#ref-2) | – | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video, LRS3 and LRS2 | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder with Transformer decoder | Self-supervised encoder with attention decoder | – | standard |
| M07 Lexicon and LM | No language model, beam 50 (released configuration) | Varies | – | standard |
| M08 Output | 1,000 unigram subwords | Subword units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 transcripts; viseme labels from forced alignment | Corpus transcripts | – | standard |
| M12 Evaluation | Four noise types at five SNRs on LRS3; per-utterance paired t-tests | Stated-SNR additive noise, one value per condition | – | standard |
| M13 Device and cost | 162M (Base) and 484M (Large) parameters | Reported parameter count | – | standard |

## Where the claims outrun the evidence

- Selection on test data: the baseline row of Tables 5 and 9 (15.91% and 6.965% at -10 and -5 dB, 1.4% clean) equals the mean of the Table 3 test cells and the Table 2 test WER, and the selected Large row matches them at -10 dB and clean <!--calc-->. α, head depth and noise recipe were thus tuned on LRS3 test, although Sec. 7 cites only "balanced improvements across both clean and noisy conditions".
- The selected Large model's -5 dB average is 7.89% in Tables 5 and 9 and 17.89% in Table 8, against 6.67% from its Table 3 cells <!--calc-->.
- The 51.4% WER and 58.0% CER reductions (Sec. 5, 9.4) mix noise recipes; the matched Table 7 has no tests or clean row.
- The paired t-tests run per utterance on one trained model per side (Sec. 5); retraining the Large baseline alone moves Babble at -10 dB from 30.00% to 33.26%.
- Sec. 9.1 reports a 22% gain for Large at -10 dB speech noise on LRS2; Table 6 gives 27.1% to 24.13%, an 11% cut, and 22% fits the Base row (39.89% to 31.09%) <!--calc-->.

## What the field needs next

- M02: the viseme head against a matched-recipe baseline over several seeds, tuned on validation data, with clean and noisy rows.
- M02: the head against a phoneme head and UniVPM's mapping objective [[5]](#ref-5) on one test mixing.

## Questions for the authors

- What are the clean WERs and paired tests for the Table 7 models?
- Which validation WER did the released checkpoint selection reach, and does the -5 dB value of Table 8 or of Tables 5 and 9 hold?

## Appendix: literature search

- Dating and population: target first public 2026-04 (arXiv:2604.00982 v1); prior before 2025-10, [concurrent] 2025-10 to 2026-10. One population for every slot: AVSR decoders named in the title or study summary, with surveys, datasets, perception studies and non-decoders removed and versions merged, AV-HuBERT (arXiv:2201.02184) added after the title filter missed it, target excluded: 281 unique studies (237 prior, 40 [concurrent], 4 date unresolved). Same-group priors: [[8]](#ref-8) and two further action-unit-loss decoders (arXiv:2005.09297, arXiv:2012.07467); [[9]](#ref-9). Known-item recall over the AVSR decoders the target cites: 1.0 (10 of 10, AV-HuBERT added after the title filter).
- M02, avsr-visual-stream-auxiliary-supervision (topic table, appended). Inclusion rule: decoders of the population classified by a training-only articulatory target on the encoder or visual stream besides the text loss (viseme or phoneme class targets as auxiliary, multi-task or CTC losses; viseme-phoneme clustering or mapping objectives during fine-tuning; frame-level subword or viseme labels for the visual front end; action-unit or landmark regression); self-supervised cluster targets in AV-HuBERT-style pre-training, phonemes or visemes as the main output, action units as input features and landmarks used for cropping excluded; every prior and [concurrent] keyword match read at the matching passage, and the 50 prior AVSR decoders that mention visemes reviewed by title and passage. Counts: 31 unique studies slot-filled for M02; the topic table holds 349 unique AVSR studies (pattern match). Prior (237): action-unit auxiliary loss 3 (all same group), viseme-target fine-tuning of the visual stream 1, viseme-phoneme mapping objectives in AV-HuBERT fine-tuning 1 ([[5]](#ref-5)), frame-level subword-label pre-training 1 ([[7]](#ref-7)), supervised viseme or phoneme loss on a fused encoder 0; usual design, no such target, 231 of 237 (pattern match, every match read; the last two designs were found on the viseme review, not by the auxiliary-loss keywords). [Concurrent] (40): 0. Whole collection (7,388 unique studies, all signal types), viseme near auxiliary, multi-task, CTC or loss wording: 19 matches (13 prior, 5 [concurrent], 1 date unresolved), all classified; prior viseme training targets in [[6]](#ref-6) and [[10]](#ref-10); [concurrent] ones only in visual-only lip reading. Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[9]](#ref-9), [[2]](#ref-2) (prior); [[4]](#ref-4), [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Papadopoulos, A., Jain, R., Harte, N. “VisG AV-HuBERT: Viseme-Guided AV-HuBERT.” *Pattern Recognition. ICPR 2026, Lecture Notes in Computer Science, vol. 16812*, 2026, 667-682. doi:[10.1007/978-3-032-31335-5_45](https://doi.org/10.1007/978-3-032-31335-5_45). arXiv:[2604.00982](https://arxiv.org/abs/2604.00982). Target; first public as arXiv:2604.00982 v1 (2026-04). [wiki: arxiv-2604-00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-00982-visg/article.md) [wiki: arxiv-2604.00982](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982/article.md) [wiki: arxiv-2604.00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982-visg/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the AV-HuBERT noise recipe and noisy benchmark the target follows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; best average noisy WER on the LRS3 benchmark with an AV-HuBERT encoder. [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; training-only video temporal-dynamics targets on AV-HuBERT Large, same noisy benchmark. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
5. <a id="ref-5"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL 2023), Volume 1: Long Papers*, 2023, 15213-15232. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Prior; viseme-phoneme mapping objectives while fine-tuning AV-HuBERT Large for noisy AVSR; cited by the target as [20]. [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
6. <a id="ref-6"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior; viseme-target fine-tuning of AV-HuBERT for lip reading and AVSR. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
7. <a id="ref-7"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME 2023)*, 2023. arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; frame-level subword labels from audio forced alignment to pre-train the AVSR visual front end. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
8. <a id="ref-8"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior, same group; auxiliary action-unit loss on the AVSR visual stream. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
9. <a id="ref-9"></a>Papadopoulos, A., Harte, N. “Interpreting the Role of Visemes in Audio-Visual Speech Recognition.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-8. doi:[10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749). arXiv:[2509.16023](https://arxiv.org/abs/2509.16023). Prior, same first author; probing of viseme information in AV-HuBERT. [wiki: arxiv-2509-16023-visemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16023-visemes/article.md)
10. <a id="ref-10"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163). arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). Prior; auxiliary viseme classification in word-level lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition) [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)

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
- [`components/M02/avsr-visual-stream-auxiliary-supervision.csv`](../../components/M02/avsr-visual-stream-auxiliary-supervision.csv): M02 topic "avsr-visual-stream-auxiliary-supervision", every candidate paper with its decision (31 slot-filled, 349 pattern match, usual design in 84, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
