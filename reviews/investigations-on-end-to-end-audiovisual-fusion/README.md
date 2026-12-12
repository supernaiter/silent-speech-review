# Investigations on End-to-End Audiovisual Fusion

Wand, Vu, Schmidhuber. IEEE ICASSP, 2018. [doi:10.1109/ICASSP.2018.8461900](https://doi.org/10.1109/ICASSP.2018.8461900) · [arXiv:1804.11127](https://arxiv.org/abs/1804.11127)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID read sentences | Voiced speech corpora |  | ● Standard (Public corpus.) |
| M02 Teacher signal | Corpus word labels | Transcripts |  | ● Standard (Provided boundaries.) |
| M03 Train / calibrate | Per-speaker training, single or all noise levels | Supervised training |  | ● Standard (Speaker-dependent.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Corpus recordings.) |
| M05 Sensing | Face video and microphone; babble -5 to 5 dB | Camera and microphone |  | ● Standard (One noise type.) |
| M06 Decoding | Joint audio-video LSTM; gradient saliency per modality | HMM-family fusion | 63 of 92 | ▲ Ahead (Saliency new; joint network in 7 of 92; babble shift shown earlier with stream weights.) |
| M07 Runtime aids | Closed-set softmax over 51 words | Closed vocabulary |  | ● Standard (No language model.) |
| M08 Output | Isolated word labels | Words |  | ● Standard (51 classes.) |
| M09 Confirmation | None | Confirmation |  | – Not applicable (Offline study.) |
| M10 Correction | None | Correction |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus word segmentation | Corpus references |  | ● Standard (Provided labels.) |
| M12 Evaluation | Word accuracy, 13 held-out speakers, paired t-tests | Accuracy on held-out data |  | ● Standard (Clean-audio gain untested.) |
| M13 Hardware & limits | Offline | Device constraints |  | – Not applicable (No device.) |

</details>

## Verdict

At publication the headline had no shared measure: fusion reaches 86.9% word accuracy against 74.4% audio-only at -5 dB and 96.2% against 95.3% on clean audio for pre-segmented GRID words [[1]](#ref-1), while earlier GRID audio-visual results under babble decode connected sentences at 0-15 dB (92.81% at 0 dB [[2]](#ref-2)); today the authors' follow-up leads the same split on clean audio at 98.0%, with the 2018 network, rerun as its baseline, at 97.3% [[3]](#ref-3). The changed component is the fusion network and the measurement of its reliance on each modality; one jointly trained network is standard, used by 7 of 92 earlier audio-visual recognizers, among them [[4]](#ref-4) and [[5]](#ref-5) (Appendix). Measuring that reliance post hoc, by input-gradient saliency in a network without explicit stream weights, is ahead by design: none of the 92 earlier studies did so (Appendix), although stream-weight systems had already shown that babble shifts the best weighting toward video [[2]](#ref-2). The adaptation claim outruns its evidence: in the network trained on all noise levels, audio saliency also rises at -5 dB (Table 4), and babble is always a trained noise; the clean-audio gain carries no significance mark (Table 3).

## Against the field, component by component

### M06 Processing: joint audio-video network and per-modality saliency

**Usual approach:** Of 92 earlier audio-visual recognizers (Appendix), 63 fuse the streams inside HMM-family models, mostly with stream weights, 14 train neural streams separately before fusing, and 7 train one network over both streams [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5); none measures how much a trained joint recognizer relies on each modality (Appendix).

**State of the art:** On this split, two-step trainable fusion (2020) reaches 98.0% with clean-audio training and test against 96.2% here; no later result uses babble training [[3]](#ref-3) [later]. [Later] reliance studies mostly remove or mask one modality at inference [[8]](#ref-8), [[9]](#ref-9); the broadest (2026) gives Shapley audio shares for six recognizers on LRS3, 63-73% on clean audio and 39-46% at -10 dB for most models [[10]](#ref-10).

The fusion design is not new. Petridis et al. trained an audio-visual network end-to-end from mouth images and spectrograms under NOISEX babble eight months earlier<!--calc--> (Sec. 5.2 of [[5]](#ref-5)), and WLAS trained one network on audio-only, lips-only and audio-visual inputs because "the audio signal dominates" (Sec. 3.3 of [[4]](#ref-4)). Section 2 of the paper cites none of the 7 jointly trained recognizers (Appendix). The layer search confirms, as the authors note, Meutzner et al.'s earlier observation that input-level fusion is substantially worse than fusion after modality-specific layers (Sec. 4.2).

The effect itself was known: on GRID with NOISEX babble, the grid-searched audio-to-video weight ratio of a turbo decoder falls from 4.00 on clean audio to 0.06 at 0 dB (Table 1 of [[2]](#ref-2)), and MLPs had estimated such weights from reliability measures [[11]](#ref-11). What is new is measuring it inside a jointly trained network with no weights to read: WLAS noted audio dominance only informally, and neither it nor Petridis et al. attributes the joint model's output to a modality (Sec. 3.3 of [[4]](#ref-4); Sec. 5 of [[5]](#ref-5)). The video-saliency rise from each noise level to the next is significant over 13 evaluation speakers (Table 4). Verdict: ahead, by design, since such a measurement replaces stream weights as the view into a joint recognizer; the joint fusion is standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Corpus word labels | Transcripts | – | standard |
| M03 Training and adaptation | Per-speaker training, single or all noise levels | Supervised training | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face video and microphone; babble -5 to 5 dB | Camera and microphone | – | standard |
| M06 Processing and decoding | Joint audio-video LSTM; gradient saliency per modality | HMM-family fusion (63) | 98.0%, clean-audio training and test, 13 evaluation speakers [[3]](#ref-3); no later result with babble training | ahead |
| M07 Lexicon and LM | Closed-set softmax over 51 words | Closed vocabulary | – | standard |
| M08 Output | Isolated word labels | Words | – | standard |
| M09 Confirmation | None | Confirmation | – | not applicable |
| M10 Correction | None | Correction | – | not applicable |
| M11 Reference construction | Corpus word segmentation | Corpus references | – | standard |
| M12 Evaluation | Word accuracy, 13 held-out speakers, paired t-tests | Accuracy on held-out data | – | standard |
| M13 Device and cost | Offline | Device constraints | – | not applicable |

## Where the claims outrun the evidence

- **Adaptation inside one network.** The single-level columns of Table 4 compare four separately trained networks. In the all-level network, the direct test of adaptation, video saliency rises significantly at every step (5.37 to 6.27), while audio saliency is flat to 0 dB (1.87, 1.89, 1.88) and then also rises (2.05), so the video-to-audio ratio moves only from 2.87 to 3.06<!--calc--> (Table 4). The authors state that the acoustic saliencies behave differently (Sec. 5) and gave no consistent result (Sec. 6), yet Sec. 1 claims the network adjusts "the relevance of the different input modalities".
- **One trained noise.** Babble at -5, 0 and 5 dB is the sole noise and is present in training at every tested level (Sec. 3). Trained on clean audio, the same design reaches 63.1% on untrained noises against 85.8% for fixed-weight late fusion (Table 1 of [[3]](#ref-3)) [later]; the authors call for other noise types (Sec. 6).
- **Clean audio.** Fusion gains 0.9 points on clean audio (95.3% to 96.2%) and 0.6 points in the all-level system (93.8% to 94.4%), smaller than the spread across speakers and without a significance mark (Table 3)<!--calc-->. The all-level fusion network trails the clean-trained audio-only recognizer on clean audio (94.4% against 95.3%, Table 3).
- **Saliency scale.** Saliencies sum over 27 log Mel bands against 3,200 pixels<!--calc--> (Sec. 5), so only trends within a modality can be read.

## What the field needs next

- M06: one network tested on unseen noises and SNRs, with saliency and removal of each modality side by side.
- M06: saliency normalised per input dimension, so that an audio share can be compared with later Shapley shares [[10]](#ref-10).
- M03: modality-dropout training, and late fusion with babble in training, against the joint network on the same split.

## Questions for the authors

- How many training runs per speaker underlie Table 3, and is the clean-audio gain significant under the same paired test?
- Was the all-level network tested at SNRs outside -5 to 5 dB?

## Appendix: literature search

**M06, avsr-modality-contribution-analysis.** Inclusion rule: audio-visual speech recognizers (audio plus lip or face video, recognising words, phones or text) first public before 2017-10, from one filtered population (title or study summary names audio-visual speech recognition; surveys, datasets without a new recognizer, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by title), plus the recognizers the target cites and one known end-to-end recognizer whose summary lacks the phrase. Each study is labelled by (a) its fusion and training design and (b) whether it measures post hoc how much the trained joint recognizer relies on each modality (input gradients or saliency, inference-time removal or masking, weight sweeps, attention inspection). Stream weights or reliability estimates inside the recognizer count as fusion design; comparisons of separately trained or configured systems are not a post hoc measurement; the target is excluded. Counts: M06 slot filled in 7,345 unique studies; the topic table holds 51 keyword matches (unique studies). Population: 92 prior studies included, 2 corpus papers excluded, 7 [concurrent]. Fusion design (per-study labels, confirmed): HMM-family fusion 63, neural streams trained separately or in stages 14, one joint network 7 (per-modality sub-networks 3, concatenated frame features 4), other classifiers 5, unresolved 3 (cited 1984-1994 works without source text); 6 cited studies have no source text and are labelled from their title or the target's description. Post hoc reliance measurement: 0 of 92. Keyword search of the main text of the 86 prior studies with source text for saliency, gradient attribution and modality removal wording: 3 matches, 0 uses. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) and [[11]](#ref-11) (deciding priors), [[12]](#ref-12) (earlier GRID word result of the group), [[3]](#ref-3) and [[10]](#ref-10) (state of the art). Known-item recall of the population filter: 0.5 (2 of 4); the two missed recognizers were added. The topic table's earlier search for reliance analyses recalled 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Vu, N. T., Schmidhuber, J. “Investigations on End-to-End Audiovisual Fusion.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 3041–3045. doi:[10.1109/ICASSP.2018.8461900](https://doi.org/10.1109/ICASSP.2018.8461900). arXiv:[1804.11127](https://arxiv.org/abs/1804.11127). [wiki: arxiv-1804.11127](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.11127/article.md)
2. <a id="ref-2"></a>Gergen, S., Zeiler, S., Abdelaziz, A. H., Nickel, R., Kolossa, D. “Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR.” *Interspeech*, 2016, 2135–2139. doi:[10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr) [wiki: isca-gergen16-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16-streamw/article.md)
3. <a id="ref-3"></a>Wand, M., Schmidhuber, J. “Fusion Architectures for Word-Based Audiovisual Speech Recognition.” *Interspeech*, 2020, 3491–3495. doi:[10.21437/Interspeech.2020-2117](https://doi.org/10.21437/Interspeech.2020-2117). [later] [wiki: isca-wand20-fusionarch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20-fusionarch/article.md) [wiki: isca-wand20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20_interspeech/article.md)
4. <a id="ref-4"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444–3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
5. <a id="ref-5"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Audiovisual Fusion with LSTMs.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017, 36–40. doi:[10.21437/AVSP.2017-8](https://doi.org/10.21437/AVSP.2017-8). arXiv:[1709.04343](https://arxiv.org/abs/1709.04343). [wiki: arxiv-1709.04343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.04343/article.md) [wiki: isca-petridis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis17_avsp/article.md)
6. <a id="ref-6"></a>Sanabria, R., Metze, F., De La Torre, F. “Robust End-to-End Deep Audiovisual Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1611.06986](https://arxiv.org/abs/1611.06986). [wiki: arxiv-1611.06986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.06986/article.md)
7. <a id="ref-7"></a>Tian, C., Ji, W. “Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading.” *arXiv preprint*, 2017. arXiv:[1701.04224](https://arxiv.org/abs/1701.04224). [wiki: arxiv-1701.04224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.04224/article.md)
8. <a id="ref-8"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27445–27455. arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). [later] [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
9. <a id="ref-9"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
10. <a id="ref-10"></a>Cappellazzo, U., Petridis, S., Pantic, M. “Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2603.12046](https://arxiv.org/abs/2603.12046). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dr-shap-av-decoding-relative-modality-contributions-via-shapley-attribution-in-audio-visual-speech-r) [wiki: arxiv-2603-12046-drshapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-12046-drshapav/article.md) [wiki: arxiv-2603.12046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.12046/article.md)
11. <a id="ref-11"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech*, 2014, 1144–1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md)
12. <a id="ref-12"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115–6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/avsr-modality-contribution-analysis.csv`](../../components/M06/avsr-modality-contribution-analysis.csv): M06 topic "avsr-modality-contribution-analysis", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 4, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.
- [Deep Word Embeddings for Visual Speech Recognition](../deep-word-embeddings-for-visual-speech-recognition/) (2018). Best LRW lip reading of late 2017 without word boundaries (84.33%, 1.36 points over the prior best); its 88.08% needs boundaries given at test. First to enrol unseen words from examples.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
