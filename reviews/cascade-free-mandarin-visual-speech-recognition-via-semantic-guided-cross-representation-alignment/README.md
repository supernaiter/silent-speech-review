# Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment

Yang, L., He, Y., Wu, F., Wang, S. · arXiv preprint · 2026 · [doi:10.48550/arXiv.2603.21808](https://doi.org/10.48550/arXiv.2603.21808) · [arXiv:2603.21808](https://arxiv.org/abs/2603.21808)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Joint multitask training | Joint end-to-end training |  | ● Standard (One-stage training.) |
| M02 Teacher signal | Phoneme and viseme labels from transcripts | Transcripts only |  | ● Standard (No extra data (§II-A).) |
| M03 Train / calibrate | Length curriculum, crop, time masking | Standard recipe |  | ● Standard (Standard recipe.) |
| M04 Use-time act | Overt broadcast speech, audio removed | Overt speech video |  | ● Standard (CMLR news readers.) |
| M05 Sensing | 3D convolution, ResNet, Conformer | Lip video front end |  | ● Standard (Common front end.) |
| M06 Decoding | Parallel phoneme and viseme branches, contrastive alignment | Direct characters (22 of 32); cascade in 6 | 22 of 32 | ● Standard (Phonetic supervision without a cascade in 2 earlier studies.) |
| M07 Runtime aids | Decoding and language model not stated | Beam search with LM |  | ✕ Not reported (Unstated; Ma et al. use an LM.) |
| M08 Output | Chinese characters | Characters |  | ● Standard (Same output as the field.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | CMLR references | Corpus references |  | ● Standard (Released transcripts.) |
| M12 Evaluation | Official split, s2/s6 held out, no repeats | One CER without spread (9 of 10) | 9 of 10 | ● Standard (Strongest priors absent, as in 5 of 6.) |
| M13 Hardware & limits | Parameters and latency (Table VI) | Not reported |  | ● Standard (Full model slower than a dual-stage cascade.) |

</details>

## Verdict

On the official CMLR split the paper's 20.38% CER [[1]](#ref-1) (Table III) is level with SIFLip's 20.55% [[2]](#ref-2) but more than twice the 9.1% Ma et al. reported in 2022 over ten runs from the same 61 hours of video, with audio-derived auxiliary targets and an external-text language model [[3]](#ref-3); the [concurrent] VALLR-Pin now reports 7.89% [[4]](#ref-4), and on unseen speakers the paper's 38.23% trails SIFLip's 32.16%. Its phoneme and viseme branches with contrastive alignment (M06) are standard: 2 of 32 classified earlier Mandarin sentence decoders already supervise the visual encoder with phonetic units without a cascade (Appendix). The state-of-the-art claim (§I) fails: Table III omits Ma et al., which the paper cites, and the uncited SIFLip. Calling intermediate units "essential" (§III-D) rests on a direct baseline at 35.25%, while Ma et al.'s direct-character video model without audio targets reaches 10.7% on the same video. The within-model effects hold: the branches lower CER to 24.47% even when off at inference, and alignment is worth 3.96 points (Tables IV, V)<!--calc-->.

## Against the field, component by component

### M06 Processing: parallel phoneme and viseme branches instead of a pinyin cascade

**Usual approach:** of 32 classified earlier Mandarin sentence lip-reading decoders, 22 output characters directly, 6 use a pinyin or phonetic cascade, among them LipFormer [[5]](#ref-5) and SIFLip [[2]](#ref-2), and 2 supervise the visual encoder with phonetic units in parallel (Appendix). The paper fuses phoneme and viseme CTC branches into the character encoder and aligns them in a 5-frame window (§II-B, §III-B).

**State of the art:** the [concurrent] VALLR-Pin (2025) reaches 7.89% CER on CMLR by adding a toneless-pinyin decoder and LLM refinement to Ma et al.'s model [[4]](#ref-4); the best prior without an LLM is 9.1% (2022), with audio-derived auxiliary targets and a language model trained on CMLR and news2016zh text [[3]](#ref-3), 11.28 points ahead of the paper<!--calc-->.

Phonetic supervision without a cascade predates the paper: Dai et al. pre-train with "a frame-level subword unit classification task" on Mandarin syllables [[6]](#ref-6), a CNVSRC 2023 system "used phonemes as supplementary modelling units and designed a separate decoder for phoneme recognition" [[7]](#ref-7), and AlignVSR adds "a frame-level local alignment loss" between video frames and audio units [[8]](#ref-8). Neither of the 2 earlier designs without a cascade (Appendix) pairs phoneme and viseme units through a mask inside a contrastive window.

In Tables IV and V, with the same training data and transcript-derived labels (§II-A), the alignment loss lowers CER from 24.34% to 20.38% (seen) and 42.13% to 38.23% (unseen). The branch effect is measured from a 35.25% baseline, more than three times the 10.7% of Ma et al.'s predictor-free video model on the same 61 hours [[3]](#ref-3)<!--calc-->, which keeps the external language model. On unseen speakers it beats the cascade LipFormer (43.18%, Table III) but loses to the cascade SIFLip (32.16%) [[2]](#ref-2), so cascade-free decoding is not shown to be better. Verdict: standard.

### M12 Evaluation: the CMLR comparison leaves out the strongest results

**Usual approach:** 9 of 10 classified earlier CMLR decoders report one CER per system with no run spread, and 5 of the 6 that appeared after Ma et al. leave its result out of their comparison; JEP-KD lists it at 9.10% [[9]](#ref-9) (Appendix). The paper's LipNet, CSSMCM, LCSNet and LipFormer rows equal LipFormer's table [[5]](#ref-5), repeated in SIFLip's [[2]](#ref-2).

**State of the art:** Ma et al. (2022): 9.1±0.05% over ten runs on the official split, with the conditions above [[3]](#ref-3); unseen speakers: SIFLip (2025), 32.16% [[2]](#ref-2).

The omission undoes the state-of-the-art claims (§I, §IV). The seen split matches: 71,448, 10,206 and 20,418 clips in both [[3]](#ref-3) (Table II). Their predictor-free video model (10.7%) uses no audio but keeps the external-text language model; the paper states none. The unseen split nearly matches: SIFLip follows LipFormer's 2 test speakers with 20,978 sentences [[5]](#ref-5), against s2 and s6 with 20,980 utterances (Table II). Verdict: standard, as the omission is the norm (5 of 6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Joint multitask training | Joint end-to-end training | – | standard |
| M02 Training-only supervision | Phoneme and viseme labels from transcripts | Transcripts only | – | standard |
| M03 Training and adaptation | Length curriculum, crop, time masking | Standard recipe | – | standard |
| M04 Use-time action | Overt broadcast speech, audio removed | Overt speech video | – | standard |
| M05 Sensors | 3D convolution, ResNet, Conformer | Lip video front end | – | standard |
| M06 Processing and decoding | Parallel phoneme and viseme branches, contrastive alignment | Direct characters (22 of 32); cascade in 6 (22) | [[4]](#ref-4) (2025): CMLR CER 7.89% with LLM; prior [[3]](#ref-3): 9.1% with audio-feature targets and external-text LM | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search with LM | – | not reported |
| M08 Output | Chinese characters | Characters | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | CMLR references | Corpus references | – | standard |
| M12 Evaluation | Official split, s2/s6 held out, no repeats | One CER without spread (9 of 10) (9) | [[3]](#ref-3) (2022): 9.1±0.05% over ten runs, audio-feature targets, external-text LM; unseen [[2]](#ref-2): 32.16% | standard |
| M13 Device and cost | Parameters and latency (Table VI) | Not reported | – | standard |

## Where the claims outrun the evidence

- "This design significantly reduces inference latency compared to traditional cascaded structures" (§II-D). The configuration behind 20.38% takes 95.2 ms against 92.7 ms for the dual-stage CTCH-LipNet and 52.3 ms for LipNet (Table VI); it is faster than CSSMCM (137.2 ms) and CT-MIR-Net (160.9 ms), so the claim fails against CTCH-LipNet only, which also beats the faster visual-only path (79.1 ms, 24.47%) with 22.02% (Tables III, V).
- Visemes are said to indicate "speaker-independent features" (§III-E), yet phoneme branches alone do better on unseen speakers, 40.15% against 41.37% (Table V).
- The authors concede persisting homophone errors and the seen-unseen gap (§III-F).

## What the field needs next

- M06: add the branches and alignment loss to a direct-character model at the 10.7% level [[3]](#ref-3), with and without a language model.
- M12: CMLR tables listing Ma et al., stating language-model use, unseen speaker lists and run spread.

## Questions for the authors

- Is a language model used at inference?
- Why are Ma et al. and SIFLip absent from Table III, and were baselines re-run?
- Are s2 and s6 the speakers held out in LipFormer's unseen split?
- How many runs stand behind each cell, and on what hardware were Table VI latencies measured?

## Appendix: literature search

- M06, mandarin-sentence-lipreading-cascade-free-phonetic-supervision (new). Inclusion rule: Mandarin sentence-level lip-reading decoders, VSR or AVSR systems that take lip or face video at test and output character or subword sequences on a Mandarin sentence corpus (CMLR, CN-CVS, CNVSRC, MISP, Chinese-LiPS, own corpora), including challenge or dataset papers that report decoders and the decoders the target cites; word-level classification, keyword spotting, synthesis, enhancement, perception and neural studies and non-Mandarin decoders excluded; versions merged by title; dated by first public version against 2026-03. Keyword matches in the study records: 236 unique studies (slot-filled 7,345); each candidate decided. Population: 37 prior (32 classified, 5 with no source text), 14 [concurrent], 0 [later], plus the target. Prior designs: direct characters or subwords 22, pinyin or phonetic cascade 6, phonetic supervision of the visual encoder without a cascade (joint or pre-training) 2 [[6]](#ref-6) [[7]](#ref-7), frame-level alignment to audio units 1 [[8]](#ref-8), speech as intermediate 1. Usual design: direct characters, 22 of 32 (confirmed). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4); read at the matching passage: [[6]](#ref-6), [[8]](#ref-8). Known-item recall 1.0 (9 known studies).
- M12, cmlr-lipreading-comparison-coverage (new). Inclusion rule: lip-reading decoders reporting CER on the CMLR test set (official seen split or an unseen-speaker split), including the five the target cites with no source text (unclassified); labelled by run spread, unseen-speaker test and, after 2022-02, whether the comparison lists Ma et al.; mentions of CMLR without a lip-reading result excluded. Keyword matches: 20 unique studies (slot-filled 6,960), plus 31 records found only in the source texts, all of them other-language lip reading, surveys, a toolkit, an unrelated method sharing the acronym or neural studies. Population: 15 prior (10 classified), 5 [concurrent], 0 [later], plus the target. Prior classified: run spread 1 of 10, unseen-speaker test 3 of 10, Ma et al. listed 1 of 6. Usual design: one CER per system without spread, 9 of 10 (confirmed). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9). Known-item recall 1.0 (8 known studies).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.21808](https://doi.org/10.48550/arXiv.2603.21808). arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). Target. arXiv:2603.21808v1 (23 Mar 2026), the only version. [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)
2. <a id="ref-2"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.07572](https://doi.org/10.48550/arXiv.2506.07572). arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Prior; best earlier CMLR results in the LipFormer lineage, seen and unseen. [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; CMLR result over ten runs on the official split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
4. <a id="ref-4"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.20032](https://doi.org/10.48550/arXiv.2512.20032). arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). Concurrent; best CMLR result now. [concurrent] [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; pinyin cascade and the CMLR unseen-speaker protocol. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
6. <a id="ref-6"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; frame-level Mandarin syllable classification pre-training of the visual front end. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
7. <a id="ref-7"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech*, 2024. doi:[10.48550/arXiv.2406.10313](https://doi.org/10.48550/arXiv.2406.10313). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Prior; a participant system with a separate phoneme decoder. [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: in24-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-cnvsrc/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md) [wiki: isca-chen24y_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y_interspeech/article.md)
8. <a id="ref-8"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *Proceedings of the 2025 11th International Conference on Communication and Information Processing*, 2025. doi:[10.1145/3784833.3784842](https://doi.org/10.1145/3784833.3784842). arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). Prior (first public as arXiv:2410.16438, 2024-10); frame-level local alignment loss to audio units. [wiki: arxiv-2410.16438](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.16438/article.md) [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md)
9. <a id="ref-9"></a>Sun, C., Yang, H., Qin, B. “JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.18843](https://doi.org/10.48550/arXiv.2403.18843). arXiv:[2403.18843](https://arxiv.org/abs/2403.18843). Prior; CMLR comparison that lists Ma et al. [wiki: arxiv-2403.18843](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.18843/article.md)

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
- [`components/M06/mandarin-sentence-lipreading-cascade-free-phonetic-supervision.csv`](../../components/M06/mandarin-sentence-lipreading-cascade-free-phonetic-supervision.csv): M06 topic "mandarin-sentence-lipreading-cascade-free-phonetic-supervision", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/cmlr-lipreading-comparison-coverage.csv`](../../components/M12/cmlr-lipreading-comparison-coverage.csv): M12 topic "cmlr-lipreading-comparison-coverage", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
