# Assessing True Generalisability of Audio-Visual Speech Recognisers

Lin, Z., Petridis, S., Pantic, M., Harte, N. · Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-2583](https://doi.org/10.21437/Interspeech.2026-2583) · [arXiv:2606.07259](https://arxiv.org/abs/2606.07259)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Checkpoints' voiced training corpora | Voiced speech |  | ● Standard (Nothing trained in this study.) |
| M02 Teacher signal | Checkpoints' text and pseudo-labels | Text labels |  | ● Standard (Auto-AVSR's AVSpeech pseudo-labels come from Whisper.) |
| M03 Train / calibrate | Five released checkpoints, no adaptation | Supervised or self-supervised training |  | ● Standard (AV-HuBERT, Auto-AVSR, USR, Whisper-Flamingo, Llama-AVSR.) |
| M04 Use-time act | Voiced speech | Produced speech |  | ● Standard (Voiced speech only.) |
| M05 Sensing | Face video and microphone | Camera and microphone |  | ● Standard (Mouth crops by the Auto-AVSR pipeline.) |
| M06 Decoding | Five released decoders | Released decoders |  | ● Standard (Llama-AVSR capped at 32 output tokens, as the authors note; other decoding settings not stated.) |
| M07 Runtime aids | Decoder LMs inside checkpoints | Decoder LM |  | ● Standard (LLM decoder in Llama-AVSR; no external lexicon.) |
| M08 Output | Word transcript | Word transcript |  | ● Standard (Hypothesis and reference normalization not stated.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | WhisperX transcripts, 1-h check | Clip-verified pseudo-transcripts or human transcripts |  | ● Standard (1-h check at 2.3% WER against clip-by-clip verification in WildVSR; difference not supported well enough to call.) |
| M12 Evaluation | LRS3-matched unseen AV set, 5 draws, leave-one-factor-out | Visual-only WER on WildVSR | 4 of 8 | ▲ Ahead (No earlier study matches a test set to a benchmark distribution; no overlap audit for Auto-AVSR.) |
| M13 Hardware & limits | None | Hardware or cost |  | – Not applicable (No device or cost claim.) |

</details>

## Verdict

At first public (June 2026) this was the first audio-visual test set matched to the LRS3 test distribution (Appendix): the best released recogniser, Auto-AVSR, went from 0.95% WER on LRS3 to 14.0 ± 0.3% [[1]](#ref-1), against 19.1% to 38.6% visual-only on the closest prior, WildVSR [[2]](#ref-2), and no other system has been reported on the set since (Appendix). The changed component is the evaluation (M12), and it is ahead: none of the 8 earlier out-of-domain tests of trained lip-reading or audio-visual recognisers (Appendix) matched a test set to a benchmark distribution or redrew it. The claim that LRS3 WER overstates generalisation holds; the diagnosis of adaptive overfitting does not, because matching seven attributes leaves the video source and the reference labeller (WhisperX, which also sets the punctuation clips are cut at) different; §9.3 concedes other confounders, yet the Conclusion keeps the diagnosis. Duration is named the primary driver (§9.2), yet with duration matched every model sits at 14.0-23.5% (Table 1). Auto-AVSR's top rank, stability and visual gain are confounded with AVSpeech training data that shares video IDs with the test pool, and no video-ID check of the kind earlier web-scale work ran [[3]](#ref-3) is reported. The audio-only advantage holds for 3 of 5 models and extends the authors' own earlier finding that recognisers underuse video [[4]](#ref-4).

## Against the field, component by component

### M12 Evaluation: unseen test set matched to the benchmark distribution

**Usual approach:** before June 2026, 4 of the 8 earlier out-of-domain tests of trained lip-reading or audio-visual recognisers (Appendix) report visual-only WER on WildVSR [[2]](#ref-2), built by repeating the LRS3 curation; 2 score YouTube-trained models zero-shot on LRS3-TED [[3]](#ref-3) [[5]](#ref-5), and 3 test audio-visual models out of domain [[6]](#ref-6) [[3]](#ref-3) [[7]](#ref-7). The paper draws, five times, a MultiVSR subset matched to the LRS3 test set on seven attributes.

**State of the art:** the only result on an LRS3-matched audio-visual set (2026) is this paper's Auto-AVSR at 14.0 ± 0.3%, 13.05 points and 14.7 times above its LRS3 WER<!--calc-->; WildVSR's gap for Auto-AVSR's visual-only model was 19.5 points but 2.0 times<!--calc-->.

Repeating the LRS3 pipeline gave WildVSR 5.3 times the duration and 3 times the vocabulary of the LRS3 test set (4.8 h against 0.9 h; 6,040 against 1,997 words [[2]](#ref-2))<!--calc-->, and its authors concede that the distribution gap remains the main explanation [[2]](#ref-2). Matching measured attributes, with audio, is the step that design lacked; the idea comes from image classification, which the authors cite (§1). The YouTube-trained and cocktail-party tests [[3]](#ref-3) [[7]](#ref-7) measure robustness to another domain, not benchmark fitting. The five draws have standard deviations of 0.3 to 1.0 points (Table 1); the narrowest rank gap, 2.0 points between USR and AV-HuBERT, is over three times the larger of their two<!--calc-->, and the 10x set keeps the ranking (Table 2). Verdict: ahead, by design, repeated over five draws and five models.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Checkpoints' voiced training corpora | Voiced speech | – | standard |
| M02 Training-only supervision | Checkpoints' text and pseudo-labels | Text labels | – | standard |
| M03 Training and adaptation | Five released checkpoints, no adaptation | Supervised or self-supervised training | – | standard |
| M04 Use-time action | Voiced speech | Produced speech | – | standard |
| M05 Sensors | Face video and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | Five released decoders | Released decoders | – | standard |
| M07 Lexicon and LM | Decoder LMs inside checkpoints | Decoder LM | – | standard |
| M08 Output | Word transcript | Word transcript | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | WhisperX transcripts, 1-h check | Clip-verified pseudo-transcripts or human transcripts | – | standard |
| M12 Evaluation | LRS3-matched unseen AV set, 5 draws, leave-one-factor-out | Visual-only WER on WildVSR (4) | [[1]](#ref-1): Auto-AVSR 14.0% AV WER on MV2LRS3 | ahead |
| M13 Device and cost | None | Hardware or cost | – | not applicable |

## Where the claims outrun the evidence

- "Current AVSR models fail to generalise as robustly as image classifiers and VSR models" (§9.1) rests on a slope of 10.4 fitted over an LRS3 range of 0.73 points<!--calc--> against WildVSR's 1.31 over visual-only WERs tens of points wide [[2]](#ref-2). In absolute points the audio-visual drop is the smaller one; the authors blame saturation (§9.1), which makes the slope a property of the scale.
- The Conclusion calls the drop "adaptive overfitting"; §9.3 concedes unobserved confounders (accent, speaking style, occlusion, lexicon). References are WhisperX output checked on one hour at 2.3% WER (§2.1), about three times the best LRS3 WER of 0.77%<!--calc-->, and their punctuation sets the clip boundaries (§2.1). Words shared with the LRS3 test vocabulary still rise from 0.8% to 8.5% IWER for Auto-AVSR (Table 5).
- "Duration is the primary driver" (§9.2): freeing duration admits 20 s clips and lowers WER (Table 3), but the lowest value, 9.9%, still exceeds every LRS3 WER<!--calc-->; Llama-AVSR's column is confounded by its 32-token cap, as the authors note (§5.1).
- Auto-AVSR "proves to be the most stable and reliable model" (§5.1) and "gains advantage from using the visual modality" (§7): MultiVSR reuses AVSpeech's video IDs (§2.1), on which Auto-AVSR trained with Whisper pseudo-labels (§3), and the references are Whisper output too. The authors flag domain familiarity for the ranking (§4.1) yet draw the stability conclusion without the video-ID check that web-scale work had run [[3]](#ref-3).
- "This is not observed on LRS3" (§7): Whisper-Flamingo is better audio-only there too, 0.85% against 0.86% (Table 6). "Almost all" (§9.4) means three models; USR's 0.5-point gap<!--calc--> is near its draw spread, AV-HuBERT ties and Auto-AVSR gains 2.4 points with video<!--calc-->.

## What the field needs next

- M12: the same matching on TED talks outside LRS3; WER near LRS3 values would make the MultiVSR gap a source shift, not benchmark fitting.
- M12: a video-ID audit against AVSpeech, as [[3]](#ref-3) ran for LRS3-TED, with Auto-AVSR re-scored on the clean part.
- M11: every clip's reference checked, as in WildVSR [[2]](#ref-2) and the [concurrent] conversational benchmark [[8]](#ref-8).
- M06: audio-only and audio-visual results from one checkpoint per model, with stated decoding limits.

## Questions for the authors

- Were the LRS3 WERs in Table 1 re-run or copied from the source papers?
- How many utterances do the five draws share?
- Which balance statistic, beyond visual inspection (§2.3), supports the match?
- Which decoding settings did each model use, and how were hypotheses and references normalized?

## Appendix: literature search

- M12 cross-corpus-avsr-generalization (topic table). Inclusion rule for this review: studies that score a trained visual-only or audio-visual sentence recognizer on a corpus or recording condition outside its training domain and report WER; unseen speakers within one corpus, synthetic noise on in-domain data, language or modality transfer, word-level classification, synthesis models, reviews and work that only cites such tests are excluded; versions count once; prior means first public before 2025-12, [concurrent] 2025-12 to 2026-12. Topic table: slot-filled 6,960 unique studies; keyword matches 75 unique studies. Candidates for this review: 466 records, 326 unique studies (topic-table keyword population plus a whole-collection keyword population and the target's reference list), each with an include or exclude decision; 8 prior unique studies included, 2 of them from the target's group ([[6]](#ref-6) and USR). Design labels among the 8: visual-only WER on WildVSR 4 [[2]](#ref-2); zero-shot LRS3-TED WER of YouTube-trained models 2 [[3]](#ref-3) [[5]](#ref-5); audio-visual WER outside the training condition 3 [[6]](#ref-6) [[3]](#ref-3) [[7]](#ref-7); audio-only, visual-only and audio-visual WER on one out-of-domain set 2 [[3]](#ref-3) [[7]](#ref-7); video-ID overlap check reported 1 [[3]](#ref-3); unseen set built by repeating a benchmark curation 1; test set matched to a benchmark test distribution on measured attributes 0; repeated draws of the out-of-domain set 0; factor-wise leave-one-out matching 0. Whole-collection keyword search for matched or replicated test sets: 3 unique studies, none prior (this paper, the first author's doctoral-consortium summary of it, and a duration-matched EEG test). Results on MV2LRS3, whole-collection keyword matches (main text): 2 unique studies, this paper and its doctoral-consortium summary with the same results; [concurrent] AVSRBench [[9]](#ref-9) mentions the matched subsets without results. Papers read at the passages holding the cited values: [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 0.57 (7 known items); earlier topic-table value 0.5.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lin, Z., Petridis, S., Pantic, M., Harte, N. “Assessing True Generalisability of Audio-Visual Speech Recognisers.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2583](https://doi.org/10.21437/Interspeech.2026-2583). arXiv:[2606.07259](https://arxiv.org/abs/2606.07259). Target. Read as arXiv v2; v1 gives the same table values. [wiki: arxiv-2606-07259-genvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07259-genvsr/article.md) [wiki: arxiv-2606.07259](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07259/article.md) [wiki: arxiv-2606.07259-mv2lrs3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07259-mv2lrs3/article.md) [wiki: isca-lin26m_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lin26m_interspeech/article.md)
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Le Bihan, E., Boussaid, H., Almazrouei, E., Debbah, M. “Do VSR Models Generalize Beyond LRS3?.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV 2024)*, 2024. doi:[10.1109/WACV57701.2024.00650](https://doi.org/10.1109/WACV57701.2024.00650). arXiv:[2311.14063](https://arxiv.org/abs/2311.14063). Prior; deciding prior for M12. [wiki: arxiv-2311.14063](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.14063/article.md)
3. <a id="ref-3"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU 2019)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; deciding prior for M12 (zero-shot LRS3-TED test of web-trained models, video-ID overlap check). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md)
4. <a id="ref-4"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Prior; same group as the target; visual contribution in audio-visual recognisers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
5. <a id="ref-5"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Prior; zero-shot LRS3-TED test of a web-trained video front-end (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Prior; same group as the target; audio-visual test under a speaking-style mismatch (M12). [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md)
7. <a id="ref-7"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Prior; deciding prior for M12 (zero-shot audio-visual test of released checkpoints). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
8. <a id="ref-8"></a>Kwak, D., Choi, J., Lee, S., Chung, J. S. “LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2604.27866](https://doi.org/10.48550/arXiv.2604.27866). arXiv:[2604.27866](https://arxiv.org/abs/2604.27866). Concurrent; human-annotated conversational test set (M11, M12). [concurrent] [wiki: arxiv-2604-27866-lrsvoxmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-27866-lrsvoxmm/article.md) [wiki: arxiv-2604.27866](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.27866/article.md) [wiki: arxiv-2604.27866-lrsvoxmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.27866-lrsvoxmm/article.md)
9. <a id="ref-9"></a>Jain, R., Harte, N. “AVSRBench: A Multi-Condition AVSR Benchmark.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.10366](https://doi.org/10.48550/arXiv.2609.10366). arXiv:[2609.10366](https://arxiv.org/abs/2609.10366). Concurrent; same senior author; multi-condition AVSR benchmark (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avsrbench-a-multi-condition-avsr-benchmark) [wiki: arxiv-2609.10366-avsrbench](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10366-avsrbench/article.md)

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
- [`components/M12/cross-corpus-avsr-generalization.csv`](../../components/M12/cross-corpus-avsr-generalization.csv): M12 topic "cross-corpus-avsr-generalization", every candidate paper with its decision (6960 slot-filled, 75 pattern match, usual design in 33, 4 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/) (2026). Cannot be placed on any benchmark: the test corpus is unnamed. Read as LRS2, its 6.2% clean WER trails 4.2% (2021) and 1.4% (2024). Its two-way cross-attention fusion has earlier uses.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
