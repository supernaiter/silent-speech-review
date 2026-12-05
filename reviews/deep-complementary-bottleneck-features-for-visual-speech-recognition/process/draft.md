# Deep Complementary Bottleneck Features for Visual Speech Recognition

Petridis, S., Pantic, M. · ICASSP 2016 · 2016 · [DOI:10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088)

## Verdict

The paper [[1]](#ref-1) changes the visual front end (M06) and its training targets (M02); both are standard. Its priority claim fails: in July 2015 Takashima et al. took 30-unit bottleneck features from a network fed 12 × 24 lip-image pixels [[2]](#ref-2), and DCT concatenated with bottleneck features at use time is the design of Sui et al. [[3]](#ref-3). What is new is injecting DCT into the bottleneck during fine-tuning (0 of 122 prior lip-reading decoders, pattern match, Appendix), but its gain over plain concatenation, 2.0 points on OuluVS and 2.7 on AVLetters from a lone run each (Table 1), is the size of the run-to-run spread on the same AVLetters protocol, SD 1.2 to 2.0 [[4]](#ref-4), [[5]](#ref-5) (inference). On that protocol the best result, 58.1%, is 6.3 points below a 2011 autoencoder (inference), and the authors' own [later] end-to-end model reaches 66.3% mean over ten runs [[5]](#ref-5). The k-means targets (M02) and the LSTM (M06) have no comparison with forced-alignment labels or an HMM (Table 1).

## Against the field, component by component

### M06 Front end and temporal model: DCT-complementary pixel bottleneck, LSTM

**Usual approach:** Of 122 lip-reading decoders first public before 2015-09 (pattern match, mention counts, Appendix), 96 name hand-crafted features (61 DCT), 10 learned deep features and 5 a neural network on pixel input; 111 name an HMM and 4 a recurrent network. The paper concatenates a 50-unit pixel bottleneck with DCT and classifies frames with an LSTM (Sec. 3).

**State of the art:** On the same AVLetters split (26 letters, chance 3.8%) (inference), the group's [later] end-to-end model (2019) reaches 66.3% mean (SD 2.0) over ten runs, maximum 69.2% [[5]](#ref-5), against the paper's 58.1% (Table 1).

The authors' three named priors do start from PCA or LBP (Sec. 1): Ngiam et al. whiten each ROI to 32 PCA dimensions [[4]](#ref-4); the [concurrent] Ninomiya et al. use eigenface scores [[6]](#ref-6). Noda et al. had trained a CNN on raw mouth images [[7]](#ref-7). The decisive prior is uncited: Takashima et al. fed 12 × 24 luminance lip images to a convolutive bottleneck network and reached 50.9% visual-only word recognition with its 30-unit bottleneck [[2]](#ref-2). Use-time DCT concatenation is Sui et al.'s: in the [concurrent] [[8]](#ref-8) Table 4 their bottleneck feature goes from 57.3% to 67.8% with DCT. DCT injection during fine-tuning has no prior among the 122 (Appendix), but with ±2.4 (2 s.d.) initialisation noise on AVLetters [[4]](#ref-4), two lone runs differ by about 1.7 points SD (inference), so a lone run per dataset cannot establish 2.0–2.7 points. The LSTM, the only classifier (Table 1), is untested against the usual HMM and the recurrent priors [[9]](#ref-9), [[10]](#ref-10). Verdict: standard.

### M02 Training targets: k-means image clusters

**Usual approach:** Of the 122 prior decoders (pattern match, mention counts, Appendix), 46 name a neural network; 8 name forced-alignment frame labels, as in [[7]](#ref-7) and [[2]](#ref-2); clustering pseudo-targets: 0. The corpora lacking viseme labels, the paper fine-tunes on 15 k-means clusters (Sec. 3).

**State of the art:** The [later] end-to-end model (2019) labels every frame with its utterance label, votes per sequence, and reaches 66.3% (SD 2.0) on AVLetters [[5]](#ref-5).

Clustering needs no audio or transcripts, a real difference from forced alignment. With no bottleneck features reported before fine-tuning (Table 1), the targets have no measured effect, and 15 clusters chosen as "the usual number of visemes" (Sec. 3) are not shown to be visemes. Verdict: standard.

### M12 Evaluation: repetition splits, no spread, size chosen on test

**Usual approach:** Of the 122 prior decoders (pattern match, mention counts, Appendix), 50 name speaker-independent and 37 speaker-dependent evaluation, 34 a standard deviation or significance test, 8 a validation set and 6 chance level. Both splits hold out repetitions of seen speakers (Sec. 4.1).

**State of the art:** [[5]](#ref-5) (2019) runs the same AVLetters split ten times: 66.3% (SD 2.0).

[[4]](#ref-4) gives error bars over initialisation on this split. The paper picks bottleneck size 50 by test score (Sec. 4.3) and gives no seeds. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read letters and phrases | Read speech | – | standard |
| M02 Training-only supervision | 15 k-means image clusters | Forced-alignment frame labels named (pattern match 8) | [[5]](#ref-5) (2019): utterance labels, 66.3% | standard |
| M03 Training and adaptation | Per-corpus training, no adaptation | Per-corpus training | – | standard |
| M04 Use-time action | Pre-segmented utterance clips | Pre-segmented clips common | – | standard |
| M05 Sensors | Camera mouth ROI, 30 x 40 or 32 x 32 | Camera video | – | standard |
| M06 Processing and decoding | Pixel bottleneck with DCT injected, + DCT, LSTM | Hand-crafted features named (DCT in 61) (pattern match 96) | [[5]](#ref-5) (2019): AVLetters 66.3% (SD 2.0) | standard |
| M07 Lexicon and LM | None, closed vocabulary | No LM | – | standard |
| M08 Output | 26 letters or 10 phrases | Utterance classes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus utterance labels | Corpus references | – | standard |
| M12 Evaluation | Repetition splits, no spread | Both splits common: speaker-independent named (pattern match 50) | [[5]](#ref-5) (2019): ten runs, 66.3% (SD 2.0) | standard |
| M13 Device and cost | Offline laboratory study | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Priority.** The claim to be "the first work that extracts DBNFs for visual speech recognition directly from pixels" (Abstract) is contradicted by [[2]](#ref-2) (Appendix), which "only three works" (Sec. 1) omits.
- **Complementarity.** "Clearly shows" (Sec. 4.4) rests on 7 of 260 AVLetters and 8 of 400 OuluVS test utterances (inference), no spread, size picked on test.
- **Internal inconsistency.** At size 50, Sec. 4.3 gives DBNF-C 50.8% on AVLetters, Table 1 48.5%; on OuluVS DBNF-C peaks at size 60 (Sec. 4.3).
- **Segmentation.** Both corpora supply one clip per utterance (Sec. 2) and the label is a majority vote over it (Sec. 4.2), which contradicts modelling "without explicit knowledge of the beginning and end" (Sec. 4.4).
- **Baselines.** The authors discount Ngiam et al.'s result for extra unlabelled data (Sec. 4.4); Bakry and Elgammal's 65.3% on the same split [[5]](#ref-5) goes unmentioned.

## What the field needs next

- M06: DCT-injected versus plain bottleneck over ten seeds, size chosen on a validation split.
- M02: autoencoder-only, k-means and utterance-label targets compared on the same features.
- M06: the same features with an HMM and an LSTM.

## Questions for the authors

- How many runs stand behind each Table 1 cell, and how large is their spread?
- Were normalisation statistics fitted on training data only (Sec. 4.1)?
- Is DBNF-C on AVLetters at size 50 48.5% or 50.8%?

## Appendix: literature search

Population for every topic: lip-reading, VSR or AVSR decoders whose ledger names optical-camera input (or whose title names a lip-reading term), non-decoders removed by a checked list and a recognizer-term filter, versions merged; 1,359 ledger folders and 975 unique studies by pattern match. Dated against the target's first public month 2016-03 (ICASSP 2016): prior before 2015-09 (122 studies), [concurrent] 2015-09 to 2016-09 (19), [later] (727), 1 date unresolved. Counts are full-text pattern matches with reference lists removed; related-work mentions count, so they are upper bounds.

**M06, deep-bottleneck-visual-features-lipreading.** Inclusion rule: decoders classified by the visual front end their text names (bottleneck features, deep autoencoder, learned deep features, pixel-input network, hand-crafted features, hand-crafted features injected into a hidden layer or trained to be complementary). Slot-filled M06: 7,345 unique studies; pattern match 975 unique studies. Prior (122): hand-crafted 96, DCT 61, learned deep features 10, pixel-input network 5, deep autoencoder 2, bottleneck 1 (an audio autoencoder), injection into a hidden layer 0, complementary training 0. [Concurrent] (19): bottleneck 4, incl. [[6]](#ref-6), [[8]](#ref-8), [[11]](#ref-11). [Later] (727): bottleneck 137. Priors found by citation tracking: [[2]](#ref-2), [[3]](#ref-3) (reference 8 of the target). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[11]](#ref-11); state of the art [[5]](#ref-5). Known-item recall 1.0 (5 of 5).

**M06, lipreading-temporal-model-and-feature-learning.** Inclusion rule: the same population, classified by temporal and visual model named. Slot-filled M06: 7,345 unique studies; pattern match 975 unique studies. Prior (122): HMM 111, SVM 15, time-delay network 9, recurrent network 4 (two decoders: [[9]](#ref-9), [[10]](#ref-10)). [Concurrent] (19): recurrent 3, incl. [[12]](#ref-12). [Later] (727): recurrent 469, HMM 242. Read in full: [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12). Known-item recall 1.0 (9 of 9).

**M02, visual-network-frame-training-targets.** Inclusion rule: the same population, classified by the frame-level target named for a neural network on visual input (forced-alignment labels, HMM-state targets, viseme labels, clustering pseudo-targets); k-means for HMM initialisation or segmentation does not count. Slot-filled M02: 31 unique studies; pattern match 975 unique studies; design counts come from full text. Prior (122): neural network 46, forced alignment 8, HMM-state targets 5, viseme labels 1, clustering pseudo-targets 0. [Concurrent] (19): forced alignment 4, clustering 0. [Later] (727): forced alignment 57, clustering 16. Read in full: [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 0.75 (3 of 4).

**M12, lipreading-speaker-dependence-protocol.** Inclusion rule: the same population, classified by evaluation partition, variability reporting, selection set and chance level. Slot-filled M12: 6,960 unique studies; pattern match 975 unique studies. Prior (122): speaker-independent 50, speaker-dependent 37, variability or significance 34, validation set 8, chance level 6. [Later] (727): variability 268, validation set 231. Read in full: [[4]](#ref-4); state of the art [[5]](#ref-5). Known-item recall 1.0 (8 of 8).

Same-group priors: the authors' earlier audiovisual work classified laughter versus speech from tracked facial-point shape features, as listed in the [concurrent] [[13]](#ref-13); none extracts bottleneck features or recognises speech content.

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-complementary-bottleneck-features-for-visual-speech-recognition.bib](deep-complementary-bottleneck-features-for-visual-speech-recognition.bib).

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
