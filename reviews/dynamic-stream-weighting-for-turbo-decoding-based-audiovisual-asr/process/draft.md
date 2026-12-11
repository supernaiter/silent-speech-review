# Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR

Sebastian Gergen, Steffen Zeiler, Ahmed Hussen Abdelaziz, Robert Nickel, Dorothea Kolossa. Interspeech 2016. [doi:10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166)

## Verdict

The headline 96.06% average word accuracy on noisy GRID is an oracle bound with no shared measure: the weights are chosen with the reference transcript on the development set, and it sits 1.83 points above the same group's oracle-weighted coupled-HMM bound of 94.23% [[1]](#ref-1), [[2]](#ref-2)<!--calc-->, while the best deployable prior result on the same corpus and noise protocol was 90.45% with MLP-estimated weights [[3]](#ref-3); no later study in the Appendix population reports a blind turbo-decoder estimator under this protocol, and on LRS2 a learned fusion network has since beaten oracle dynamic weights, 16.09% against 17.10% average WER [[4]](#ref-4). The paper changes one component, the fusion weights inside turbo decoding (M06), and that change is standard: dynamic and discriminatively estimated stream weights, oracle dynamic weights and weights freed from the sum-to-one constraint all appear in earlier AVSR work (Appendix). What is new is moving transcript-derived frame weights into the two exponents and four iterations of a turbo decoder. The authors say the method is not applicable directly to recognition (§6), so the result stands as a bound. Its lead over dynamically weighted coupled HMMs is confounded by a far larger per-frame weight search on the turbo side (§4, Table 2).

## Against the field, component by component

### M06 Fusion: dynamic stream weights for turbo decoding

**Usual approach:** before 2016-03, 45 of 81 AVSR decoders name stream-weighted multi-stream or coupled HMMs, 21 name dynamic, estimated or learned weights, and none names turbo or iterative decoding (Appendix); weights are usually one exponent per stream that sums to one, set per noise condition, per model or per frame [[5]](#ref-5), [[3]](#ref-3). The paper keeps the turbo decoder of the earlier literature [[6]](#ref-6), [[7]](#ref-7) and replaces its fixed exponents with two per-frame, per-iteration oracle exponents chosen by a boosted-MMI-style cost over the oracle path and 15 confusion paths (§3.2, §4).

**State of the art:** the best later evidence is from 2022: on LRS2 under additive noise a learned fusion network reaches 16.09% average WER against 17.10% for oracle dynamic weights and 27.83% audio only [[4]](#ref-4), so oracle exponents bound only exponent weighting, not fusion. The co-author's 2017 turbo decoder returns to grid-searched weights per iteration [[8]](#ref-8); no later work reports this GRID protocol.

Each ingredient has a prior. Discriminatively trained stream weights date to MCE training [[5]](#ref-5). Oracle frame-wise weights as targets for an estimator, the paper's announced next step (§6), were already trained into an MLP for coupled-HMM AVSR on GRID with babble and white noise at 0 to 15 dB [[3]](#ref-3). Weights freed from the sum-to-one constraint, presented as the conceptual difference of turbo weighting (§2.3), were studied for multi-stream HMMs a year earlier [[9]](#ref-9).

Within its frame the evidence is consistent: for turbo decoding, oracle dynamic weights beat fixed weights in all nine conditions (Table 3), from 93.22% to 96.06%, removing 41.9% of the remaining errors<!--calc-->; with coupled HMMs the step is 92.33% to 94.23% (Table 2), 24.8%<!--calc-->. What decides its worth is the prior: on the same corpus and noise protocol the MLP estimator reached 0.9045 against 0.9052 for oracle fixed and 0.9345 for oracle dynamic weights [[3]](#ref-3), so the deployable estimator fell short even of oracle fixed weights<!--calc-->. A larger oracle margin is a larger target, not a larger achievable gain. Verdict: standard.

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
| M13 Device and cost | Not reported; 4 turbo iterations | – | – | standard |

## Where the claims outrun the evidence

- **Turbo against coupled HMM (§6).** The claimed gain "in comparison to dynamically weighted CHMM-decoding" compares oracles of unequal freedom: two exponents per frame and iteration from 1000 values each (§4) against one exponent per frame whose search is given only by reference to earlier EM work (§3, Table 2). The 1.83-point lead<!--calc--> may be search freedom rather than decoder. At equal weights turbo decoding wins in "many but not all" conditions (§5).
- **Fixed against dynamic (Table 3).** Fixed turbo weights come from eight powers of two per stream, dynamic ones from 1000 values (§4); part of the 2.84-point gain<!--calc--> may be resolution rather than time variation.
- **Evaluation set.** All numbers are on the development set where the weights were chosen, as the authors state (§4), with no significance test; the prior same-protocol work used a separate test set and Fisher's exact test [[3]](#ref-3).

## What the field needs next

- M06: train the announced estimator on these targets and report it on the held-out GRID test set beside the 2014 coupled-HMM MLP, to compare the share of the oracle margin each decoder recovers.
- M06: give fixed weights the same 1000-value resolution and the coupled-HMM oracle the same per-frame discriminative search, to separate decoder, resolution and time variation.
- M05 and M06: degrade the video too; with clean video throughout (§4) the weights only learn to trust video as audio worsens.

## Questions for the authors

- How were the coupled-HMM oracle dynamic weights in Table 2 obtained: the EM method of the earlier journal paper, or the discriminative cost of §3.2 restricted to one exponent?
- What is the accuracy of the turbo decoder with fixed weights searched over the same 1000 values used for the dynamic weights?
- How many development utterances and speakers enter each cell of Tables 2 and 3, and what is the spread across speakers?
- The paper describes GRID as 34 speakers (§4), while the group's 2014 paper uses 33; which speakers are in the development set?

## Appendix: literature search

Topic M06, avsr-stream-fusion-and-weighting. Inclusion rule: AVSR decoders of one filtered lip-reading decoder population (269 unique AVSR studies; target and its second record excluded), dated against 2016-09 (prior before 2016-03, [concurrent] 2016-03 to 2017-03), classified by the fusion design the main text names; mention counts (upper bounds), related-work mentions included; versions count once; turbo-decoding AVSR works the target cites that the collection lacks are named, not counted.

Counts: slot-filled 7,345 unique studies; pattern match 349 unique AVSR studies in the topic table; dated population 269 (prior 81, [concurrent] 6, [later] 181, date unresolved 1). Among the 81 prior: stream-weighted multi-stream or coupled HMM 45 (usual design, pattern match), dynamic, estimated or learned weights 21, discriminative weight criterion 10 (design on reading in [[5]](#ref-5); the other hits are citations or passing mentions), oracle weights 2 (oracle dynamic weights only in [[3]](#ref-3); the other uses an oracle fixed weight), weights freed from the sum-to-one constraint 3 (design in [[9]](#ref-9)), turbo or iterative decoding 0, feature concatenation 39, deep multimodal fusion 5. [Concurrent] 6: turbo 0, oracle weights 0. Turbo-decoding keyword over all 7,388 unique studies with text: 22 matches, none first public before 2016-03.

Papers read in full or at the matching passage: [[3]](#ref-3), [[5]](#ref-5), [[9]](#ref-9) (prior); [[8]](#ref-8), [[4]](#ref-4) ([later]). Cited by the target and not in the collection: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2). Known-item recall of the dynamic-weighting keywords on six prior stream-weighting studies: 4 of 6 (0.67).

## References

Numbered by first citation. BibTeX in the same order and keys: [dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr.bib](dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr.bib).

1. <a id="ref-1"></a>Gergen, S., Zeiler, S., Abdelaziz, A. H., Nickel, R., Kolossa, D. “Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR.” *Interspeech 2016*, 2016, 2135-2139. doi:[10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166). Target. [wiki: isca-gergen16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16_interspeech/article.md) [wiki: isca-gergen16-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16-streamw/article.md)
2. <a id="ref-2"></a>Abdelaziz, A. H., Zeiler, S., Kolossa, D. “Learning Dynamic Stream Weights for Coupled-HMM-based Audio-visual Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2015, 23(5), 863-876. doi:[10.1109/TASLP.2015.2409785](https://doi.org/10.1109/TASLP.2015.2409785). Prior (early access 2015-03); same group; cited by the target as ref. [17].
3. <a id="ref-3"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech 2014*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior; same group; deciding prior for M06 (oracle dynamic weights as MLP training targets, GRID). [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; learned fusion compared with oracle dynamic stream weights on LRS2. [later] [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
5. <a id="ref-5"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; discriminatively trained stream weights. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
6. <a id="ref-6"></a>Shivappa, S. T., Rao, B. D., Trivedi, M. M. “Multimodal information fusion using the iterative decoding algorithm and its application to audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2008, 2241-2244. doi:[10.1109/ICASSP.2008.4518091](https://doi.org/10.1109/ICASSP.2008.4518091). Prior; cited by the target as ref. [15].
7. <a id="ref-7"></a>Receveur, S., Weiss, R., Fingscheidt, T. “Turbo Automatic Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2016, 24(5), 846-862. doi:[10.1109/TASLP.2016.2520364](https://doi.org/10.1109/TASLP.2016.2520364). Prior (early access 2016-02); cited by the target as ref. [12].
8. <a id="ref-8"></a>Abdelaziz, A. H. “Turbo Decoders for Audio-Visual Continuous Speech Recognition.” *Interspeech 2017*, 2017, 3667-3671. doi:[10.21437/Interspeech.2017-799](https://doi.org/10.21437/Interspeech.2017-799). Later; co-author of the target; turbo decoding with per-iteration grid-searched weights on TCD-TIMIT. [later] [wiki: isca-abdelaziz17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17_interspeech/article.md) [wiki: isca-abdelaziz17-turboav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17-turboav/article.md) [wiki: isca-abdelaziz17_turboavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17_turboavsr/article.md)
9. <a id="ref-9"></a>Ukai, K., Tamura, S., Hayamizu, S. “Stream weight estimation using higher order statistics in multi-modal speech recognition.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/ukai15_avsp.html> Prior; audio and visual weights freed from the sum-to-one constraint. [wiki: isca-ukai15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ukai15_avsp/article.md)
