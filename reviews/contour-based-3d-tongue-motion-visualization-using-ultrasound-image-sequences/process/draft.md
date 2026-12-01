# Contour-based 3D tongue motion visualization using ultrasound image sequences

Kele Xu, Yin Yang, Clémence Leboullenger, Pierre Roussel, Bruce Denby · ICASSP 2016 · 2016 · [doi:10.1109/ICASSP.2016.7472705](https://doi.org/10.1109/ICASSP.2016.7472705) · [arXiv:1605.05967](https://arxiv.org/abs/1605.05967)

## Verdict

The paper [[1]](#ref-1) changes how ultrasound drives a 3D tongue (M06): where 5 of 11 prior systems impose measured points on the model every frame (Appendix), it picks the nearest of 1000 pre-simulated finite-element shapes by midsagittal contour distance. That is standard, not ahead: a codebook lookup over shapes made by the same four-node constraint drive, with no evidence that it beats the group's speckle-driven model [[2]](#ref-2). Evaluation (M11, M12) is behind the best comparable work, which in 2014 scored ultrasound-driven 3D tongue animation with a decoder trained on reference EMA [[3]](#ref-3); this paper reports no error, speaker count or frame count, only overlays judged "by visual observation" (§5). "Real-time tongue visualization" (§2) is contradicted by the measured 1.2 s per frame (§5). Whether the shapes are right in 3D stays open, as the authors concede when deferring validation to MRI and EMA (§6).

## Against the field, component by component

### M06 Processing: 2D contour to 3D tongue model

**Usual approach:** Of 11 prior systems driving a 3D tongue from direct tongue measurements (pattern match, screened, Appendix), 5 impose measured points on model nodes each frame, e.g. EMA coils on a spline rig [[4]](#ref-4), EMA sensors on avatar control points [[5]](#ref-5), and the group's speckle-tracked points on the same constraint nodes [[2]](#ref-2); 3 fit model parameters, 2 interpolate surfaces, 1 learns a regression. The paper instead searches 1000 shapes made offline by random displacement of four constraint nodes (§4).

**State of the art:** Fabre et al. (2017) [later] map ultrasound images to tongue-model controls with 2.2 mm RMSE against EMA (reference speaker, 5-fold cross-validation), nearly 1 mm worse for new speakers after about 1 min of enrollment [[6]](#ref-6). With no error reported here, no gap can be stated.

The search adds no new mechanism: database shapes come from the same positional constraints (four nodes, 2 degrees of freedom each, §4), and the runtime step is a nearest-neighbour lookup, the device of codebook inversion that the authors list among their references [[7]](#ref-7) but never discuss. 1000 shapes over eight degrees of freedom give about 2.4 values per degree of freedom (inference); frames are matched independently and unphysical shapes "discarded manually" (§4). Same-group priors: [[2]](#ref-2), [[8]](#ref-8), and co-author Yang's EMA-driven tongue [[9]](#ref-9). The contour step is the authors' snake [[10]](#ref-10); in a [concurrent] test the snake tracker EdgeTrak averaged 3.11 mm RMSE against manual tracings over four speakers, the DBN tracker AutoTrace 1.76 mm [[11]](#ref-11). Today 9 of 13 ledger trackers are CNNs (Appendix); UltraUNet reaches 0.993 px MSD on 224×224 images at 250 fps [[12]](#ref-12). Verdict: standard.

### M11 and M12 Evaluation: reference and protocol

**Usual approach:** Of the 11 prior systems, 9 test the displayed tongue quantitatively and 8 against an external reference (pattern match, Appendix), e.g. denser ultrasound [[13]](#ref-13) or reference EMA with a phonetic decoder [[3]](#ref-3). The paper only overlays the model contour on ultrasound frames (Fig. 4).

**State of the art:** Fabre et al. (2017) [later]: 2.2 mm RMSE against reference-speaker EMA, whose articulation the authors concede is taken as ground truth [[6]](#ref-6).

Yardstick: best comparable work. Fabre et al. report 69.1 ± 9.9% decoder accuracy for converted trajectories (E1), 75.1% after expert reassessment [[3]](#ref-3); Lundberg and Stone 0.36 mm average error for 19 sounds of one speaker [[13]](#ref-13); Katz et al. 40–80% hit accuracy for talkers without feedback [[5]](#ref-5). The MSD of Eq. (4) on the shown frames was at hand yet is not reported; it would measure fit to the 2D input, not 3D accuracy (inference). Verdict: behind on both slots.

### M13 Operating constraints: runtime

**Usual approach:** 8 of the 11 prior systems render offline or state no runtime (pattern match, Appendix); 1.2 s per frame on an i7 desktop (§5) fits that default.

**State of the art:** Opti-Speech (2014) displayed an EMA-driven 3D tongue in real time on a standard PC [[5]](#ref-5), as does the [concurrent] [[14]](#ref-14); contour extraction alone now runs at 250 fps [[12]](#ref-12).

At typical ultrasound rates of 30–100 fps [[11]](#ref-11), 1.2 s per frame is 36–120 times slower than acquisition (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No training data | – | – | not applicable |
| M02 Training-only supervision | No supervision | – | – | not applicable |
| M03 Training and adaptation | Generic model, no speaker calibration | – | – | not reported |
| M04 Use-time action | Speech, speakers unstated | – | – | not reported |
| M05 Sensors | Midsagittal B-mode ultrasound | Midsagittal ultrasound | – | standard |
| M06 Processing and decoding | Snake contour, 1000-shape search | Direct node constraints (pattern match 5) | [[6]](#ref-6) (2017): 2.2 mm RMSE vs EMA | standard |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | 3D FE tongue per frame | 3D tongue display | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | No reference | External reference (pattern match 8) | [[6]](#ref-6) (2017): EMA reference | behind |
| M12 Evaluation | Visual overlays only | Quantitative test (pattern match 9) | [[6]](#ref-6) (2017): 2.2 mm RMSE | behind |
| M13 Device and cost | 1.2 s per frame, desktop | Offline or unstated (pattern match 8) | [[5]](#ref-5) (2014): real time | standard |

## Where the claims outrun the evidence

- "Real-time" (§2) concerns the modal-reduced simulation; the measured pipeline takes 1.2 s per frame (§5), with no stage breakdown.
- Contours are called superior to speckle tracking in "performance and robustness" (§1) on the strength of the group's earlier work [[2]](#ref-2), not a comparison here.
- Image-to-model registration, "a major challenge" (§4), is said to become a shape search, but no scaling or calibration of the pixel contour to model coordinates is given beyond two endpoint nodes (§4).
- "Qualitatively realistic" (§5) rests on no viewers or rating protocol.
- The authors concede independent driving nodes (§5), midsagittal-only input (§6) and a possibly suboptimal MSD (§6).

## What the field needs next

- M11/M12: co-registered ultrasound and EMA [[6]](#ref-6), with 3D error at coil positions over several speakers.
- M06: shape search against per-frame constraint solving [[2]](#ref-2) on the same frames, with a database-size curve.
- M06 (contour step): tracker error in mm against manual tracings [[11]](#ref-11).
- M13: latency per stage and sustained frame rate.

## Questions for the authors

- How many speakers, sessions, utterances and frames underlie Figs. 3–4?
- How is the image contour scaled and aligned to the model?
- Which displacement threshold was used, and how many shapes were discarded?
- What MSD values did the selected shapes reach?
- Which stage takes the 1.2 s?
- Was shape generation seeded?

## Appendix: literature search

- M06, measured-tongue-data-to-3d-tongue-model (new). Inclusion rule: systems that animate or reconstruct a 3D tongue shape frame by frame from direct tongue measurements during speech (ultrasound, EMA, optopalatography, tagged MRI); 3D tongues driven by acoustics, text, face motion or muscle commands, static MRI or CT anatomy, 2D-only displays, decoders and reviews excluded; versions count once by title. Ledger: 7,345 unique studies slot-filled for M06; 145 unique studies pattern match, screened to 11 prior, 1 [concurrent] and 2 [later] systems besides the target. Coupling designs among the 11 prior: direct positional constraints 5, model-parameter fit 3, surface interpolation 2, learned regression 1, codebook search 0 (pattern match). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[13]](#ref-13), [[6]](#ref-6). Known-item recall 1.0 (7 seeds).
- M06, ultrasound-tongue-contour-extraction (new). Inclusion rule: methods or tool evaluations that extract or track the tongue surface from ultrasound images; phonetic studies using traced contours as measurements, decoders, reviews, datasets and contour prediction from non-ultrasound inputs excluded. Ledger: 48 unique studies pattern match, screened to 13 besides the target: CNN segmentation or keypoints 9 (2019 or later), speckle tracking 1, active shape model with particle filter 1, EigenTongue with neural network 1, tracker evaluation 1 (snake, MRF and DBN trackers); at the target time 1 prior and 3 [concurrent]. Read in full: [[11]](#ref-11), [[2]](#ref-2), [[12]](#ref-12). Known-item recall 1.0 (6 seeds).
- M11, reference-for-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 11 prior systems, classified by the external reference the display is scored against. External reference 8, none or input-only 3 (pattern match). Read in full: [[13]](#ref-13), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6). Known-item recall 1.0 (7 seeds).
- M12, evaluation-of-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 11 prior systems, classified by evaluation. Quantitative test 9, qualitative or none 2 (pattern match). Read in full: as for M11. Known-item recall 1.0 (7 seeds).
- M13, runtime-of-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 11 prior systems, classified by runtime. Offline or not stated 8, real time shown or claimed 3 (pattern match). Read in full: [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0 (7 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences.bib](contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences.bib).

1. <a id="ref-1"></a>Xu, K., Yang, Y., Leboullenger, C., Roussel, P., Denby, B. “Contour-based 3D tongue motion visualization using ultrasound image sequences.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 5380-5384. doi:[10.1109/ICASSP.2016.7472705](https://doi.org/10.1109/ICASSP.2016.7472705). arXiv:[1605.05967](https://arxiv.org/abs/1605.05967). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences) [wiki: arxiv-1605.05967](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1605.05967/article.md)
2. <a id="ref-2"></a>Xu, K., Yang, Y., Jaumard-Hakoun, A., Adda-Decker, M., Amelot, A., Al Kork, S. K., et al. “3D tongue motion visualization based on ultrasound image sequences.” *Proc. Interspeech 2014 (Show & Tell)*, 2014, 1482-1483. <https://www.isca-archive.org/interspeech_2014/xu14b_interspeech.html> Same group. [wiki: isca-xu14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xu14b_interspeech/article.md)
3. <a id="ref-3"></a>Fabre, D., Hueber, T., Badin, P. “Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression.” *Proc. Interspeech 2014*, 2014, 2293-2297. doi:[10.21437/Interspeech.2014-184](https://doi.org/10.21437/Interspeech.2014-184). [wiki: isca-fabre14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fabre14_interspeech/article.md)
4. <a id="ref-4"></a>Steiner, I., Richmond, K., Ouni, S. “Speech animation using electromagnetic articulography as motion capture data.” *Proc. AVSP 2013*, 2013. arXiv:[1310.8585](https://arxiv.org/abs/1310.8585). [wiki: isca-steiner13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-steiner13_avsp/article.md) [wiki: arxiv-1310.8585](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1310.8585/article.md)
5. <a id="ref-5"></a>Katz, W., Campbell, T. F., Wang, J., Farrar, E., Eubanks, J. C., Balasubramanian, A., et al. “Opti-Speech: a real-time, 3D visual feedback system for speech training.” *Proc. Interspeech 2014*, 2014, 1174-1178. doi:[10.21437/Interspeech.2014-298](https://doi.org/10.21437/Interspeech.2014-298). [wiki: isca-katz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-katz14_interspeech/article.md)
6. <a id="ref-6"></a>Fabre, D., Hueber, T., Girin, L., Alameda-Pineda, X., Badin, P. “Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract.” *Speech Communication*, 2017, 93, 63-75. doi:[10.1016/j.specom.2017.08.002](https://doi.org/10.1016/j.specom.2017.08.002). [later] [wiki: doi-10.1016-j.specom.2017.08.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.08.002/article.md)
7. <a id="ref-7"></a>Atal, B. S., Chang, J. J., Mathews, M. V., Tukey, J. W. “Inversion of articulatory-to-acoustic transformation in the vocal tract by a computer-sorting technique.” *The Journal of the Acoustical Society of America*, 1978, 63(5), 1535-1555. doi:[10.1121/1.381848](https://doi.org/10.1121/1.381848). Listed by the target as reference [18].
8. <a id="ref-8"></a>Xu, K., Yang, Y., Jaumard-Hakoun, A., Leboullenger, C., Dreyfus, G., Roussel, P., et al. “Development of a 3D tongue motion visualization platform based on ultrasound image sequences.” *Proc. 18th International Congress of Phonetic Sciences (ICPhS 2015)*, 2015. arXiv:[1605.06106](https://arxiv.org/abs/1605.06106). Same group; cited by the target as [2].
9. <a id="ref-9"></a>Yang, Y., Guo, X., Vick, J., Torres, L. G., Campbell, T. F. “Physics-based deformable tongue visualization.” *IEEE Transactions on Visualization and Computer Graphics*, 2013, 19(5), 811-823. doi:[10.1109/TVCG.2012.174](https://doi.org/10.1109/TVCG.2012.174). Co-author Y. Yang; cited by the target as [17].
10. <a id="ref-10"></a>Xu, K., Yang, Y., Stone, M., Jaumard-Hakoun, A., Leboullenger, C., Dreyfus, G., et al. “Robust contour tracking in ultrasound tongue image sequences.” *Clinical Linguistics & Phonetics*, 2016, 30(3-5), 313-327. doi:[10.3109/02699206.2015.1110714](https://doi.org/10.3109/02699206.2015.1110714). Same group; the target's contour tracker, cited as [19]. [concurrent]
11. <a id="ref-11"></a>Csapó, T. G., Lulich, S. M. “Error analysis of extracted tongue contours from 2D ultrasound images.” *Proc. Interspeech 2015*, 2015, 2157-2161. doi:[10.21437/Interspeech.2015-486](https://doi.org/10.21437/Interspeech.2015-486). [concurrent] [wiki: isca-csapo15b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo15b_interspeech/article.md)
12. <a id="ref-12"></a>Myrgyyassov, A., Song, Z., Sun, Y., Wang, B. X., Wong, M. N., Zheng, Y. “UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions.” *arXiv preprint*, 2025. arXiv:[2509.23225](https://arxiv.org/abs/2509.23225). [later] [wiki: arxiv-2509.23225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.23225/article.md)
13. <a id="ref-13"></a>Lundberg, A. J., Stone, M. “Reconstructing the tongue surface from six cross-sectional contours: ultrasound data.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-808](https://doi.org/10.21437/ICSLP.1998-808). [wiki: isca-lundberg98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lundberg98_icslp/article.md)
14. <a id="ref-14"></a>James, K., Hewer, A., Steiner, I., Wuhrer, S. “A real-time framework for visual feedback of articulatory data using statistical shape models.” *Proc. Interspeech 2016*, 2016. arXiv:[1612.06114](https://arxiv.org/abs/1612.06114). [concurrent] [wiki: isca-james16_rtema](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-james16_rtema/article.md) [wiki: arxiv-1612.06114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1612.06114/article.md)
