# Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition

YoungChae Kim, Da-Hee Yang, Joon-Hyuk Chang. arXiv preprint, 2026. [arXiv:2608.26213](https://arxiv.org/abs/2608.26213)

## Verdict

On clean LRS3 the paper's best system, Llama-AVSR with reliability-scaled contrastive decoding [[1]](#ref-1), reaches 0.82% WER, above the earlier 0.72% of an LLM recogniser trained on the same LRS3 and VoxCeleb2 data [[2]](#ref-2) and the 0.56% of a Whisper large-v2 recogniser trained on 433 hours [[3]](#ref-3), still the best today; its noisy results are compared only with the same models decoded without the contrast. The paper changes one component, decoding (M06), in two parts, and the first is ahead: subtracting the model's own audio-only log-probabilities has no precedent among 234 earlier audio-visual recognisers (Appendix), the nearest operation being classifier-free guidance on video in lip-to-speech synthesis [[4]](#ref-4), and it lowers WER in all 30 cells of Table 1<!--calc-->. The titled part, per-token reliability scaling, is standard and unsupported: entropy- and dispersion-driven stream weights date from 2001 [[5]](#ref-5), [[6]](#ref-6), and in Table 2 fixed weights of 0.2, 0.3 and 0.4 give lower five-condition means than the adaptive rule (13.48%, 13.53%, 13.43% against 13.63%)<!--calc-->. The best fixed weight still beats it by 1.37 and 2.19 points at −10 and −15 dB, so the trade-off it is meant to remove remains<!--calc-->. The clean gains start from a Llama-AVSR baseline at 0.95%, the value its authors report for 433 hours, not the 0.77% they report for the stated 1,756-hour configuration [[7]](#ref-7).

## Against the field, component by component

### M06 Decoding: contrast against the model's own audio-only prediction

**Usual approach:** None of the 234 earlier audio-visual recognisers subtracts a visual-free prediction at inference; robustness comes from fusion, gating, noisy training or, in 6 of them, per-frame stream weights from posterior entropy and dispersion [[5]](#ref-5), [[6]](#ref-6) (Appendix).

**State of the art:** The lowest clean LRS3 audio-visual WER is 0.56% (2025, Whisper large-v2, 433 labelled hours) [[3]](#ref-3); with an LLM decoder and 1,759 hours it is 0.72% [[2]](#ref-2). The paper's 0.82% trails them by 0.26 and 0.10 points<!--calc-->.

None of the 36 [concurrent] recognisers uses it either (Appendix). The step itself, one prediction with and one without the video condition and extrapolation toward the conditioned one, is classifier-free guidance as LipVoicer used it for lip-to-speech synthesis [[4]](#ref-4); the paper carries it to transcript tokens. In Table 1 it lowers WER over the audio-visual baseline in every cell across three LLM decoders, two test sets and five conditions, by 2.87% to 21.83% relative. The largest gain (Omni-AVSR, clean LRS3, 1.42% to 1.11%) comes where the audio-only "Amateur" at 1.32% beats the audio-visual "Expert" (Table 1), which the authors' rationale of over-reliance on audio (Sec. 1) does not explain. Verdict: ahead by design, repeated over three decoders and two test sets.

### M06 Decoding: per-token reliability scaling of the contrast

**Usual approach:** The 6 reliability-weighted decoders among the 234 derive per-frame weights from entropy, dispersion or posterior-difference measures [[5]](#ref-5), [[6]](#ref-6) (Appendix). The paper's cues, audio-attention energy and entropy and the Expert-Amateur Jensen-Shannon divergence (Secs. 2.2.1-2.2.3), are reliability measures of the same kind read from attention, and the authors credit adaptive strength to text generation (Sec. 1).

**State of the art:** In the paper's own comparison (2026, Llama-AVSR, LRS3, Table 2) a fixed weight of 0.4 is best at −10 dB (20.30%) and −15 dB (31.50%); the adaptive rule is best only at 0 and −5 dB, by 0.02 and 0.23 points over a fixed 0.1<!--calc-->.

A fixed weight of 0.1 delivers 71% to 108% of the adaptive gain over no contrast at each SNR<!--calc-->. The authors picked 0.3 as "the best overall performance across the explored range" (Sec. 3.5); on the five-condition mean 0.4 is best, and the adaptive rule (13.63%) trails 0.2, 0.3 and 0.4 while beating no contrast (14.98%)<!--calc-->. In Table 3 the Jensen-Shannon gate alone averages 13.42% and reaches 32.20% at −15 dB, against 33.69% for the three-cue product<!--calc-->. A product of three gates in [0, 1] only shrinks the weight, so the rule behaves like a small fixed contrast, and the condition dependence the authors note for fixed weights (Sec. 3.5) remains. With no run spread, gaps of 0.02 to 0.23 points cannot be told from noise<!--calc-->. Verdict: standard, with no measurable gain over a tuned fixed weight.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (existing checkpoints) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts | Text labels | – | standard |
| M03 Training and adaptation | No training; gate settings tuned on a validation subset | Fine-tuned encoders or adapters | – | not reported |
| M04 Use-time action | Voiced speech; MUSAN mixture at test | Voiced speech with added noise | – | standard |
| M05 Sensors | Video plus audio; frozen AV-HuBERT, Whisper | Camera plus microphone | – | standard |
| M06 Processing and decoding | Audio-visual minus audio-only log-probabilities, weight scaled per token | No audio-only contrast; 6 reliability-weighted (234) | [[3]](#ref-3) 0.56% clean LRS3 | ahead |
| M07 Lexicon and LM | No external LM; LLM decoder | No external LM | – | not reported |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline transcription) | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test (1,327 utterances); LRS2 | LRS3 test set | – | standard |
| M12 Evaluation | One WER per cell | One WER per system | – | standard |
| M13 Device and cost | +8.6% latency, A100 | Not measured | – | standard |

## Where the claims outrun the evidence

- The conclusion that, "unlike static approaches", the method improves severe-noise robustness without clean degradation (Sec. 4) is contradicted by Table 2: the static weight 0.4 is better at −10 and −15 dB, and the static 0.1 matches the clean result within 0.01 points<!--calc-->.
- The clean gains "across all model sizes" (Sec. 3.4) start from baselines weaker than their sources: Llama-AVSR at 0.95% against 0.77% published with beam width 15 [[7]](#ref-7); the only decoding the paper names is greedy (Sec. 3.3).

## What the field needs next

- M06: the contrast against a fixed weight chosen on a disjoint validation set, with beam search and several seeds, on LRS3 and LRS2.
- M06: the audio-only contrast against entropy-weighted combination of the two single-stream predictions.

## Questions for the authors

- Which data formed the validation subset that set the gate parameters, and is it disjoint from the test sets?
- Was Table 1 decoded greedily or with beam search, and which checkpoint gives 0.95% for Llama-AVSR with 1,756 hours?
- How many LRS2 test utterances were used, and how many runs stand behind each cell?

## Appendix: literature search

- M06, avsr-modality-contrastive-decoding. Inclusion rule: audio-visual speech recognisers (systems that output a transcript from audio and video); surveys, datasets, perception, voice-activity, visual-only, separation-only and synthesis studies removed, versions merged by title, every audio-visual recogniser the target cites added (AV-HuBERT added on that basis), target excluded. Dated by first public month against 2026-08 (arXiv:2608.26213): prior before 2026-02, [concurrent] 2026-02 to 2027-02. Each study labelled for (a) an inference-time contrast between predictions with and without the visual stream (contrastive decoding, classifier-free guidance on the visual condition, subtraction of single-stream log-probabilities, negative stream weights) and (b) decode-time stream weights set from reliability measures of the posteriors; fusion layers, encoder gating, training-time modality dropout and CTC/attention weights do not count. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies pattern match; 274 unique studies after the filter: prior 234, [concurrent] 36, date unresolved 4. Prior (234): contrast wording in 3 main-text keyword matches, all decided, 0 designs (training-time negative mask weights, a reference title, "amateur videos"); reliability-measure stream weights in 12 keyword matches, 6 designs [[5]](#ref-5), [[6]](#ref-6) and four others (inverse posterior entropy, entropy and dispersion fed to a stream-weight estimator, model- and signal-based measures, dispersion in a thesis), 6 excluded; reliability or dynamic weight wording 53 mentions, not decided; 0 unclassified. [Concurrent] (36): 0 contrast designs. Any signal, contrastive decoding or classifier-free guidance wording over all main texts: one earlier design, classifier-free guidance on the video condition in lip-to-speech synthesis [[4]](#ref-4); the other matches are contrastive (InfoNCE) decoders for brain signals and guidance in face-video generation. Read: [[3]](#ref-3) (state of the art), [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (prior). Known-item recall 1.0 (6 LLM-era audio-visual seeds; 15 of 15 audio-visual recognisers cited by the target in the population).

## References

Numbered by first citation. BibTeX in the same order and keys: [attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit.bib](attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit.bib).

1. <a id="ref-1"></a>Kim, Y., Yang, D., Chang, J. “Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.26213](https://doi.org/10.48550/arXiv.2608.26213). arXiv:[2608.26213](https://arxiv.org/abs/2608.26213). Target. arXiv:2608.26213 v1 (26 Aug 2026). [wiki: arxiv-2608-26213-agrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-26213-agrs/article.md) [wiki: arxiv-2608.26213](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.26213/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; 0.72% clean LRS3 with 1,759 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
3. <a id="ref-3"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). Prior; 0.56% clean LRS3 with 433 h, Whisper large-v2. [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
4. <a id="ref-4"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; classifier-free guidance on the video condition in lip-to-speech synthesis. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
5. <a id="ref-5"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition.” *Eurospeech*, 2001. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior; entropy and dispersion stream confidence measures. [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *International Conference on Pattern Recognition (ICPR)*, 2020. arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; reliability measures drive dynamic stream weights. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; source of the Llama-AVSR checkpoint configuration. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
