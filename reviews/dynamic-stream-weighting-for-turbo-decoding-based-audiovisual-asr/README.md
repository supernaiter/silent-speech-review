# Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR

Sebastian Gergen, Steffen Zeiler, Ahmed Hussen Abdelaziz, Robert Nickel, Dorothea Kolossa. Interspeech 2016. [doi:10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID subset, 90/5/5 split | Public AV corpus |  | ● Standard (No new data.) |
| M02 Teacher signal | Word labels; transcript also drives the weight search | Transcripts or labels |  | ● Standard (Oracle weights use the reference transcript.) |
| M03 Train / calibrate | Speaker-dependent word HMMs | Speaker-dependent HMMs on GRID |  | ● Standard (Same lineage as the CHMM baseline.) |
| M04 Use-time act | Voiced read sentences, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone; frontal camera, mouth DCT; clean video | Mouth region of interest |  | ● Standard (Only the audio is degraded.) |
| M06 Decoding | Per-frame, per-iteration oracle audio and video weights for turbo decoding, chosen by a boosted-MMI-style cost | Stream-weighted multi-stream or coupled HMM, among 81 prior | 45 of 81 | ● Standard (Oracle bound only; dynamic weights and discriminative weight criteria are prior designs.) |
| M07 Runtime aids | GRID grammar, 51 words | Closed small vocabulary |  | ● Standard (Unchanged.) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Development-set oracle bounds, nine noise conditions | Held-out test set at stated SNRs |  | ● Standard (Departs from held-out testing, as the authors state; both oracle comparators share the same development set, so the oracle comparison is internally matched; no significance test.) |
| M13 Hardware & limits | Not reported; 4 turbo iterations | – |  | ✕ Not reported (No runtime, cost or device reported.) |

</details>

## Verdict

The headline 96.06% average word accuracy on noisy GRID [[1]](#ref-1) is an oracle bound with no shared measure: the weights are chosen with the reference transcript on the development set, and it sits 1.83 points above the oracle-weighted coupled-HMM bound of 94.23% re-run in the paper (Table 2)<!--calc-->, while the group's 2014 conference result with MLP-estimated weights on the same corpus, noise types and levels was 90.45% on a test set [[2]](#ref-2); no later study in the Appendix population reports a blind turbo-decoder estimator under this protocol, and on LRS2 a learned fusion network has since beaten oracle dynamic weights, 13.75% against 17.10% average WER [[3]](#ref-3), [[4]](#ref-4). The paper changes one component, the fusion weights inside turbo decoding (M06), and that change is standard: dynamic and discriminatively estimated stream weights, oracle dynamic weights and weights freed from the sum-to-one constraint all appear in earlier AVSR work (Appendix). The authors say the method is not applicable directly to recognition (§6), so the result stands as a bound. Its lead over dynamically weighted coupled HMMs is confounded by more free weights per frame and a discriminative rather than likelihood criterion on the turbo side (§3, §4).

## Against the field, component by component

### M06 Fusion: dynamic stream weights for turbo decoding

**Usual approach:** before 2016-03, 45 of 81 AVSR decoders name stream-weighted multi-stream or coupled HMMs, 21 name dynamic, estimated or learned weights, and none in this population names turbo or iterative decoding, although the target cites four earlier or [concurrent] turbo-decoding AVSR works (Appendix); weights are usually one exponent per stream that sums to one, set per noise condition, per model or per frame [[5]](#ref-5), [[2]](#ref-2). The paper keeps the turbo decoder of the earlier literature [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) and replaces its fixed exponents with two per-frame, per-iteration oracle exponents chosen by a boosted-MMI-style cost over the oracle path and 15 confusion paths (§3.2, §4).

**State of the art:** the best later evidence dates from 2021: on LRS2 under additive noise a learned fusion network beat oracle dynamic weights on average, 16.09% against 17.10% WER with 27.83% audio only [[3]](#ref-3), and with reliability inputs it reaches 13.75% [[4]](#ref-4), so oracle exponents bound only exponent weighting, not fusion. A [concurrent] same-group DNN recogniser already used dynamic stream reliability estimates [[10]](#ref-10). The co-author's 2017 turbo decoder returns to grid-searched weights per iteration [[11]](#ref-11); no later work reports this GRID protocol.

Each ingredient has a prior: MCE-trained stream weights [[5]](#ref-5); oracle frame-wise weights as estimator targets, the paper's announced next step (§6), already trained into an MLP for coupled-HMM AVSR on GRID with babble and white noise at 0 to 15 dB [[2]](#ref-2). Weights freed from the sum-to-one constraint, presented as the conceptual difference of turbo weighting (§2.3), were studied for multi-stream HMMs a year earlier [[12]](#ref-12).

Within its frame the evidence is consistent: for turbo decoding, oracle dynamic weights beat fixed weights in all nine conditions (Table 3), from 93.22% to 96.06%, removing 41.9% of the remaining errors<!--calc-->; with coupled HMMs the step is 92.33% to 94.23% (Table 2), 24.8%<!--calc-->. What decides its worth is the prior: on the same corpus, noise types and levels (different audio front end; test rather than development set) the 2014 MLP estimator reached 0.9045 against 0.9052 for oracle fixed and 0.9345 for oracle dynamic weights [[2]](#ref-2), falling short even of oracle fixed weights<!--calc-->; the group's 2015 journal follow-up [[13]](#ref-13) is the fuller test of blind estimation. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID subset, 90/5/5 split | Public AV corpus | – | standard |
| M02 Training-only supervision | Word labels; transcript also drives the weight search | Transcripts or labels | – | standard |
| M03 Training and adaptation | Speaker-dependent word HMMs | Speaker-dependent HMMs on GRID | – | standard |
| M04 Use-time action | Voiced read sentences, offline | Voiced speech | – | standard |
| M05 Sensors | Microphone; frontal camera, mouth DCT; clean video | Mouth region of interest | – | standard |
| M06 Processing and decoding | Per-frame, per-iteration oracle audio and video weights for turbo decoding, chosen by a boosted-MMI-style cost | Stream-weighted multi-stream or coupled HMM, among 81 prior (45) | – | standard |
| M07 Lexicon and LM | GRID grammar, 51 words | Closed small vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Development-set oracle bounds, nine noise conditions | Held-out test set at stated SNRs | – | standard |
| M13 Device and cost | Not reported; 4 turbo iterations | – | – | not reported |

## Where the claims outrun the evidence

- **Turbo against coupled HMM (§6).** The claimed gain "in comparison to dynamically weighted CHMM-decoding" compares oracles of unequal freedom: two exponents per frame in each of four iterations, chosen by a discriminative cost over 15 confusion paths (§3.2, §4), against one exponent per frame from the earlier likelihood-based EM method (§3, Table 2). The 1.83-point lead<!--calc--> may be degrees of freedom and criterion rather than decoder. At equal weights turbo decoding wins in "many but not all" conditions (§5); a larger oracle margin is a larger target, not a larger achievable gain.
- **Fixed against dynamic (Table 3).** Fixed turbo weights come from eight powers of two per stream, dynamic ones from 1000 values (§4); part of the 2.84-point gain<!--calc--> may be resolution rather than time variation.
- **Evaluation set.** All numbers are on the development set where the weights were chosen, as the authors state (§4), with no significance test; the prior same-protocol work used a separate test set and Fisher's exact test [[2]](#ref-2).

## What the field needs next

- M06: train the announced estimator on these targets and report it on the held-out GRID test set beside the 2014 coupled-HMM MLP, to compare the share of the oracle margin each decoder recovers.
- M06: give fixed weights the same 1000-value resolution and the coupled-HMM oracle the same per-frame discriminative search, to separate decoder, resolution and time variation.

## Questions for the authors

- How were the coupled-HMM oracle dynamic weights in Table 2 obtained: the EM method of the earlier journal paper, or the discriminative cost of §3.2 restricted to one exponent?
- The paper describes GRID as 34 speakers (§4), while the group's 2014 paper uses 33; which speakers are in the development set?

## Appendix: literature search

Topic M06, avsr-stream-fusion-and-weighting. Inclusion rule: AVSR decoders of one filtered lip-reading decoder population (269 unique AVSR studies; target and its second record excluded), dated against 2016-09 (prior before 2016-03, [concurrent] 2016-03 to 2017-03), classified by the fusion design the main text names; mention counts, related-work mentions included; the dynamic-weighting count misses studies that say only stream confidence (recall below); versions count once; turbo-decoding AVSR works the target cites that the collection lacks are named, not counted.

Counts: slot-filled 7,345 unique studies; pattern match 349 unique AVSR studies in the topic table; dated population 269 (prior 81, [concurrent] 6, [later] 181, date unresolved 1). Among the 81 prior: stream-weighted multi-stream or coupled HMM 45 (usual design, pattern match), dynamic, estimated or learned weights 21, discriminative weight criterion 10 (design on reading in [[5]](#ref-5); the other hits are citations or passing mentions), oracle weights 2 (oracle dynamic weights only in [[2]](#ref-2); the other uses an oracle fixed weight), weights freed from the sum-to-one constraint 3 (design in [[12]](#ref-12)), turbo or iterative decoding 0, feature concatenation 39, deep multimodal fusion 5. [Concurrent] 6: turbo 0, oracle weights 0. Not in the collection: [[9]](#ref-9) and [[10]](#ref-10) ([concurrent], same group). Turbo-decoding keyword over all 7,388 unique studies with text: 22 matches, none first public before 2016-03.

Papers read in full or at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[12]](#ref-12) (prior); [[11]](#ref-11), [[4]](#ref-4) ([later]). Also read: [[3]](#ref-3) ([later]). Cited by the target and not in the collection: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[13]](#ref-13). Known-item recall of the dynamic-weighting keywords on six prior stream-weighting studies: 4 of 6 (0.67).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gergen, S., Zeiler, S., Abdelaziz, A. H., Nickel, R., Kolossa, D. “Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR.” *Interspeech 2016*, 2016, 2135-2139. doi:[10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166). Target. [wiki: isca-gergen16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16_interspeech/article.md) [wiki: isca-gergen16-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16-streamw/article.md)
2. <a id="ref-2"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech 2014*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior; same group; deciding prior for M06 (oracle dynamic weights as MLP training targets, GRID). [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
3. <a id="ref-3"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *arXiv preprint*, 2021. arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Later; first public version of the LRS2 comparison of learned fusion with oracle stream weights. [later] [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; learned fusion compared with oracle dynamic stream weights on LRS2. [later] [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
5. <a id="ref-5"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; discriminatively trained stream weights. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
6. <a id="ref-6"></a>Shivappa, S. T., Rao, B. D., Trivedi, M. M. “Multimodal information fusion using the iterative decoding algorithm and its application to audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2008, 2241-2244. doi:[10.1109/ICASSP.2008.4518091](https://doi.org/10.1109/ICASSP.2008.4518091). Prior; cited by the target as ref. [15].
7. <a id="ref-7"></a>Receveur, S., Scheler, D., Fingscheidt, T. “A Turbo-Decoding Weighted Forward-Backward Algorithm for Multimodal Speech Recognition.” *Situated Dialog in Speech-Based Human-Computer Interaction (5th International Workshop on Spoken Dialog Systems, 2014)*, 2016, 179-192. doi:[10.1007/978-3-319-21834-2_16](https://doi.org/10.1007/978-3-319-21834-2_16). Prior (workshop 2014; book 2016); cited by the target as ref. [4].
8. <a id="ref-8"></a>Receveur, S., Weiss, R., Fingscheidt, T. “Turbo Automatic Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2016, 24(5), 846-862. doi:[10.1109/TASLP.2016.2520364](https://doi.org/10.1109/TASLP.2016.2520364). Prior (early access 2016-02); cited by the target as ref. [12].
9. <a id="ref-9"></a>Zeiler, S., Nickel, R., Ma, N., Brown, G. J., Kolossa, D. “Robust audiovisual speech recognition using noise-adaptive linear discriminant analysis.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2797-2801. doi:[10.1109/ICASSP.2016.7472187](https://doi.org/10.1109/ICASSP.2016.7472187). Same group; cited by the target as ref. [16]. [concurrent]
10. <a id="ref-10"></a>Meutzner, H., Ma, N., Nickel, R., Schymura, C., Kolossa, D. “Improving audio-visual speech recognition using deep neural networks with dynamic stream reliability estimates.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5320-5324. doi:[10.1109/ICASSP.2017.7953172](https://doi.org/10.1109/ICASSP.2017.7953172). Same group; DNN-based AVSR with dynamic stream reliability estimates. [concurrent]
11. <a id="ref-11"></a>Abdelaziz, A. H. “Turbo Decoders for Audio-Visual Continuous Speech Recognition.” *Interspeech 2017*, 2017, 3667-3671. doi:[10.21437/Interspeech.2017-799](https://doi.org/10.21437/Interspeech.2017-799). Later; co-author of the target; turbo decoding with per-iteration grid-searched weights on TCD-TIMIT. [later] [wiki: isca-abdelaziz17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17_interspeech/article.md) [wiki: isca-abdelaziz17-turboav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17-turboav/article.md) [wiki: isca-abdelaziz17_turboavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17_turboavsr/article.md)
12. <a id="ref-12"></a>Ukai, K., Tamura, S., Hayamizu, S. “Stream weight estimation using higher order statistics in multi-modal speech recognition.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/ukai15_avsp.html> Prior; audio and visual weights freed from the sum-to-one constraint. [wiki: isca-ukai15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ukai15_avsp/article.md)
13. <a id="ref-13"></a>Abdelaziz, A. H., Zeiler, S., Kolossa, D. “Learning Dynamic Stream Weights for Coupled-HMM-based Audio-visual Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2015, 23(5), 863-876. doi:[10.1109/TASLP.2015.2409785](https://doi.org/10.1109/TASLP.2015.2409785). Prior (early access 2015-03); same group; cited by the target as ref. [17].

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


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
