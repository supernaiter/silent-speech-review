# Lip Reading Using Convolutional Auto Encoders as Feature Extractor

D. Parekh, A. Gupta, S. Chhatpar, A. Yash, M. Kulkarni. arXiv preprint, 2018 (also IEEE I2CT 2019). [arXiv:1805.12371](https://arxiv.org/abs/1805.12371) · [doi:10.1109/I2CT45611.2019.9033664](https://doi.org/10.1109/I2CT45611.2019.9033664)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW subsets of 9 and 27 words, MIRACL-VC1 ten words, GRID words from 5 speakers | Public word corpora |  | ● Standard (Subsets chosen by the authors (Sec. 3.1).) |
| M02 Teacher signal | Word class labels | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Autoencoder trained on mouth crops with mean squared error, then LSTM on fixed features | Two-stage training |  | ● Standard (Pre-training uses only the labelled corpora.) |
| M04 Use-time act | Voiced speech, video only at classification | Video of voiced speech |  | ● Standard (No silent articulation.) |
| M05 Sensing | Greyscale mouth crops from a Haar cascade | Mouth-region video crops |  | ● Standard (72 x 42 or 72 x 28 pixels (Table 1).) |
| M06 Decoding | Frozen convolutional-autoencoder encoder (100 features per frame) feeding an LSTM (512 units) | Frame encoder trained with the utterance labels, earlier deep isolated-unit recognizers whose method is described | 9 of 14 | ● Standard (Closest prior: autoencoder features into an LSTM [@petridis2016deep].) |
| M07 Runtime aids | Pre-segmented word clips, padded to 29 or 25 frames | Segmented isolated utterances |  | ● Standard (GRID words cut from sentences.) |
| M08 Output | Word class (9, 27 or 10 classes) | Word class |  | ● Standard (SoftMax output.) |
| M09 Confirmation | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus labels | Corpus labels |  | ● Standard (As distributed.) |
| M12 Evaluation | Own splits; benchmark values from another split; baseline CNN trained on lips versus non-lips; one run each | Fixed benchmark split or published protocol, earlier deep isolated-unit recognizers | 10 of 15 | ▼ Behind (Undoes the claim of beating CNN + LSTM.) |
| M13 Hardware & limits | No compute, latency or parameter figure | Not reported |  | ✕ Not reported (None given.) |

</details>

## Verdict

At publication the headline results, 98% on ten MIRACL-VC1 words with seen speakers and 63.22% with the test speaker held out [[1]](#ref-1), shared no measure with the 93.4% and 62.1% they claim to beat: those come from HOG features of colour and depth images plus MBH with an HMM, under a speaker-independent split the authors concede differs and a seen-speaker split they do not give [[2]](#ref-2); a [later] recurrent CNN reports 90.67% on the same words under its own split [[3]](#ref-3). The changed component, a frozen convolutional-autoencoder frame encoder feeding an LSTM, is standard: Petridis and Pantic had fed deep-autoencoder frame features to an LSTM in 2016 [[4]](#ref-4), and unsupervised pre-training of the frame encoder appears in 6 of 14 earlier deep isolated-word recognizers whose method is described (Appendix). Evaluation is behind: both benchmark claims cross splits, and the 6.16-point gain on nine LRW words is measured against a frozen CNN trained to tell lips from non-lips<!--calc-->. The claim of beating CNN + LSTM (Sec. 6) is therefore untested, since the family that claim stands for trains the CNN on words.

## Against the field, component by component

### M06 Frame encoder: frozen convolutional autoencoder

**Usual approach:** 9 of 14 earlier deep isolated-word recognizers whose method is described train the frame encoder with the utterance labels, 6 from random weights [[5]](#ref-5) and 3 after RBM pre-training [[6]](#ref-6), [[7]](#ref-7); 5 of 14 keep it fixed while the temporal model trains, among them PCA-network filters [[8]](#ref-8) (Appendix). The paper uses a convolutional autoencoder and keeps the word labels away from the encoder (Secs. 4.2 and 6).

**State of the art:** End-to-end encoders lead on the full LRW vocabulary: 93.2% top-1 without word boundaries (95.0% with), audio-token targets in training, mean of three seeds ([later], 2024) [[9]](#ref-9); the paper's nine- and 27-word subsets share no measure with it.

The closest prior is Petridis and Pantic: a deep autoencoder on mouth pixels, fine-tuned on k-means viseme clusters rather than utterance labels, whose bottleneck features feed an LSTM on OuluVS and AVLetters [[4]](#ref-4). The target changes two things, convolutional layers and no fine-tuning on any targets; none of the 15 earlier recognizers trains a convolutional autoencoder (Appendix), but no experiment isolates either change. Freezing runs against the field's evidence: with the front end fixed, Stafylakis and Tzimiropoulos obtained 79.6% on LRW and gained 1.9 points by training end to end [[10]](#ref-10). Verdict: standard.

### M12 Evaluation: comparisons across splits and a baseline trained on another task

**Usual approach:** 10 of 15 earlier recognizers test on a fixed benchmark split or a published protocol (LRW; OuluVS2 with 40 training and 12 test subjects [[6]](#ref-6); AVLetters), so that compared numbers share a test set (Appendix).

**State of the art:** No study shares the paper's MIRACL-VC1 splits; on LRW the official test split with the mean of three seeds is the reference practice ([later], 2024) [[9]](#ref-9).

The authors concede that their 13-1-1 speaker split differs from the 14-1 split behind 62.1% (Sec. 5.3.2); the 1.12-point margin is about 17 of 1,500 test utterances<!--calc-->. For seen speakers the paper does not say how the 2 held-back repetitions are divided, so at most 300 utterances serve validation and test, and with half in the test set one error moves accuracy by 0.67 points<!--calc-->. On LRW the CNN + LSTM arm uses a CNN trained on lip and non-lip patches and then frozen (Sec. 4.1), not the word-trained CNN of the family it stands for, which had reached 83.0% end to end on all 500 words [[10]](#ref-10). Inferring from task size, a nine-way baseline at 79.45% while a frozen word-trained CNN scored 79.6% over 500 words points to a weak baseline<!--calc-->. Tuning on LRW (Sec. 4), reporting only the best approaches (Sec. 5.3) and one run each add selection on top. Verdict: behind (10 earlier recognizers meet the shared-split condition; best read [[10]](#ref-10)).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW subsets of 9 and 27 words, MIRACL-VC1 ten words, GRID words from 5 speakers | Public word corpora | – | standard |
| M02 Training-only supervision | Word class labels | Utterance class labels | – | standard |
| M03 Training and adaptation | Autoencoder trained on mouth crops with mean squared error, then LSTM on fixed features | Two-stage training | – | standard |
| M04 Use-time action | Voiced speech, video only at classification | Video of voiced speech | – | standard |
| M05 Sensors | Greyscale mouth crops from a Haar cascade | Mouth-region video crops | – | standard |
| M06 Processing and decoding | Frozen convolutional-autoencoder encoder (100 features per frame) feeding an LSTM (512 units) | Frame encoder trained with the utterance labels, earlier deep isolated-unit recognizers whose method is described (9) | – | standard |
| M07 Lexicon and LM | Pre-segmented word clips, padded to 29 or 25 frames | Segmented isolated utterances | – | standard |
| M08 Output | Word class (9, 27 or 10 classes) | Word class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Corpus labels | Corpus labels | – | standard |
| M12 Evaluation | Own splits; benchmark values from another split; baseline CNN trained on lips versus non-lips; one run each | Fixed benchmark split or published protocol, earlier deep isolated-unit recognizers (10) | – | behind |
| M13 Device and cost | No compute, latency or parameter figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Breaks the set benchmarks" (Abstract): neither MIRACL-VC1 comparison shares a split or the input (greyscale video against colour plus depth, Tables 4-5) with its reference [[2]](#ref-2).
- Train and test accuracy diverge (97.91% against 85.61%, Table 2; 92.29% against 63.22%, Table 5); the 27-word and GRID results have no baseline (Tables 3 and 6).
- Garg et al. are credited to the reference list's MIRACL-VC1 entry of Rekik et al. (Sec. 2).

## What the field needs next

- M06: one encoder trained with word labels from random weights, initialised from the autoencoder and fine-tuned, and frozen, on one split with several seeds.
- M03: autoencoder pre-training on unlabelled lip video beyond the labelled clips.
- M12: the official LRW test set and a published speaker-held-out MIRACL-VC1 protocol.

## Questions for the authors

- Which LRW words were used, and are the 50 test clips per word the official ones?
- How many test utterances lie behind 98%, and under which split did Rekik et al. obtain 93.4%?
- How many runs lie behind each table, and how were epochs and architecture chosen?
- What do the baseline CNN trained with word labels and the fine-tuned autoencoder encoder reach?

## Appendix: literature search

- M06 and M12, isolated-word-lipreading-frame-attention-and-test-split; inclusion rule: deep-network recognizers that report their own visual-only accuracy for a closed set of isolated words, digits, letters or short phrases from camera video, any corpus, merged by real title; sentence or continuous transcription, keyword spotting, audio-visual-only results, hand-engineered features without a deep network, synthesis, enhancement, separation and perception studies, surveys and theses excluded. Re-dated against 2018-05: prior before 2017-11, [concurrent] 2017-11 to 2018-11. Every recognizer the target cites was checked: Chung and Zisserman 2016, Garg et al. 2016 and Wand et al. 2016 are in the population; Rekik et al. 2014 and 2015 use hand-crafted HOG and MBH features with a non-deep classifier and fall outside the deep-network rule. Deep-autoencoder lip readers before the window are named separately [[11]](#ref-11).
- Candidates: slot-filled 77 records selected by component text and title; pattern match 131 unique records with a main-text keyword scan added; all 137 candidates decided, 100 excluded. Known-item recall 0.56 (5 of 9 deep recognizers listed in two other topic tables, the four missed ones added); the 3 deep recognizers the target cites are all in the population.
- Labels, prior (15 unique studies; 13 with source text, 1 described by the target, 1 without source text and not described), frame-encoder training: from random weights with the utterance labels 6 [[5]](#ref-5), [[10]](#ref-10); RBM pre-training then end-to-end training 3 [[6]](#ref-6), [[7]](#ref-7); deep autoencoder fine-tuned on viseme clusters, fixed while the LSTM trains 1 [[4]](#ref-4); PCA-network filters kept fixed 2 [[8]](#ref-8); a network trained on another labelled task kept fixed 2. Encoder trained with the utterance labels 9 of 14, unsupervised pre-training 6 of 14, encoder fixed while the temporal model trains 5 of 14, convolutional autoencoder 0 of 15; fixed benchmark split or published protocol 10 of 15. [Concurrent]: 8. Tier: confirmed.
- Absence check for convolutional autoencoders: main-text keyword search over the whole collection, 45 hits, 3 first public before 2018-05 (the target, a canonically correlated autoencoder and a table string), each decided at the matching passage.
- Read: [[1]](#ref-1), [[4]](#ref-4), [[6]](#ref-6), [[10]](#ref-10), [[11]](#ref-11), [[9]](#ref-9), [[3]](#ref-3).
- Standing: ten-word MIRACL-VC1 accuracy, visual only, seen-speaker and held-out-speaker protocols compared separately; LRW subsets share no measure with full-vocabulary LRW results.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Parekh, D., Gupta, A., Chhatpar, S., Yash, A., Kulkarni, M. “Lip Reading Using Convolutional Auto Encoders as Feature Extractor.” *arXiv preprint (also IEEE 5th International Conference for Convergence in Technology, I2CT 2019)*, 2018. doi:[10.1109/I2CT45611.2019.9033664](https://doi.org/10.1109/I2CT45611.2019.9033664). arXiv:[1805.12371](https://arxiv.org/abs/1805.12371). Target. [wiki: arxiv-1805.12371](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.12371/article.md)
2. <a id="ref-2"></a>Rekik, A., Ben-Hamadou, A., Mahdi, W. “Human Machine Interaction via Visual Speech Spotting.” *Advanced Concepts for Intelligent Vision Systems (ACIVS 2015), Lecture Notes in Computer Science 9386*, 2015. doi:[10.1007/978-3-319-25903-1_49](https://doi.org/10.1007/978-3-319-25903-1_49). Prior; HOG and MBH features with an HMM on MIRACL-VC1; values as quoted by the target.
3. <a id="ref-3"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Later; 90.67% on MIRACL-VC1 words under its own seen-speaker split. [later] [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
4. <a id="ref-4"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Prior; deep autoencoder frame features fed to an LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
5. <a id="ref-5"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; LRW benchmark. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
6. <a id="ref-6"></a>Petridis, S., Li, Z., Pantic, M. “End-To-End Visual Speech Recognition With LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Prior; RBM-pretrained encoder trained jointly with LSTMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
7. <a id="ref-7"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; RBM pre-training, then end-to-end training. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
8. <a id="ref-8"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision – ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 264-276. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; PCA-network filters learned without labels, fixed, then LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
9. <a id="ref-9"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; state of the art for visual-only LRW word accuracy. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
10. <a id="ref-10"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; fixed versus end-to-end trained front end on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
11. <a id="ref-11"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Prior; video-only deep autoencoder on mouth regions. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)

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
- [`components/M06/isolated-word-lipreading-frame-attention-and-test-split.csv`](../../components/M06/isolated-word-lipreading-frame-attention-and-test-split.csv): M06 topic "isolated-word-lipreading-frame-attention-and-test-split", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.
- [Deep Word Embeddings for Visual Speech Recognition](../deep-word-embeddings-for-visual-speech-recognition/) (2018). Best LRW lip reading of late 2017 without word boundaries (84.33%, 1.36 points over the prior best); its 88.08% needs boundaries given at test. First to enrol unseen words from examples.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
