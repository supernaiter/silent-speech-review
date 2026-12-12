# Deep Multi-Modal Learning for Audio-Visual Speech Recognition

Mroueh, Y., Marcheret, E., Goel, V. · ICASSP 2015 · [DOI:10.1109/ICASSP.2015.7178347](https://doi.org/10.1109/ICASSP.2015.7178347) · [arXiv:1501.05396](https://arxiv.org/abs/1501.05396)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read continuous speech, studio recordings | Read speech |  | ● Standard (Unchanged corpus.) |
| M02 Teacher signal | Frame labels over 1,328 context-dependent states | Aligned frame labels |  | ● Standard (Label source not stated.) |
| M03 Train / calibrate | Separate, then joint training | Cross-entropy SGD training |  | ● Standard (Run count unstated; no seeds.) |
| M04 Use-time act | Offline frame classification | Offline |  | – Not applicable (Offline study.) |
| M05 Sensing | One camera (704 x 480), one microphone (16 kHz) | Camera and microphone |  | ● Standard (Studio rig.) |
| M06 Decoding | Hidden-layer fusion, factored bilinear softmax, posterior averaging | Multi-stream HMM stream weights, mentions in 70 prior AVSR | 38 of 70 | ● Standard (Bilinear layer 0 of 70; size confound.) |
| M07 Runtime aids | No lexicon or LM; no decoding | No decoding |  | – Not applicable (Frame classification only.) |
| M08 Output | Frame-level context-dependent state labels | Word or phone sequences |  | ● Standard (Not a transcript.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus frame labels; speaker disjointness unstated | Corpus references |  | ✕ Not reported (Disjointness unstated.) |
| M12 Evaluation | Frame-state error, no decoding, no held-out set, run count unstated | Decoded word-level recognition, mentions in 70 prior AVSR | 43 of 70 | ▼ Behind (Decoding 43 of 70.) |
| M13 Hardware & limits | Offline laboratory study | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes fusion (M06) three ways; only the factored bilinear softmax is new for AVSR, named by 0 of 70 prior AVSR decoders (Appendix), adapted from Memisevic et al.'s gated softmax (Sec. 4.1); hidden-layer fusion and two-step training on separately trained streams appear in [[2]](#ref-2) and [[3]](#ref-3). Each bilinear network alone is worse than the separately trained baseline (38.36% to 39.01% against 35.83%, Table 2), and the best 34.03% averages four networks with no equal-size baseline ensemble, so M06 is standard. Evaluation (M12) is behind: frame-state error without decoding and no named selection data, where three earlier IBM multi-speaker studies decoded words, best among them speaker-independent WER on 26 unseen subjects [[4]](#ref-4). In 2024 tables, video takes Llama-AVSR's clean LRS3 WER from 0.81% to 0.77% [[5]](#ref-5) [later].

## Against the field, component by component

### M06 Fusion: hidden-layer fusion, bilinear softmax, posterior averaging

**Usual approach:** Of 70 prior AVSR decoders (Appendix), 38 name multi-stream or coupled HMMs with stream weights, 36 decision or posterior combination and 34 feature concatenation; 7 recognise both streams with a neural network (on reading).

**State of the art:** Whisper-Flamingo's Table 3 (2024) [[5]](#ref-5) [later] gives clean LRS3 WER without and with video: Llama-AVSR (1,759 labelled hours) 0.81% and 0.77%, VIT 3D (90k hours) 1.6% and 1.6%; at 0 dB babble VIT 3D falls from 6.1% to 2.9%. The paper's clean gain, 41.25% to 35.83% (Table 1), is frame-state error.

Krone et al. fused MLPs at the hidden layer and trained a variant in two steps [[2]](#ref-2); Talle and Wichert combined hidden layers and trained a combiner on per-channel MLPs in two steps [[3]](#ref-3); [[6]](#ref-6) kept streams separate up to a phoneme/viseme layer. Huang and Kingsbury [[7]](#ref-7), uncited, combined mid-level features of single-modality DBNs [[8]](#ref-8) [later], 21% relative over HMMs on 5.3 hours [[9]](#ref-9) [later], the closest prior to the first approach. Ngiam et al. concatenated learned features, below audio alone on clean CUAVE, 87.0% against 95.8% [[10]](#ref-10). No decoder among the 70, or among 1,223 earlier full texts, names a bilinear cross-modal layer (Appendix); the nearest priors weight streams per model, by GPD [[11]](#ref-11) or per phoneme-viseme pair, 20% relative WER reduction [[12]](#ref-12). The bilinear networks use 500- or 600-unit layers from random initialisation against five 1,024-unit layers per baseline stream (Sec. 3), so size and initialisation are confounded with the bilinear term. Verdict: standard; no matched no-bilinear control, one corpus.

### M12 Evaluation: frame-state error, no decoding, no held-out set

**Usual approach:** Of 70 prior AVSR decoders (Appendix), 58 name tests at stated SNRs, 43 decoded word-level recognition, 14 frame or phonetic classification, 10 a held-out set and 11 run variability or significance (4 report it on reading).

**State of the art:** USR 2.0 (2026) [[13]](#ref-13) [later] fixes seed 42 in its main runs; its appendix Table 13 gives low-resource LRS3 AVSR WER over three seeds, 2.9% ± 0.1%.

Against best comparable work: the IBM ViaVoice audio-visual database, with 260 subjects and close to 40 hours [[14]](#ref-14) and a 10,400-word vocabulary [[4]](#ref-4), matches the paper's set (Sec. 2.1)<!--calc-->. Potamianos et al. decoded words on 26 subjects absent from training [[4]](#ref-4), the best prior; Potamianos and Neti decoded a 50-subject digit subset with exponents set by WER on held-out data [[15]](#ref-15); [[16]](#ref-16) decoded 50 subjects' digit strings. The 25 networks per architecture in [[2]](#ref-2) [[3]](#ref-3) are on one speaker, so not comparable. The paper reports 1,328-state frame error without decoding (Sec. 2.3), names no selection data for its architectures and λ = 2 (Sec. 6) and gives one value per configuration, run count unstated; held-out selection and run variability were not yet usual. Verdict: behind, on decoding.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read continuous speech, studio recordings | Read speech | – | standard |
| M02 Training-only supervision | Frame labels over 1,328 context-dependent states | Aligned frame labels | – | standard |
| M03 Training and adaptation | Separate, then joint training | Cross-entropy SGD training | – | standard |
| M04 Use-time action | Offline frame classification | Offline | – | not applicable |
| M05 Sensors | One camera (704 x 480), one microphone (16 kHz) | Camera and microphone | – | standard |
| M06 Processing and decoding | Hidden-layer fusion, factored bilinear softmax, posterior averaging | Multi-stream HMM stream weights, mentions in 70 prior AVSR (38) | [[5]](#ref-5) (2024): clean LRS3, Llama-AVSR 0.81% to 0.77% WER with video | standard |
| M07 Lexicon and LM | No lexicon or LM; no decoding | No decoding | – | not applicable |
| M08 Output | Frame-level context-dependent state labels | Word or phone sequences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus frame labels; speaker disjointness unstated | Corpus references | – | not reported |
| M12 Evaluation | Frame-state error, no decoding, no held-out set, run count unstated | Decoded word-level recognition, mentions in 70 prior AVSR (43) | [[13]](#ref-13) (2026): seed 42; low-resource AVSR 2.9% ± 0.1% over three seeds (appendix) | behind |
| M13 Device and cost | Offline laboratory study | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Clean-speech framing.** Sec. 1 says most previous works focused on the noisy case and claims no priority, but omits same-laboratory clean gains: 50.38% to 54.35% phonetic accuracy, multi-subject split [[14]](#ref-14); a 7% relative WER reduction cited in [[4]](#ref-4).
- **"Tremendous" and "significant".** The Abstract and Sec. 7 use these words for one value per configuration with no test (Tables 1 and 2).
- **Ensemble confound.** The 1.8% absolute gain averages four networks (Table 2); the uncorrelated-error claim (Sec. 6) has no statistic or seeded-ensemble control.
- **Metric name.** The authors define "PER" as frame classification error over 1,328 states (Sec. 2.3); it is not a decoded phone error rate.

## What the field needs next

- M06: the architecture without the bilinear term at equal size and initialisation; four seeded bimodal networks against the 34.03% ensemble.
- M06: the bilinear term under babble noise against phoneme-viseme stream weights [[12]](#ref-12).
- M12: decoded WER on unseen speakers, selection on held-out data, several seeds.

## Questions for the authors

- Are the 22 test speakers absent from training?
- On which data were the architectures, λ and the fused dimension chosen?
- How were the frame labels aligned, and what is the class-prior baseline?
- Do Tables 1 and 2 use the 2-hour test set, and how many runs underlie each value?

## Appendix: literature search

Dating against the target's first public month 2015-01 (arXiv v1): prior before 2014-07, [concurrent] 2014-07 to 2015-07, [later] after 2015-07; months from arXiv ids and venues (ISCA September unless known; two-digit ISCA years 80-99 read as 19xx; Stewart et al., IEEE Transactions on Cybernetics, dated 2014-02 from its print issue). One decoder population for both topics: lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, education, enhancement or separation without recognition, synthesis, talking heads and keyword spotting removed by title and by checked lists; versions merged by ledger key and a merge list; PDF ligatures normalised; the target excluded. AVSR subset: 270 unique studies (prior 70, [concurrent] 3, [later] 197), including five audio-visual decoders added on reading, four of them [[10]](#ref-10) [[2]](#ref-2) [[3]](#ref-3) [[6]](#ref-6); Vanegas et al. 1998 removed as visual-only. Design counts are full-text pattern matches with reference lists removed; related-work mentions count, so they are upper bounds.

**M06, avsr-stream-fusion-and-weighting** (published table, appended). Inclusion rule: prior and [concurrent] AVSR decoders classified by the fusion design their full text names; deep, hidden-layer, bilinear and model- or class-dependent hits read in the matching passage. Ledger: slot-filled M06 7,345 unique studies; pattern match 349 unique studies. Prior (70): multi-stream or coupled HMM 38, decision or posterior combination 36, feature concatenation 34, neural network 24 (7 neural recognisers on reading), hidden-layer fusion 2 [[2]](#ref-2) [[3]](#ref-3), deep multimodal fusion 2 (1 on reading [[10]](#ref-10)), model- or class-dependent weights 6 (2 designs [[11]](#ref-11) [[12]](#ref-12)), bilinear or multiplicative layer 1 (0 on reading: bilinear image interpolation). [Concurrent] (3): bilinear 0, hidden-layer fusion 0. [Later] (197): hidden-layer fusion 17, bilinear 7. Usual design at the time: multi-stream or coupled HMM, 38 of 70 (pattern match). Whole-wiki check (1,223 folders dated before 2014-07): bilinear or multiplicative terms, 11 hits, none a decoder; hidden-layer fusion, 2 hits, both read. Target-cited non-AVSR origins of the bilinear layer: Memisevic et al. 2010 (gated softmax) and Socher et al. 2013 (neural tensor networks). Target-cited priors outside this population: Yuhas et al. 1989, Meier et al. 1996, Pitsikalis et al. 2006, Papandreou et al. 2007, Lucey and Sridharan 2006. Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[8]](#ref-8), [[9]](#ref-9); state of the art [[5]](#ref-5). Known-item recall 1.0 for the published table; for this review 0.67 (2 of 3 target-cited wiki ids found by the subset rule, the third added on reading).

**M12, avsr-noise-and-run-variability-protocol** (published table, appended). Inclusion rule: the same AVSR decoders classified by the evaluation protocol their full text names. Ledger: slot-filled M12 6,960 unique studies; pattern match 349 unique studies. Prior (70): stated SNR 58, decoded word-level recognition 43, speaker-independent test 30, frame or phonetic classification 14, run variability or significance 11 (4 on reading), held-out set 10. [Concurrent] (3). Usual design at the time: decoded word-level recognition, 43 of 70 (pattern match). Read: [[14]](#ref-14), [[4]](#ref-4), [[15]](#ref-15), [[16]](#ref-16), [[2]](#ref-2), [[3]](#ref-3); state of the art [[13]](#ref-13). Known-item recall 1.0 for the published table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep Multi-Modal Learning for Audio-Visual Speech Recognition.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 2130-2134. doi:[10.1109/ICASSP.2015.7178347](https://doi.org/10.1109/ICASSP.2015.7178347). arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Target. arXiv v1 of 22 January 2015 (the only version, comment ICASSP 2015). [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
2. <a id="ref-2"></a>Krone, G., Talle, B., Wichert, A., Palm, G. “Neural Architectures for Sensorfusion in Speechrecognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 57-60. <https://www.isca-archive.org/avsp_1997/krone97_avsp.html> Prior; hidden-layer fusion and two-step training (M06); one speaker, 25 nets per architecture (M12 context). [wiki: isca-krone97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-krone97_avsp/article.md)
3. <a id="ref-3"></a>Talle, B., Wichert, A. “Audio-Visual Sensorfusion with Neural Architectures.” *Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/talle99_avsp.html> Prior; hidden-layer fusion and two-step training (M06); one speaker, 25 runs per architecture (M12 context). [wiki: openaccess_avsp_talle99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_talle99/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; decoded speaker-independent WER on 26 unseen subjects; best comparable prior for M12. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
5. <a id="ref-5"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024. arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later; Table 3 tabulates clean and 0 dB babble LRS3 WER, audio-only and audio-visual, per model; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
6. <a id="ref-6"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; MS-TDNN with separate streams up to a phoneme/viseme layer. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
7. <a id="ref-7"></a>Huang, J., Kingsbury, B. “Audio-visual deep learning for noise robust speech recognition.” *2013 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2013, 7596-7599. doi:[10.1109/ICASSP.2013.6639140](https://doi.org/10.1109/ICASSP.2013.6639140). Prior; DBN-based audio-visual recognition; not cited by the target.
8. <a id="ref-8"></a>Ninomiya, H., Kitaoka, N., Tamura, S., Iribe, Y., Takeda, K. “Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition.” *Interspeech 2015*, 2015, 563-567. doi:[10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204). Later; describes Huang and Kingsbury 2013. [later] [wiki: isca-ninomiya15-dbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15-dbnf/article.md)
9. <a id="ref-9"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech 2019*, 2019, 4120-4124. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). Later; describes Huang and Kingsbury 2013. [later] [wiki: isca-liu19j-bayesianav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j-bayesianav/article.md)
10. <a id="ref-10"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML 2011)*, 2011. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; cited by the target; concatenation of separately learned audio and video features, clean and 0 dB CUAVE. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
11. <a id="ref-11"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-Based HMMs and Model-Dependent Stream Weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; model-dependent stream weights; nearest prior to unit-dependent cross-modal weighting (M06). [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
12. <a id="ref-12"></a>Karpov, A., Ronzhin, A., Markov, K., Zelezny, M. “Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition.” *Interspeech 2010*, 2010, 2678-2681. doi:[10.21437/Interspeech.2010-710](https://doi.org/10.21437/Interspeech.2010-710). Prior; class-specific (phoneme-viseme) stream weights, closest prior to a class-specific cross-modal term. [wiki: isca-karpov10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-karpov10/article.md)
13. <a id="ref-13"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; protocol state of the art for M12 (three seeds). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
14. <a id="ref-14"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; IBM ViaVoice-script AV database; phonetic classification with exponents on a held-out set; deciding prior for M12. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
15. <a id="ref-15"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; decoded WER, stream exponents set on held-out data (M12). [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
16. <a id="ref-16"></a>Marcheret, E., Chu, S. M., Goel, V., Potamianos, G. “Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition.” *Interspeech 2004*, 2004, 2297-2300. doi:[10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680). Prior; two of the target authors; multi-stream HMM fusion. [wiki: isca-marcheret04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04-interspeech/article.md)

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
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
