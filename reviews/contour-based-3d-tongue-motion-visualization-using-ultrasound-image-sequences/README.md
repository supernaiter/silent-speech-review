# Contour-based 3D tongue motion visualization using ultrasound image sequences

Kele Xu, Yin Yang, Clémence Leboullenger, Pierre Roussel, Bruce Denby · ICASSP 2016 · 2016 · [doi:10.1109/ICASSP.2016.7472705](https://doi.org/10.1109/ICASSP.2016.7472705) · [arXiv:1605.05967](https://arxiv.org/abs/1605.05967)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | No training data | – |  | – Not applicable (Physics model, no training.) |
| M02 Teacher signal | No supervision | – |  | – Not applicable (No learned mapping.) |
| M03 Train / calibrate | Not stated | – |  | ✕ Not reported (Image-to-model scaling not stated.) |
| M04 Use-time act | Speech, speakers unstated | – |  | ✕ Not reported (Speakers and utterances not given.) |
| M05 Sensing | Midsagittal B-mode ultrasound | Midsagittal ultrasound |  | ● Standard (Unchanged.) |
| M06 Decoding | Snake contour, 1000-shape search | Direct node constraints | 5 of 7 | ● Standard (Codebook lookup; no error reported.) |
| M07 Runtime aids | None | – |  | – Not applicable (Visualization only.) |
| M08 Output | 3D FE tongue per frame | 3D tongue display |  | ● Standard (Taken from [@xu2014tongue].) |
| M09 Confirmation | None | – |  | – Not applicable (No interaction.) |
| M10 Correction | None | – |  | – Not applicable (No correction.) |
| M11 Eval reference | No reference | MRI, EMA or calibration reference | 3 of 7 | ▼ Behind (Best comparable: [@fabre2014automatic].) |
| M12 Evaluation | Visual overlays only | Quantitative test | 5 of 7 | ▼ Behind (No MSD or error reported.) |
| M13 Hardware & limits | 1.2 s per frame, desktop | Real-time display | 3 of 7 | ▼ Behind (Claims real time; 1.2 s per frame.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes how ultrasound drives a 3D tongue (M06): its own 2015 platform imposed speckle-tracked displacements on four constraint nodes each frame [[2]](#ref-2), as 5 of 7 prior ledger systems do (Appendix); here the nearest of 1000 pre-simulated shapes is picked by midsagittal contour distance. That is standard: a codebook lookup over shapes from the same four-node drive, not shown to beat the speckle version. Evaluation (M11, M12) is behind the best comparable work, which in 2014 scored ultrasound-driven 3D tongue animation with a decoder trained on reference EMA [[3]](#ref-3); this paper reports no error, speaker count or frame count, only overlays judged "by visual observation" (§5). Runtime (M13) is behind too: §2 states that modal reduction and warping "allows real-time tongue visualization", yet the frame-to-shape association alone takes 1.2 s per frame (§5). The authors themselves defer 3D validation to MRI and EMA (§6).

## Against the field, component by component

### M06 Processing: 2D contour to 3D tongue model

**Usual approach:** Of 7 prior ledger systems driving a 3D tongue frame by frame from direct tongue measurements (pattern match, screened, Appendix), 5 impose measured points on model nodes each frame, e.g. EMA coils on a spline rig [[4]](#ref-4) or avatar control points [[5]](#ref-5) and speckle-tracked ultrasound points [[6]](#ref-6); the direct baseline is the group's ICPhS paper, the same drive on four nodes [[2]](#ref-2). The paper instead searches 1000 shapes made offline by random displacement of those four nodes (§4).

**State of the art:** Fabre et al. (2017) [later] map ultrasound images to tongue-model controls with 2.2 mm RMSE against EMA (reference speaker, 5-fold cross-validation), nearly 1 mm worse for new speakers after about 1 min of enrollment [[7]](#ref-7). No error is reported here, so no gap can be stated.

The search adds no new mechanism: database shapes come from the same constraints (four nodes, 2 degrees of freedom each, §4), and the runtime step is a nearest-neighbour lookup, the device of codebook inversion that the authors list among their references [[8]](#ref-8) but never discuss. 1000 shapes over eight degrees of freedom give about 2.4 values each (inference), and frames are matched independently (§4). It removes the manual registration the 2015 platform needed [[2]](#ref-2); co-author Yang's EMA-driven tongue is a further same-group prior [[9]](#ref-9). The contour step is the authors' snake [[10]](#ref-10). In a [concurrent] test over four speakers, the snake tracker EdgeTrak averaged 3.11 mm RMSE against manual tracings; the DBN tracker AutoTrace reached 1.76 mm when trained on the test speaker but 7.11 mm without [[11]](#ref-11). Today 9 of 13 ledger trackers are CNNs (Appendix); UltraUNet reaches 0.993 px MSD on 224×224 images [[12]](#ref-12). Verdict: standard.

### M11 and M12 Evaluation: reference and protocol

**Usual approach:** Of the 7 prior systems, 5 test the displayed tongue quantitatively and 3 score its shape or position against an external reference (pattern match, Appendix): MRI [[13]](#ref-13), sensor calibration [[14]](#ref-14) and reference EMA [[3]](#ref-3). The paper only overlays the model contour on ultrasound frames (Fig. 4), stating "there is no effective quantitative evaluation method for the 3D tongue motion visualization presently" (§5).

**State of the art:** Fabre et al. (2017) [later]: 2.2 mm RMSE against reference-speaker EMA, whose articulation the authors concede is taken as ground truth [[7]](#ref-7).

The behind rule is met by those 3 earlier systems; the best comparable work is Fabre et al. 2014, which also animates a 3D tongue model from ultrasound and reports 69.1 ± 9.9% articulatory recognition accuracy (95% confidence interval; E1, one source speaker) from an HMM decoder trained on reference EMA, whose ceiling on the reference speaker's own data is 87% [[3]](#ref-3). The group's 2015 platform at least checked volume change (under 2% in most cases) [[2]](#ref-2). The MSD of Eq. (4) on the shown frames is not reported; it would measure 2D fit, not 3D accuracy (inference). Verdict: behind on both slots.

### M13 Operating constraints: runtime

**Usual approach:** The 7 prior systems split: 3 show or claim a real-time display, 4 run offline or state no runtime (pattern match, Appendix); the group's 2015 platform reports 43.2 fps simulation throughput [[2]](#ref-2); this paper measures 1.2 s per frame on an i7 desktop (§5).

**State of the art:** Opti-Speech (2014) displayed an EMA-driven 3D tongue in real time on a standard PC [[5]](#ref-5), as does the [concurrent] [[15]](#ref-15).

At typical ultrasound rates of 30–100 fps [[11]](#ref-11), 1.2 s per frame is 36–120 times slower than acquisition (inference). Rule met by 3 earlier real-time systems; best comparable: Opti-Speech. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No training data | – | – | not applicable |
| M02 Training-only supervision | No supervision | – | – | not applicable |
| M03 Training and adaptation | Not stated | – | – | not reported |
| M04 Use-time action | Speech, speakers unstated | – | – | not reported |
| M05 Sensors | Midsagittal B-mode ultrasound | Midsagittal ultrasound | – | standard |
| M06 Processing and decoding | Snake contour, 1000-shape search | Direct node constraints (pattern match 5) | [[7]](#ref-7) (2017): 2.2 mm RMSE vs EMA | standard |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | 3D FE tongue per frame | 3D tongue display | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | No reference | MRI, EMA or calibration reference (pattern match 3) | [[7]](#ref-7) (2017): EMA reference | behind |
| M12 Evaluation | Visual overlays only | Quantitative test (pattern match 5) | [[7]](#ref-7) (2017): 2.2 mm RMSE | behind |
| M13 Device and cost | 1.2 s per frame, desktop | Real-time display (pattern match 3) | [[5]](#ref-5) (2014): real time, standard PC | behind |

## Where the claims outrun the evidence

- Real time (§2) may hold for the simulation, but the association step alone takes 1.2 s per frame (§5), with no stage breakdown.
- Contours are called superior to speckle tracking (§1) from earlier work [[6]](#ref-6), not tested here.
- Registration, "a major challenge" (§4), becomes a shape search, but no pixel-to-model scaling is given beyond two endpoint nodes (§4).
- The authors concede independent driving nodes (§5), midsagittal-only input (§6) and a possibly suboptimal MSD (§6).

## What the field needs next

- M11/M12: co-registered ultrasound and EMA [[7]](#ref-7), with 3D error at coil positions over several speakers.
- M06: shape search against four-node constraint solving [[2]](#ref-2) on the same frames, with a database-size curve.
- M13: per-stage latency and frame rate.

## Questions for the authors

- How many speakers, sessions, utterances and frames underlie Figs. 3–4?
- How is the image contour scaled and aligned to the model?
- What MSD values did the selected shapes reach?
- Which stage takes the 1.2 s?

## Appendix: literature search

- M06, measured-tongue-data-to-3d-tongue-model (new). Inclusion rule: systems that animate a 3D tongue frame by frame from direct tongue measurements during speech (ultrasound, EMA, optopalatography, tagged MRI); 3D tongues driven by acoustics, text, face motion or muscle commands, static reconstructions, 2D-only displays, perception studies, decoders and reviews excluded; versions count once by title. Ledger: 7,345 unique studies slot-filled for M06; 145 unique studies pattern match, screened to 7 prior, 1 [concurrent] and 1 [later] systems besides the target; excluded among the closest: perception studies of EMA-driven talking heads (Badin et al. 2008; Engwall and Wik 2009, two papers on one system) and the static reconstruction of Lundberg and Stone 1998. Coupling designs among the 7 prior: direct positional constraints 5, surface interpolation 1, learned regression 1, codebook search 0 (pattern match). Reference-list priors outside the ledger: [[2]](#ref-2) (target reference 2), [[9]](#ref-9) (target reference 17), Yang and Stone 2002 (target reference 15, 3D surface motion registered across utterances). Read: [[6]](#ref-6) (full), [[2]](#ref-2) (Secs. 2–4), [[5]](#ref-5) (Secs. 2–4), [[3]](#ref-3) (Secs. 2–3, Table 1), [[7]](#ref-7) (Secs. 1, 4). Known-item recall 1.0 (7 seeds).
- M06, ultrasound-tongue-contour-extraction (new). Inclusion rule: methods or tool evaluations that extract or track the tongue surface from ultrasound images; phonetic studies using traced contours as measurements, decoders, reviews, datasets and contour prediction from non-ultrasound inputs excluded. Ledger: 48 unique studies pattern match, screened to 13 besides the target: CNN segmentation or keypoints 9 (2019 or later), speckle tracking 1, active shape model with particle filter 1, EigenTongue with neural network 1, tracker evaluation 1; at the target time 1 prior and 3 [concurrent]. Reference-list trackers outside the ledger (target references 5–10): Akgul et al. 1999 and Li et al. 2005 (EdgeTrak), active contours; Roussos et al. 2009, active appearance model; Fasel and Berry 2010 and Jaumard-Hakoun et al. 2015, neural networks; Tang et al. 2012, MRF. Read: [[11]](#ref-11) (Secs. 1, 4.1, Table 1), [[6]](#ref-6), [[12]](#ref-12) (Abstract, Sec. 3, Table 1). Known-item recall 1.0 (6 seeds).
- M11, reference-for-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 7 prior systems, classified by the reference the displayed shape or position is scored against. MRI, EMA or sensor-calibration reference 3, task reference only 1, none or input-only 3 (pattern match). Read: as for M06. Known-item recall 1.0 (7 seeds).
- M12, evaluation-of-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 7 prior systems, classified by evaluation. Quantitative test 5, qualitative or none 2 (pattern match). Read: as for M06. Known-item recall 1.0 (7 seeds).
- M13, runtime-of-3d-tongue-display-from-measured-data (new). Inclusion rule: the same 7 prior systems, classified by runtime. Real time shown or claimed 3, offline or not stated 4 (pattern match). Read: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2). Known-item recall 1.0 (7 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xu, K., Yang, Y., Leboullenger, C., Roussel, P., Denby, B. “Contour-based 3D tongue motion visualization using ultrasound image sequences.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 5380-5384. doi:[10.1109/ICASSP.2016.7472705](https://doi.org/10.1109/ICASSP.2016.7472705). arXiv:[1605.05967](https://arxiv.org/abs/1605.05967). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences) [wiki: arxiv-1605.05967](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1605.05967/article.md)
2. <a id="ref-2"></a>Xu, K., Yang, Y., Jaumard-Hakoun, A., Leboullenger, C., Dreyfus, G., Roussel, P., et al. “Development of a 3D tongue motion visualization platform based on ultrasound image sequences.” *Proc. 18th International Congress of Phonetic Sciences (ICPhS 2015)*, 2015. arXiv:[1605.06106](https://arxiv.org/abs/1605.06106). Same group; cited by the target as [2].
3. <a id="ref-3"></a>Fabre, D., Hueber, T., Badin, P. “Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression.” *Proc. Interspeech 2014*, 2014, 2293-2297. doi:[10.21437/Interspeech.2014-184](https://doi.org/10.21437/Interspeech.2014-184). [wiki: isca-fabre14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fabre14_interspeech/article.md)
4. <a id="ref-4"></a>Steiner, I., Richmond, K., Ouni, S. “Speech animation using electromagnetic articulography as motion capture data.” *Proc. AVSP 2013*, 2013. arXiv:[1310.8585](https://arxiv.org/abs/1310.8585). [wiki: isca-steiner13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-steiner13_avsp/article.md) [wiki: arxiv-1310.8585](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1310.8585/article.md)
5. <a id="ref-5"></a>Katz, W., Campbell, T. F., Wang, J., Farrar, E., Eubanks, J. C., Balasubramanian, A., et al. “Opti-Speech: a real-time, 3D visual feedback system for speech training.” *Proc. Interspeech 2014*, 2014, 1174-1178. doi:[10.21437/Interspeech.2014-298](https://doi.org/10.21437/Interspeech.2014-298). [wiki: isca-katz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-katz14_interspeech/article.md)
6. <a id="ref-6"></a>Xu, K., Yang, Y., Jaumard-Hakoun, A., Adda-Decker, M., Amelot, A., Al Kork, S. K., et al. “3D tongue motion visualization based on ultrasound image sequences.” *Proc. Interspeech 2014 (Show & Tell)*, 2014, 1482-1483. <https://www.isca-archive.org/interspeech_2014/xu14b_interspeech.html> Same group. [wiki: isca-xu14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xu14b_interspeech/article.md)
7. <a id="ref-7"></a>Fabre, D., Hueber, T., Girin, L., Alameda-Pineda, X., Badin, P. “Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract.” *Speech Communication*, 2017, 93, 63-75. doi:[10.1016/j.specom.2017.08.002](https://doi.org/10.1016/j.specom.2017.08.002). [later] [wiki: doi-10.1016-j.specom.2017.08.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.08.002/article.md)
8. <a id="ref-8"></a>Atal, B. S., Chang, J. J., Mathews, M. V., Tukey, J. W. “Inversion of articulatory-to-acoustic transformation in the vocal tract by a computer-sorting technique.” *The Journal of the Acoustical Society of America*, 1978, 63(5), 1535-1555. doi:[10.1121/1.381848](https://doi.org/10.1121/1.381848). Listed by the target as reference [18].
9. <a id="ref-9"></a>Yang, Y., Guo, X., Vick, J., Torres, L. G., Campbell, T. F. “Physics-based deformable tongue visualization.” *IEEE Transactions on Visualization and Computer Graphics*, 2013, 19(5), 811-823. doi:[10.1109/TVCG.2012.174](https://doi.org/10.1109/TVCG.2012.174). Co-author Y. Yang; cited by the target as [17].
10. <a id="ref-10"></a>Xu, K., Yang, Y., Stone, M., Jaumard-Hakoun, A., Leboullenger, C., Dreyfus, G., et al. “Robust contour tracking in ultrasound tongue image sequences.” *Clinical Linguistics & Phonetics*, 2016, 30(3-5), 313-327. doi:[10.3109/02699206.2015.1110714](https://doi.org/10.3109/02699206.2015.1110714). Same group; the target's contour tracker, cited as [19]. [concurrent]
11. <a id="ref-11"></a>Csapó, T. G., Lulich, S. M. “Error analysis of extracted tongue contours from 2D ultrasound images.” *Proc. Interspeech 2015*, 2015, 2157-2161. doi:[10.21437/Interspeech.2015-486](https://doi.org/10.21437/Interspeech.2015-486). [concurrent] [wiki: isca-csapo15b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo15b_interspeech/article.md)
12. <a id="ref-12"></a>Myrgyyassov, A., Song, Z., Sun, Y., Wang, B. X., Wong, M. N., Zheng, Y. “UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions.” *arXiv preprint*, 2025. arXiv:[2509.23225](https://arxiv.org/abs/2509.23225). [later] [wiki: arxiv-2509.23225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.23225/article.md)
13. <a id="ref-13"></a>Lu, X. B., Thorpe, W., Foster, K., Hunter, P. “From experiments to articulatory motion - a three dimensional talking head model.” *Proc. Interspeech 2009*, 2009, 64-67. doi:[10.21437/Interspeech.2009-14](https://doi.org/10.21437/Interspeech.2009-14). [wiki: isca-lu09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lu09_interspeech/article.md) [wiki: isca-lu09_3dtalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lu09_3dtalk/article.md)
14. <a id="ref-14"></a>Wrench, A. A., McIntosh, A. D., Watson, C., Hardcastle, W. J. “Optopalatograph: real-time feedback of tongue movement in 3D.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-369](https://doi.org/10.21437/ICSLP.1998-369). [wiki: isca-wrench98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench98_icslp/article.md)
15. <a id="ref-15"></a>James, K., Hewer, A., Steiner, I., Wuhrer, S. “A real-time framework for visual feedback of articulatory data using statistical shape models.” *Proc. Interspeech 2016*, 2016. arXiv:[1612.06114](https://arxiv.org/abs/1612.06114). [concurrent] [wiki: isca-james16_rtema](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-james16_rtema/article.md) [wiki: arxiv-1612.06114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1612.06114/article.md)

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
- [`components/M06/measured-tongue-data-to-3d-tongue-model.csv`](../../components/M06/measured-tongue-data-to-3d-tongue-model.csv): M06 topic "measured-tongue-data-to-3d-tongue-model", every candidate paper with its decision (7345 slot-filled, 145 pattern match, usual design in 5, 4 read in full)
- [`components/M06/ultrasound-tongue-contour-extraction.csv`](../../components/M06/ultrasound-tongue-contour-extraction.csv): M06 topic "ultrasound-tongue-contour-extraction", every candidate paper with its decision (7345 slot-filled, 48 pattern match, usual design in 1, 3 read in full)
- [`components/M11/reference-for-3d-tongue-display-from-measured-data.csv`](../../components/M11/reference-for-3d-tongue-display-from-measured-data.csv): M11 topic "reference-for-3d-tongue-display-from-measured-data", every candidate paper with its decision (7345 slot-filled, 145 pattern match, usual design in 3, 4 read in full)
- [`components/M12/evaluation-of-3d-tongue-display-from-measured-data.csv`](../../components/M12/evaluation-of-3d-tongue-display-from-measured-data.csv): M12 topic "evaluation-of-3d-tongue-display-from-measured-data", every candidate paper with its decision (7345 slot-filled, 145 pattern match, usual design in 5, 4 read in full)
- [`components/M13/runtime-of-3d-tongue-display-from-measured-data.csv`](../../components/M13/runtime-of-3d-tongue-display-from-measured-data.csv): M13 topic "runtime-of-3d-tongue-display-from-measured-data", every candidate paper with its decision (7345 slot-filled, 145 pattern match, usual design in 3, 3 read in full)


## More reviews in Ultrasound & tongue imaging

- [Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM](../statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm/) (2016). M06 standard: the full-covariance HMM mapping repeats the authors' uncited 2012 design; M04 standard: modal-trained silent conversion; listeners preferred the GMM baseline on modal speech.
- [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/) (2017). M06 standard: deep regression departs from GMM/HMM mapping, but MLP, deep vowel mapping and EMA DNN came first; M05, M08 behind (lips unused, recorded F0); M12 behind (no held-out test).
- [Updating the Silent Speech Challenge benchmark with deep learning](../updating-the-silent-speech-challenge-benchmark-with-deep-learning/) (2018). Kaldi DNN-HMM cuts SSC WER from 17.4% to 6.45% (M06, M12: standard), but with the same bigram its own GMM gives 12.71%, so the DNN halves WER; one speaker, no spread.
- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features (M06) are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.
- [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../sottovoce/) (2019). Audio route into an unmodified smart speaker (M09) is ahead; CNN mapping (M06) and ultrasound-only input (M05) are standard; silent use (M04) and the unreported held-out split (M12) are behind.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
