# Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition

Shinnosuke Isobe, Satoshi Tamura, Satoru Hayamizu, Yuuto Gotoh, Masaki Nose. Future Internet 13(7):182, 2021. [doi:10.3390/fi13070182](https://doi.org/10.3390/fi13070182)

## Verdict

On OuluVS2 ten-phrase recognition with one camera view at test, the system averaged 90.95% over the 0-60° views in its [concurrent] conference version [[1]](#ref-1) and 91.18% here [[2]](#ref-2), below the 92.60% of one network trained on all views with the view as a second target (2017) [[3]](#ref-3), [[4]](#ref-4), which no later per-angle phrase result has passed (Appendix). The changed component, an angle classifier picking three of 31 extractors trained on angle subsets (M06), is standard: one model per angle was usual (4 of 7 classified earlier studies), training on all angles existed [[5]](#ref-5), [[3]](#ref-3), and View2View already put an angle classifier in front [[6]](#ref-6). The 1.55-point lead over per-angle BLSTMs (90.65% against 89.1%) [[7]](#ref-7) is not label-matched: the extractors see all five angles plus digit sequences, the baseline one angle's phrases<!--calc-->. Table 4 undercuts the credit given to angle classification: at 45° only 242 of 360 test clips are routed correctly, yet accuracy beats the true-angle run, and the model trained on all angles is never tested. Fixed-weight fusion adds 2.87 points at 0 dB<!--calc-->, but car-interior noise leaves audio-only accuracy at 95.83% or more, whereas 0 dB babble on the same corpus drops it to 28.4% [[8]](#ref-8).

## Against the field, component by component

### M06 Processing: angle handling for single-view multi-angle lip reading

**Usual approach:** Of 10 earlier OuluVS2 studies that report phrase accuracy at non-frontal angles with one view at test, the 7 whose design is stated split into one model per angle trained on that angle only (4, for example [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8)), one model trained on all angles (2: [[5]](#ref-5), [[3]](#ref-3)) and an angle classifier followed by mapping to the frontal view (1: [[6]](#ref-6)) (Appendix). The paper instead lets a per-frame angle classifier choose three of 31 angle-subset 3D-CNNs and concatenates their features (Sec. 3.1.2).

**State of the art:** Still Han et al. 2017 [[3]](#ref-3): 95.00/93.10/91.70/90.60% at 0/30/45/60° (mean 92.60%), as tabulated in 2022 [[4]](#ref-4). The paper is 3.98 points behind at 0°, 1.72 behind at 30°, 0.51 ahead at 45° and 0.51 behind at 60°<!--calc-->.

The diagonal-view gain is real: 4.08, 3.41 and 3.69 points over the per-angle BLSTM means at 30°, 45° and 60°<!--calc-->, beyond that baseline's 0.6-1.6-point standard deviations over 10 runs [[7]](#ref-7); the authors concede the per-angle system is better at frontal and profile views (Sec. 4.4.2). It comes from training data, not the classifier: the authors credit 45° data in neighbouring models (Sec. 4.4.2), while each baseline saw 1050 utterances of one view [[7]](#ref-7). The closest earlier design, Han et al., one network on all views with phrase and view as joint targets [[11]](#ref-11), is not cited and stays ahead at three of four shared angles. Lipper, a speech-reconstruction system, already classified the same five angles at 96.7% [[12]](#ref-12) (91.39% here, Sec. 4.4.1), on its own split.

Equal-weight decision fusion (Sec. 3.3) is the simplest late fusion; the earlier OuluVS2 audio-visual system fused inside a BLSTM under babble noise [[8]](#ref-8), so no matched comparison exists. Verdict: standard; both ingredients precede the paper (Appendix) and it does not pass Han et al. on matched angles.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten read phrases spoken aloud (OuluVS2) | Read or prompted speech in a recording booth | – | standard |
| M02 Training-only supervision | Phrase class labels only | Class labels of the utterances | – | standard |
| M03 Training and adaptation | 31 3D-CNNs on angle subsets plus digit sequences; noise-augmented audio model; fixed fusion weight 0.5 | One model per angle trained on that angle only | – | standard |
| M04 Use-time action | Audible speech; one camera at one of five fixed angles at test | Audible speech, frontal camera | – | standard |
| M05 Sensors | One of five fixed cameras (0-90 degrees) plus microphone | One frontal camera view | – | standard |
| M06 Processing and decoding | Angle classifier selects three of 31 angle-subset 3D-CNN extractors; concatenation; equal-weight audio-visual decision fusion | One model per angle, trained on that angle only; count of 7 classified earlier studies (4) | Han et al. 2017 [[3]](#ref-3): 92.60% mean at 0-60 degrees | standard |
| M07 Lexicon and LM | Closed set of 10 phrases, no language model | Closed-set classification | – | standard |
| M08 Output | One of 10 phrase classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus phrase labels | Corpus labels | – | standard |
| M12 Evaluation | Standard 12-speaker test; mean of three runs, no spread | Standard 40/12-speaker split; one value per system | – | standard |
| M13 Device and cost | Offline, one desktop GPU | Offline laboratory evaluation | – | standard |

## Where the claims outrun the evidence

- "Our proposed method achieved the highest accuracy" (Sec. 4.4.2) holds only against the five systems in Table 4; Han et al. [[3]](#ref-3) is absent.
- "Clarified the effectiveness of view classification" (Sec. 5) is unsupported: with the classifier, accuracy at 30-60° exceeds the true-angle run (Table 4), the means differ by 0.32 points<!--calc--> with no spread over three runs (Sec. 4.2), and the all-angle model appears only on validation data (Table 1).
- Table 3 is inconsistent: its columns each sum to 360 but its rows, labelled as true angles, sum to 278 at 45° and 459 at 60°<!--calc-->; read by columns, 118 of 360 clips at 45° are misrouted, 100 to 60°<!--calc-->.
- The per-angle BLSTM row of Table 4 is attributed to an ICASSP 2018 entry with another author list (References, item 11); the values are those of [[7]](#ref-7).
- "Significant AVSR accuracy in noisy environments" (Sec. 1) rests on car-interior noise (Sec. 4.1.3), with car noise in the audio training data (Table 2); the authors note that a 10-class task keeps noisy accuracy high (Sec. 4.4.3).

## What the field needs next

- M06: test the all-angle model and a fixed extractor concatenation against angle selection and multitask view training [[3]](#ref-3) on the 12 test speakers, with run spreads.
- M05: evaluate on unrecorded angles or continuous head rotation, where five-way angle routing is no longer a lookup.
- M12: test audio-visual fusion under noise that defeats audio, such as 0 dB babble [[8]](#ref-8), held out of audio training.

## Questions for the authors

- Which camera angle or angles supply the visual probabilities fused in Table 5, and how many test utterances does each cell cover?
- Are the axes of Table 3 swapped, given that only its columns sum to 360?
- What is the spread across the three runs for each Table 4 cell?
- What does the all-angle model score on the test speakers, with and without digit sequences?
- Were extractor selection and the fusion layer fixed on training and validation speakers only?

## Appendix: literature search

**M06, single-view-multi-angle-lipreading-view-handling.** Inclusion rule: lip-reading or audio-visual recognisers that report 10-phrase classification accuracy on OuluVS2 under the 40/12-speaker protocol at one or more non-frontal camera angles with one view at test, each labelled by how training handles the angle (one model per angle; one model trained on all angles, by cross-view training or with the angle as a second target; angle classifier then frontal mapping; angle classifier selecting angle-specific models). Frontal-only results, multi-view input at test, OuluVS2 digits or sentences, word error rate protocols and speech reconstruction are excluded; versions count once. Dated against 2021-03 (conference version): prior before 2020-09, [concurrent] 2020-09 to 2021-09, [later] after.

- Counts: 7345 unique studies with the processing slot filled; 52 unique studies keyword matches on the OuluVS2 and multi-view terms; 147 further records matched in the main text only; 209 candidate records, every one decided, 6 included records (4 studies after merging versions).
- Prior population: 10 studies, 4 in the collection and 6 cited by the target or by read papers (Anina et al. 2015, Saitoh et al. 2016, Lee et al. 2016, Han et al. 2017, Chung and Zisserman 2017 [[13]](#ref-13), Koumparoulis and Potamianos 2018). Design labels (confirmed): one model per angle 4 of 7 classified; one model trained on all angles 2; angle classifier then frontal mapping 1; angle classifier selecting angle-subset models 0; 3 unclassified (Anina, Saitoh, Chung). [concurrent] 0; [later] 0.
- Read in full at the passages used: [[7]](#ref-7), [[11]](#ref-11), [[8]](#ref-8), [[12]](#ref-12), [[4]](#ref-4).
- Known-item recall 1.0 (6 of 6 seeds); 30 keyword matches read at the matching passage, no same-design study added.

## References

Numbered by first citation. BibTeX in the same order and keys: [multi-angle-lipreading-with-angle-classification-based-feature-extraction-and-its-application-to-aud.bib](multi-angle-lipreading-with-angle-classification-based-feature-extraction-and-its-application-to-aud.bib).

1. <a id="ref-1"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-angle lipreading using angle classification and angle-specific feature integration.” *Proc. International Conference on Communications, Signal Processing, and their Applications (ICCSPA 2020)*, 2021, 1-5. doi:[10.1109/ICCSPA49915.2021.9385743](https://doi.org/10.1109/ICCSPA49915.2021.9385743). Conference version of the target, held 16-18 March 2021.
2. <a id="ref-2"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). Target. Published 15 July 2021; extended version of the ICCSPA paper of March 2021. [concurrent] [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)
3. <a id="ref-3"></a>Han, H., Kang, S., Yoo, C. D. “Multi-view visual speech recognition based on multi task learning.” *Proc. IEEE International Conference on Image Processing (ICIP)*, 2017, 3983-3987. doi:[10.1109/ICIP.2017.8297030](https://doi.org/10.1109/ICIP.2017.8297030). Prior; one network trained on all OuluVS2 views with phrase and view targets; values as tabulated by Jeon and Kim 2022 and Petridis et al. 2020.
4. <a id="ref-4"></a>Jeon, S., Kim, M. S. “End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC.” *Sensors*, 2022, 22(9), 3597. doi:[10.3390/s22093597](https://doi.org/10.3390/s22093597). Later; Table 3 tabulates earlier OuluVS2 per-angle phrase results. [later] [wiki: pmc-9099765-mvlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9099765-mvlip/article.md) [wiki: doi-10.3390-s22093597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22093597/article.md)
5. <a id="ref-5"></a>Lee, D., Lee, J., Kim, K. “Multi-view Automatic Lip-Reading Using Neural Network.” *Computer Vision - ACCV 2016 Workshops, LNCS 10117*, 2017. doi:[10.1007/978-3-319-54427-4_22](https://doi.org/10.1007/978-3-319-54427-4_22). Prior; cross-view training on all OuluVS2 views.
6. <a id="ref-6"></a>Koumparoulis, A., Potamianos, G. “Deep View2View Mapping for View-Invariant Lipreading.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2018, 588-594. doi:[10.1109/SLT.2018.8639698](https://doi.org/10.1109/SLT.2018.8639698). Prior; view classifier and mapping of non-frontal mouth images to the frontal view.
7. <a id="ref-7"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proc. British Machine Vision Conference (BMVC)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; one model per view, 10 runs. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
8. <a id="ref-8"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Audiovisual Fusion with LSTMs.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017. doi:[10.21437/AVSP.2017-8](https://doi.org/10.21437/AVSP.2017-8). arXiv:[1709.04343](https://arxiv.org/abs/1709.04343). Prior; audio-visual BLSTM fusion per OuluVS2 view under babble noise. [wiki: arxiv-1709.04343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.04343/article.md) [wiki: isca-petridis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis17_avsp/article.md)
9. <a id="ref-9"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision - ACCV 2016 Workshops, LNCS 10117*, 2017. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; single-view experiments per angle. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
10. <a id="ref-10"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017. arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Prior; per-view systems combined. [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md) [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md)
11. <a id="ref-11"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; frontal OuluVS2; describes Han et al. 2017. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
12. <a id="ref-12"></a>Kumar, Y., Jain, R., Salik, K. M., Shah, R. R., Yin, Y., Zimmermann, R. “Lipper: Synthesizing Thy Speech using Multi-View Lipreading.” *arXiv preprint*, 2019. arXiv:[1907.01367](https://arxiv.org/abs/1907.01367). Prior; speech reconstruction with an OuluVS2 view classifier. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading) [wiki: arxiv-1907.01367](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01367/article.md)
13. <a id="ref-13"></a>Chung, J. S., Zisserman, A. “Lip Reading in Profile.” *Proc. British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.155](https://doi.org/10.5244/C.31.155). Prior; per-angle OuluVS2 values as tabulated by Jeon and Kim 2022.
