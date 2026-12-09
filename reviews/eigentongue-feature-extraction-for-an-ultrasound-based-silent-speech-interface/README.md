# Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface

Thomas Hueber, Guido Aversano, Gérard Chollet, Bruce Denby, Gérard Dreyfus, Yacine Oussar, Pierre Roussel, Maureen Stone. IEEE ICASSP 2007, vol. I, pp. 1245–1248. DOI: [10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 720 sentences read aloud, one male speaker | Read sentences, one speaker |  | ● Standard (–) |
| M02 Teacher signal | Audio LSF targets | Paired audio targets |  | ● Standard (–) |
| M03 Train / calibrate | One MLP per LSF; size, runs, seeds unstated | Per-speaker training |  | ✕ Not reported (Sec. 4.) |
| M04 Use-time act | Vocalized speech | Vocalized speech |  | ● Standard (–) |
| M05 Sensing | 30 Hz ultrasound plus lip profile | Head-stabilized ultrasound plus lips |  | ● Standard (–) |
| M06 Decoding | Eigentongues (20 PCA components) plus lip curvature | Tongue contour [@denby2004speech]; 0 earlier ledger studies, 3 up to 2007-10, all PCA |  | ● Standard (Lip-reading precedent [@potamianos1997speaker].) |
| M07 Runtime aids | None (frame-wise regression) | None |  | – Not applicable (–) |
| M08 Output | 12 LSFs per frame | Spectral parameters (LSP) |  | ● Standard (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (–) |
| M10 Correction | None (offline) | – |  | – Not applicable (–) |
| M11 Eval reference | LSFs from simultaneous audio | Paired audio |  | ● Standard (–) |
| M12 Evaluation | LSF error, one 971-frame set also used for selection | Rotated held-out utterances, 3 earlier mappings [@kaburagi1998determination] |  | ▼ Behind (Best comparable work.) |
| M13 Hardware & limits | Laboratory system | Laboratory acquisition |  | ● Standard (–) |

</details>

## Verdict

The paper [[1]](#ref-1) replaces tongue contours with a PCA projection of the whole ultrasound image (Eigentongues, M06). No earlier study in the ultrasound image-feature ledger uses an image-level projection (Appendix), but in lip reading image-transform features had already beaten lip-contour features [[2]](#ref-2); the verdict is standard. The contour arm has 6 tongue inputs against 20 components and was trained without the 15% of frames where tracking failed (Secs. 3.1.1, 4.1), so the gain from 14.7% to 13.0% of the LSF range (11% relative)<!--calc-->, which the authors call small (Sec. 4.1), does not isolate image coding. The evaluation (M12) is behind the best comparable work: three earlier articulatory-to-acoustic mappings rotate held-out utterances [[3]](#ref-3), while the paper scores one 971-frame set that also selected its models (Sec. 4). The authors concede that SSI adequacy stays open until synthesis is tested (Sec. 5).

## Against the field, component by component

Precedents and protocol are judged across visual and articulatory-to-acoustic mapping (Appendix).

### M06 Processing: ultrasound image features

**Usual approach:** The paper's contour arm follows the group's earlier ultrasound mappings [[4]](#ref-4) [[5]](#ref-5), which use only the tongue surface (Sec. 3.1.1). No study in the literature predates the target, and the 3 unique studies up to 2007-10 are the target and two [concurrent] papers of its group, all PCA (Appendix).

**State of the art:** Denoising convolutional autoencoder features give 6.17% WER against 6.58% for DCT at equal length 60 (DNN-HMM, WSJ language model, single-speaker Silent Speech Challenge; 2019, [later]) [[6]](#ref-6). For spectral regression, single-frame autoencoder features give test NMSE 0.435 against 0.534 for raw pixels, one speaker, with no PCA arm (2019, [later]) [[7]](#ref-7). Neither metric matches the paper's error. Image-level coding became the default, but PCA gave way to DCT in the group's own recognizer, about 5% more accuracy [[8]](#ref-8), then to learned encoders; 32 of 39 unique studies mention PCA or EigenTongues (all years; Appendix).

Across visual speech the idea was not new: image-transform mouth features beat geometric lip-contour features on single-speaker digits [[2]](#ref-2), and Eigenlips had followed Eigenfaces (Bregler and Konig 1994, as described in [[9]](#ref-9)). The authors credit only Eigenfaces (Sec. 3.1.2). Barker and Berthommier had already shown that dynamic visual features raise a neural LSP mapping from correlation 0.49 to 0.54 [[10]](#ref-10) before the history inputs (Sec. 4.2). Verdict: standard; one speaker and one split give no repetition.

### M12 Evaluation: frame-wise spectral error

**Usual approach:** No ultrasound-to-speech study in the surveyed literature precedes the target (0 of 51 unique studies, Appendix); its references [[4]](#ref-4) [[5]](#ref-5) are earlier ultrasound mappings of the group. Across signals, three earlier mappings rotate held-out utterances: leave-one-out over 488 utterances with a 30-order cepstral distance and an 84% listener preference [[3]](#ref-3), three-fold rotation [[10]](#ref-10), and jackknife with informal listening [[11]](#ref-11).

**State of the art:** Frame-wise spectral distance remains common (MCD, 21 of 51 unique studies), now usually with MUSHRA tests (14 of 51; Appendix); the best intelligibility result is 15.93% Whisper-Medium WER on synthesized speech for the single TaL1 speaker, 31.64% multi-speaker (2026, [later]) [[12]](#ref-12).

LPC resynthesis is offered (Sec. 3.3), but no audio result is reported. If the 971 frames are contiguous sentences (about 32 s)<!--calc-->, the ±0.2 to ±0.4 Gaussian bars of Table 1 are too narrow; if interleaved with training frames, the split leaks. Verdict: behind, against the best comparable work, Kaburagi and Honda [[3]](#ref-3): all three priors meet the rotation condition the paper does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 720 sentences read aloud, one male speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Audio LSF targets | Paired audio targets | – | standard |
| M03 Training and adaptation | One MLP per LSF; size, runs, seeds unstated | Per-speaker training | – | not reported |
| M04 Use-time action | Vocalized speech | Vocalized speech | – | standard |
| M05 Sensors | 30 Hz ultrasound plus lip profile | Head-stabilized ultrasound plus lips | – | standard |
| M06 Processing and decoding | Eigentongues (20 PCA components) plus lip curvature | Tongue contour [[5]](#ref-5); 0 earlier studies, 3 up to 2007-10, all PCA | 6.17% WER vs 6.58% DCT [[6]](#ref-6); NMSE 0.435 vs 0.534 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | None (frame-wise regression) | None | – | not applicable |
| M08 Output | 12 LSFs per frame | Spectral parameters (LSP) | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | LSFs from simultaneous audio | Paired audio | – | standard |
| M12 Evaluation | LSF error, one 971-frame set also used for selection | Rotated held-out utterances, 3 earlier mappings [[3]](#ref-3) | 15.93% Whisper WER on synthesized speech, TaL1 [[12]](#ref-12) | behind |
| M13 Device and cost | Laboratory system | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- **Coverage.** With no 6-component Eigentongue arm, "better results" (Sec. 5) is not attributed to image coding.
- **What the basis encodes.** The authors note Eigentongues also capture the hyoid bone and muscles (Sec. 3.1.2); a one-speaker basis need not transfer across speakers or probe placements, and on multi-speaker lip data PCA features separated speakers more than words [[9]](#ref-9).
- **Error range.** Sec. 5 gives 11–16%; Table 1 spans 10.6–16.4% with history, and LSFs 5 and 8 get worse with history (11.5 to 11.9, 11.8 to 12.1).
- **Corpus length.** Neither "one hour" (Abstract, Sec. 1) nor the 43 minutes of the [concurrent] paper [[13]](#ref-13) fits 72473 frames at 30 Hz, about 40 minutes<!--calc-->.
- **Silent speech.** All data are vocalized (Sec. 2.1); in the group's [later] isolated-word recognition study, accuracy fell from 75.3% to 45.7% when silent articulation met a vocalized reference (portable system, four speakers) [[14]](#ref-14).

## What the field needs next

- **M06:** Contour against appearance at equal input size, and PCA, DCT and learned encoders on one corpus.
- **M12 and M03:** Rotated sentence-disjoint splits, several speakers, and listener or ASR scores of audio.
- **M04:** Training on vocalized and testing on silent articulation.

## Questions for the authors

1. Were failed-tracking frames removed from the validation frames for the contour arm?
2. Were the 971 validation frames whole held-out sentences?
3. What were the MLP sizes, runs and seeds behind Table 1?
4. Were the 1000 basis images training frames only, and why 20 components?
5. What errors did unfiltered images give?

## Appendix: literature search

**M06, ultrasound-tongue-image-features.** Inclusion rule: studies that compress ultrasound tongue images (with or without lip images) into feature vectors for recognition, synthesis or articulatory mapping by DCT, PCA/EigenTongues, autoencoders or learned CNN encoders; contour-only tracking without a downstream feature vector, raw-image end-to-end models with no stated feature stage, and reviews excluded; versions counted once. Ledger counts: 7345 slot-filled unique studies; 39 pattern-match unique studies (45 folders). Full-text pattern over the whole wiki (ultrasound within 300 characters of eigentongue, PCA or principal component analysis): 49 further folders, none first public before 2007-04. Mentions, all years: PCA/EigenTongue 32 and DCT 13 of 39 unique studies (pattern match). At the target's time: 0 earlier studies; 3 unique studies up to 2007-10, all by the target's group and all PCA; the contour practice of the time is taken from the target's references [[4]](#ref-4) [[5]](#ref-5). Read in full: [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[13]](#ref-13), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7). Known-item recall: 4 of 4 seeds; 0.75 for the earlier seed set of this topic.

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: studies that synthesize speech or acoustic features from ultrasound tongue images (with or without lip video) and evaluate the output, classified by output measure; recognition-only studies, contour tracking and reviews excluded; versions counted once. Ledger counts: 6960 slot-filled unique studies; 51 pattern-match unique studies (70 folders). Mentions, all years: MCD 21 of 51, MUSHRA 14 of 51 (pattern match). At the target's time: 0 earlier ultrasound-to-speech studies in the ledger; the target's references [[4]](#ref-4) [[5]](#ref-5) are earlier ones outside it. Comparison set for the verdict: 3 earlier cross-signal mappings, all rotating held-out utterances. Read in full: [[3]](#ref-3), [[10]](#ref-10), [[11]](#ref-11), [[14]](#ref-14), [[12]](#ref-12). Known-item recall: 0.57.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2007)*, 2007, I, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Target. [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
2. <a id="ref-2"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *Proc. Auditory-Visual Speech Processing (AVSP 1997)*, 1997, 65–68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; deciding prior for M06 (image-transform against geometric lip-contour features). [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
3. <a id="ref-3"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior; deciding prior for M12 (leave-one-utterance-out spectral distance and listening test). [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
4. <a id="ref-4"></a>Denby, B., Oussar, Y., Dreyfus, G., Stone, M. “Prospects for a Silent Speech Interface using Ultrasound Imaging.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2006)*, 2006, I-365–I-368. doi:[10.1109/ICASSP.2006.1660033](https://doi.org/10.1109/ICASSP.2006.1660033). Prior; the target's reference [3].
5. <a id="ref-5"></a>Denby, B., Stone, M. “Speech synthesis from real time ultrasound images of the tongue.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2004)*, 2004, I-685–I-688. doi:[10.1109/ICASSP.2004.1326078](https://doi.org/10.1109/ICASSP.2004.1326078). Prior; the target's reference [4].
6. <a id="ref-6"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *Proc. IEEE ICASSP 2019*, 2019, 7130–7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). State of the art for M06 (recognition). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
7. <a id="ref-7"></a>Gosztolya, G., Pintér, Á., Tóth, L., Grósz, T., Markó, A., Csapó, T. G. “Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces.” *Proc. International Joint Conference on Neural Networks (IJCNN 2019)*, 2019, 1–8. doi:[10.1109/IJCNN.2019.8852153](https://doi.org/10.1109/IJCNN.2019.8852153). arXiv:[1904.05259](https://arxiv.org/abs/1904.05259). State of the art for M06 (spectral regression). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces) [wiki: arxiv-1904.05259](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05259/article.md)
8. <a id="ref-8"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Same group; DCT against EigenTongue features (M06). [later] [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md)
9. <a id="ref-9"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; summarises the Eigenlips and area-versus-contour precedents (Sec. 1); speaker-over-word separation of PCA and DCT features on multi-speaker data (Sec. 5). [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
10. <a id="ref-10"></a>Barker, J. P., Berthommier, F. “Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> Prior; deciding prior for M06 (dynamic features in a neural mapping to LSP) and M12 (rotated test partitions). [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
11. <a id="ref-11"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909–1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; deciding prior for M12. [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
12. <a id="ref-12"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). State of the art for M12. [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
13. <a id="ref-13"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658–661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Same group, same corpus. [concurrent] [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
14. <a id="ref-14"></a>Florescu, V. M., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Same group; M04 vocalized-to-silent transfer. [later] [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md)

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
- [`components/M06/ultrasound-tongue-image-features.csv`](../../components/M06/ultrasound-tongue-image-features.csv): M06 topic "ultrasound-tongue-image-features", every candidate paper with its decision (7345 slot-filled, 39 pattern match, usual design in 32, 3 read in full)
- [`components/M12/ultrasound-to-speech-output-evaluation.csv`](../../components/M12/ultrasound-to-speech-output-evaluation.csv): M12 topic "ultrasound-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)


## More reviews in Ultrasound & tongue imaging

- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
