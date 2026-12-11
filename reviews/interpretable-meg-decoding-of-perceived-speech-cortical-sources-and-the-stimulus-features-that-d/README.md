# Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval

Semenkov I, Kleeva D, Dakhtin I, Maksudova Z, Ossadtchi A. arXiv preprint, 2026. [arXiv:2608.01481](https://arxiv.org/abs/2608.01481)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g   t o   n a r r a t i v e   s t o r i e s   ( M E G - M A S C ) | Listening or reading |  | ● Standard (Perception task of the benchmark corpus.) |
| M02 Teacher signal | C o n t r a s t i v e   l o s s   t o   f r o z e n   w a v 2 v e c   2 . 0   B a s e   f e a t u r e s | Contrastive alignment to speech features |  | ● Standard (Same objective family as the Défossez decoder; one-directional loss.) |
| M03 Train / calibrate | 2 7   p a r t i c i p a n t s   p o o l e d   w i t h   s u b j e c t - s p e c i f i c   l a y e r s ;   s i x   s e e d s | Pooled training with subject layers |  | ● Standard (Main model repeated over seeds 42 to 47; ablations at seed 42.) |
| M04 Use-time act | P e r c e p t i o n   o n l y | Perception |  | ● Standard (No production or imagery condition.) |
| M05 Sensing | 2 0 8 - c h a n n e l   M E G ,   I C A - c l e a n e d ,   1 0 0   H z | MEG or EEG |  | ● Standard (Benchmark recordings.) |
| M06 Decoding | S p h e r i c a l - h a r m o n i c   s p a t i a l   a t t e n t i o n ,   2 5   b r a n c h e s ,   t e m p o r a l   f i l t e r s ;   w e i g h t s   m a p p e d   t o   c o r t i c a l   s o u r c e s   a n d   s p e c t r a | Sensor-space weights, not source-mapped | 33 of 35 | ▲ Ahead (First deep non-invasive perceived-speech decoder whose front-end weights are localized to cortical sources with spectra, extending the authors' intracranial framework; spherical basis is a reparameterization of planar attention.) |
| M07 Runtime aids | C l o s e d   b a n k   o f   1 , 0 0 5   h e l d - o u t   a u d i o   w i n d o w s ,   n o   l a n g u a g e   m o d e l | Closed candidate set |  | ● Standard (No context or language prior at use time.) |
| M08 Output | R a n k e d   a u d i o   s e g m e n t s | Ranking or class label |  | ● Standard (No text or speech is produced.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | F i x e d - s t r i d e   3   s   a u d i o   w i n d o w s ,   M E G   l a g g e d   1 5 0   m s | Word-onset-aligned windows in this line |  | ● Standard (Removes word-onset timing from the test windows.) |
| M12 Evaluation | T o p - 1 / T o p - 1 0   a m o n g   1 , 0 0 5 ,   s i x   s e e d s ,   s a m e   l i s t e n e r s ;   p a i r e d   o c c l u s i o n | Top-k retrieval over a closed bank |  | ● Standard (Chance Top-1 and Top-10 not stated; no unseen-listener test.) |
| M13 Hardware & limits | L a b o r a t o r y   M E G | Laboratory |  | – Not applicable (Offline laboratory study.) |

</details>

## Verdict

On MEG-MASC segment retrieval the paper [[1]](#ref-1) reaches 39.75% Top-1 among 1,005 fixed-stride 3 s windows over six seeds (Abstract), with no shared measure against earlier work: the best prior figure is 41.3% Top-1 among 1,363 word-onset-aligned segments [[2]](#ref-2) and the best today 44.4% among 1,464 onset-locked windows [[3]](#ref-3), a [concurrent] study; the smaller bank favours this paper, onset alignment favours the others, and no decoder was run on both protocols. The one changed component, the spatial front end (M06), is ahead as a first demonstration: it carries the authors' intracranial weight-to-pattern framework [[4]](#ref-4), [[5]](#ref-5) to non-invasive perceived speech, and none of 35 earlier EEG/MEG perception decoders localizes a deep decoder's front-end weights to cortical sources with spectra (Appendix). The spherical basis is a reparameterization of planar Fourier attention worth about one point from one seed-42 run per variant (Fig. 12), and the 20-fold parameter saving is against an unretrained specification (Appendix C). The occlusion analysis shows which stimulus features the decoder uses, silence, loudness, onsets and phonetic classes among them, but, as the authors state, mask duration prevents ranking them (Sec. 4.5); separating acoustic-state cues from phonetic or lexical use needs a duration-matched occlusion or an audio-only control.

## Against the field, component by component

### M06 Decoding: source-mapped front end

**Usual approach:** Of 35 earlier EEG/MEG perception decoders, 33 keep their learned weights in sensor space (Appendix). The 5 in the Défossez line, among them [[6]](#ref-6), learn spatial attention "parameterized in the Fourier space" over a 2D projection of the sensors [[2]](#ref-2); the 2 that show cortical maps are linear classifiers run in source space [[7]](#ref-7), [[8]](#ref-8). The paper uses spherical harmonics, 25 branches and 150 ms temporal filters (Secs. 3.1–3.3).

**State of the art:** The best MEG-MASC figure now is 44.4% window-level R@1 among 1,464 word-onset-locked windows, three seeds, from a [concurrent] 2026 study, 52.1% with test-time aggregation across the windows of a sentence, which this paper has no counterpart to [[3]](#ref-3). The paper's 39.75% uses another bank and alignment, so the gap is unmeasured; its clear advantage is size, 486,619 parameters against 9,565,054 for the Défossez decoder (Appendix C).

The interpretable part is not new: the paper builds on the framework of [[4]](#ref-4) ("Its weights map to source space [4, 8]", Abstract), and the same group's compact network decoded 26+1 spoken words from intracranial electrodes by "extracting spatial and frequency domain patterns" from its weights [[5]](#ref-5); Défossez's attention is already a smooth learned map over sensor positions [[2]](#ref-2). The step here is localizing such weights to cortical sources on non-invasive perceived speech at benchmark scale. The main model holds over six seeds (±0.34 points); the spherical gain, about three times that spread, is from one run per variant (Sec. 3.8)<!--calc-->. Branch source maps recur across listeners (within-cluster median correlations 0.51–0.67, Sec. 4.4). Verdict: ahead as a first demonstration, not by design; none of the deciding priors [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5) localizes a deep non-invasive decoder's weights to cortical sources with spectra (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrative stories (MEG-MASC) | Listening or reading | – | standard |
| M02 Training-only supervision | Contrastive loss to frozen wav2vec 2.0 Base features | Contrastive alignment to speech features | – | standard |
| M03 Training and adaptation | 27 participants pooled with subject-specific layers; six seeds | Pooled training with subject layers | – | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | 208-channel MEG, ICA-cleaned, 100 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Spherical-harmonic spatial attention, 25 branches, temporal filters; weights mapped to cortical sources and spectra | Sensor-space weights, not source-mapped (33) | 44.4% window-level R@1 among 1,464 onset-locked windows (52.1% with sentence aggregation), 2026 [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Closed bank of 1,005 held-out audio windows, no language model | Closed candidate set | – | standard |
| M08 Output | Ranked audio segments | Ranking or class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Fixed-stride 3 s audio windows, MEG lagged 150 ms | Word-onset-aligned windows in this line | – | standard |
| M12 Evaluation | Top-1/Top-10 among 1,005, six seeds, same listeners; paired occlusion | Top-k retrieval over a closed bank | – | standard |
| M13 Device and cost | Laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Performance range. The Discussion places the model "in the same broad performance range", while saying the scores "do not support a direct ranking", and cites the [concurrent] study at 39.6–41.9% Top-1; those are its two Défossez-style backbones, while its Dense-TCNN row reaches 44.4% [[3]](#ref-3). Chance Top-1, about 0.1%, is not given (Sec. 3.6)<!--calc-->.
- Parameter efficiency. The Défossez decoder was not retrained here; the paper's own 7,210,224-parameter variant scores 36.41% against 40.01% at seed 42 (Appendix C, Table 1), which we read as poor tuning, not proof that capacity is unneeded<!--calc-->.
- What the decoder reveals. The authors themselves state that effect order "is confounded by the duration of the replaced intervals" (Sec. 4.5), that magnitudes are not "a calibrated ranking" (Fig. 7 caption) nor "an independent causal contribution" (Discussion), and conclude that the decoder relies on "sustained acoustic state" and segmenting changes (Discussion). The "knowledge-discovery tools" framing (Abstract) lacks the control that separates phonetic or lexical use from acoustic state.
- Scope. Source maps use a template, as reconstruction "succeeded for only six participants" (Discussion); the test reuses the training listeners, and replication "for new narratives" is not established (Sec. 6).

## What the field needs next

- M06: retrain the Défossez decoder and a dense temporal network on this split and preprocessing over several seeds [[3]](#ref-3).
- M06: repeat the front-end ablations over seeds 42–47.
- M12: duration-matched occlusion across features, and an audio-only control that ranks candidates from the energy and pause contour alone.

## Questions for the authors

- What are chance Top-1 and Top-10 for the 1,005-window bank, and how many candidates overlap a query window at the 1 s stride?
- Do the occlusion effects of phonetic classes hold in windows without silence?

## Appendix: literature search

- M06 noninvasive-perception-decoder-spatial-front-end. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded during language perception (listening or reading), any decoder type; the population and exclusions of the perception-decoder topic table are re-dated to this target. Boundary: production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic or envelope reconstruction, sub-word units only, spellers, intracranial recordings and other signals excluded; versions merged. Design compared: how the spatial front end is built and whether learned spatial and temporal weights are converted into cortical source maps and spectra. Prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02. Counts: slot-filled 7,345 unique studies; pattern match 503 unique studies. Candidate decisions over 693 unique studies: include 35 (prior), exclude 567, merged 11, [concurrent] 79, target 1; the 42 year-only 2026 dates were resolved from publisher records (13 records of perception decoders, copies included, all first public 2026-03 or later and [concurrent]) or excluded on topic (29). Designs among the 35 prior: planar Fourier spatial attention with a subject layer 5; linear decoding in cortical source space with source-level maps 2; other sensor-space decoders (hand-crafted channel features, covariance or unconstrained learned mixing) 28; spherical-harmonic spatial basis 0; deep-decoder front-end weights converted to cortical source maps and spectra 0 (labels from keyword matches in the main text, every match checked at the passage). Whole-collection keyword check for "spherical harmonic": 11 matches, none a learned decoder layer. Closest designs outside the population: the same group's intracranial compact networks [[4]](#ref-4), [[5]](#ref-5). Read in full: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5); state of the art [[3]](#ref-3). Known-item recall 1.0 (3 of 3 perception decoders cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Semenkov, I., Kleeva, D., Dakhtin, I., Maksudova, Z., Ossadtchi, A. “Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.01481](https://doi.org/10.48550/arXiv.2608.01481). arXiv:[2608.01481](https://arxiv.org/abs/2608.01481). Target; v1. [wiki: arxiv-2608.01481-megmasc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.01481-megmasc/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Concurrent; cited by the target. [concurrent] [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md)
4. <a id="ref-4"></a>Petrosyan, A., Sinkin, M., Lebedev, M., Ossadtchi, A. “Decoding and interpreting cortical signals with a compact convolutional neural network.” *Journal of Neural Engineering*, 2021, 18(2), 026019. doi:[10.1088/1741-2552/abe20e](https://doi.org/10.1088/1741-2552/abe20e). Prior; same group; framework the target builds on (its ref. 4).
5. <a id="ref-5"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *Journal of Neural Engineering*, 2022, 19(6), 066016. doi:[10.1088/1741-2552/aca1e1](https://doi.org/10.1088/1741-2552/aca1e1). Prior; same group as the target; preprint 2022-06, doi:10.1101/2022.06.07.495084. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro) [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
7. <a id="ref-7"></a>Keitel, A., Gross, J., Kayser, C. “Shared and modality-specific brain regions that mediate auditory and visual word comprehension.” *eLife*, 2020, 9, e56972. doi:[10.7554/eLife.56972](https://doi.org/10.7554/eLife.56972). Prior. [wiki: doi-10.7554-eLife.56972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-eLife.56972/article.md)
8. <a id="ref-8"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Prior; preprint 2023-07 (doi:10.1101/2023.07.20.549326). [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)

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
- [`components/M06/noninvasive-perception-decoder-spatial-front-end.csv`](../../components/M06/noninvasive-perception-decoder-spatial-front-end.csv): M06 topic "noninvasive-perception-decoder-spatial-front-end", every candidate paper with its decision (7345 slot-filled, 503 pattern match, usual design in 33, 5 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/) (2026). Earlier work on these recordings decodes sentences, not envelopes; no listener shows envelope tracking (best |r| 0.19, not tracking); the online conformal exit is new but needs true labels.
- [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/) (2026). No matched result exists for its 92.30% on 100 silent words with five face and neck accelerometers; the subset search is standard and its five-sensor coverage test is confounded.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.
- [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/) (2026). A camera-tracked strain choker reaches 85.8% on 26 words, below earlier wearables (95.25% on 20, 97.4% on 93); its subject-independent split cannot be reproduced from the paper.
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). First open-vocabulary silent speech result from acoustic-sensing glasses (26.3% WER, one speaker); the same test set now reaches 14.9% with a language model and ensembling.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
