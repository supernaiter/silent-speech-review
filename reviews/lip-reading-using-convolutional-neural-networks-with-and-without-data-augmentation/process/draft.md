# Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models

Tayyip Ozcan, Alper Basturk. Balkan Journal of Electrical & Computer Engineering 7(2):195-201, 2019. DOI: [10.17694/bajece.479891](https://doi.org/10.17694/bajece.479891)

## Verdict

The headline 54.62% letter accuracy on AVLetters (video only, speakers seen in training, third repetition held out) [[1]](#ref-1) was about ten points below the best earlier results on that protocol, 64.4% [[2]](#ref-2) and 65.13% [[3]](#ref-3), and remains below today's 66.3% [[4]](#ref-4) [concurrent]<!--calc-->. Tiling 20 frames into one image for a CNN (M06) is behind: three earlier letter decoders score higher on the same protocol (Appendix), and the tiling came from OuluVS2 work [[5]](#ref-5). ImageNet initialisation plus eight noise- and filter-based copies per image (M03) is standard: its effect is mixed and not separated from the extra updates. Both conclusions, that augmentation is "a good way of getting more successful results" and that AlexNet "gave the best success rate" (p. 199-200), rest on the best of 18 test-set evaluations, the ranking on a 0.39-point lead, so neither holds as stated<!--calc-->.

## Against the field, component by component

### M06 Recognizer: frames tiled into one still image

**Usual approach:** All 16 earlier letter decoders with a record treat the clip as a frame sequence, 11 with hand-engineered features and 5 with learned ones [[6]](#ref-6) (Appendix); the paper tiles 20 frames as a 5x4 image (p. 197) for a small CNN, AlexNet or GoogLeNet.

**State of the art:** On the same split, video only, 66.3% over ten runs [[4]](#ref-4) [concurrent] (2019); the best earlier figure is 64.4% ± 2.4% (2 s.d.) [[2]](#ref-2) (2011). The paper trails them by 11.68 and 9.78 points<!--calc-->.

Three earlier studies on the repetition protocol report higher video-only accuracy: 64.4% [[2]](#ref-2), 65.13% with one repetition held out [[3]](#ref-3) and 58.1% on the identical 520/260 split [[6]](#ref-6); the best was read, so the behind rule (best comparable work) is met. The image conversion listed as a contribution (p. 195) follows Saitoh et al. [[5]](#ref-5), as Jang et al. note [[7]](#ref-7) [concurrent]. On the same split a plain CNN on tiled frames reached 39.23% [[8]](#ref-8) [concurrent]. The authors concede the autoencoder [[2]](#ref-2) is better (p. 199). Verdict: behind.

### M03 Training: noise and filter augmentation, ImageNet initialisation

**Usual approach:** 14 of 16 earlier letter decoders with a record train on the labelled clips alone (Appendix); Tian and Ji used ImageNet-pretrained VGG-16 features of AVLetters lips with temporal-shift augmentation [[9]](#ref-9). Pixel-noise and filtering copies (p. 198) appear in none of the 16 (Appendix).

**State of the art:** The best video-only result on this split, 66.3% [[4]](#ref-4) [concurrent] (2019), uses the letter clips alone; audio-trained models score higher [[10]](#ref-10), a different condition.

The claim that AlexNet transfer was used "for the first time on the AvLetters dataset" (p. 195) holds for AlexNet by name only, given VGG-16 transfer on AVLetters in 2017 [[9]](#ref-9) (Appendix). With the same 520 labelled clips on both sides, six of nine pairs in Table I improve, two drop and one ties<!--calc-->. At the best settings the gain is 52.31% to 54.62%, 2.31 points or 6 of 260 test clips<!--calc-->, inside the 2-s.d. band of 2.4 points that Ngiam et al. report on this split [[2]](#ref-2). With 100 epochs in every row, augmented runs also take several times more updates<!--calc-->. Verdict: standard.

### M12 Evaluation: model choice on the test clips

**Usual approach:** 15 of 16 earlier letter decoders with a record state a split by held-out repetitions or speakers (Appendix); the paper's third-repetition test is that protocol (p. 197).

**State of the art:** The strongest same-split study averages ten runs, with standard deviations of 2.0 to 2.1 points [[4]](#ref-4) [concurrent] (2019).

With only a training and a test folder (p. 197), each of 18 configurations is run once and the best reported. AlexNet leads the designed CNN with augmentation by 54.62% to 54.23%, one test clip<!--calc-->. The designed CNN without augmentation at minibatch 8 scored 3.46%, under the 3.85% chance level of 26 classes, a failed run that supplies the largest augmentation gain<!--calc-->. The authors' "there is not an absolute winning model" (p. 200) is what the data support. Verdict: standard for the split; the test-set selection undoes the ranking and the augmentation conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | AVLetters | Public letter benchmark | – | standard |
| M02 Training-only supervision | Letter labels | Class labels | – | standard |
| M03 Training and adaptation | ImageNet initialisation; 8 noise and filter copies | Letter clips alone; of 16 (14) | [[4]](#ref-4) 66.3%, same split, video only (2019) | standard |
| M04 Use-time action | Voiced speech video | Voiced speech video | – | standard |
| M05 Sensors | Corpus lip regions | Mouth crops | – | standard |
| M06 Processing and decoding | 20 frames tiled as one image; CNN | Frame sequence; of 16 (16) | [[4]](#ref-4) 66.3%, same split, video only (2019) | behind |
| M07 Lexicon and LM | Argmax, 26 classes | Argmax | – | standard |
| M08 Output | Letter | Class label | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | Corpus labels | Corpus labels | – | standard |
| M12 Evaluation | Third repetition test; best of 18 test-set runs | Repetition or speaker split; of 16 (15) | [[4]](#ref-4) mean of 10 runs (2019) | standard |
| M13 Device and cost | Not reported | Not reported offline | – | not applicable |

## Where the claims outrun the evidence

- "Data augmentation is a good way of getting more successful results" (p. 200): mixed across pairs, within run spread at the best settings, confounded with updates.
- Low rates are blamed on too little data (p. 199), yet an end-to-end network trained on the same 520 clips reaches 65.9% [[4]](#ref-4) [concurrent].
- Table II (p. 200) omits the 58.1% reported on the identical split [[6]](#ref-6), above all three of the paper's rows, and calls its rows "standardized" (p. 199) without naming their split.

## What the field needs next

- M12: mean and spread over seeds, hyper-parameters chosen on held-out training repetitions.
- M03: augmentation ablated at a fixed number of updates, by noise type, filter and colour copy.
- M06: tiled images against a temporal front end with the same initialisation, split and budget.

## Questions for the authors

1. Were minibatch size, epochs and learning rate chosen on data other than the 260 test clips?
2. Does the augmented set keep the original image, and how many images per epoch result?
3. How many runs stand behind each cell of Table I?
4. Which split do the rows from reference 18 use?

## Appendix: literature search

Target first public 2019-04 (BAJECE 7(2), issue dated 2019-04-30; accepted 2019-04-03); prior means first public before 2018-10, [concurrent] 2018-10 to 2019-10. One population serves all three topics.

- Population: isolated-letter lip-reading decoders (video input, visual-only or audio-visual, one letter class per clip) reporting a letter result, merged by real title; candidates are every record of the two letter topic tables below (M12 and M06) plus every work the target cites. Every candidate received a decision: 20 prior studies included (16 with a record, 4 without: Matthews et al. 2002 and Feng et al. 2017, both cited by the target, and two letter studies carried over from the M12 topic table), 3 [concurrent], 6 later; excluded were surveys, corpora without a letter result, related-work mentions, continuously spelled letter sequences, digit or word corpora (CUAVE, OuluVS2, LRW) and the target.
- M06, avletters-cuave-learned-visual-features. Inclusion rule: the 16 prior letter decoders with a record, labelled by whether the recognizer treats the clip as a frame sequence or as frames tiled into one image, and by whether features are hand-engineered or learned. Topic-table counts: slot-filled 7345 unique studies; keyword matches 91 unique AVLetters or CUAVE studies. Design labels (confirmed): frame sequence 16 of 16, tiled image 0 of 16; hand-engineered 11, learned 5; video-only results on the repetition protocol above 54.62%: 3. Known-item recall over the letter decoders the target cites that are in the collection (Ngiam et al.): 1.0. Deciding priors read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[10]](#ref-10); tiling precedent read at the matching passage of [[7]](#ref-7) and [[8]](#ref-8); state of the art: [[4]](#ref-4).
- M03, visual-front-end-external-pretraining. Inclusion rule: the same 16 prior letter decoders, labelled by ImageNet or other external pre-training, external unlabelled corpora and training-data augmentation (temporal shifts, pixel noise, filtering, geometric or colour copies); methods named only in related work do not count. Topic-table counts: slot-filled 1526 unique studies; keyword matches 1178 unique studies. Design labels (confirmed): letter corpus alone without augmentation 14 of 16; ImageNet-pretrained features with temporal-shift augmentation 1; external unlabelled corpora 1; pixel-noise or filtering copies 0. Known-item recall 1.0, as above. Read: [[9]](#ref-9), [[2]](#ref-2).
- M12, letter-lipreading-test-split. Inclusion rule: the same 16 prior letter decoders, labelled by whether a split by held-out repetitions or speakers is stated; run spread on the AVLetters third-repetition split from the studies that report one. Topic-table counts: slot-filled 6960 unique studies; keyword matches 53 unique studies. Design labels (confirmed): split stated 15 of 16 (Tian and Ji state none for AVLetters); Ngiam et al. state the third-repetition test (Sec. 4.1), which the topic table had recorded as not located. Known-item recall 1.0, as above. Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation.bib](lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation.bib).

1. <a id="ref-1"></a>Ozcan, T., Basturk, A. “Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models.” *Balkan Journal of Electrical & Computer Engineering*, 2019, 7(2), 195-201. doi:[10.17694/bajece.479891](https://doi.org/10.17694/bajece.479891). [wiki: w2944749979-turkishcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2944749979-turkishcnn/article.md)
2. <a id="ref-2"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
3. <a id="ref-3"></a>Bakry, A., Elgammal, A. “Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1601.05861](https://arxiv.org/abs/1601.05861). [wiki: arxiv-1601.05861](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.05861/article.md)
4. <a id="ref-4"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Numbers taken from arXiv v4 (2019-07). [concurrent] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
5. <a id="ref-5"></a>Saitoh, T., Zhou, Z., Zhao, G., Pietikäinen, M. “Concatenated Frame Image Based CNN for Visual Speech Recognition.” *Computer Vision - ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 277-289. doi:[10.1007/978-3-319-54427-4_21](https://doi.org/10.1007/978-3-319-54427-4_21). Described by Jang et al. 2019 and Mesbah et al. 2019.
6. <a id="ref-6"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
7. <a id="ref-7"></a>Jang, D., Kim, H., Je, C., Park, R., Park, H. “Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images.” *IEEE Access*, 2019, 7, 90125-90131. doi:[10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166). [concurrent] [wiki: doi-10.1109-access.2019.2927166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2019.2927166/article.md)
8. <a id="ref-8"></a>Mesbah, A., Berrahou, A., Hammouchi, H., Berbia, H., Qjidaa, H., Daoudi, M. “Lip Reading with Hahn Convolutional Neural Networks.” *Image and Vision Computing*, 2019. doi:[10.1016/j.imavis.2019.04.010](https://doi.org/10.1016/j.imavis.2019.04.010). [concurrent] [wiki: w3082193865-hahncnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w3082193865-hahncnn/article.md)
9. <a id="ref-9"></a>Tian, C., Ji, W. “Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading.” *arXiv preprint*, 2017. arXiv:[1701.04224](https://arxiv.org/abs/1701.04224). [wiki: arxiv-1701.04224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.04224/article.md)
10. <a id="ref-10"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.538](https://doi.org/10.1109/CVPR.2017.538). arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
