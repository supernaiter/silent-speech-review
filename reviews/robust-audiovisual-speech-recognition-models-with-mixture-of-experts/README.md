# Robust Audiovisual Speech Recognition Models with Mixture-of-Experts

Yihan Wu, Yifan Peng, Yichen Lu, Xuankai Chang, Ruihua Song, Shinji Watanabe. IEEE Spoken Language Technology Workshop (SLT), 2024. [doi:10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196) [arXiv:2409.12370](https://arxiv.org/abs/2409.12370)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in instructional and egocentric video | Voiced speech corpora |  | ● Standard (How2 training; VisSpeech and Ego4D test.) |
| M02 Teacher signal | User-uploaded How2 transcripts | Transcripts |  | ● Standard (No extra supervision.) |
| M03 Train / calibrate | OWSM v3.1 (180k h) fully fine-tuned on 300 h How2 | Full fine-tuning of a pretrained recogniser |  | ● Standard (Backbone carries the VisSpeech gain over the 5% AVFormer.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Offline recordings.) |
| M05 Sensing | Microphone; 4 full-frame CLIP-Large frames per clip | Lip crops or full frames |  | ● Standard (Visual tokens as in AVFormer.) |
| M06 Decoding | 8 routed FFN experts (top-4) over concatenated visual and speech tokens in the encoder | Dense recogniser, no expert layers | 194 of 194 | ▲ Ahead (No earlier expert-layer recogniser; gain 0.3-2.7 points, not capacity-matched.) |
| M07 Runtime aids | Not stated | Beam search, optional LM |  | ✕ Not reported (Beam, CTC weight and LM not given.) |
| M08 Output | English text | Text |  | ● Standard (WER.) |
| M09 Confirmation | None | Confirmation |  | – Not applicable (Offline study.) |
| M10 Correction | None | Correction |  | – Not applicable (Offline study.) |
| M11 Eval reference | How2, VisSpeech and Ego4D references | Benchmark transcripts |  | ● Standard (Ego4D clip segmentation unstated.) |
| M12 Evaluation | One run per system | One run per system |  | ● Standard (No run spread; Table 1 protocol mixing discussed in the text.) |
| M13 Hardware & limits | 4 V100 or 4 A100 GPUs for training | Offline model |  | ● Standard (Code promised, not released at publication.) |

</details>

## Verdict

At publication EVA [[1]](#ref-1) set the best Ego4D result without Ego4D training, 57.2% WER on clips cut by an unstated rule, against 64.63% for AVFormer's full-data model on ground-truth segments [[2]](#ref-2) (64.75% for the 5% model EVA tabulates); it did not reach the state of the art on all three benchmarks claimed in Sec. 6, since the authors concede AVATAR's How2 lead (9.11% against 9.5%, Sec. 5) [[3]](#ref-3) and its 14.8% on VisSpeech trails AVATAR's own 11.28% and the 7.60% of a visually prompted Whisper [[4]](#ref-4), both cited but not tabulated. Today the authors' [concurrent] BPO-AVASR leads Ego4D at 56.5% and improves on EVA on all three (9.2%, 14.5%) [[5]](#ref-5), but AVATAR's 9.11% on How2 and prompted Whisper's 7.60% on VisSpeech remain lower. The new component, routed expert layers over CLIP and speech tokens in a pretrained recogniser (M06), is ahead by design: the authors' first-use claim (Sec. 2) holds, as none of 194 earlier audio-visual recognisers uses expert layers (Appendix). Visual tokens on the OWSM backbone carry most of the Ego4D lead (59.9% without experts); the experts add 2.7 points there and 0.3 and 0.5 elsewhere, one run each, against a smaller model (Table 2)<!--calc-->. The VisSpeech gain over AVFormer's 5% model is the backbone's, as OWSM tuned on How2 without video also scores 16.6% (Table 2), and the "~400x" less audio-visual data is near 22x against that model<!--calc-->.

## Against the field, component by component

### M06 Processing: routed expert layers over audio-visual tokens

**Usual approach:** All 194 earlier audio-visual recognisers in the population are dense (Appendix). Full-frame systems fused streams in one encoder (AVATAR [[3]](#ref-3)), fed CLIP tokens through adapters into a frozen recogniser (AVFormer [[2]](#ref-2)) or prompted Whisper with frame text [[4]](#ref-4). EVA copies the second feed-forward block of each encoder layer into 8 experts, 4 active per token, and fine-tunes everything (Sec. 3.3, 4).

**State of the art:** On Ego4D without Ego4D training, the authors' [concurrent] BPO-AVASR medium (2024) at 56.5%, described without experts [[5]](#ref-5). On LRS3 the [concurrent] MoHAVE (2025) found plain experts no better than dense at Large size (5.7% noisy WER each) and encoder placement, as in EVA, worse than decoder placement [[6]](#ref-6).

Ahead by design: none of the 194 earlier recognisers routes tokens to experts, and the one earlier match (2007) only likens an N-best combiner to a mixture of experts (Appendix); the deciding priors AVATAR, AVFormer and prompted Whisper are dense. Adding video lowers Ego4D WER from 70.6% to 57.2% (Table 2). The no-expert model, whose size the paper omits, runs a quarter of the feed-forward computation per expert layer<!--calc-->. Against AVFormer's run spread (0.17 points on VisSpeech, 1.05 on Ego4D) [[2]](#ref-2), the 0.5 and 2.7-point drops are two to three spreads from one run each<!--calc-->. Their later OWSM-visual small, described without experts, scores 15.8% and 59.9% [[5]](#ref-5), against 15.8% and 59.4% for EVA-small.

### M03 Training: full fine-tuning of a 180k-hour recogniser

**Usual approach:** End-to-end fine-tuning is the default (AVATAR); AVFormer instead freezes BEST-RQ and trains 4M parameters on 5% of HowTo100M [[2]](#ref-2). EVA fine-tunes OWSM v3.1, pretrained on 180k labelled hours (Sec. 3), on 300 hours of How2.

**State of the art:** On Ego4D, the same backbone with preference optimisation ([concurrent] BPO-AVASR, 2024) [[5]](#ref-5); on How2 AVATAR (2022) at 9.11% [[3]](#ref-3) and on VisSpeech prompted Whisper (2023) at 7.60% [[4]](#ref-4).

Standard. The backbone carries much of the headline: without video it scores 16.6% on VisSpeech and 10.3% on How2, against AVFormer's 16.60% (5% model; 16.39% with full data) and fine-tuned 10.22% [[2]](#ref-2) (Table 2). Its 180k labelled hours, against BEST-RQ's 960 [[2]](#ref-2), are missing from the "~400x" framing. Excluding Whisper over possible contamination (Sec. 1) is fair but leaves the best VisSpeech result untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in instructional and egocentric video | Voiced speech corpora | – | standard |
| M02 Training-only supervision | User-uploaded How2 transcripts | Transcripts | – | standard |
| M03 Training and adaptation | OWSM v3.1 (180k h) fully fine-tuned on 300 h How2 | Full fine-tuning of a pretrained recogniser | BPO-AVASR (2024): 56.5% Ego4D; AVATAR 9.11% How2 [[3]](#ref-3) and prompted Whisper 7.60% VisSpeech [[4]](#ref-4) remain lower [[5]](#ref-5) | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Microphone; 4 full-frame CLIP-Large frames per clip | Lip crops or full frames | – | standard |
| M06 Processing and decoding | 8 routed FFN experts (top-4) over concatenated visual and speech tokens in the encoder | Dense recogniser, no expert layers (194) | BPO-AVASR (2024): 56.5% WER on Ego4D without Ego4D training [[5]](#ref-5) | ahead |
| M07 Lexicon and LM | Not stated | Beam search, optional LM | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | Confirmation | – | not applicable |
| M10 Correction | None | Correction | – | not applicable |
| M11 Reference construction | How2, VisSpeech and Ego4D references | Benchmark transcripts | – | standard |
| M12 Evaluation | One run per system | One run per system | – | standard |
| M13 Device and cost | 4 V100 or 4 A100 GPUs for training | Offline model | – | standard |

## Where the claims outrun the evidence

- Table 1 mixes protocols within rows. The AVFormer row joins 10.2% on How2 after How2 fine-tuning (AVFormer Table 4) with 16.6% and 64.8% from a zero-shot model (AVFormer Table 3) [[2]](#ref-2). The AVATAR (HowTo100M) row joins AVATAR's How2 figure with AVFormer's re-run without How2 fine-tuning (35.66%, 92.03%), while AVATAR reports 11.28% on VisSpeech [[3]](#ref-3).
- HowTo100M has 131k hours (Table 1 caption); AVFormer used about 6,550 of them<!--calc-->.
- Table 2's audio-only row, labelled medium, matches the VisSpeech and Ego4D values (16.6%, 70.6%) the authors' next paper gives for OWSM-ft small, though How2 differs (10.3% against 10.8%) [[5]](#ref-5); which size it is remains unclear.
- Called fully reproducible (Sec. 1), its code and checkpoints were unreleased per the [concurrent] MoHAVE authors [[6]](#ref-6).

## What the field needs next

- M06: a dense control matched in parameters and compute, with several seeds.
- M03: frozen adapters on OWSM against full fine-tuning, and Whisper with a test-overlap check.

## Questions for the authors

- How many parameters and FLOPs do EVA-medium and its no-expert ablation have?
- How were the Ego4D videos cut into clips?
- Is the audio-only row of Table 2 the medium or the small model?
- Why is AVATAR's VisSpeech result given as 35.7% rather than its reported 11.28%?
- Does OWSM v3.1 training data overlap How2, HowTo100M or VisSpeech?
- Which decoding settings (beam, CTC weight, language model) are used?

## Appendix: literature search

- M06, avsr-mixture-of-experts-capacity (topic table, appended). Inclusion rule: the table's rule (audio-visual speech recognisers whose study record names audio-visual speech recognition; non-decoders and duplicate records excluded; each labelled by whether the recogniser contains routed expert layers; mentions do not count), plus AVFormer, which the target cites. Counts: 319 unique studies slot-filled for M06; 349 unique studies pattern match. Dated against 2024-09 at month level, versions merged by title, target excluded: prior (before 2024-03) 194, [concurrent] (2024-03 to 2025-03) 29, [later] 75, date unresolved 23. Prior designs: routed expert layers 0 of 194; mixture-of-experts keyword matches in the main text 1 (2007, an N-best combiner its authors liken to a mixture of experts; no routed expert layer). Usual design: dense recogniser without expert layers, 194 of 194 prior. Expert-layer designs after the target: MoHAVE [[6]](#ref-6) ([concurrent]), Llama-SMoP [[7]](#ref-7) ([later]). Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4) (prior); [[5]](#ref-5) (state of the art); [[6]](#ref-6) ([concurrent]). Cited by the target without source text in the collection: LLD, VAT, MultiRes and a visual error-correction system (refs. 14, 16, 27, 28); the expert models it cites (refs. 17-21) are outside speech recognition. Known-item recall 1.0 (3 of 3). Recall check outside the population (first public before 2024-03, main text): 15 studies with mixture-of-experts or expert wording, none a speech recogniser with expert layers (9 grant or affiliation names, 3 related-work mentions, a margin-of-error abbreviation, a talking-head expression synthesiser and a spinal-stimulation controller).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43–48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Target. First public as arXiv:2409.12370v1 (19 Sep 2024). [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
2. <a id="ref-2"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922–22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior; deciding prior for M06 and M03 (visual tokens and adapters in a frozen recogniser); best prior zero-shot Ego4D result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr) [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
3. <a id="ref-3"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech*, 2022, 2818–2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; deciding prior for M06 (early fusion in a jointly trained encoder); best prior How2 result. [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md) [wiki: isca-gabeur22-avatar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22-avatar/article.md) [wiki: isca-gabeur22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22_interspeech/article.md)
4. <a id="ref-4"></a>Peng, P., Yan, B., Watanabe, S., Harwath, D. “Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization.” *Interspeech*, 2023, 396–400. doi:[10.21437/Interspeech.2023-2032](https://doi.org/10.21437/Interspeech.2023-2032). arXiv:[2305.11095](https://arxiv.org/abs/2305.11095). Prior; shares an author with the target; best prior VisSpeech result (visual prompts into Whisper). [wiki: arxiv-2305.11095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.11095/article.md)
5. <a id="ref-5"></a>Wu, Y., Lu, Y., Peng, Y., Wang, X., Song, R., Watanabe, S. “Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025, 39(24), 25516–25524. doi:[10.1609/aaai.v39i24.34741](https://doi.org/10.1609/aaai.v39i24.34741). arXiv:[2412.19005](https://arxiv.org/abs/2412.19005). Concurrent; same first author; best Ego4D result without Ego4D training. [concurrent] [wiki: arxiv-2412.19005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.19005/article.md)
6. <a id="ref-6"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent; sparse experts in an AV-HuBERT decoder; compares with EVA's encoder placement. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Later; sparsely gated expert projectors before an LLM. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-and-enhancing-llm-based-avsr-a-sparse-mixture-of-projectors-approach) [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md) [wiki: isca-cappellazzo25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25_interspeech/article.md)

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
- [`components/M06/avsr-mixture-of-experts-capacity.csv`](../../components/M06/avsr-mixture-of-experts-capacity.csv): M06 topic "avsr-mixture-of-experts-capacity", every candidate paper with its decision (319 slot-filled, 349 pattern match, usual design in 242, 4 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
