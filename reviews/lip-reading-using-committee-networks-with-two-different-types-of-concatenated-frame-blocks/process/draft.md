# Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images

Dong-Won Jang, Hong-In Kim, Changsoo Je, Rae-Hong Park, Hyung-Min Park. IEEE Access 7, 90125-90131, 2019. [doi:10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166)

## Verdict

On the OuluVS2 ten-phrase task (12 unseen test speakers, no external data) the committee's 90.9% [[1]](#ref-1) was below the best earlier comparable result, 91.8% mean of 10 runs on the frontal view [[2]](#ref-2), and a [concurrent] model reaches 93.6% under the same conditions [[3]](#ref-3). Its claim to beat the state of the art without large-scale pre-training holds against the rows of its Table 6, not against that uncited prior. The changed front end, two tiled-frame images (whole mouth; patches around 16 lip landmarks) whose CNN posteriors are averaged, is standard: an earlier OuluVS2 decoder combined two representations of the mouth video [[4]](#ref-4), and landmark-patch appearance was already a lip-reading feature [[5]](#ref-5). Training on OuluVS2 alone is standard. Evaluation is behind: the landmark subset and the committee size were chosen on the test speakers, and the patch image beats the whole-mouth image only for the chosen subset. The camera view is not stated, though the Table 6 rows are frontal-view figures.

## Against the field, component by component

### M06 Processing: two tiled-frame images and a committee

**Usual approach:** 8 of the 9 earlier OuluVS2 phrase decoders feed whole-mouth crop pixels alone to one network (Appendix), as in the tiled-frame CNN the first image type follows [[6]](#ref-6). The paper adds an image of 39 x 39 patches centred on 16 landmarks and averages eight separately trained CNNs.

**State of the art:** the [concurrent] raw-plus-difference-image model (2019) reaches 93.6% mean of 10 runs, maximum 95.6%, frontal and OuluVS2 only [[3]](#ref-3); the paper is 2.7 points short of it and 0.9 points short of the 2017 single-stream mean <!--calc-->.

Neither half is new. Two representations of the same mouth video, raw and difference images fused by a BLSTM, gave 84.5% on this corpus in 2017 [[4]](#ref-4); the paper describes that work as needing additional training data (Sec. I), yet it used only the 40 OuluVS2 training speakers. Patch active appearance models built from 17 x 17 pixel neighbourhoods of the landmarks already outperformed holistic appearance for lip reading [[5]](#ref-5). Its gain is small: at eight members the mixed committee reaches about 90.9% against about 90.1% for patch networks alone (Fig. 5), while single patch networks range from 87.2% to 90.6% across ten initialisations (Table 5). The authors concede the patch image needs near-frontal faces (Sec. III-C). Verdict: standard.

### M03 Training: temporal crops and a slim network

**Usual approach:** 8 of the 9 earlier OuluVS2 phrase decoders use no external data (Appendix); the exception, a CNN pre-trained on BBC data, reaches 93.2% frontal [[7]](#ref-7). The paper follows the majority with random temporal crops resampled to 20 frames and a VGG-m cut from 64 to 24 first-layer kernels.

**State of the art:** the [concurrent] small-data model (2019) reaches 93.6% without external data [[3]](#ref-3).

No ablation removes the augmentation. The cost result is clear: about 1.1 GFLOPs and 32 MB for eight members against 1.684 GFLOPs and 377 MB for one VGG-m (Table 3), at similar single-network accuracy (Table 2). Verdict: standard.

### M12 Evaluation: choices made on the test speakers

**Usual approach:** 4 of the 6 earlier OuluVS2 phrase decoders in the collection hold out validation speakers or cross-validate inside the 40 training speakers (Appendix), for example a 35/5 split [[8]](#ref-8). The paper mentions no validation data (Sec. II-III).

**State of the art:** the best prior frontal result (2017), 91.8% mean of 10 runs, reports its spread and validates inside the training speakers [[2]](#ref-2).

Two named conclusions rest on test-set choices. The patch image beats the whole-mouth image (Sec. I) after the corner landmarks were dropped because that subset scored best on the test speakers: with all 18 landmarks it scores 83.9% against 86.9% for the whole-mouth image, with 16 it scores 89.1% (Tables 2 and 4). The committee size of eight was set where test accuracy saturated (Fig. 5). Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Phrases spoken aloud, recorded corpus | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Phrase labels from the corpus prompts | Prompt labels | – | standard |
| M03 Training and adaptation | Temporal crops resampled to 20 frames; slim VGG-m from scratch | Trained on the OuluVS2 training speakers only (8) | – | standard |
| M04 Use-time action | Ten everyday English phrases, speaker independent | Small closed set of phrases or words | – | standard |
| M05 Sensors | OuluVS2 video; camera view not stated | Frontal view named | – | not reported |
| M06 Processing and decoding | Whole-mouth and landmark-patch tiled images; eight CNNs averaged | Whole-mouth crop pixels, one representation, one network (8) | 93.6%, frontal, OuluVS2 only [[3]](#ref-3) [concurrent] | standard |
| M07 Lexicon and LM | None (closed-set classifier) | None | – | not applicable |
| M08 Output | One of ten phrase labels | Closed-set label | – | standard |
| M09 Confirmation | None (offline evaluation) | None | – | not applicable |
| M10 Correction | None (offline evaluation) | None | – | not applicable |
| M11 Reference construction | Prompted phrase identity | Prompted labels | – | standard |
| M12 Evaluation | Landmark subset and committee size chosen on the test speakers | Validation inside the training speakers (4) | 91.8%, frontal, validated [[2]](#ref-2) | behind |
| M13 Device and cost | About 1.1 GFLOPs, 32 MB (eight members) | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Outperformed the state-of-the-art methods without pre-training" (Abstract): a frontal, OuluVS2-only 91.8% mean (94.7% maximum) from 2017 is missing from Table 6 [[2]](#ref-2).
- The same single patch network scores 83.9% in Table 2 and 88.9% in Table 5; the 83.9% equals the 18-landmark row of Table 4, which suggests Table 2 used the unselected landmarks <!--calc-->.
- The ±0.7 in Table 6 is undefined; a spread over committee draws from one pool of ten networks would understate retraining spread.
- The complementarity claim (Sec. III-B) rests on Fig. 6, where 5 of the 12 test speakers score below the better single network.

## What the field needs next

- M06: averaging versus learned fusion of the same two images, against the raw-plus-difference baseline [[4]](#ref-4), under one protocol.
- M12: landmark subset and committee size chosen on validation speakers, one test report with retraining spread.
- M05: all five OuluVS2 views, since the patch image depends on landmark detection.

## Questions for the authors

- Which OuluVS2 camera view was used?
- Which landmark set does Table 2 use, and why does it differ from Table 5?
- What does the ±0.7 in Table 6 measure?
- Why is the 2017 BMVC result on the same protocol absent from Table 6?

## Appendix: literature search

- Slot and topic: M06, OuluVS2 phrase front-end representation (also the basis of the M03 and M12 counts).
- Inclusion rule: lip-reading decoders reporting their own speaker-independent OuluVS2 ten-phrase accuracy (40 training / 12 test speakers), from every record naming OuluVS2, versions merged by title, plus the three OuluVS2 phrase decoders the target cites from outside the collection (Saitoh et al. 2016, Lee et al. 2016, Fung and Mak 2018); labels: input representation, combination of networks, external pre-training, held-out validation. Excluded: speech reconstruction, OuluVS2 digits or sentences, the 20-class task, viseme error rates, frontalization-only uses, corpora and surveys. Prior before 2019-01; [concurrent] 2019-01 to 2020-01; [later] after 2020-01.
- Counts: slot filled, 7,345 unique studies with a recorded processing component; 27 unique studies name OuluVS2 in their indexed records and 95 more records by keyword matches in the main text; 125 candidate records, 112 excluded. Prior included: 9 unique decoders (6 in the collection, 3 cited from outside); [concurrent] 2; [later] 1.
- Prior design labels (confirmed, unique studies): whole-mouth crop pixels as the only representation 8 of 9 (7 of them without external data); two representations combined 1 of 9 [[4]](#ref-4); landmark patches 0 of 9; averaging of separately trained networks 0 of 9; external pre-training 1 of 9 [[7]](#ref-7); validation speakers or cross-validation 4 of the 6 in the collection, 2 not classified.
- Landmark-patch keyword check over all records (main text): 6 unique studies; the lip-reading decoders among them are the target, one prior [[5]](#ref-5) and one [later] study.
- Papers read in full: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7), [[5]](#ref-5) (prior); [[3]](#ref-3) (state of the art, [concurrent]).
- Known-item recall: 2 of 2 OuluVS2 phrase decoders that the target cites and the collection holds were found (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks.bib](lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks.bib).

1. <a id="ref-1"></a>Jang, D., Kim, H., Je, C., Park, R., Park, H. “Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images.” *IEEE Access*, 2019, 90125-90131. doi:[10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166). Target; IEEE Access 7, published 8 July 2019. [wiki: doi-10.1109-access.2019.2927166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2019.2927166/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; Tables 2-3 (frontal single view, mean and maximum of 10 runs). [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *arXiv preprint*, 2019. arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Concurrent; Table 1 (raw + difference images, mean of 10 runs). [concurrent] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2017)*, 2017. arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Prior; target ref. 10; Table 1 (raw, difference and two-stream results). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
5. <a id="ref-5"></a>Sterpu, G., Harte, N. “Towards Lipreading Sentences with Active Appearance Models.” *International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14). Prior; patch active appearance models (Fig. 1, Sec. 3-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-lipreading-sentences-with-active-appearance-models) [wiki: isca-sterpu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu17_avsp/article.md) [wiki: arxiv-1805.11688](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11688/article.md)
6. <a id="ref-6"></a>Saitoh, T., Zhou, Z., Zhao, G., Pietikainen, M. “Concatenated Frame Image Based CNN for Visual Speech Recognition.” *Asian Conference on Computer Vision Workshops (ACCV 2016)*, 2016, 277-289. doi:[10.1007/978-3-319-54427-4_21](https://doi.org/10.1007/978-3-319-54427-4_21). Prior; target ref. 8; frontal OuluVS2 result as tabulated by the target and by Petridis et al. 2017.
7. <a id="ref-7"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV 2016)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; target ref. 7; Table 4 (OuluVS2 frontal phrases after external pre-training). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
8. <a id="ref-8"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Audiovisual Fusion with LSTMs.” *International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-8](https://doi.org/10.21437/AVSP.2017-8). Prior; Sec. 4 (training/validation split). [wiki: isca-petridis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis17_avsp/article.md) [wiki: arxiv-1709.04343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.04343/article.md)
9. <a id="ref-9"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Asian Conference on Computer Vision Workshops (ACCV 2016)*, 2016. arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; frontal-view cross-validation and test results. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
