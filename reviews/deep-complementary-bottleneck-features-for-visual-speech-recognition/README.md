# Deep Complementary Bottleneck Features for Visual Speech Recognition

Petridis, S., Pantic, M. · ICASSP 2016 · 2016 · [DOI:10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read letters and phrases | Read speech |  | ● Standard (Visual-only, read letters and phrases.) |
| M02 Teacher signal | 15 k-means image clusters | Forced-alignment frame labels named | 8 of 122 | ● Standard (Clustering targets 0 of 122; effect not isolated.) |
| M03 Train / calibrate | Per-corpus training, no adaptation | Per-corpus training |  | ● Standard (No seeds stated.) |
| M04 Use-time act | Pre-segmented utterance clips | Pre-segmented clips common |  | ● Standard (Majority vote over each supplied clip.) |
| M05 Sensing | Camera mouth ROI, 30 x 40 or 32 x 32 | Camera video |  | ● Standard (Corpus-supplied or tracked mouth ROI.) |
| M06 Decoding | Pixel bottleneck with DCT injected, + DCT, LSTM | Hand-crafted features named (DCT in 61) | 96 of 122 | ● Standard (Pixel bottleneck prior (2015); DCT injection 0 of 122.) |
| M07 Runtime aids | None, closed vocabulary | No LM |  | ● Standard (Closed set, no LM.) |
| M08 Output | 26 letters or 10 phrases | Utterance classes |  | ● Standard (One label per utterance.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline.) |
| M11 Eval reference | Corpus utterance labels | Corpus references |  | ● Standard (Corpus labels.) |
| M12 Evaluation | Repetition splits, no spread reported | Both splits common: speaker-independent named | 50 of 122 | ● Standard (Size chosen on test; variability named by 34 of 122.) |
| M13 Hardware & limits | Offline laboratory study | Offline |  | – Not applicable (Offline.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the front end (M06) and training targets (M02), both standard. Its claim to be first with pixel bottleneck features fails: in July 2015 Takashima et al. took 30-unit bottleneck features from a network fed 12 × 24 lip-image pixels [[2]](#ref-2); use-time concatenation with DCT is Sui et al.'s design, as the authors state (Sec. 1) [[3]](#ref-3). What is new is injecting DCT into the bottleneck during fine-tuning (0 of 122 prior lip-reading decoders, Appendix), but its gain over plain concatenation, 2.0 points on OuluVS and 2.7 on AVLetters, has no spread reported (Table 1) and a size tuned on test for that variant only (Sec. 4.3). The best AVLetters result, 58.1%, matches Zhao et al.'s 2009 58.85% [[4]](#ref-4), as the authors note (Sec. 4.4); their [later] end-to-end model reaches 66.3% over ten runs [[5]](#ref-5). The k-means targets (M02) are not compared with autoencoder-only or utterance-label training, nor the LSTM (M06) with an HMM (Table 1).

## Against the field, component by component

### M06 Front end and temporal model: DCT-complementary pixel bottleneck, LSTM

**Usual approach:** Of 122 lip-reading decoders first public before 2015-09 (mention counts, Appendix), 96 name hand-crafted features (61 DCT), 10 learned deep features and 5 a network on pixel input (2 distinct systems); 111 name an HMM and 4 a recurrent network. The paper concatenates a 50-unit pixel bottleneck with DCT and classifies frames with an LSTM (Sec. 3).

**State of the art:** On the same AVLetters split (26 letters, chance 3.8%, speaker-dependent)<!--calc-->, the group's [later] end-to-end model (arXiv 2019) reaches 66.3% mean (SD 2.0) over ten runs, maximum 69.2% [[5]](#ref-5); the paper's best is 58.1% (Table 1).

The authors' named priors start from PCA (Sec. 1): 32 whitened dimensions [[4]](#ref-4), eigenface scores in the [concurrent] [[6]](#ref-6). Noda et al., cited by the authors, trained a phoneme CNN on raw mouth images, without a bottleneck [[7]](#ref-7). The decisive prior is uncited: Takashima et al. fed 12 × 24 lip images to a convolutive bottleneck network, reaching 50.9% visual-only word recognition with its 30-unit bottleneck (one speaker, 216 Japanese words) [[2]](#ref-2). With DCT, Sui's bottleneck feature rises from 57.3% to 67.8% on AusTalk digits ([concurrent] [[8]](#ref-8) Table 4). DCT injection during fine-tuning has no prior among the 122 or the read priors (Appendix), but its effect is not separated from a better-trained bottleneck: DBNF-C alone already beats DBNF, 78.0 vs 75.8 and 48.5 vs 44.6 (Table 1), and run-to-run SD on this split is 0.8 to 2.5 points elsewhere [[5]](#ref-5). The LSTM, the only classifier (Table 1), is untested against an HMM or the recurrent priors [[9]](#ref-9), [[10]](#ref-10). Verdict: standard.

### M02 Training targets: k-means image clusters

**Usual approach:** Of the 122 prior decoders (mention counts, Appendix), 46 name a neural network; 8 name forced-alignment frame labels, as in [[7]](#ref-7), and the citation-tracked [[2]](#ref-2) uses them too; clustering pseudo-targets: 0. The corpora lacking viseme labels, the paper fine-tunes on 15 k-means clusters (Sec. 3).

**State of the art:** [[5]](#ref-5) (arXiv 2019) trains on utterance labels per frame with a sequence vote: 66.3% (SD 2.0) on AVLetters.

Clustering needs no audio, and AVLetters has none for forced alignment [[4]](#ref-4). With no bottleneck features reported before fine-tuning (Table 1), the targets have no measured effect, and 15 clusters ("the usual number of visemes", Sec. 3) are not shown to be visemes. Verdict: standard.

### M12 Evaluation: repetition splits, no spread, size chosen on test

**Usual approach:** Of the 122 prior decoders (mention counts, Appendix), 50 name speaker-independent and 37 speaker-dependent evaluation, 34 a standard deviation or significance test, 8 a validation set and 6 chance level. Both splits hold out repetitions of seen speakers (Sec. 4.1).

**State of the art:** [[5]](#ref-5) (arXiv 2019): ten runs on the same AVLetters split, 66.3% (SD 2.0).

[[4]](#ref-4) gives error bars over initialisation on this split; the paper gives no spread, and sweeps size on test for DCT + DBNF-C only, reusing 50 for the baselines (Sec. 4.3, Fig. 2, Table 1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read letters and phrases | Read speech | – | standard |
| M02 Training-only supervision | 15 k-means image clusters | Forced-alignment frame labels named (8) | [[5]](#ref-5) (arXiv 2019): 66.3% | standard |
| M03 Training and adaptation | Per-corpus training, no adaptation | Per-corpus training | – | standard |
| M04 Use-time action | Pre-segmented utterance clips | Pre-segmented clips common | – | standard |
| M05 Sensors | Camera mouth ROI, 30 x 40 or 32 x 32 | Camera video | – | standard |
| M06 Processing and decoding | Pixel bottleneck with DCT injected, + DCT, LSTM | Hand-crafted features named (DCT in 61) (96) | [[5]](#ref-5) (arXiv 2019): 66.3% (SD 2.0) | standard |
| M07 Lexicon and LM | None, closed vocabulary | No LM | – | standard |
| M08 Output | 26 letters or 10 phrases | Utterance classes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus utterance labels | Corpus references | – | standard |
| M12 Evaluation | Repetition splits, no spread reported | Both splits common: speaker-independent named (50) | [[5]](#ref-5) (arXiv 2019): ten runs, SD 2.0 | standard |
| M13 Device and cost | Offline laboratory study | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Priority.** The claim to be "the first work that extracts DBNFs for visual speech recognition directly from pixels" (Abstract) is contradicted by [[2]](#ref-2) (Appendix), which "only three works" (Sec. 1) omits.
- **Complementarity.** "Clearly shows" (Sec. 4.4) rests on 7 of 260 AVLetters and 8 of 400 OuluVS test utterances<!--calc-->, no spread given; DBNF-C alone also beats DBNF (Table 1), and only the proposed variant was tuned (Fig. 2).
- **Internal inconsistency.** At size 50, Sec. 4.3 gives DBNF-C 50.8% on AVLetters, Table 1 48.5%.
- **Segmentation.** One clip per utterance (Sec. 2) with a majority vote over it (Sec. 4.2) contradicts modelling "without explicit knowledge of the beginning and end" (Sec. 4.4).
- **Baselines.** The authors note Ngiam et al.'s external data (Sec. 4.4); Bakry and Elgammal's 65.3%, listed by [[5]](#ref-5) with the same-split results, goes unmentioned.

## What the field needs next

- M06: DCT-injected versus plain bottleneck, ten seeds, both sized on validation data.
- M02: autoencoder-only, k-means and utterance-label targets on the same features.
- M06: the same features with an HMM and with an LSTM.

## Questions for the authors

- How many runs stand behind each Table 1 cell, with what spread?
- Were normalisation statistics fitted on training data only (Sec. 4.1)?

## Appendix: literature search

Population for every topic: lip-reading, VSR or AVSR decoders whose ledger names optical-camera input (or whose title names a lip-reading term), non-decoders removed by a checked list and a recognizer-term filter, versions merged; 1,359 ledger folders and 975 unique studies by ledger pattern match; after version merging and non-decoder removal, 869 decoders. Dated against the target's first public month 2016-03 (ICASSP 2016): prior before 2015-09 (122 studies), [concurrent] 2015-09 to 2016-09 (19), [later] (727), 1 date unresolved. Counts are full-text pattern matches with reference lists removed; related-work mentions count, so they are upper bounds.

**M06, deep-bottleneck-visual-features-lipreading.** Inclusion rule: decoders classified by the visual front end their text names (bottleneck features, deep autoencoder, learned deep features, pixel-input network, hand-crafted features, hand-crafted features injected into a hidden layer or trained to be complementary). Slot-filled M06: 7,345 unique studies; pattern match 975 unique studies. Prior (122): hand-crafted 96, DCT 61, learned deep features 10, pixel-input network 5 (2 distinct systems: the Noda conference and journal versions, an MLP on pixel blocks; 2 mentions), deep autoencoder 2, bottleneck 1 (an audio autoencoder), injection into a hidden layer 0, complementary training 0. Full-text step over all wiki folders with text (8,995 folders, 7,388 unique), with an injection, joint-training and complementarity pattern: 2 hits, the target and a [later] description of it; no full-text-only folder, so the recall sample is empty. [Concurrent] (19): bottleneck 4, incl. [[6]](#ref-6), [[8]](#ref-8), [[11]](#ref-11). [Later] (727): bottleneck 137. Priors found by citation tracking: [[2]](#ref-2), [[3]](#ref-3) (reference 8 of the target). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[11]](#ref-11); state of the art [[5]](#ref-5). Known-item recall 1.0 (5 of 5).

**M06, lipreading-temporal-model-and-feature-learning.** Inclusion rule: the same population, classified by temporal and visual model named. Slot-filled M06: 7,345 unique studies; pattern match 975 unique studies. Prior (122): HMM 111, SVM 15, time-delay network 9, recurrent network 4 (two decoders: [[9]](#ref-9), [[10]](#ref-10)). [Concurrent] (19): recurrent 3, incl. [[12]](#ref-12). [Later] (727): recurrent 469, HMM 242. Read in full: [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12). Known-item recall 1.0 (9 of 9, seeds of the published table; 8 of 8 with this review's cited priors as seeds).

**M02, visual-network-frame-training-targets.** Inclusion rule: the same population, classified by the frame-level target named for a neural network on visual input (forced-alignment labels, HMM-state targets, viseme labels, clustering pseudo-targets); k-means for HMM initialisation or segmentation does not count. Slot-filled M02: 31 unique studies; pattern match 975 unique studies; design counts come from full text. Prior (122): neural network 46, forced alignment 8, HMM-state targets 5, viseme labels 1, clustering pseudo-targets 0. [Concurrent] (19): forced alignment 4, clustering 0. [Later] (727): forced alignment 57, clustering 16. Read in full: [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 0.75 (3 of 4).

**M12, lipreading-speaker-dependence-protocol.** Inclusion rule: the same population, classified by evaluation partition, variability reporting, selection set and chance level. Slot-filled M12: 6,960 unique studies; pattern match 975 unique studies. Prior (122): speaker-independent 50, speaker-dependent 37, variability or significance 34, validation set 8, chance level 6. [Later] (727): variability 268, validation set 231. Read in full: [[4]](#ref-4); state of the art [[5]](#ref-5). Known-item recall 1.0 (8 of 8, seeds of the published table; 8 of 8 with this review's cited priors as seeds).

Priors cited by the target and absent from the population, described through its citations: Zhao et al. 2009 (local binary patterns, 58.85% on the same AVLetters split, via [[4]](#ref-4)), Matthews et al. 2002 (the protocol's origin, Sec. 4.1), Huang and Kingsbury 2013 (a deep belief network on HMM-state targets, Sec. 1), Pei et al. 2013 (a different protocol, Sec. 4.4).

Same-group priors: the authors' earlier audiovisual work classified laughter versus speech from tracked facial-point shape features, as listed in the [concurrent] [[13]](#ref-13); none extracts bottleneck features or recognises speech content.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Target. [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
2. <a id="ref-2"></a>Takashima, Y., Kakihara, Y., Aihara, R., Takiguchi, T., Ariki, Y., Mitani, N., et al. “Audio-Visual Speech Recognition Using Convolutive Bottleneck Networks for a Person with Severe Hearing Loss.” *IPSJ Transactions on Computer Vision and Applications*, 2015, 7, 64-68. doi:[10.2197/ipsjtcva.7.64](https://doi.org/10.2197/ipsjtcva.7.64). Prior; deciding prior for M06 (bottleneck features from lip-image pixels) and M02 (forced-alignment phoneme targets); cited as earlier work by Takashima et al. 2016.
3. <a id="ref-3"></a>Sui, C., Togneri, R., Bennamoun, M. “Extracting Deep Bottleneck Features for Visual Speech Recognition.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 1518-1522. doi:[10.1109/ICASSP.2015.7178224](https://doi.org/10.1109/ICASSP.2015.7178224). Prior; cited by the target as ref. [8]; bottleneck features from LBP concatenated with DCT at use time, as described by the target (Sec. 1) and by Sui et al. 2015 (ICCV) Table 4.
4. <a id="ref-4"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML 2011)*, 2011, 689-696. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; cited by the target; PCA-whitened mouth ROI, AVLetters same protocol with error bars over random initialisation. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
5. <a id="ref-5"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). State of the art for M06, M02 and M12 on the target's AVLetters protocol (ten runs); same group. Read as arXiv v4. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
6. <a id="ref-6"></a>Ninomiya, H., Kitaoka, N., Tamura, S., Iribe, Y., Takeda, K. “Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition.” *Interspeech 2015*, 2015, 563-567. doi:[10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204). Concurrent; cited by the target; bottleneck features from eigenface (PCA) scores. [concurrent] [wiki: isca-ninomiya15-dbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15-dbnf/article.md) [wiki: isca-ninomiya15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15_interspeech/article.md)
7. <a id="ref-7"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; CNN on raw mouth images predicting forced-alignment phoneme labels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)
8. <a id="ref-8"></a>Sui, C., Bennamoun, M., Togneri, R. “Listening with Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines.” *2015 IEEE International Conference on Computer Vision (ICCV)*, 2015, 154-162. doi:[10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26). Concurrent; LBP-TOP input; Table 4 reports the Sui et al. ICASSP 2015 bottleneck feature with and without DCT. [concurrent] [wiki: iccv15-sui_dboltzmann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv15-sui_dboltzmann/article.md)
9. <a id="ref-9"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; stochastic recurrent network on lip-contour features. Same paper also held as wiki folder avsp99-movellan99_avsp. [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
10. <a id="ref-10"></a>Wojdeł, J. C. “Automatic Lipreading in the Dutch Language.” *PhD thesis, Technische Universiteit Delft*, 2003. <https://openalex.org/W1607796654> Prior; partially recurrent (Jordan, Elman) networks for frame tasks. [wiki: oa-W1607796654](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W1607796654/article.md)
11. <a id="ref-11"></a>Takashima, Y., Aihara, R., Takiguchi, T., Ariki, Y., Mitani, N., Omori, K., et al. “Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss.” *Interspeech 2016*, 2016, 277-281. doi:[10.21437/Interspeech.2016-721](https://doi.org/10.21437/Interspeech.2016-721). Concurrent; CNN and DNN bottleneck features from lip images. [concurrent] [wiki: isca-takashima16-bimodalbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takashima16-bimodalbnf/article.md) [wiki: isca-takashima16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takashima16_interspeech/article.md)
12. <a id="ref-12"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Concurrent; feed-forward and LSTM layers trained jointly on mouth pixels. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md)
13. <a id="ref-13"></a>Petridis, S., Rajgarhia, V., Pantic, M. “Comparison of Single-Model and Multiple-Model Prediction-Based Audiovisual Fusion.” *Proc. FAAVSP 2015*, 2015. <https://www.isca-archive.org/avsp_2015/petridis15_avsp.html> Concurrent; same group; laughter-versus-speech fusion from facial-point shape features; lists the group's earlier audiovisual work. [concurrent] [wiki: isca-petridis15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis15_avsp/article.md)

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
- [`components/M02/visual-network-frame-training-targets.csv`](../../components/M02/visual-network-frame-training-targets.csv): M02 topic "visual-network-frame-training-targets", every candidate paper with its decision (31 slot-filled, 975 pattern match, usual design in 8, 4 read in full)
- [`components/M06/deep-bottleneck-visual-features-lipreading.csv`](../../components/M06/deep-bottleneck-visual-features-lipreading.csv): M06 topic "deep-bottleneck-visual-features-lipreading", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 96, 7 read in full)
- [`components/M06/lipreading-temporal-model-and-feature-learning.csv`](../../components/M06/lipreading-temporal-model-and-feature-learning.csv): M06 topic "lipreading-temporal-model-and-feature-learning", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.
- [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/) (2016). An oracle bound, not a recogniser: 96.06% average GRID accuracy with transcript-chosen weights, 1.83 points over an oracle-weighted coupled-HMM decoder; no blind estimator shown to approach it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
