# Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval

Semenkov I, Kleeva D, Dakhtin I, Maksudova Z, Ossadtchi A. arXiv preprint, 2026. [arXiv:2608.01481](https://arxiv.org/abs/2608.01481)

## Verdict

On MEG-MASC segment retrieval the paper [[1]](#ref-1) reaches 39.75% Top-1 among 1,005 fixed-stride 3 s windows over six seeds (Abstract), with no shared measure against earlier work: the best prior figure is 41.3% Top-1 among 1,363 word-onset-aligned segments [[2]](#ref-2), and the best figure today is 44.4% among 1,464 onset-locked windows from a [concurrent] study [[3]](#ref-3). The one changed component, the spatial front end (M06), is ahead by design: none of 35 earlier EEG/MEG perception decoders maps a deep decoder's front-end weights to cortical sources and spectra or uses a spherical-harmonic basis (Appendix). Its measured gains are thin: about one point over planar attention from one seed-42 run per variant (Fig. 12), and a 20-fold parameter saving against an unretrained specification (Appendix C). The main overreach is the reading of what drives retrieval: silence (+75.62 rank positions) and high loudness (+60.77) dominate the occlusion effects, against +12.80 for fricatives (Sec. 4.5), which indicates that retrieval rests mostly on the energy and pause structure of the audio.

## Against the field, component by component

### M06 Decoding: physics-constrained, source-mapped front end

**Usual approach:** Of 35 earlier EEG/MEG perception decoders, 33 never map their learned weights to cortical sources (Appendix). The 5 in the Défossez line, among them [[4]](#ref-4), learn spatial attention "parameterized in the Fourier space" over a 2D projection of the sensors [[2]](#ref-2); the 2 that show cortical maps are linear classifiers run in source space [[5]](#ref-5), [[6]](#ref-6). The paper uses spherical harmonics, 25 branches instead of 270 channels, and 150 ms temporal filters, so each branch has a spatial pattern and a spectrum (Secs. 3.1–3.3).

**State of the art:** The best MEG-MASC figure now is 44.4% R@1 among 1,464 word-onset-locked windows, three seeds, from a [concurrent] 2026 study [[3]](#ref-3). The paper's 39.75% uses another bank and alignment, so the gap is unmeasured; its clear advantage is size, 486,619 parameters against 9,565,054 for the Défossez decoder (Appendix C).

The closest earlier design is the authors' own compact network, which decoded 26+1 spoken words from intracranial electrodes with "a stable, interpretable and physiologically meaningful decision rule" [[7]](#ref-7); the step here is non-invasive perceived speech at benchmark scale. The main model holds over six seeds (±0.34 points) and branch counts plateau at K = 10–25 (Sec. 4.1); the spherical gain, about three times that spread, is from one run per variant (Sec. 3.8)<!--calc-->. Branch source maps recur across listeners (within-cluster median correlations 0.51–0.67, Sec. 4.4). Verdict: ahead by design; none of the deciding priors [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) maps a deep perception decoder's weights to sources and spectra (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrative stories (MEG-MASC) | Listening or reading | – | standard |
| M02 Training-only supervision | Contrastive loss to frozen wav2vec 2.0 Base features | Contrastive alignment to speech features | – | standard |
| M03 Training and adaptation | 27 participants pooled with subject-specific layers; six seeds | Pooled training with subject layers | – | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | 208-channel MEG, ICA-cleaned, 100 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Spherical-harmonic spatial attention, 25 branches, temporal filters; weights mapped to cortical sources and spectra | Sensor-space weights, not source-mapped (of 35) (33) | 44.4% R@1 among 1,464 onset-locked windows, 2026 [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Closed bank of 1,005 held-out audio windows, no language model | Closed candidate set | – | standard |
| M08 Output | Ranked audio segments | Ranking or class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Fixed-stride 3 s audio windows, MEG lagged 150 ms | Word-onset-aligned windows in this line | – | standard |
| M12 Evaluation | Top-1/Top-10 among 1,005, six seeds, same listeners; paired occlusion | Top-k retrieval over a closed bank | – | standard |
| M13 Device and cost | Laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Performance range. The Discussion places the model "in the same broad performance range", while saying the scores "do not support a direct ranking", and cites the [concurrent] study at 39.6–41.9% Top-1; those are its two Défossez-style backbones, while its Dense-TCNN row reaches 44.4% [[3]](#ref-3). Chance Top-1, about 0.1%, is not given (Sec. 3.6)<!--calc-->.
- Parameter efficiency. The Défossez decoder was not retrained here. The paper's own 7,210,224-parameter variant scores 36.41% against 40.01% for the main model at seed 42 (Appendix C, Table 1); we read this as a larger configuration poorly tuned for this preprocessing, not as proof that capacity is unneeded<!--calc-->.
- What the decoder reveals. Silence (+75.62), high loudness (+60.77), vowels (+38.70) and strong acoustic onsets (+36.19) lead the occlusion effects; fricatives (+12.80), stops (+9.27), high surprisal (+7.34) and pseudowords (+1.71) are 6 to 44 times smaller<!--calc--> (Sec. 4.5). The "knowledge-discovery tools" framing (Abstract) thus rests mostly on energy and pauses. The authors themselves say the magnitudes are not "a calibrated ranking" (Fig. 7 caption) and not "an independent causal contribution" (Discussion).
- Scope. Source maps use a template because reconstruction "succeeded for only six participants" (Discussion); the test reuses the 27 training listeners, and the authors note that replication "for new narratives" is not established (Sec. 6).

## What the field needs next

- M06: retrain the Défossez decoder and a dense temporal network on this split and preprocessing over several seeds [[3]](#ref-3).
- M06: repeat the front-end ablations over seeds 42–47.
- M12: an audio-only control that ranks candidates from the energy and pause contour alone.
- M12: leave-listener-out and new-narrative tests.

## Questions for the authors

- What are chance Top-1 and Top-10 for the 1,005-window bank, and how many candidates overlap a query window at the 1 s stride?
- Were the Fig. 12 ablations run at seed 42 only?
- Do the occlusion effects of phonetic classes hold in windows without silence?

## Appendix: literature search

- M06 noninvasive-perception-decoder-spatial-front-end. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded during language perception (listening or reading), any decoder type; the population and exclusions of the perception-decoder topic table are re-dated to this target. Boundary: production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic or envelope reconstruction, sub-word units only, spellers, intracranial recordings and other signals excluded; versions merged. Design compared: how the spatial front end is built and whether learned spatial and temporal weights are converted into cortical source maps and spectra. Prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02. Counts: slot-filled 7,345 unique studies; pattern match 503 unique studies. Candidate decisions over 693 unique studies: include 35 (prior), exclude 538, merged 11, [concurrent] 66, date unresolved 42, target 1. Designs among the 35 prior: planar Fourier spatial attention with a subject layer 5; linear decoding in cortical source space with source-level maps 2; other sensor-space decoders (hand-crafted channel features, covariance or unconstrained learned mixing) 28; spherical-harmonic basis or deep-decoder weights converted to cortical source maps and spectra 0 (labels from keyword matches in the main text, every match checked at the passage). Whole-collection keyword check for "spherical harmonic": 11 matches, none a learned decoder layer. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); state of the art [[3]](#ref-3). Known-item recall 1.0 (3 of 3 perception decoders cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d.bib](interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d.bib).

1. <a id="ref-1"></a>Semenkov, I., Kleeva, D., Dakhtin, I., Maksudova, Z., Ossadtchi, A. “Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.01481](https://doi.org/10.48550/arXiv.2608.01481). arXiv:[2608.01481](https://arxiv.org/abs/2608.01481). Target; v1. [wiki: arxiv-2608.01481-megmasc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.01481-megmasc/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Concurrent; cited by the target. [concurrent] [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md)
4. <a id="ref-4"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
5. <a id="ref-5"></a>Keitel, A., Gross, J., Kayser, C. “Shared and modality-specific brain regions that mediate auditory and visual word comprehension.” *eLife*, 2020, 9, e56972. doi:[10.7554/eLife.56972](https://doi.org/10.7554/eLife.56972). Prior. [wiki: doi-10.7554-eLife.56972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-eLife.56972/article.md)
6. <a id="ref-6"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Prior; preprint 2023-07 (doi:10.1101/2023.07.20.549326). [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)
7. <a id="ref-7"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *bioRxiv*, 2022. doi:[10.1101/2022.06.07.495084](https://doi.org/10.1101/2022.06.07.495084). Prior; same group as the target. [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)
