# Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement

Hang Chen, Jun Du, Yu Hu, Li-Rong Dai, Bao-Cai Yin, Chin-Hui Lee. Neural Networks 143:171-182, 2021 (arXiv preprint 2020). DOI: [10.1016/j.neunet.2021.06.003](https://doi.org/10.1016/j.neunet.2021.06.003); arXiv: [2009.09561](https://arxiv.org/abs/2009.09561)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read TIMIT sentences, voiced, simulated additive noise | Voiced speech with simulated noise |  | ● Standard (57 training speakers, 35 h of noisy pairs.) |
| M02 Teacher signal | Embedding extractor trained on 10 articulation-place classes mapped from phones | No speech-unit target on the visual stream | 30 of 37 | ● Standard (Coarse-label trend shown earlier; gain over phones 0.03-0.07 PESQ.) |
| M03 Train / calibrate | Frozen pre-trained extractor; enhancer trained on IRM with MSE | Pre-trained frozen lip front end (word-level) |  | ● Standard (Place extractor uses the enhancement training data only.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Offline.) |
| M05 Sensing | One microphone, frontal camera, 98x98 lip crop | Single microphone with lip or face video |  | ● Standard (Frontal view only.) |
| M06 Decoding | Audio and lip streams fused in a place-supervised extractor before a 1-D convolutional enhancer | Concatenation inside the enhancement network | 16 of 37 | ● Standard (Twin-HMM systems fused streams before enhancement; gain over concatenation 0.02-0.08 PESQ.) |
| M07 Runtime aids | None | None |  | – Not applicable (Enhancement; no lexicon or language model.) |
| M08 Output | Ratio mask on the noisy magnitude spectrum | Masks or spectra |  | ● Standard (Noisy phase kept.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Clean close-talk TCD-TIMIT recordings | Clean source recordings |  | ● Standard (LRS2 rejected as noisy reference.) |
| M12 Evaluation | PESQ and STOI, 2 unseen test speakers, 3 unseen noises, 5 SNRs | PESQ and STOI on simulated mixtures |  | ● Standard (No repeated runs; many gaps of 0.01-0.05 PESQ.) |
| M13 Hardware & limits | Not stated | Not stated |  | ✕ Not reported (No parameter count or runtime.) |

</details>

## Verdict

The headline has no shared measure: no earlier or later work reports on the paper's own TCD-TIMIT test (two unseen speakers, three unseen NOISEX-92 noises); against the paper's re-implementation of the usual word-level lip-reading embedding, the audio-visual embedding raises PESQ at -5 dB from 2.16 to 2.29 and STOI from 66.26% to 68.96% [[1]](#ref-1). Both changed components are standard. The articulation-place target for the visual embedding (M02) extends Wu et al.'s finding that phone targets beat words and context-independent phones beat context-dependent ones [[2]](#ref-2), and gains 0.03 to 0.07 PESQ over phones from one run each<!--calc-->. Fusing audio and video inside a phonetically supervised model before the enhancer (M06) was the design of twin-HMM enhancement [[3]](#ref-3); the neural version beats plain concatenation of the same embeddings by 0.02 to 0.08 PESQ<!--calc-->. The strongest overreach is the early-fusion conclusion (§4.5), whose middle-fusion controls use separately trained embeddings.

## Against the field, component by component

### M02 Training-only supervision: what trains the visual embedding

**Usual approach:** 30 of 37 earlier audio-visual enhancement or separation systems put no speech-unit target on the visual stream, using hand-crafted lip features or a front end learned through the enhancement loss [[4]](#ref-4), [[5]](#ref-5); 4 pre-train on word-level lip reading [[6]](#ref-6), 2 use face recognition [[7]](#ref-7) and 1 frame-level phones [[2]](#ref-2) (Appendix). The paper trains on 10 articulation-place classes mapped from phones (§2.4).

**State of the art:** None on this test set; by 2023 [later] self-supervised AV-HuBERT embeddings reached 1.40 PESQ on Mandarin speakers at -1 to -10 dB, a test this paper does not share [[8]](#ref-8).

None of the 37 earlier systems trains its visual front end on articulatory classes (Appendix); the idea has precedents. The place inventory itself comes from the senior author's earlier audio attribute detectors (refs. 48-49 of the target, Table 1). In lip reading, Saenko et al. trained lip-image classifiers only on lip features, chosen because the lips are "always visible in the image" [[9]](#ref-9); the paper's places include velar and glottal classes (Table 1). In separation, Wu et al. found CI-phone targets better than words (9.41 against 8.25 dB Si-SNR, three-speaker LRS2) and than context-dependent phones, with words on LRW and phones on LRS2, so the same domain confound [[2]](#ref-2). Phone against place on the same data: 2.14 against 2.21 PESQ at -5 dB (Table 2). Over the word embedding the gain is 0.01 to 0.05 PESQ<!--calc-->, STOI at 15 dB favours words (§4.3), and the authors concede the LRW extractor sees far more data (§4.3), so label and training domain change together. Verdict: standard.

### M06 Processing: where audio and video are fused

**Usual approach:** 16 of 37 earlier systems, and 16 of the 22 deep-learning ones, concatenate or attend audio and visual features inside the enhancement network [[6]](#ref-6), [[2]](#ref-2) (Appendix). The paper fuses them earlier, in an extractor trained on place labels (§3.2).

**State of the art:** None on this test set; the 2023 AV-HuBERT enhancer also fuses audio and video before the enhancer, self-supervised and on other data [[8]](#ref-8).

Fusing both streams in a speech-unit model before enhancement is the twin-HMM design, where a coupled audio-visual HMM picks the states that select the clean-speech statistics [[3]](#ref-3); 3 of the 37 systems do this (Appendix). MEASE beats cMEASE, the concatenation of the same separately trained embeddings, by 0.02 PESQ at -5 dB and 0.08 at 15 dB (Table 3)<!--calc-->, but its extractor is trained further with an extra recurrent stack (§3.2), adding training on one side only. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences, voiced, simulated additive noise | Voiced speech with simulated noise | – | standard |
| M02 Training-only supervision | Embedding extractor trained on 10 articulation-place classes mapped from phones | No speech-unit target on the visual stream (30) | – | standard |
| M03 Training and adaptation | Frozen pre-trained extractor; enhancer trained on IRM with MSE | Pre-trained frozen lip front end (word-level) | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | One microphone, frontal camera, 98x98 lip crop | Single microphone with lip or face video | – | standard |
| M06 Processing and decoding | Audio and lip streams fused in a place-supervised extractor before a 1-D convolutional enhancer | Concatenation inside the enhancement network (16) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Ratio mask on the noisy magnitude spectrum | Masks or spectra | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Clean close-talk TCD-TIMIT recordings | Clean source recordings | – | standard |
| M12 Evaluation | PESQ and STOI, 2 unseen test speakers, 3 unseen noises, 5 SNRs | PESQ and STOI on simulated mixtures | – | standard |
| M13 Device and cost | Not stated | Not stated | – | not reported |

## Where the claims outrun the evidence

- Early against middle fusion (§4.5, Fig. 8): every Middle-i model uses extractors "trained independently" and one shared-weight stack for both embeddings (§3.4, Eqs. 23-24), whereas MEASE's fused representation is trained on place labels, so the figure does not isolate the fusion stage.
- Complementarity by place (§4.4, Table 4): at 5 dB the visual embedding leads in Labial, Mid and High by 0.05, 0.01 and 0.03 PESQ and the audio one in the other 6 of 9 classes, by up to 0.23 in Dental (2.21 against 1.98)<!--calc-->; Labial, Mid and High favour video at 0 dB too (1.81 against 1.75 in Labial). The direction recurs, but leads of 0.01 to 0.08 from one run each and two test speakers need repeated runs or a significance test<!--calc-->.
- The premise that place correlates with lip shape rests on one speaker's lip images (Fig. 2); no extractor accuracy is reported (§2-4).
- "No additional data" (§1) holds, but the place extractor shares the enhancer's speakers and sentences while the word baseline uses LRW; the language-independence argument (§2.4) is untested.

## What the field needs next

- M02: word, phone and place extractors trained on the same data, with frame accuracy.
- M06: a middle-fusion control with the same joint place-supervised training.
- M12: more test speakers and repeated runs, so that differences of 0.01 to 0.05 PESQ can be judged.

## Questions for the authors

- What frame-level accuracy do the word, phone, place and audio-visual extractors reach on the TCD-TIMIT test speakers?
- Which data selected the best extractor checkpoint ("highest frame-level classification accuracy", §2.2)?
- How much do PESQ and STOI vary across training runs, and what values lie behind Fig. 8?

## Appendix: literature search

Population (both topics): audio-visual enhancement, separation and target-speaker extraction systems (audio plus lip or face video in, speech out) first public before 2021-04, found from titles and system records and from abstracts of camera papers (80 unique studies matched), versions merged by title. Dated against arXiv v1 (2020-09): prior before 2020-03, [concurrent] 2020-03 to 2021-03. Prior 37, [concurrent] 14, excluded 29 (perception, recognition with text output, surveys, localisation and detection). Known-item recall: 1.0 (7 of 7 such systems cited by the target and held in the collection). Cited by the target but outside the collection: Girin et al. 1995 and 2001, Fisher et al. 2001, Goecke et al. 2002, Hershey and Casey 2002, Gabbay et al. 2018 and Ideli et al. 2019 (prior), Wang et al. 2020 and Iuzzolino and Koishida 2020 ([concurrent]).

- M02 avse-visual-embedding-training-target. Inclusion rule: each prior system labelled by what trains its visual representation (hand-crafted features; a front end learned through the enhancement loss only; pre-trained face recognition; word-level lip reading; frame-level phones; articulatory or viseme classes); landmarks used only to crop the mouth do not count. Slot-filled: 0 of 37. Keyword matches, classified at the passage: no speech-unit target 30 (hand-crafted 21, enhancement loss only 9), word-level 4, face recognition 2, phone 1, articulatory classes 0. Collection-wide search for articulatory-class targets near visual wording: 48 unique studies; none an enhancement or separation system before the target; lip-reading precedent read [[9]](#ref-9). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[9]](#ref-9), [[8]](#ref-8).
- M06 avse-audio-visual-fusion-stage. Inclusion rule: same 37 prior systems, labelled by where audio and video are combined (statistical model or visual-to-audio mapping; a speech-unit recogniser whose decisions drive enhancement; concatenation or attention inside the network; visually conditioned variational model). Slot-filled: 37 of 37. Keyword matches, classified at the passage: inside the network 16, statistical or mapping 15, recogniser-driven 3, variational 3. Known-item recall: 1.0. Read: [[3]](#ref-3), [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, H., Du, J., Hu, Y., Dai, L., Yin, B., Lee, C. “Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement.” *Neural Networks*, 2021, 143, 171–182. doi:[10.1016/j.neunet.2021.06.003](https://doi.org/10.1016/j.neunet.2021.06.003). arXiv:[2009.09561](https://arxiv.org/abs/2009.09561). [wiki: arxiv-2009.09561](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.09561/article.md)
2. <a id="ref-2"></a>Wu, J., Xu, Y., Zhang, S., Chen, L., Yu, M., Xie, L., et al. “Time Domain Audio Visual Speech Separation.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 667–673. doi:[10.1109/ASRU46091.2019.9003983](https://doi.org/10.1109/ASRU46091.2019.9003983). arXiv:[1904.03760](https://arxiv.org/abs/1904.03760). [wiki: arxiv-1904.03760](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.03760/article.md)
3. <a id="ref-3"></a>Abdelaziz, A. H., Zeiler, S., Kolossa, D. “Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition.” *Interspeech*, 2013, 867–871. doi:[10.21437/Interspeech.2013-257](https://doi.org/10.21437/Interspeech.2013-257). [wiki: isca-abdelaziz13-twinhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz13-twinhmm/article.md) [wiki: isca-abdelaziz13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz13_interspeech/article.md)
4. <a id="ref-4"></a>Hou, J., Wang, S., Lai, Y., Tsao, Y., Chang, H., Wang, H. “Audio-Visual Speech Enhancement Using Multimodal Deep Convolutional Neural Networks.” *IEEE Transactions on Emerging Topics in Computational Intelligence*, 2018, 2(2), 117–128. doi:[10.1109/TETCI.2017.2784878](https://doi.org/10.1109/TETCI.2017.2784878). arXiv:[1709.00944](https://arxiv.org/abs/1709.00944). Conference version arXiv:1703.10893 [wiki: arxiv-1709.00944](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00944/article.md) [wiki: arxiv-1703.10893](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.10893/article.md)
5. <a id="ref-5"></a>Gabbay, A., Shamir, A., Peleg, S. “Visual Speech Enhancement.” *Interspeech*, 2018, 1170–1174. doi:[10.21437/Interspeech.2018-1955](https://doi.org/10.21437/Interspeech.2018-1955). arXiv:[1711.08789](https://arxiv.org/abs/1711.08789). [wiki: arxiv-1711.08789](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1711.08789/article.md) [wiki: isca-gabbay18-visualenhance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabbay18-visualenhance/article.md) [wiki: isca-gabbay18_vispeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabbay18_vispeech/article.md) [wiki: isca-gabbay18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabbay18_interspeech/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “The Conversation: Deep Audio-Visual Speech Enhancement.” *Interspeech*, 2018, 3244–3248. doi:[10.21437/Interspeech.2018-1400](https://doi.org/10.21437/Interspeech.2018-1400). arXiv:[1804.04121](https://arxiv.org/abs/1804.04121). [wiki: arxiv-1804.04121](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.04121/article.md) [wiki: isca-afouras18-conversation](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18-conversation/article.md)
7. <a id="ref-7"></a>Ephrat, A., Mosseri, I., Lang, O., Dekel, T., Wilson, K., Hassidim, A., et al. “Looking to Listen at the Cocktail Party: A Speaker-Independent Audio-Visual Model for Speech Separation.” *ACM Transactions on Graphics*, 2018, 37(4). doi:[10.1145/3197517.3201357](https://doi.org/10.1145/3197517.3201357). arXiv:[1804.03619](https://arxiv.org/abs/1804.03619). [wiki: arxiv-1804.03619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.03619/article.md)
8. <a id="ref-8"></a>Chern, I., Hung, K., Chen, Y., Hussain, T., Gogate, M., Hussain, A., et al. “Audio-Visual Speech Enhancement and Separation by Utilizing Multi-Modal Self-Supervised Embeddings.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2023. doi:[10.1109/ICASSPW59220.2023.10193049](https://doi.org/10.1109/ICASSPW59220.2023.10193049). arXiv:[2210.17456](https://arxiv.org/abs/2210.17456). [later] [wiki: arxiv-2210.17456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.17456/article.md)
9. <a id="ref-9"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Multistream Articulatory Feature-Based Models for Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2009, 31(9), 1700–1707. doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303). [wiki: rs-19574628-saenko](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-19574628-saenko/article.md)
10. <a id="ref-10"></a>Inan, B., Cernak, M., Grabner, H., Peic Tukuljac, H., Pena, R. C. G., Ricaud, B. “Evaluating Audiovisual Source Separation in the Context of Video Conferencing.” *Interspeech*, 2019, 4579–4583. doi:[10.21437/Interspeech.2019-2671](https://doi.org/10.21437/Interspeech.2019-2671). [wiki: isca-inan19-avsepeval](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inan19-avsepeval/article.md) [wiki: isca-inan19](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inan19/article.md)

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
- [`components/M02/avse-visual-embedding-training-target.csv`](../../components/M02/avse-visual-embedding-training-target.csv): M02 topic "avse-visual-embedding-training-target", every candidate paper with its decision (0 slot-filled, 80 pattern match, usual design in 30, 6 read in full)
- [`components/M06/avse-audio-visual-fusion-stage.csv`](../../components/M06/avse-audio-visual-fusion-stage.csv): M06 topic "avse-audio-visual-fusion-stage", every candidate paper with its decision (37 slot-filled, 80 pattern match, usual design in 16, 4 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
