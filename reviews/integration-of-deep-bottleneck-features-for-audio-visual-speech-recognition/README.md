# Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition

Hiroshi Ninomiya, Norihide Kitaoka, Satoshi Tamura, Yurie Iribe, Kazuya Takeda. Interspeech 2015, 563-567. [doi:10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Japanese connected digits | Read speech |  | ● Standard (CENSREC-1-AV, 42 training speakers.) |
| M02 Teacher signal | HMM-state targets, 179 states | Aligned frame labels |  | ● Standard (Alignment source for the visual network not stated.) |
| M03 Train / calibrate | Multi-condition training (car, music noise) | Per-corpus training |  | ● Standard (Multi-condition sets are standard in CENSREC-1 and AURORA-2J audio ASR.) |
| M04 Use-time act | Pre-recorded utterances, offline | Offline corpus input |  | ● Standard (Offline.) |
| M05 Sensing | Microphone; 81 x 55 grayscale lip images | Microphone and camera |  | ● Standard (Corpus capture.) |
| M06 Decoding | HMM-state bottleneck features per stream, two-stream HMM, weights 0.8/0.2 | Weighted multi-stream HMM, of 82 prior AVSR | 42 of 82 | ● Standard (Deep features in a multi-stream HMM prior; no hand-crafted multi-stream baseline.) |
| M07 Runtime aids | Ten digits; grammar and LM not stated | Closed vocabulary |  | ● Standard (Digit HMMs, silence and short-pause models.) |
| M08 Output | Digit strings | Words or digits |  | ● Standard (WER.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | Corpus digit transcripts | Corpus references |  | ● Standard (Zero read as zero or maru.) |
| M12 Evaluation | Weights best over test sets; trained noise types; no spread | Stated SNRs, of 82 prior AVSR | 65 of 82 | ▼ Behind (Held-out set named in 14 of 82; three read priors tune off the test data.) |
| M13 Hardware & limits | Laboratory corpus; no runtime | Rarely reported |  | ● Standard (Offline.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): HMM-state bottleneck features in each stream, joined by a two-stream GMM-HMM. M06 is standard: learned deep features in a multi-stream HMM are Noda et al.'s design [[2]](#ref-2) (1 of 82 prior AVSR decoders on reading, Appendix), speech-unit bottleneck features appear in [concurrent] AVSR work [[3]](#ref-3), and the gain rests on one corpus with no spread reported. The 68.7% headline is against a multi-condition MFCC system at 60.3% WER (Table 4), far weaker than the corpus's clean-trained audio-only HMM, which averages about 5% and 10% WER on its city and expressway sets (<!--calc-->averaging differs) [[4]](#ref-4); the run that isolates the features, a multi-stream HMM on MFCC and eigenface streams as in that baseline, is missing. One weight pair, 0.8/0.2, is chosen on the test sets (Sec. 5), so evaluation (M12) is behind priors that tune weights off the test data [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). No row of Table 6 matches a mean over the 31 test sets, and the multi-stream 18.9% exceeds both its matched 8.5% and mismatched 17.3% WER<!--calc-->.

## Against the field, component by component

### M06 Features and fusion: per-stream deep bottleneck features, multi-stream HMM

**Usual approach:** Of 82 AVSR decoders first public before 2015-03 (mention counts, Appendix), 42 name weighted multi-stream or coupled HMMs, 37 feature concatenation; 5 name learned deep features, 2 on reading [[2]](#ref-2), [[8]](#ref-8), and 1 feeds them to a multi-stream HMM [[2]](#ref-2). Of 130 prior lip-reading, VSR and AVSR decoders, 101 name hand-crafted visual features (65 PCA or eigenface) and 0 take bottleneck features from a network trained on speech units (Appendix); the nearest precedent the authors cite combines mid-level features of single-modality DBNs, not bottlenecks (Huang and Kingsbury 2013, Sec. 1). The paper adds a 40-unit HMM-state bottleneck to the eigenface and MFCC streams (Table 3).

**State of the art:** Serdyuk et al. (2022) fall from 6.1% audio-only to 2.9% audio-visual WER on LRS3 with babble at 0 dB [[9]](#ref-9) [later], 52% relative<!--calc-->, with about 90k hours of training video, open vocabulary, speaker-independent; corpus and task differ, so no gap is stated. None of the 189 [later] AVSR decoders reports CENSREC-1-AV connected-digit WER (Appendix).

Noda et al. call their deep-feature multi-stream system "a rather simple tandem approach" [[2]](#ref-2); the step here is a tandem bottleneck in both streams. [Concurrent] Takashima et al. take 30-unit bottleneck features from lip images, one speaker and 216 words [[3]](#ref-3). Against hand-crafted streams, as in the corpus baseline [[4]](#ref-4), the features are unmeasured. Single-stream concatenation is 3.2 points worse than DBAF alone (Table 5), 8.9% relative<!--calc-->, so the 51.9% gain over it measures stream separation and weighting, not the features; as the authors note, averages hide SNR crossovers (Sec. 5, Fig. 5). The 0.8 weight matches Dean et al.'s 80% [[10]](#ref-10). Verdict: standard.

### M12 Evaluation: weights chosen on the test sets, trained noise types

**Usual approach:** Of the 82 prior AVSR decoders (mention counts, Appendix), 65 name stated SNRs, 29 babble, 14 a held-out or development set and 12 run variability. The corpus defines clean training data [[4]](#ref-4); the paper trains on city, expressway and music noise (Sec. 4.1) and tests on the same types and their mixtures (Table 1).

**State of the art:** USR 2.0 (2026) reports spread over three random seeds for its low-resource LRS3 runs [[11]](#ref-11) [later]; the paper reports none.

Papandreou et al. choose the audio weight per noise level on a reserved experiment repetition [[7]](#ref-7), Potamianos and Neti on a held-out set [[5]](#ref-5), Miyajima et al. by GPD with a speaker jackknife [[6]](#ref-6). The paper sets one pair manually, "with best performance under all the test conditions" (Sec. 5), milder than the per-condition best of Noda et al. [[2]](#ref-2) and of the corpus baseline, best of 11 values [[4]](#ref-4), but still test-tuned. To its credit, corpus test speakers are disjoint from training [[4]](#ref-4), though the paper gives only speaker counts (Sec. 4.1). Verdict: behind (three read priors; best comparable, Papandreou et al., tunes on a reserved repetition).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Japanese connected digits | Read speech | – | standard |
| M02 Training-only supervision | HMM-state targets, 179 states | Aligned frame labels | – | standard |
| M03 Training and adaptation | Multi-condition training (car, music noise) | Per-corpus training | – | standard |
| M04 Use-time action | Pre-recorded utterances, offline | Offline corpus input | – | standard |
| M05 Sensors | Microphone; 81 x 55 grayscale lip images | Microphone and camera | – | standard |
| M06 Processing and decoding | HMM-state bottleneck features per stream, two-stream HMM, weights 0.8/0.2 | Weighted multi-stream HMM, of 82 prior AVSR (42) | [[9]](#ref-9) (2022): LRS3, babble 0 dB, AV 2.9% WER, 90k h | standard |
| M07 Lexicon and LM | Ten digits; grammar and LM not stated | Closed vocabulary | – | standard |
| M08 Output | Digit strings | Words or digits | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | Corpus digit transcripts | Corpus references | – | standard |
| M12 Evaluation | Weights best over test sets; trained noise types; no spread | Stated SNRs, of 82 prior AVSR (65) | [[11]](#ref-11) (2026): three seeds, low-resource runs | behind |
| M13 Device and cost | Laboratory corpus; no runtime | Rarely reported | – | standard |

## Where the claims outrun the evidence

- The authors conclude that "the most effective approach for integrating DBNFs for AVSR tasks is our proposed method" (Sec. 6): only the multi-stream system has a free parameter, set on the test sets (Sec. 5).
- The system "worked robustly under both matched and mismatched conditions" (Sec. 5): mismatched sets mix trained noise types (Sec. 4.1, Table 1); the corpus's gamma-distorted video [[4]](#ref-4) is unused.
- Table 6 against Tables 4-5: set-count means over its 19 matched and 12 mismatched sets give 11.9% multi-stream, 51.1% MFCC and 23.8% DBAF, against 18.9%, 60.3% and 36.1%<!--calc-->.

## What the field needs next

- M06: multi-stream HMMs on MFCC and eigenface streams against bottleneck streams, same weight selection, on CENSREC-1-AV.
- M06 and M12: held-out per-SNR or confidence-driven weights [[5]](#ref-5) against the fixed 0.8/0.2.
- M12: untrained noise, distorted video, seed spread.

## Questions for the authors

- How were the HMM-state targets of the visual network obtained?
- What WER does the multi-stream HMM reach with MFCC and eigenface streams at the 0.8 audio weight?
- How are the 31 test sets averaged in Tables 4-6?
- Which digit grammar or language model is used?

## Appendix: literature search

- Dating and population: target first public 2015-09 (Interspeech 2015); prior before 2015-03, [concurrent] 2015-03 to 2016-03, [later] after 2016-03. One filtered population of lip-reading, VSR and AVSR decoders named in the title or the ledger slots; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition and synthesis removed; versions merged; target excluded. Full population 619 unique studies: 130 prior, 7 [concurrent], 478 [later], 4 date unresolved. AVSR subset 273 unique studies: 82 prior, 2 [concurrent] (one same-group, on CENSREC-1-AV), 189 [later]. Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds). Same-group priors: the CENSREC-1-AV corpus and baseline [[4]](#ref-4); audio-only bottleneck work by Hayashi, Kitaoka and Takeda (target ref. 6). Same-group [concurrent]: Ukai et al. 2015 (stream-weight estimation on CENSREC-1-AV) and Tamura et al., APSIPA ASC 2015, a bottleneck-feature AVSR recognizer, listed as ref. 6 of Tamura et al. 2017. The population definition (filtered decoder population) differs from the title-pattern population of the published Noda et al. review, so counts are not comparable across the two.
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the subset classified by multi-stream or coupled HMMs with stream weights, automatic or adaptive weights, reliability- or SNR-driven weights, feature concatenation, deep multimodal networks, and learned deep features fed to a multi-stream HMM. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (82): multi-stream HMM or stream weights 42, feature concatenation 37, automatic or adaptive weighting 19, reliability- or SNR-driven weights 25, deep multimodal network 1, learned deep features 5 (2 on reading), learned deep features in a multi-stream HMM 3 (1 on reading, [[2]](#ref-2)). Also cited by the target: Huang and Kingsbury 2013 (target ref. 9). Read in full: [[2]](#ref-2), [[10]](#ref-10) (prior); [[9]](#ref-9) (state of the art). Known-item recall 1.0 (5 of 5).
- M06, deep-bottleneck-visual-features-lipreading (published table, appended). Inclusion rule: decoders of the full population classified by bottleneck features, deep autoencoder, learned deep features, a network on pixel input, hand-crafted features (PCA or eigenface, DCT, AAM), and bottleneck features from hand-crafted inputs; an autoencoder code is not a speech-unit bottleneck. Ledger counts: 975 unique studies pattern match in the published table. Prior (130): hand-crafted 101, PCA or eigenface 65, DCT 64, learned deep features 10, pixel-input network 5, bottleneck named 1 (an audio denoising autoencoder, [[2]](#ref-2)); speech-unit bottleneck features 0. AVSR subset (82 prior): bottleneck or tandem named 1, the same study. [Concurrent]: [[3]](#ref-3) (read). Known-item recall 1.0 (published table).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the AVSR subset classified by stated SNRs, babble, run variability, speaker rotation, a held-out or development set, degraded video and multi-condition training. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (82): stated SNR 65, babble 29, speaker rotation 15, held-out or development set 14, run variability 12, degraded video 23, multi-condition training 1. [Later]: 2 name CENSREC; one cites this paper, the other adds its car noise to OuluVS2 phrases. Read: [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4) (prior); [[11]](#ref-11) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ninomiya, H., Kitaoka, N., Tamura, S., Iribe, Y., Takeda, K. “Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition.” *Interspeech 2015*, 2015, 563-567. doi:[10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204). Target. [wiki: isca-ninomiya15-dbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15-dbnf/article.md) [wiki: isca-ninomiya15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15_interspeech/article.md)
2. <a id="ref-2"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42, 722-737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Prior (published online 2014-12); deciding prior for M06 (learned deep features per stream in a multi-stream HMM) and M12 (best result over all weight pairs); cited by the target (ref. [10]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
3. <a id="ref-3"></a>Takashima, Y., Kakihara, Y., Aihara, R., Takiguchi, T., Ariki, Y., Mitani, N., et al. “Audio-Visual Speech Recognition Using Convolutive Bottleneck Networks for a Person with Severe Hearing Loss.” *IPSJ Transactions on Computer Vision and Applications*, 2015, 7, 64-68. doi:[10.2197/ipsjtcva.7.64](https://doi.org/10.2197/ipsjtcva.7.64). Bottleneck features from lip-image pixels in AVSR, one speaker (M06). [concurrent]
4. <a id="ref-4"></a>Tamura, S., Miyajima, C., Kitaoka, N., Yamada, T., Tsuge, S., Takiguchi, T., et al. “CENSREC-1-AV: An Audio-Visual Corpus for Noisy Bimodal Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 2010)*, 2010, 85-88. <https://www.isca-archive.org/avsp_2010/tamura10_avsp.html> Same-group prior; corpus definition (clean training data, speaker-disjoint test) and multi-stream baseline with weights chosen per test condition (M06, M12); target ref. [20]. [wiki: isca-tamura10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10_avsp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; deciding prior for M12 (stream exponents estimated on a held-out set). [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; deciding prior for M12 (stream weights trained by GPD, speaker jackknife). [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
7. <a id="ref-7"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; deciding prior for M12 (audio weight per noise level chosen on a reserved experiment repetition). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
8. <a id="ref-8"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep Multi-Modal Learning for Audio-Visual Speech Recognition.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 2130-2134. doi:[10.1109/ICASSP.2015.7178347](https://doi.org/10.1109/ICASSP.2015.7178347). arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Prior; deep multimodal network fusion for AVSR (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-multimodal-learning-for-audio-visual-speech-recognition) [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
9. <a id="ref-9"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). State of the art for M06: LRS3 babble 0 dB, 6.1% audio-only against 2.9% audio-visual WER, about 90k hours of training video. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
10. <a id="ref-10"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.html> Prior; about 80% audio weight best on average in a multi-stream HMM (M06). [wiki: isca-dean07-mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07-mshmm/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Protocol yardstick for M12 (three random seeds). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)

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
- [`components/M06/deep-bottleneck-visual-features-lipreading.csv`](../../components/M06/deep-bottleneck-visual-features-lipreading.csv): M06 topic "deep-bottleneck-visual-features-lipreading", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 96, 7 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
