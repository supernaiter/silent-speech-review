# Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion

Matthijs Van keirsbilck, Bert Moons, Marian Verhelst. arXiv preprint (technical report), 2018. [arXiv:1803.04840](https://arxiv.org/abs/1803.04840)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences, TIMIT and 3 TCD-TIMIT lipspeakers | Voiced read speech |  | ● Standard |
| M02 Teacher signal | Forced-aligned frame phone labels | Transcripts |  | ● Standard |
| M03 Train / calibrate | Separate pretraining, joint fine-tuning; attention net retrained on noisy audio | Joint training |  | ● Standard |
| M04 Use-time act | Voiced, offline; white noise 40 to 0 dB | Voiced, offline, added noise |  | ● Standard |
| M05 Sensing | Microphone MFCCs; 120x120 mouth crops | Microphone plus mouth video |  | ● Standard |
| M06 Decoding | Attention network weighting concatenated audio and video features | Concatenation or stream weights |  | ● Standard (Confidence-driven weighting predates it; gain shown once without matched noise training.) |
| M07 Runtime aids | None | Language model in decoding |  | ● Standard |
| M08 Output | Phone label per reference segment | Phone or word sequence |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Forced-aligned reference segments | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Midpoint-frame accuracy per reference segment vs an HMM baseline | Sequence decoding scored by error rate; segment classification with reference boundaries as a simplified setting |  | ● Standard (Protocol differs from that of the HMM baseline it is compared with.) |
| M13 Hardware & limits | FLOPs and MB per architecture against accuracy | No FLOPs reported | 132 of 132 | ▲ Ahead (No FLOP count in 132 earlier decoders (keyword matches).) |

</details>

## Verdict

The headline has no shared measure: 75.70% phone accuracy with clean audio and 58.55% at 0 dB white noise on the TCD-TIMIT lipspeakers score the midpoint frame of each force-aligned reference phone segment, while the 59% and 44% it beats come from the corpus paper's HMM baseline [[1]](#ref-1), [[2]](#ref-2), which the paper does not show was scored on the same segments, so the "over 14 percentage points" claim is not shown to rank the system<!--calc-->. The component that leads its field is cost accounting (M13): FLOPs and model size tabulated against accuracy for every candidate network, which none of 132 earlier lip-reading and AVSR decoders reports (Appendix). The attention fusion (M06) weights learned features inside the network beyond confidence-driven weighting [[3]](#ref-3), [[4]](#ref-4), but rates standard because its gain is shown once, on one corpus and one noise type. That 16.5-point gain at 0 dB over plain concatenation<!--calc--> is not matched for training, since only the attention network is described as retrained with noisy audio (§5). What stands is a careful cost-accuracy sweep.

## Against the field, component by component

### M13 Inference cost: FLOPs and memory against accuracy

**Usual approach:** none of 132 earlier lip-reading and AVSR decoders names a FLOP or multiply-add count; one gives a front-end parameter count [[5]](#ref-5) and two time a recogniser on named hardware [[6]](#ref-6), [[7]](#ref-7) (Appendix). The paper tabulates FLOP and MB for every candidate network (Tables 1-3), accounting it takes from embedded audio recognition (its reference 21).

**State of the art:** [later] work times recognisers on devices: an audio-visual recogniser processes 1.2 s of video in 0.7 s on a mobile device with an Intel i7 (2023) [[8]](#ref-8), and a lip-reading encoder is timed on an RTX 3090Ti GPU (2025) [[9]](#ref-9). The paper times no device (Tables 1-3).

VGG13 costs 4.14e9 FLOP per image and 485.77 MB for 41.91% phone accuracy, against 1.05e9 FLOP, 27.39 MB and 39.90% for the small CNN of Chung et al. (Table 2), and a deeper audio network gains about one point (82.04% against 80.98%) for six times the cost (§3). Such accounting reaches lip reading in 2019, in [later] models [[10]](#ref-10), [[11]](#ref-11). Verdict: ahead by design, repeated over the TIMIT sweep, three CNN front ends and the four systems of Table 3. The authors concede that their best system needs more than the HMM baseline (§6). Table 3 gives 30 x 1.12e9 FLOP per second, 3.4e10<!--calc-->, while §6 states 30e9.

### M06 Fusion: attention weights over audio and visual features

**Usual approach:** earlier audio-visual decoders concatenate features or weight streams in multi-stream HMMs; the reliability line sets per-frame stream weights from confidence measures, by fitted exponents [[3]](#ref-3) or a trained MLP [[4]](#ref-4), and WLAS attends to each stream separately [[12]](#ref-12) (Appendix). The paper maps both subnetworks' outputs to a weight vector over the concatenated features (§5, Fig. 7).

**State of the art:** on LRS3 with babble noise at 0 dB, a [later] comparison (2024) lists 1.9% WER at best, and 2.9% against 6.1% audio-only for the best pair [[13]](#ref-13); word error on another corpus gives no gap to this paper.

The idea, weighting each stream by how certain it is (§5), comes from the reliability line, but those priors weight HMM stream likelihoods with scalar exponents set from hand-designed measures, the MLP trained on oracle weights [[4]](#ref-4). Weighting learned features inside a network trained on the task loss has no read prior (Appendix); the [concurrent] end-to-end fusion studies leave weighting implicit [[14]](#ref-14), [[15]](#ref-15), and modality attention returns [later] [[16]](#ref-16). Verdict: standard, because the gain is shown once, on one corpus and one noise type, without matched noise training.

Without attention the fused network scores 42.03% at 0 dB, below the 51.02% of video alone; with attention 58.55% (Table 3). Only the attention network is described as retrained "with varying levels of additive white noise" (§5). Against video alone the gain is 7.5 points at 0 dB<!--calc-->; against concatenation it loses 0.49 points at 40 dB<!--calc--> (Table 3, where Fig. 6 shows 76.16 for 76.19).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, TIMIT and 3 TCD-TIMIT lipspeakers | Voiced read speech | – | standard |
| M02 Training-only supervision | Forced-aligned frame phone labels | Transcripts | – | standard |
| M03 Training and adaptation | Separate pretraining, joint fine-tuning; attention net retrained on noisy audio | Joint training | – | standard |
| M04 Use-time action | Voiced, offline; white noise 40 to 0 dB | Voiced, offline, added noise | – | standard |
| M05 Sensors | Microphone MFCCs; 120x120 mouth crops | Microphone plus mouth video | – | standard |
| M06 Processing and decoding | Attention network weighting concatenated audio and video features | Concatenation or stream weights | – | standard |
| M07 Lexicon and LM | None | Language model in decoding | – | standard |
| M08 Output | Phone label per reference segment | Phone or word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned reference segments | Corpus transcripts | – | standard |
| M12 Evaluation | Midpoint-frame accuracy per reference segment vs an HMM baseline | Sequence decoding scored by error rate; segment classification with reference boundaries as a simplified setting | – | standard |
| M13 Device and cost | FLOPs and MB per architecture against accuracy | No FLOPs reported (132) | – | ahead |

## Where the claims outrun the evidence

- **Scoring (M12).** The paper takes "the top phoneme prediction" at the middle frame of each force-aligned interval, with "no extra decoding step", chosen "for more direct comparison of network performance" (§3); the video branch sees only each interval's midpoint frame (§4). Boundaries come from the reference transcript (§3), so insertions and deletions cannot occur<!--calc-->. The authors themselves call the TCD-TIMIT visual baseline HMM-based "classification" (§4), but an HMM recogniser decodes sequences, and the paper does not state that the 59% and 44% were scored on the same segments (Table 3); "over 14 percentage points" (Abstract) and "up to 16%" (§6) are therefore not shown to compare one measurement<!--calc-->.

## What the field needs next

- M12: decode phone sequences without reference boundaries and report phone error on held-out speakers.
- M06: train concatenation and attention on the same noisy data and test on unseen noise types, against reliability-driven weighting [[4]](#ref-4).
- M13: time the selected networks on an embedded processor.

## Questions for the authors

- How were the three lipspeakers split, and how many test segments are there?
- Was the network without attention also retrained with noisy audio?
- Was the 59% and 44% baseline scored on the same segments, with insertions counted?

## Appendix: literature search

- Dating: target first public 2018-03 (arXiv v1, 13 March 2018; no later version); prior before 2017-09, [concurrent] 2017-09 to 2018-09, [later] after 2018-09. Month from the arXiv id or venue, ISCA papers dated September of their year; the ICASSP 2016 viseme paper posted to arXiv in 2017-10 is counted as prior.
- Population: one shared lip-reading population of 610 unique decoders (surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; non-decoders excluded; versions merged by title and key; target excluded): 132 prior, 34 [concurrent], 442 [later], 2 date unresolved.
- M13, lipreading-compute-cost-reporting (topic table, appended). Inclusion rule: decoders of the shared population labelled per study by what their main text reports about inference cost for their own recogniser (FLOP or multiply-add count, parameter count or model size, timing on named hardware); AAM parameter counts and related-work mentions do not count. Counts: 6,075 unique studies slot filled for M13; topic table 238 unique studies by keyword matches. Keyword matches over the main text (FLOP, FLOPs, MAC, multiply-add, multiply-accumulate), with the parameter, memory and timing matches checked, 132 prior: FLOP count 0; parameter count of the recogniser 1 [[5]](#ref-5); model size 0; timed on named hardware 2 [[6]](#ref-6), [[7]](#ref-7); accuracy against compute and memory across architectures 0. Usual design, no FLOP count: 132 of 132 (terms such as operations per second, MIPS, computational complexity or real-time factor not covered). Such accounting was established in embedded audio recognition, the target's reference 21. [concurrent] 34: FLOP count 0, parameter counts 3, timing 1. Known-item recall: 3 of 3 lip-reading decoders cited by the target and present in the collection are in the population (1.0). Read at the matching passage: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); [later] cost reports also cited: [[10]](#ref-10), [[11]](#ref-11), [[9]](#ref-9).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR decoders of the shared population (title or record names audio-visual, audiovisual, AVSR, bimodal or multimodal speech), labelled by stream combination: feature concatenation; one decoder attention per modality; fixed or tuned stream weights; per-frame weights from estimated reliability, by rule or trained network; a trained network weighting the streams' learned features from those features. Weights tuned per noise condition count as fixed. Counts: 7,345 unique studies slot filled for M06; topic table 349 unique AVSR studies by keyword matches; population 308 unique AVSR decoders, 81 prior and 10 [concurrent]. No prior decoder's main text names modality attention or attention over the streams; the stream-weight matches were checked against the deciding priors. Deciding priors read: [[4]](#ref-4) (trained MLP from reliability measures to per-frame weights), [[12]](#ref-12) (dual attention); reliability-rule prior [[3]](#ref-3). Known-item recall: 1 of 1 AVSR decoder cited by the target and present in the collection is in the population (1.0). State of the art read at Table 3 of [[13]](#ref-13): best entry 1.9% WER; best with an audio-only pair 2.9% against 6.1%.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Van keirsbilck, M., Moons, B., Verhelst, M. “Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion.” *arXiv preprint (technical report)*, 2018. arXiv:[1803.04840](https://arxiv.org/abs/1803.04840). Target; arXiv v1 is the only version. [wiki: arxiv-1803.04840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04840/article.md)
2. <a id="ref-2"></a>Harte, N., Gillen, E. “TCD-TIMIT: An Audio-Visual Corpus of Continuous Speech.” *IEEE Transactions on Multimedia*, 2015, 17(5), 603-615. doi:[10.1109/TMM.2015.2407694](https://doi.org/10.1109/TMM.2015.2407694). Prior; corpus and HMM baselines the target compares against (its reference 9).
3. <a id="ref-3"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; per-frame stream weights from confidence estimates. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
4. <a id="ref-4"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech*, 2014, 1144–1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior; MLP maps reliability measures to frame-dependent stream weights. [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; front-end parameter count. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
6. <a id="ref-6"></a>Kolossa, D., Chong, J., Zeiler, S., Keutzer, K. “Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data.” *Interspeech 2010*, 2010, 2698-2701. doi:[10.21437/Interspeech.2010-715](https://doi.org/10.21437/Interspeech.2010-715). Prior; audio-visual recogniser timed on CPU and GPU. [wiki: isca-kolossa10-manychmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa10-manychmm/article.md)
7. <a id="ref-7"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; lip-reading system timed on a laptop. [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
8. <a id="ref-8"></a>Ryumin, D., Ivanko, D., Ryumina, E. “Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices.” *Sensors*, 2023, 23(4), 2284. doi:[10.3390/s23042284](https://doi.org/10.3390/s23042284). AVSR timed on mobile devices. [later] [wiki: doi-10.3390-s23042284](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042284/article.md) [wiki: pmc-9967234-mobavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobavsr/article.md) [wiki: pmc-9967234-mobileav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobileav/article.md) [wiki: pmc-9967234-mobileavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobileavsr/article.md)
9. <a id="ref-9"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Lip-reading encoder timed on a GPU. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
10. <a id="ref-10"></a>Shrivastava, N., Saxena, A., Kumar, Y., Shah, R. R., Stent, A., Mahata, D., et al. “MobiVSR: Efficient and Light-Weight Neural Network for Visual Speech Recognition on Mobile Devices.” *Interspeech 2019*, 2019, 2753-2757. doi:[10.21437/Interspeech.2019-3273](https://doi.org/10.21437/Interspeech.2019-3273). arXiv:[1905.03968](https://arxiv.org/abs/1905.03968). Lightweight lip reader timed on a CPU. [later] [wiki: arxiv-1905.03968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.03968/article.md) [wiki: isca-shrivastava19-mobivsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19-mobivsr/article.md) [wiki: isca-shrivastava19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19_interspeech/article.md)
11. <a id="ref-11"></a>Koumparoulis, A., Potamianos, G. “MobiLipNet: Resource-Efficient Deep Learning Based Lipreading.” *Interspeech 2019*, 2019, 2763-2767. doi:[10.21437/Interspeech.2019-2618](https://doi.org/10.21437/Interspeech.2019-2618). Resource-efficient lip reader. [later] [wiki: isca-koumparoulis19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19_interspeech/article.md) [wiki: isca-koumparoulis19-mobilipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19-mobilipnet/article.md)
12. <a id="ref-12"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; WLAS, dual attention over video and audio (target reference 7). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
13. <a id="ref-13"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Table 3 lists noisy LRS3 results. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
14. <a id="ref-14"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). End-to-end audio-visual recognition with BLSTM fusion. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
15. <a id="ref-15"></a>Wand, M., Vu, N. T., Schmidhuber, J. “Investigations on End-to-End Audiovisual Fusion.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 3041–3045. doi:[10.1109/ICASSP.2018.8461900](https://doi.org/10.1109/ICASSP.2018.8461900). arXiv:[1804.11127](https://arxiv.org/abs/1804.11127). End-to-end audio-visual fusion. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/investigations-on-end-to-end-audiovisual-fusion) [wiki: arxiv-1804.11127](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.11127/article.md)
16. <a id="ref-16"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-End Audio-visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). Modality attention for end-to-end AVSR. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M13/lipreading-compute-cost-reporting.csv`](../../components/M13/lipreading-compute-cost-reporting.csv): M13 topic "lipreading-compute-cost-reporting", every candidate paper with its decision (6075 slot-filled, 238 pattern match, usual design in 3, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Audio-visual speech-processing system for Polish applicable to human-computer interaction](../audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction/) (2018). Level with the author's own uncited 2015 result on the same corpus: 79% of Polish phrases at 0 dB against 76%, but the audio-only baseline differs and the fusion ranking has no spread.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Can DNNs Learn to Lipread Full Sentences?](../can-dnns-learn-to-lipread-full-sentences/) (2018). Highest reported speaker-dependent TCD-TIMIT viseme accuracy (66.27% vs 46.61%), on its own viseme map; a decoder given no video already scores 45.87%.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
