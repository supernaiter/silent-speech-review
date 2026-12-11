# Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition

YoungChae Kim, Da-Hee Yang, Joon-Hyuk Chang. Interspeech 2026. [doi:10.21437/Interspeech.2026-929](https://doi.org/10.21437/Interspeech.2026-929) · [arXiv:2608.26213](https://arxiv.org/abs/2608.26213)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (existing checkpoints) | Voiced speech |  | ● Standard (Llama-AVSR, Omni-AVSR lineage.) |
| M02 Teacher signal | Transcripts | Text labels |  | ● Standard (–) |
| M03 Train / calibrate | No training; gate settings tuned on a validation subset | Fine-tuned encoders or adapters |  | ✕ Not reported (Subset not identified (Sec. 3.3).) |
| M04 Use-time act | Voiced speech; MUSAN mixture at test | Voiced speech with added noise |  | ● Standard (–) |
| M05 Sensing | Video plus audio; frozen AV-HuBERT, Whisper | Camera plus microphone |  | ● Standard (–) |
| M06 Decoding | Audio-visual minus audio-only log-probabilities, weight scaled per token | No audio-only contrast; 6 reliability-weighted | 234 of 234 | ▲ Ahead (Contrast ahead within audio-visual recognition; scaling does not beat fixed weights (Table 2).) |
| M07 Runtime aids | No external LM; LLM decoder | No external LM |  | ✕ Not reported (Table 1 decoding not stated.) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None (offline transcription) | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | LRS3 test (1,327 utterances); LRS2 | LRS3 test set |  | ● Standard (LRS2 size not stated.) |
| M12 Evaluation | One WER per cell | One WER per system |  | ● Standard (Llama-AVSR baseline 0.95% against 0.77% published.) |
| M13 Hardware & limits | +8.6% latency, A100 | Not measured |  | ● Standard (–) |

</details>

## Verdict

On clean LRS3 with LRS3 and VoxCeleb2 training data, the paper's best system, Llama-AVSR with reliability-scaled contrastive decoding [[1]](#ref-1), reaches 0.82% WER, behind the 0.72% MMS-LLaMA reported earlier on the same data with beam search [[2]](#ref-2) and the 0.68% of the [concurrent] M2S-AVSR [[3]](#ref-3); its noisy results have only the same models without the contrast as reference. The paper changes one component, decoding (M06), in two parts, and the first is ahead within audio-visual recognition: none of 234 earlier audio-visual recognisers subtracts a visual-free prediction (Appendix), the same contrast having come earlier in audio-language and audio-visual LLMs [[4]](#ref-4), [[5]](#ref-5), and it lowers WER in all 30 cells of Table 1<!--calc-->. The titled part, per-token reliability scaling, is standard and unsupported: entropy- and dispersion-driven stream weights date from 2001 [[6]](#ref-6), [[7]](#ref-7), and in Table 2 fixed weights of 0.2, 0.3 and 0.4 give lower five-condition means than the adaptive rule (13.48%, 13.53%, 13.43% against 13.63%)<!--calc-->. The best fixed weight still beats it by 1.37 and 2.19 points at −10 and −15 dB, so the trade-off it is meant to remove remains<!--calc-->. The clean gains start from a Llama-AVSR baseline at 0.95%, not the 0.77% its authors report with beam search for the stated 1,756-hour configuration [[8]](#ref-8).

## Against the field, component by component

### M06 Decoding: contrast against the model's own audio-only prediction

**Usual approach:** None of the 234 earlier audio-visual recognisers subtracts a visual-free prediction at inference; robustness comes from fusion, gating, noisy training or, in 6 of them, per-frame stream weights from posterior entropy and dispersion [[6]](#ref-6), [[7]](#ref-7) (Appendix).

**State of the art:** On clean LRS3 with the 1,759-hour LRS3 and VoxCeleb2 set, the best earlier result is 0.72% (2025, beam size 5) [[2]](#ref-2) and the best now 0.68% (2026, [concurrent]) [[3]](#ref-3); the paper's 0.82% trails them by 0.10 and 0.14 points<!--calc-->. A Whisper large-v2 recogniser tuned on 433 hours reaches 0.56%, its audio-only model 0.54% [[9]](#ref-9): clean differences this small sit near the floor.

One audio-visual recogniser shares the contrast: the same group's [concurrent] Gated Contrastive Decoding [[10]](#ref-10), a separate paper (EMNLP, October 2026) gating the same term with margin and dispersion signals; none of the 36 [concurrent] recognisers in the population uses it (Appendix). Outside recognition it is older: logits with and without audio in an audio-language model [[4]](#ref-4), a modality-masked contrast in audio-visual LLMs [[5]](#ref-5), and classifier-free guidance on video in lip-to-speech synthesis [[11]](#ref-11). In Table 1 it lowers WER in every cell (three LLM decoders, two test sets, five conditions), by 2.87% to 21.83% relative. The largest gain (Omni-AVSR, clean LRS3, 1.42% to 1.11%) comes where the audio-only "Amateur" (1.32%) beats the "Expert" (Table 1), which over-reliance on audio (Sec. 1) does not explain. Verdict: ahead as a first demonstration in audio-visual transcription (Appendix), repeated over three decoders and two sets.

### M06 Decoding: per-token reliability scaling of the contrast

**Usual approach:** 6 of the 234 earlier decoders derive per-frame weights from entropy, dispersion or posterior-difference measures [[6]](#ref-6), [[7]](#ref-7) (Appendix). The paper's cues, audio-attention energy and entropy and the Expert-Amateur Jensen-Shannon divergence (Secs. 2.2.1-2.2.3), are measures of the same kind; AVCD already steered its contrast with attention and entropy [[5]](#ref-5), and the divergence cue follows divergence-weighted contrast in text generation that the authors cite (Sec. 1).

**State of the art:** In the paper's own comparison (2026, Llama-AVSR, LRS3, Table 2) a fixed weight of 0.4 is best at −10 dB (20.30%) and −15 dB (31.50%); the adaptive rule is best only at 0 and −5 dB, by 0.02 and 0.23 points over a fixed 0.1<!--calc-->.

A fixed weight of 0.1 delivers 71% to 108% of the adaptive gain over no contrast at each SNR<!--calc-->. Against the authors' choice of 0.3 as "the best overall performance across the explored range" (Sec. 3.5), 0.4 has the best five-condition mean, and the adaptive rule (13.63%) trails 0.2, 0.3 and 0.4 while beating no contrast (14.98%)<!--calc-->. In Table 3 the Jensen-Shannon gate alone averages 13.42% and reaches 32.20% at −15 dB, against 33.69% for the three-cue product<!--calc-->. Three gates in [0, 1] multiplied only shrink the weight, so the rule acts as a small fixed contrast; the [concurrent] gated variant reports reduced sensitivity to the coefficient [[10]](#ref-10), which Table 2 does not show here. Verdict: standard, with no measurable gain over a tuned fixed weight.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (existing checkpoints) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts | Text labels | – | standard |
| M03 Training and adaptation | No training; gate settings tuned on a validation subset | Fine-tuned encoders or adapters | – | not reported |
| M04 Use-time action | Voiced speech; MUSAN mixture at test | Voiced speech with added noise | – | standard |
| M05 Sensors | Video plus audio; frozen AV-HuBERT, Whisper | Camera plus microphone | – | standard |
| M06 Processing and decoding | Audio-visual minus audio-only log-probabilities, weight scaled per token | No audio-only contrast; 6 reliability-weighted (234) | [[3]](#ref-3) 0.68% clean LRS3, 1,759 h | ahead |
| M07 Lexicon and LM | No external LM; LLM decoder | No external LM | – | not reported |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline transcription) | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test (1,327 utterances); LRS2 | LRS3 test set | – | standard |
| M12 Evaluation | One WER per cell | One WER per system | – | standard |
| M13 Device and cost | +8.6% latency, A100 | Not measured | – | standard |

## Where the claims outrun the evidence

- The conclusion that, "unlike static approaches", the method improves severe-noise robustness without clean degradation (Sec. 4) is contradicted by Table 2: the static weight 0.4 is better at −10 and −15 dB, and the static 0.1 is 0.01 points better on clean<!--calc-->.
- The clean gains "across all model sizes" (Sec. 3.4) are measured with greedy decoding (Sec. 3.3), while Llama-AVSR's 0.77% used beam width 15 [[8]](#ref-8).

## What the field needs next

- M06: the contrast against a fixed weight chosen on a disjoint validation set, with beam search and several seeds.
- M06: the attention scaling against the margin-and-dispersion gate on the same checkpoints.

## Questions for the authors

- Which data formed the validation subset that set the gate parameters, and is it disjoint from the test sets?
- Was Table 1 decoded greedily or with beam search, which checkpoint gives 0.95% for Llama-AVSR with 1,756 hours, and how many runs stand behind each cell?

## Appendix: literature search

- M06, avsr-modality-contrastive-decoding. Inclusion rule: audio-visual speech recognisers (systems that output a transcript from audio and video); surveys, datasets, perception, voice-activity, visual-only, separation-only and synthesis studies removed, versions merged by title, every audio-visual recogniser the target cites added (AV-HuBERT added on that basis), target excluded. Dated by first public month against 2026-08 (arXiv:2608.26213): prior before 2026-02, [concurrent] 2026-02 to 2027-02. Each study labelled for (a) an inference-time contrast between predictions with and without the visual stream (contrastive decoding, classifier-free guidance on the visual condition, subtraction of single-stream log-probabilities, negative stream weights) and (b) decode-time stream weights set from reliability measures of the posteriors; fusion layers, encoder gating, training-time modality dropout and CTC/attention weights do not count. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies pattern match; 274 unique studies after the filter: prior 234, [concurrent] 36, date unresolved 4. Prior (234): contrast wording in 3 main-text keyword matches, all decided, 0 designs (training-time negative mask weights, a reference title, "amateur videos"); reliability-measure stream weights in 12 keyword matches, 6 designs [[6]](#ref-6), [[7]](#ref-7) and four others (inverse posterior entropy, entropy and dispersion fed to a stream-weight estimator, model- and signal-based measures, dispersion in a thesis), 6 excluded; reliability or dynamic weight wording 53 mentions, not decided; 0 unclassified. [Concurrent] (36): 0 contrast designs; outside the population, 1 same-group design [[10]](#ref-10). Recall sample over the population with broader wording (contrastive decoding, audio-aware decoding, guidance, subtraction of distributions, modality masking at inference, hallucination-aware decoding): prior 13 keyword matches, 0 designs; [concurrent] 6, 0 designs. Any signal, contrastive decoding or classifier-free guidance wording over all main texts: one earlier design, classifier-free guidance on the video condition in lip-to-speech synthesis [[11]](#ref-11); the other matches are contrastive (InfoNCE) decoders for brain signals and guidance in face-video generation. Outside speech decoding, prior same-model modality contrasts in audio-language and audio-visual LLMs [[4]](#ref-4), [[5]](#ref-5). Read: [[3]](#ref-3) (state of the art), [[2]](#ref-2), [[9]](#ref-9), [[8]](#ref-8), [[11]](#ref-11), [[6]](#ref-6), [[7]](#ref-7) (prior). Known-item recall 1.0 (6 LLM-era audio-visual seeds; 15 of 15 audio-visual recognisers cited by the target in the population).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, Y., Yang, D., Chang, J. “Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition.” *Interspeech*, 2026. doi:[10.21437/Interspeech.2026-929](https://doi.org/10.21437/Interspeech.2026-929). arXiv:[2608.26213](https://arxiv.org/abs/2608.26213). Target. First public as arXiv:2608.26213 v1 (26 Aug 2026); the Interspeech 2026 version carries the same Tables 1-3. [wiki: arxiv-2608-26213-agrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-26213-agrs/article.md) [wiki: arxiv-2608.26213](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.26213/article.md) [wiki: isca-kim26h_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim26h_interspeech/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; 0.72% clean LRS3 with 1,759 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). [Concurrent]; 0.68% clean LRS3 with 1,759 h. [concurrent] [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md)
4. <a id="ref-4"></a>Hsu, T., Lu, K., Chiang, C., Lee, H. “Reducing Object Hallucination in Large Audio-Language Models via Audio-Aware Decoding.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434595](https://doi.org/10.1109/ASRU65441.2025.11434595). arXiv:[2506.07233](https://arxiv.org/abs/2506.07233). Prior; contrast of logits with and without audio in audio-language models; cited by the target (its ref. 21).
5. <a id="ref-5"></a>Jung, C., Jang, Y., Chung, J. S. “AVCD: Mitigating Hallucinations in Audio-Visual Large Language Models through Contrastive Decoding.” *arXiv preprint*, 2025. arXiv:[2505.20862](https://arxiv.org/abs/2505.20862). Prior; attention-guided, entropy-adaptive contrastive decoding in audio-visual LLMs.
6. <a id="ref-6"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition.” *Eurospeech*, 2001. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior; entropy and dispersion stream confidence measures. [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *International Conference on Pattern Recognition (ICPR)*, 2020. arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; reliability measures drive dynamic stream weights. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
8. <a id="ref-8"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; source of the Llama-AVSR checkpoint configuration. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
9. <a id="ref-9"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). Prior; 0.56% clean LRS3 with 433 h on Whisper large-v2 (audio-only 0.54%). [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
10. <a id="ref-10"></a>Yang, D., Chang, J. “Gated Contrastive Decoding via Local Candidate Geometry for Audio-Visual Speech Recognition.” *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, 2026, 23767-23778. doi:[10.18653/2026.emnlp-main.1035](https://doi.org/10.18653/2026.emnlp-main.1035). [Concurrent]; same group, a separate paper with a different per-step gate. [concurrent]
11. <a id="ref-11"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; classifier-free guidance on the video condition in lip-to-speech synthesis. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)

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
- [`components/M06/avsr-modality-contrastive-decoding.csv`](../../components/M06/avsr-modality-contrastive-decoding.csv): M06 topic "avsr-modality-contrastive-decoding", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 234, 6 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/) (2026). Its 98.29% GRID lip-reading accuracy has no test split or error rate to compare; the T5 text corrector is never run on the lip reader's output, and no dysarthric speaker is tested.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
