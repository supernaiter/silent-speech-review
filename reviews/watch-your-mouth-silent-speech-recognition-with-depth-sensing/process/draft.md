# Watch Your Mouth: Silent Speech Recognition with Depth Sensing

Wang, Su, Rekimoto, Zhang. CHI 2024, pp. 1-15. [doi:10.1145/3613904.3642092](https://doi.org/10.1145/3613904.3642092)

## Verdict

The paper is the first in the depth-sensing literature to recognise sentences from depth alone, at 8.06% word error rate (WER) within-user and 29.14% across users on its own 40-word, GRID-style corpus [[1]](#ref-1)<!--calc-->, where the best earlier depth-only sequence result was 20.72% word accuracy on connected digits [[2]](#ref-2); no later study reports a depth-only sentence result (Appendix). The sensor setup (M05) is ahead as a first demonstration and the point-cloud sequence model (M06) is ahead by design. The priority claim is wrong as worded: depth-only silent recognition [[3]](#ref-3) and depth point clouds with PointNet [[4]](#ref-4) came first, and none of the 9 earlier depth-input systems is cited (Appendix). The RGB comparison changes sensor and model at once against an untuned baseline, so the 4.96-point WER lead does not isolate depth, and Section 5.3.1 does not state whether the speech was silent.

## Against the field, component by component

### M05 Sensors: depth as the only input

**Usual approach:** 8 of the 9 earlier depth-input recognisers use depth as an extra stream beside colour, grey-level or audio (Appendix), e.g. Kinect depth in multi-stream HMMs [[2]](#ref-2), [[5]](#ref-5) or Azure Kinect depth added to RGB and audio [[6]](#ref-6); the paper uses the TrueDepth stream alone.

**State of the art:** No other study in the population, earlier or later, recognises sentences from depth alone (Appendix), so this paper's 8.06% within-user WER (2024) is the reference; the closest depth-only results are closed-set: 92.0% on seven consonant classes from one speaker [[4]](#ref-4) and, [concurrent], 92.34% on 80 isolated words [[7]](#ref-7).

Earlier depth-only results were weak: 70.6% word error on ten silently spoken digits [[3]](#ref-3), and depth added to RGB moved Mandarin character error only from 8.96% to 8.78% [[6]](#ref-6). Sub-10% sentence WER for ten participants is therefore a first demonstration, so ahead. Its limits: 40 words in fixed order (Table 1)<!--calc-->, one camera (conceded, Sec. 8), and folds that mix placements (Sec. 6.2.1), so the lead at all three locations shows robustness to placements seen in training, not transfer to a new one.

### M06 Processing: point-cloud sequence network

**Usual approach:** 6 of the 9 earlier systems use hand-crafted depth or 3D lip features with HMMs or classical classifiers, 2 learn features from depth frames as images [[5]](#ref-5), [[6]](#ref-6), and 1 classifies single-frame point clouds with PointNet [[4]](#ref-4) (Appendix); the paper models point-cloud sequences with TNet alignment, point 4D convolution, a transformer, BiGRU and CTC (Sec. 4.3).

**State of the art:** None of the 9 earlier systems, and none later, models point-cloud sequences (Appendix); this paper's 8.06% WER (2024) has no matched competitor.

Ahead by design, but Sections 6 and 7 never measure the advantage over depth frames as images. The ablation (Table 3; 90.49% WER without TNet, 24.43% without point convolution) uses 2 of 5 folds (Sec. 7.1) and has no depth-image arm, so it shows the parts matter inside this network only.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own 40-word GRID-style corpus, 10 participants | Small own corpus | – | standard |
| M02 Training-only supervision | Character transcripts | Text labels | – | standard |
| M03 Training and adaptation | CTC from scratch | CTC or HMM training | – | standard |
| M04 Use-time action | Not stated ("speak naturally") | Stated speaking mode | – | not reported |
| M05 Sensors | TrueDepth depth only, three placements | Depth beside colour or audio (8) | 8.06% WER, depth-only sentences [[1]](#ref-1) | ahead |
| M06 Processing and decoding | Point-cloud sequence network | Hand-crafted depth features (6) | 8.06% WER, depth-only sentences [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | Greedy CTC, spelling correction | No language model | – | standard |
| M08 Output | Characters; 30 commands | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted text | Prompted text | – | standard |
| M12 Evaluation | 5-fold within and cross-user | Held-out speakers | – | not reported |
| M13 Device and cost | iPhone 12 mini; 20M parameters | Desktop sensor | – | standard |

## Where the claims outrun the evidence

- **Priority.** Section 9 claims the first "silent speech recognition approach using depth as the sole source of information"; [[3]](#ref-3), [[2]](#ref-2) and [[4]](#ref-4) came first, and Section 2.2 names an RGB system as the closest prior.
- **Silent speech.** The speaking mode is not stated; participants were "allowed to speak naturally" at 2.2 words/s (Sec. 5.3.1).
- **Depth over RGB.** The baseline is the LRS3 Conformer of [[8]](#ref-8) without its attention loss (Sec. 6.2), with no statement of LRS3 initialisation. The authors concede it "might not constitute a fair comparison" (Sec. 7.4), and the trimmed 20M version is worse (36.62% WER, Table 4), so neither RGB arm was tuned for small data.
- **Reported epoch.** Not stated in Sec. 6.2.1; the released script evaluates the test file each epoch and keeps the lowest WER (lines 172 and 212 of its sentence training script).
- **Light and skin tone.** Argued (Sec. 1) and shown only in demonstrations (Fig. 8), with no measurement; all rates follow spelling correction (Sec. 6.1).

## What the field needs next

- M04, M05: mouthed and voiced speech in one session, controlled light against RGB, a held-out placement.
- M06: depth frames as images and an RGB-D model on the same folds.
- M12: validation-based epoch choice, uncorrected rates, per-participant tests.

## Questions for the authors

1. Were the utterances mouthed, whispered or voiced?
2. Did VideoVSR start from LRS3 weights?
3. Are the reported rates minima over epochs on the test folds?
4. What is the WER before spelling correction?

## Appendix: literature search

**Population (both topics).** Automatic recognisers of speech content (phonemes or visemes, isolated words, digit strings, phrases or sentences) whose input includes per-frame depth or 3D facial surface data from an active depth sensor or stereo reconstruction, first public before 2023-11: 266 candidates (keyword matches in 43 unique studies, main text, plus 216 further entries naming depth sensing in the main text), each given an include or exclude decision<!--calc-->; 9 unique prior systems included (13 entries counting versions). Excluded: corpora whose recognisers do not take depth, depth cameras used only for landmark or skeleton tracking, speaker or emotion recognition, clinical kinematics, synthesis, perception and neural studies, surveys. First public within six months of 2024-05 is concurrent: 2 systems (one cited here, [[7]](#ref-7)); 1 later system. The target's reference list (its Sec. 2.2) contains no depth-input speech recogniser.

**M05 / depth-sensing-speech-recognition.** Inclusion rule: the 9 prior systems, classified by how depth enters the recogniser. Counts: slot-filled 7,329 unique studies; keyword matches 43 unique studies (main text). Usual design (confirmed): depth fused with colour, grey-level or audio streams, 8 of 9; depth as the sole input, 1 of 9 (seven consonant classes, one speaker); depth as the sole input for sentences, 0 of 9; depth stream also reported alone, 2; silent articulation, 1. Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[9]](#ref-9), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 1.0 (7 known items).

**M06 / depth-speech-representation.** Inclusion rule: the same 9 prior systems, classified by representation and model. Counts: slot-filled 7,345 unique studies; keyword matches 43 unique studies (main text). Usual design (confirmed): hand-crafted depth or 3D lip features with a statistical recogniser, 6 of 9; learned features from depth images, 2; per-frame point-set network, 1; spatio-temporal point-cloud sequence network, 0. Read: as for M05. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [watch-your-mouth-silent-speech-recognition-with-depth-sensing.bib](watch-your-mouth-silent-speech-recognition-with-depth-sensing.bib).

1. <a id="ref-1"></a>Wang, X., Su, Z., Rekimoto, J., Zhang, Y. “Watch Your Mouth: Silent Speech Recognition with Depth Sensing.” *Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI 2024)*, 2024, 1-15. doi:[10.1145/3613904.3642092](https://doi.org/10.1145/3613904.3642092). [wiki: doi-10.1145-3613904.3642092](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3613904.3642092/article.md)
2. <a id="ref-2"></a>Galatas, G., Potamianos, G., Makedon, F. “Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect.” *Proceedings of the 20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2714-2717. doi:[10.5281/zenodo.43183](https://doi.org/10.5281/zenodo.43183). [wiki: doi-10.5281-zenodo.43183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.43183/article.md)
3. <a id="ref-3"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-multimodal-silent-speech-interfaces-with-feature-selection) [wiki: isca-freitas14-featselect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14-featselect/article.md) [wiki: isca-freitas14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14_interspeech/article.md)
4. <a id="ref-4"></a>Hsieh, H., Zheng, W., Chen, K., Lai, Y. “Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study.” *Interspeech 2019*, 2019, 2300-2304. doi:[10.21437/Interspeech.2019-1893](https://doi.org/10.21437/Interspeech.2019-1893). [wiki: isca-hsieh19_depthcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hsieh19_depthcons/article.md)
5. <a id="ref-5"></a>Tamura, S., Miyazaki, K., Hayamizu, S. “Lipreading using deep bottleneck features for optical and depth images.” *Auditory-Visual Speech Processing (AVSP 2017)*, 2017. <https://www.isca-archive.org/avsp_2017/tamura17_avsp.html> [wiki: isca-tamura17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura17_avsp/article.md)
6. <a id="ref-6"></a>Wang, J., Huo, Y., Liu, L., Xu, T., Li, Q., Li, S. “MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information.” *Interspeech 2023*, 2023, 2113-2117. doi:[10.21437/Interspeech.2023-823](https://doi.org/10.21437/Interspeech.2023-823). arXiv:[2306.02263](https://arxiv.org/abs/2306.02263). [wiki: isca-wang23o_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o_interspeech/article.md) [wiki: isca-wang23o-mavd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o-mavd/article.md) [wiki: arxiv-2306.02263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02263/article.md)
7. <a id="ref-7"></a>Lee, K. “Improving the Performance of Automatic Lip-Reading Using Image Conversion Techniques.” *Electronics*, 2024, 13(6), 1032. doi:[10.3390/electronics13061032](https://doi.org/10.3390/electronics13061032). [concurrent] [wiki: mdpi-e13061032_lipconv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-e13061032_lipconv/article.md) [wiki: doi-10.3390-electronics13061032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics13061032/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “End-To-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
9. <a id="ref-9"></a>Sui, C., Togneri, R., Bennamoun, M. “A Cascade Gray-Stereo Visual Feature Extraction Method for Visual and Audio-Visual Speech Recognition.” *Speech Communication*, 2017, 90, 26-38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)
