# Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface

Thomas Hueber, Guido Aversano, Gérard Chollet, Bruce Denby, Gérard Dreyfus, Yacine Oussar, Pierre Roussel, Maureen Stone. IEEE ICASSP 2007, vol. I, pp. 1245–1248. DOI: [10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140)

## Verdict

The paper [[1]](#ref-1) changes one component, the ultrasound feature stage (M06), replacing tongue contours with a PCA projection of the whole image (Eigentongues). No earlier study in the ultrasound image-feature population uses an image-level projection (Appendix), but the design is the Eigenlips feature of lip reading, where area-based features had already beaten contours [[2]](#ref-2); the verdict is standard. The evidence is one male speaker and one 971-frame set that also selected the models (Sec. 4). The contour arm has 6 tongue inputs against 20 components and was trained without the 15% of frames where tracking failed (Sec. 3.1.1), so the mean gain from 14.7% to 13.0% of the LSF range (11% relative; inference) does not isolate image coding. No synthesized speech is scored (M12), which the authors concede leaves SSI adequacy open (Sec. 5).

## Against the field, component by component

### M06 Processing: ultrasound image features

**Usual approach:** In 2007 ultrasound-to-speech mapping used the tongue contour as the only image information, and the paper's contour arm follows the group's earlier work [[3]](#ref-3) [[4]](#ref-4) (Sec. 3.1.1). No study in the population predates the target, and the 3 unique studies up to 2007-10 are the target and two [concurrent] papers of its group, all PCA (pattern match; Appendix). The paper moves from geometry to whole-image coding.

**State of the art:** The feature stage is now learned: denoising convolutional autoencoder features give 6.17% WER against 6.45% for DCT on the single-speaker Silent Speech Challenge (2019, [later]) [[5]](#ref-5), and autoencoder features over 13 frames give test NMSE 0.377 against 0.534 for raw pixels in spectral regression, one speaker, no PCA arm (2019, [later]) [[6]](#ref-6). Neither metric matches the paper's range-normalized error, so the gap is one of design, not a number; whole-image coding itself survived, with 32 of 39 unique studies mentioning PCA or EigenTongues (pattern match, all years; Appendix).

Across visual speech the idea was not new: Eigenlips followed Eigenfaces, and area-based mouth features outperformed contours and resisted visual noise [[2]](#ref-2). The authors credit Eigenfaces (Sec. 3.1.2) but not this precedent, and their result repeats the lip-reading one on a new image type. The history inputs (Sec. 4.2) follow Barker and Berthommier, where dynamic visual features raised a neural LSP mapping from correlation 0.49 to 0.54 [[7]](#ref-7). The group's [concurrent] paper already replaced random basis frames with frames picked per phone class [[8]](#ref-8). Verdict: standard; the transfer became the field's default, but it rests on one speaker and one split, and ahead requires repetition.

### M12 Evaluation: frame-wise spectral error

**Usual approach:** No ultrasound-to-speech study precedes the target (0 of 51 unique studies, pattern match; Appendix). Prior mappings to LSP rotate their test partitions, three-fold [[7]](#ref-7) or jackknife with informal listening [[9]](#ref-9); the paper scores one 971-frame set used also for model selection (Sec. 4).

**State of the art:** Audio is scored now, MCD in 21 and MUSHRA in 14 of 51 unique studies (pattern match; Appendix), with 15.93% ASR WER on synthesized speech for the single TaL1 speaker (2026, [later]) [[10]](#ref-10). The paper's 11–16% range errors (Sec. 5) measure a different quantity.

The ±0.2 to ±0.4 bars of Table 1 assume independent Gaussian samples, but 971 consecutive frames cover about 32 s of speech (inference), so the bars are too narrow and "statistically significant" (Sec. 4.1) is not established. Verdict: standard; the protocol is weaker than both prior mappings, but behind needs three.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 720 sentences read aloud, one male speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Audio LSF targets | Paired audio targets | – | standard |
| M03 Training and adaptation | One MLP per LSF; size, runs, seeds unstated | Per-speaker training | – | not reported |
| M04 Use-time action | Vocalized speech | Vocalized speech | – | standard |
| M05 Sensors | 30 Hz ultrasound plus lip profile | Head-stabilized ultrasound plus lips | – | standard |
| M06 Processing and decoding | Eigentongues (20 PCA components) plus lip curvature | Tongue contour [[4]](#ref-4); 0 earlier studies, 3 up to 2007-10, all PCA | 6.17% WER [[5]](#ref-5); NMSE 0.377 [[6]](#ref-6) | standard |
| M07 Lexicon and LM | None (frame-wise regression) | None | – | not applicable |
| M08 Output | 12 LSFs per frame | Spectral parameters (LSP) | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | LSFs from simultaneous audio | Paired audio | – | standard |
| M12 Evaluation | LSF error on one 971-frame set, also used for selection | Rotated test partitions [[7]](#ref-7); 0 earlier ultrasound studies | 15.93% ASR WER, TaL1 [[10]](#ref-10) | standard |
| M13 Device and cost | Laboratory system | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- **Coverage.** The paper does not say whether the failed-tracking frames were also dropped from the validation set (Sec. 4.1), and there is no 6-component Eigentongue arm, so "better results" (Sec. 5) is not attributed to image coding.
- **What the basis encodes.** The authors note Eigentongues also capture the hyoid bone and muscles (Sec. 3.1.2); with one speaker this can encode anatomy and probe placement, and PCA mouth features separated speakers more than words [[2]](#ref-2).
- **History.** LSF 5 rises from 11.5 to 11.9 and LSF 8 from 11.8 to 12.1 (Table 1); the mean falls 4% (inference), which the authors fairly call small.
- **Corpus length.** "One-hour" (Sec. 1) does not fit 72473 frames at 30 Hz, about 40 minutes (inference); the [concurrent] paper says 43 minutes [[8]](#ref-8).
- **Silent speech.** All data are vocalized (Sec. 2.1); the group's [later] study found word accuracy falling from 75.3% to 45.7% when silent articulation met a vocalized reference [[11]](#ref-11).

## What the field needs next

- **M06:** Contour against appearance at equal input size with all frames scored, and learned encoders against PCA on one corpus [[6]](#ref-6).
- **M12 and M03:** Sentence-disjoint splits, repeated runs, several speakers, and listener or ASR scores of synthesized audio.
- **M04:** Training on vocalized and testing on silent articulation.

## Questions for the authors

1. Were failed-tracking frames removed from the validation frames for the contour arm?
2. Were the 971 validation frames whole held-out sentences?
3. What were the MLP sizes, and how many runs and seeds stand behind Table 1?
4. Were the 1000 basis images training frames only, and why 20 components?
5. What errors did unfiltered images give?

## Appendix: literature search

**M06, ultrasound-tongue-image-features.** Inclusion rule: studies that compress ultrasound tongue images (with or without lip images) into feature vectors for recognition, synthesis or articulatory mapping by DCT, PCA/EigenTongues, autoencoders or learned CNN encoders; contour-only tracking without a downstream feature vector, raw-image end-to-end models with no stated feature stage, and reviews excluded; versions counted once. Ledger counts: 7345 slot-filled unique studies; 39 pattern-match unique studies (45 folders). Full-text pattern over the whole wiki (ultrasound within 300 characters of eigentongue, PCA or principal component analysis): 49 further folders, none first public before 2007-04. Usual design, all years: PCA/EigenTongue or 2D-DCT, 32 of 39 unique studies (pattern match). At the target's time: 0 earlier studies; 3 unique studies up to 2007-10, all by the target's group and all PCA; the contour practice of the time is taken from the target's references [[3]](#ref-3) [[4]](#ref-4). Read in full: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6). Known-item recall: 4 of 4 seeds (topic table: 0.75).

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: studies that synthesize speech or acoustic features from ultrasound tongue images (with or without lip video) and evaluate the output, classified by output measure; recognition-only studies, contour tracking and reviews excluded; versions counted once. Ledger counts: 6960 slot-filled unique studies; 51 pattern-match unique studies (70 folders). Usual design, all years: MCD 21 of 51, MUSHRA 14 of 51 (pattern match). At the target's time: 0 earlier ultrasound-to-speech studies; up to 2007-10 the target and two [concurrent] papers of its group. Read in full: [[7]](#ref-7), [[9]](#ref-9), [[11]](#ref-11); state of the art from the topic table: [[10]](#ref-10). Known-item recall of the topic table: 0.57.

## References

Numbered by first citation. BibTeX in the same order and keys: [eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface.bib](eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface.bib).

1. <a id="ref-1"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2007)*, 2007, I, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Target. [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
2. <a id="ref-2"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; deciding prior for M06 (area-based PCA/DCT against contour features in lip reading). [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
3. <a id="ref-3"></a>Denby, B., Oussar, Y., Dreyfus, G., Stone, M. “Prospects for a Silent Speech Interface using Ultrasound Imaging.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2006)*, 2006, I-365–I-368. doi:[10.1109/ICASSP.2006.1660033](https://doi.org/10.1109/ICASSP.2006.1660033). Prior; the target's reference [3].
4. <a id="ref-4"></a>Denby, B., Stone, M. “Speech synthesis from real time ultrasound images of the tongue.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2004)*, 2004, I-685–I-688. doi:[10.1109/ICASSP.2004.1326078](https://doi.org/10.1109/ICASSP.2004.1326078). Prior; the target's reference [4].
5. <a id="ref-5"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *Proc. IEEE ICASSP 2019*, 2019, 7130–7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). State of the art for M06 (recognition). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
6. <a id="ref-6"></a>Gosztolya, G., Pintér, Á., Tóth, L., Grósz, T., Markó, A., Csapó, T. G. “Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces.” *Proc. International Joint Conference on Neural Networks (IJCNN 2019)*, 2019, 1–8. doi:[10.1109/IJCNN.2019.8852153](https://doi.org/10.1109/IJCNN.2019.8852153). arXiv:[1904.05259](https://arxiv.org/abs/1904.05259). State of the art for M06 (spectral regression). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces) [wiki: arxiv-1904.05259](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05259/article.md)
7. <a id="ref-7"></a>Barker, J. P., Berthommier, F. “Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> Prior; deciding prior for M06 (dynamic features in a neural mapping to LSP) and M12 (rotated test partitions). [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
8. <a id="ref-8"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658–661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Same group, same corpus. [concurrent] [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
9. <a id="ref-9"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909–1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; deciding prior for M12. [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
10. <a id="ref-10"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). State of the art for M12. [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
11. <a id="ref-11"></a>Florescu, V. M., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Same group; M04 vocalized-to-silent transfer. [later] [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md)
