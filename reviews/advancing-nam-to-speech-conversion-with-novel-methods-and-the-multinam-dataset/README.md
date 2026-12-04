# Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset

Neil Shah, Shirish Karande, Vineet Gandhi. ICASSP 2025, 2025. DOI: [10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101) · arXiv: [2412.18839](https://arxiv.org/abs/2412.18839)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Two healthy speakers, read sentences | Read sentences |  | ● Standard (Training speaker = test speaker.) |
| M02 Teacher signal | Video-derived target (Diff-NAM); inherited MFA-TTS | Recorded, time-aligned target | 16 of 23 | ● Standard (Diff-NAM new (0 of 23 earlier) but beaten by the inherited pooled MFA-TTS.) |
| M03 Train / calibrate | Per-speaker or pooled; LRS3-pretrained simulators | Per-speaker training |  | ● Standard (Synthetic-NAM step follows the group's augmentation [@shah2024towards].) |
| M04 Use-time act | Murmur with soft whisper | Murmur or whisper |  | ● Standard (Healthy speakers only.) |
| M05 Sensing | Stethoscope; NAM, whisper, video, text; 7.96 h | Air microphone, no video | 21 of 23 | ● Standard (Video with NAM since 2008 [@tran2008improvement].) |
| M06 Decoding | NAR Seq2Seq to HuBERT space, CTC head | Spectral mapping |  | ● Standard (Inherited from [@shah2024towards].) |
| M07 Runtime aids | None at use time | None |  | ● Standard (Ground-truth text only builds targets.) |
| M08 Output | Speech, one voice | Speech audio |  | ● Standard (–) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt text | Prompt text |  | ● Standard (–) |
| M12 Evaluation | Whisper ASR only; split unstated | Listener test | 14 of 21 | ✕ Not reported (No split, seeds or listener test.) |
| M13 Hardware & limits | Consumer stethoscope; offline | Offline |  | ● Standard (Offline study; no latency or compute.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the training target (M02) by building it from video (Diff-NAM), which none of 23 earlier converters does (Appendix), and the corpus (M05), adding face video to murmur and whisper; both are standard. Its TTS and whisper-resynthesis targets are the group's own earlier designs [[2]](#ref-2), [[3]](#ref-3). Diff-NAM beats the other video routes and per-speaker MFA-TTS, but the inherited NAM-plus-text target pooled over both speakers gives lower converted WER, 26.38% against 32.39% (S1) and 32.61% against 38.94% (S2) (Table II); the [later] paper calls StethoSpeech the best simulation of speaker-specific aligned targets [[4]](#ref-4). The §V claim to remove reliance on NAMs overreaches, although §I and §III-C disclose the NAM conditioning. The §I statement that methods overlook video is contradicted for NAM conversion [[5]](#ref-5). No test split, recognizer size or listener test is given (M12).

## Against the field, component by component

### M02 Training-only supervision: source of the training target

**Usual approach:** Of 23 earlier converters of murmur or whisper into speech (pattern match, Appendix), 16 train on recorded speech or whisper time-aligned with the input [[6]](#ref-6), [[7]](#ref-7), 2 on targets synthesized by TTS or resynthesis, both the group's own [concurrent] papers that the target cites as baselines [[2]](#ref-2), [[3]](#ref-3), and none on a target built from video. The paper's own step is Diff-NAM, conditioned on lip video, synthetic-NAM embeddings and ground-truth text (§III-C).

**State of the art:** The group's [later] model (2025) builds targets by TTS from text without alignment and reaches 17.85% WER on MultiNAM S1 and 40.10% on S2, trained on 83.52 h of pairs from both corpora including synthetic ones (whisper-medium, 5% test split) [[4]](#ref-4). Not comparable with Table II: pooled StethoSpeech scores 75.89% and 135.30% there, 26.38% and 32.61% here.

The cited prior Mspec-Net aligns studio speech by DTW [[8]](#ref-8). The video route loses on its own step to the pooled NAM-plus-text target, simulated WER 17.24% against 12.37% (S1) and 21.73% against 19.64% (S2) (Table II). The authors limit the claim to "lip-to-speech methods" (§IV-B); their [later] paper reports "generalization and intelligibility issues" [[4]](#ref-4). A new design without a gain over the inherited target: standard.

### M05 Sensors: corpus channels

**Usual approach:** Of 23 prior converters and corpora in the same population, 21 record murmur or whisper with an air microphone and no video (pattern match, Appendix); of CSTR NAM TIMIT Plus (one speaker) [[9]](#ref-9), 40 minutes are used here (§II). MultiNAM adds face video and text, 7.96 h from two speakers, with an off-the-shelf stethoscope (§II).

**State of the art:** The group's StethoText corpus (2024) [[3]](#ref-3) is larger, 4.38 h and 4.18 h from two speakers plus 7 hours from ten others, no video (sizes from [[4]](#ref-4)); the one audiovisual NAM set in the population has 120 training and 25 test sentences from one speaker [[5]](#ref-5) (Appendix).

§I overstates for conversion methods: face-marker features fused with NAM-captured whisper cut spectral distortion by 2.3% and voicing error by 16.5% [[5]](#ref-5); NAM recognition fused face markers too [[10]](#ref-10); audiovisual whisper corpora exist without a NAM channel [[11]](#ref-11). None is cited. Verdict: standard.

### M12 Evaluation: test protocol

**Usual approach:** 14 of the 21 prior converters report a listener rating or dictation test, 4 an ASR error rate (pattern match, Appendix); ten listeners transcribed in [[6]](#ref-6). Here only Whisper WER and CER, model size unstated (§II).

**State of the art:** The [later] same-group paper (2025) states a 5% per-speaker split and whisper-medium and tests unseen speakers, 27.72% WER for StethoText S11 [[4]](#ref-4).

No split, seeds or overlap rule is given (§II–IV), yet AV-HuBERT is fine-tuned on all video–text pairs (§III-C). The per-speaker MFA-TTS rates, 56.65% and 69.45%, equal the speaker-specific StethoSpeech rows of the [later] paper, which suggests its 5% split (inference). HuBERT-HiFi on CSTR gives 23.77% WER and 14.00% CER here (Table I) but 24.73% and 12.43% in the group's earlier paper, whose test set is a random 13% split [[2]](#ref-2); the gap is unexplained. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Two healthy speakers, read sentences | Read sentences | – | standard |
| M02 Training-only supervision | Video-derived target (Diff-NAM); inherited MFA-TTS | Recorded, time-aligned target (pattern match 16) | 17.85% WER S1, other training data, 2025 [[4]](#ref-4) | standard |
| M03 Training and adaptation | Per-speaker or pooled; LRS3-pretrained simulators | Per-speaker training | – | standard |
| M04 Use-time action | Murmur with soft whisper | Murmur or whisper | – | standard |
| M05 Sensors | Stethoscope; NAM, whisper, video, text; 7.96 h | Air microphone, no video (pattern match 21) | StethoText, 12 speakers [[3]](#ref-3) | standard |
| M06 Processing and decoding | NAR Seq2Seq to HuBERT space, CTC head | Spectral mapping | – | standard |
| M07 Lexicon and LM | None at use time | None | – | standard |
| M08 Output | Speech, one voice | Speech audio | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | Whisper ASR only; split unstated | Listener test (pattern match 14) | 5% split, unseen speaker [[4]](#ref-4) | not reported |
| M13 Device and cost | Consumer stethoscope; offline | Offline | – | standard |

## Where the claims outrun the evidence

- "To eliminate reliance on NAMs/whispers" (§V): §IV-B motivates the video route with patients unable to murmur, yet Table II lists Diff-NAM as "Lip, NAM, text"; its synthetic NAMs need a decoder trained on recorded NAMs (§III-C). It removes whisper, not NAM.
- Diff-NAM against Lipvoicer, 17.24% against 27.01% for S1 (Table II), changes encoder, conditioning and settings at once, unablated (§III-C).
- The best target, whisper-based MFA-TTS at 5.84% for S1 (Table I, §IV-A), never reaches converted speech (Table II).
- Mspec-Net is scored on MultiNAM (Table II) with no stated target; the group's earlier paper could not train it without studio speech [[2]](#ref-2).

## What the field needs next

- M02: one held-out split comparing recorded, NAM–text TTS and video targets on one converter, and Diff-NAM without NAM conditioning.
- M05: fixed splits, session labels and more speakers, for unseen-speaker tests.
- M12: listener transcription next to ASR WER with a named recognizer, as in [[6]](#ref-6).

## Questions for the authors

- Which split and test count underlie Tables I–II, and were test videos in the AV-HuBERT fine-tuning?
- Which Whisper model and normalisation?
- On which target was Mspec-Net trained for MultiNAM?
- What converted WER do whisper-derived targets give?

## Appendix: literature search

- Population for all topics: systems converting non-audible murmur or whisper into audible speech audio, plus corpora released for that task; electrolaryngeal and other alaryngeal-voiced input, recognizers, analysis studies, normal-to-whisper synthesis, speaker verification and overviews excluded; versions merged. Dated at the target's first public date, 2024-12: prior before 2024-06, [concurrent] 2024-06 to 2025-06.
- M02 whisper-to-normal-training-pairing. Inclusion rule: published table (whisper, NAM or alaryngeal speech converted to voiced speech, classified by supervision), filtered as above and classified by the source of the training target. Ledger: slot-filled 31 unique studies; pattern match 60 unique studies (all years). Filtered prior population 21 unique studies (12 NAM, 9 whisper; Mspec-Net named through the target's reference list): recorded time-aligned target 16, unpaired 2, no voiced target 2, not stated 1, synthesized target 0 (pattern match). With the group's two earlier papers (2024-07, 2024-08; cited by the target as baselines): 23 earlier studies, synthesized target 2, video-derived target 0. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), target. Known-item recall 1.0 (published seeds); 0.62 for 8 NAM seeds.
- M05 nam-whisper-corpus-paired-channels. Inclusion rule: the same population plus released corpora, classified by channels recorded with the murmur or whisper (air microphone, face or lip video), speakers and duration. Ledger pattern match 215 unique studies (mention count, all years); filtered prior population 23 unique studies: air-microphone channel without video 21, video 2 (pattern match); 2 further audiovisual whisper corpora named through [[11]](#ref-11). Read in full: [[5]](#ref-5), [[11]](#ref-11), [[10]](#ref-10), [[4]](#ref-4), target. Known-item recall 1.0.
- M12 whisper-conversion-evaluation. Inclusion rule: published table (same population as M02, classified by evaluation measure), with this review's filter. Ledger: pattern match 60 unique studies (all years). Filtered prior population 21: listener rating or dictation 14, spectral distance 12, ASR error 4, none stated 3 (pattern match; a study counts under every measure). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shah, N., Karande, S., Gandhi, V. “Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101). arXiv:[2412.18839](https://arxiv.org/abs/2412.18839). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset) [wiki: arxiv-2412.18839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.18839/article.md)
2. <a id="ref-2"></a>Shah, N., Karande, S., Gandhi, V. “Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models.” *Proc. Interspeech 2024*, 2024, 2470-2474. doi:[10.21437/Interspeech.2024-672](https://doi.org/10.21437/Interspeech.2024-672). arXiv:[2407.18541](https://arxiv.org/abs/2407.18541). Same group, earlier; cited by the target as ref. [13] (HuBERT-HiFi baseline). [concurrent] [wiki: arxiv-2407.18541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.18541/article.md) [wiki: isca-shah24-namssl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah24-namssl/article.md)
3. <a id="ref-3"></a>Shah, N., Sahipjohn, N., Tambrahalli, V., Subramanian, R., Gandhi, V. “StethoSpeech: Speech Generation Through a Clinical Stethoscope Attached to the Skin.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2024, 8(3). doi:[10.1145/3678515](https://doi.org/10.1145/3678515). Same group, earlier; cited by the target as ref. [14] (MFA-TTS baseline). [concurrent]
4. <a id="ref-4"></a>Shah, N., Karande, S., Gandhi, V. “NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models.” *Proc. Interspeech 2025*, 2025, 5608-5612. doi:[10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537). Same group. [later] [wiki: isca-shah25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25_interspeech/article.md) [wiki: isca-shah25-nammultitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25-nammultitask/article.md)
5. <a id="ref-5"></a>Tran, V., Bailly, G., Loevenbruck, H., Jutten, C. “Improvement to a NAM captured whisper-to-speech system.” *Proc. Interspeech 2008*, 2008, 1465-1468. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
6. <a id="ref-6"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
7. <a id="ref-7"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
8. <a id="ref-8"></a>Malaviya, H., Shah, J., Patel, M., Munshi, J., Patil, H. A. “Mspec-Net: Multi-Domain Speech Conversion Network.” *Proc. IEEE ICASSP 2020*, 2020, 7764-7768. doi:[10.1109/ICASSP40776.2020.9052966](https://doi.org/10.1109/ICASSP40776.2020.9052966). Target ref. [12].
9. <a id="ref-9"></a>Yamagishi, J., Brown, G., Yang, C., Clark, R., King, S. “CSTR NAM TIMIT Plus (Version 0.8).” *University of Edinburgh DataShare*, 2012. doi:[10.7488/ds/2994](https://doi.org/10.7488/ds/2994). [wiki: doi-10.7488-ds-2994](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7488-ds-2994/article.md)
10. <a id="ref-10"></a>Heracleous, P., Hagita, N. “Non-Audible Murmur Recognition Based on Fusion of Audio and Visual Streams.” *Proc. Interspeech 2010*, 2010, 2706-2709. doi:[10.21437/Interspeech.2010-717](https://doi.org/10.21437/Interspeech.2010-717). [wiki: isca-heracleous10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_interspeech/article.md) [wiki: isca-heracleous10-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10-nam/article.md) [wiki: isca-heracleous10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10/article.md)
11. <a id="ref-11"></a>Zhou, J., Hu, Y., Lian, H., Pang, C., Wang, H., Tao, L. “An Audio-Visual Whisper Database in Chinese.” *Journal of Physics: Conference Series*, 2019, 1237, 022106. doi:[10.1088/1742-6596/1237/2/022106](https://doi.org/10.1088/1742-6596/1237/2/022106). [wiki: doi-10.1088-1742-6596-1237.2.022106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1742-6596-1237.2.022106/article.md)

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
- [`components/M02/whisper-to-normal-training-pairing.csv`](../../components/M02/whisper-to-normal-training-pairing.csv): M02 topic "whisper-to-normal-training-pairing", every candidate paper with its decision (31 slot-filled, 60 pattern match, usual design in 39, 5 read in full)
- [`components/M05/nam-whisper-corpus-paired-channels.csv`](../../components/M05/nam-whisper-corpus-paired-channels.csv): M05 topic "nam-whisper-corpus-paired-channels", every candidate paper with its decision (7329 slot-filled, 215 pattern match, usual design in 21, 4 read in full)
- [`components/M12/whisper-conversion-evaluation.csv`](../../components/M12/whisper-conversion-evaluation.csv): M12 topic "whisper-conversion-evaluation", every candidate paper with its decision (6960 slot-filled, 60 pattern match, usual design in 26, 4 read in full)


## More reviews in Lip & face video

- [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/) (2025). Lip-landmark graph plus pixel fusion is a standard design (2020 precedent); the 0.90-point low-data gain comes from one unseeded run, and LRW 91.69% stays below 95.0%.
- [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../large-language-models-are-strong-audio-visual-speech-recognition-learners/) (2025). Llama-AVSR is a strong engineering result but not a new design: VSP-LLM already had a frozen-encoder LoRA LLM decoder; SOTA margins are single-run and under 0.1 WER points.
- [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/) (2025). Diffusion decoder with per-frame MP-FiLM (M06) and audio-only pretraining (M02) are standard; quality and speaker-similarity leads rest on enhanced targets and a clean-reference enrollment.
- [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/) (2025). Mandarin lip-to-speech whose gain over Intelligible matches its English-initialization ablation; the tone components move CER little with no repeats reported, and pitch removal leaves TER at 40.9%.
- [MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens](../mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens/) (2025). MMS-LLaMA cuts LLM tokens; duration-scaled Q-Former tokens and token shortening had precedents, the rate-conditioned count is untested beyond one benchmark, and SOTA margins have no spread.
- [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/) (2025). DDSP prior and jointly trained vocoder (M06) are standard: joint waveform training predates it; quality leads its baselines, but LRS3 WER 30.4% trails the uncompared LipVoicer (21.4%).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
