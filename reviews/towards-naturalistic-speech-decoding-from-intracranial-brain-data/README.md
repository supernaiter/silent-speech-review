# Towards Naturalistic Speech Decoding from Intracranial Brain Data

Julia Berezutskaya, Luca Ambrogioni, Nick F. Ramsey, Marcel A. J. van Gerven. 2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC), 2022. DOI: [10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive film viewing | Passive listening |  | ● Standard (Same task in training and test.) |
| M02 Teacher signal | Film log-mel; discriminator-feature loss | Stimulus spectrogram |  | ● Standard (Generator pretrained on external audio.) |
| M03 Train / calibrate | 9 patients pooled; one split | Per-subject decoders |  | ● Standard (No cross-validation.) |
| M04 Use-time act | Feature-film soundtrack | Audio only, of 11 prior | 11 of 11 | ▲ Ahead (First film soundtrack reconstruction (Appendix).) |
| M05 Sensing | Clinical ECoG and sEEG, 687 electrodes | Clinical intracranial electrodes |  | ● Standard (Mostly left perisylvian.) |
| M06 Decoding | ResNet-18 to a 300-d SpecGAN latent | Spectrogram or feature target, of 11 prior | 9 of 11 | ● Standard (Wang 2020 used the same GAN-latent design (Appendix).) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | 0.9-s log-mel; Parallel WaveGAN | Spectrogram to audio |  | ● Standard (Direct decoders gave noise.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Time-aligned soundtrack | Time-aligned stimulus |  | ● Standard (No lag search reported.) |
| M12 Evaluation | Mel r, VAD, pitch vs 1000 shuffles | Correlation or intelligibility, held out |  | ● Standard (No listener test.) |
| M13 Hardware & limits | Offline; one GPU | Offline |  | ● Standard (No code release stated.) |

</details>

## Verdict

At first public (July 2022) this was the first reconstruction of a film soundtrack from intracranial recordings, so no earlier result shares its task (Appendix): log-mel r = 0.64 ± 0.07 for the direct decoder and 0.49 ± 0.09 for the GAN-latent decoder on 150 test fragments from 9 pooled patients [[1]](#ref-1), and today no later film study reports a test score: a 2024 preprint gives validation error alone [[2]](#ref-2) and a 2025 thesis none in its abstract [[3]](#ref-3), while clean heard sentences, a different condition, reach mel-spectrogram correlation 0.824 [[4]](#ref-4). Film listening is ahead as a first demonstration, since none of the 11 earlier reconstructions presents anything but audio (Appendix). The headline component, decoding the latent of a pretrained GAN, is standard: two earlier decoders mapped heard-speech ECoG into a pretrained autoencoder [[5]](#ref-5) or a pretrained GAN generator [[6]](#ref-6). The claim that the GAN decoder reconstructs best does not hold as stated: it loses 23% of the direct decoder's mel correlation<!--calc-->, and its lead rests on voice-activity and pitch match and on the authors' own listening, which they say needs behavioural tests (Section V). Intelligibility is untested, with no listener or recognizer test (Section V), and no single-patient decoder is reported, since all 687 electrodes of 9 patients feed one model (Section III.A).

## Against the field, component by component

### M04 Use-time action: the soundtrack of a feature film

**Usual approach:** All 11 earlier heard-sound reconstructions present audio only [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5) (Appendix); the paper decodes the soundtrack of a full-length film while patients watch it (Sec. III.A).

**State of the art:** On film, this 2022 test-set r = 0.64 is still the only published test score (Appendix): the [later] 2024 film preprint reports validation error only [[2]](#ref-2), and a [later] 2025 master's thesis decoding movie trailers gives no figure in its abstract [[3]](#ref-3). Clean heard sentences, a different condition, reached mel-spectrogram correlation 0.824 in 2025 [[4]](#ref-4).

Repetition: 150 held-out fragments, each decoder above 1000 shuffled pairings (Sec. III.E; Fig. 4); no per-patient result or cross-validation (Sec. III.C). Verdict: ahead, as the first demonstration of reconstructing a film soundtrack from intracranial recordings (Appendix).

### M06 Processing: decoding a pretrained generator's latent

**Usual approach:** 9 of 11 earlier reconstructions regress a spectrogram, modulation or acoustic-feature target directly, as with linear decoders [[8]](#ref-8), [[7]](#ref-7) or a WaveNet-like network [[9]](#ref-9) (Appendix). GAN-Z instead predicts a 300-dimensional latent for a SpecGAN generator retrained on 5.5 hours of Dutch speech and 3 hours of sounds (Sec. III.B).

**State of the art:** On film no other latent decoder exists (Appendix). On clean TIMIT sentences, a different condition, the best [later] system (2025) decodes into a pretrained synthesis pathway: mel-spectrogram correlation 0.824 and an 18.9% Whisper word error rate [[4]](#ref-4); a pretrained latent first public in 2018 gave 75% listener digit recognition [[5]](#ref-5).

Two of the 11 earlier studies already decoded such a latent (Appendix). Akbari et al. reconstructed the 256-dimensional bottleneck of an autoencoder trained on 80 hours of a separate corpus and decoded it to vocoder parameters [[5]](#ref-5); the paper cites them only for vocoder parameters (Sec. II). Wang et al. pre-trained a Wasserstein GAN generator from Gaussian latents on 4876 spoken words and trained an encoder that maps heard-word ECoG into its latent space [[6]](#ref-6), uncited; this is the GAN-Z design, and only the film data and the discriminator-feature loss differ. The authors credit GAN-latent decoders from vision, including their group's, as the source of the idea (Sec. II). Verdict: standard; two earlier decoders used a pretrained generative latent and no matched result places GAN-Z above them.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive film viewing | Passive listening | – | standard |
| M02 Training-only supervision | Film log-mel; discriminator-feature loss | Stimulus spectrogram | – | standard |
| M03 Training and adaptation | 9 patients pooled; one split | Per-subject decoders | – | standard |
| M04 Use-time action | Feature-film soundtrack | Audio only, of 11 prior (11) | Film: validation MSE only [[2]](#ref-2) | ahead |
| M05 Sensors | Clinical ECoG and sEEG, 687 electrodes | Clinical intracranial electrodes | – | standard |
| M06 Processing and decoding | ResNet-18 to a 300-d SpecGAN latent | Spectrogram or feature target, of 11 prior (9) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 0.9-s log-mel; Parallel WaveGAN | Spectrogram to audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Time-aligned soundtrack | Time-aligned stimulus | – | standard |
| M12 Evaluation | Mel r, VAD, pitch vs 1000 shuffles | Correlation or intelligibility, held out | – | standard |
| M13 Device and cost | Offline; one GPU | Offline | – | standard |

## Where the claims outrun the evidence

- The Abstract states: "We show that the novel approach provides more accurate reconstructions compared to the baselines", although two earlier decoders used the design (Appendix); GAN-Z has the lowest mel correlation of the three decoders (0.49 against 0.64; Fig. 4), and its perceptual edge rests on listening that the authors say needs "support from behavioral experiments" (Sec. V).
- Pitch match favours any output with a pitch: for the direct decoder pitch "was hard to detect", giving "zero values in many cases" (Sec. IV.B, illustrated in Fig. 5), so the GAN lead partly measures the generator's speech prior; VAD match against shuffled pairs is not reported per decoder (Fig. 4).
- Many generator samples "sounded like speech but were not intelligible" (Sec. IV.A) [[1]](#ref-1), so natural-sounding output is no evidence of decoded words.
- The paper does not say whether the 150 test fragments are speech only, while Fig. 1 lists music and noise in the soundtrack.
- The Abstract's BCI relevance rests on one model pooling 687 electrodes from 9 patients, which no single user could run [[1]](#ref-1), and on a perception task the authors flag (Sec. V).

## What the field needs next

- M04: the film paradigm with per-patient decoders and with produced speech, the authors' stated next step.
- M06: adversarial and autoencoder latents [[5]](#ref-5) compared under listener tests.
- M12: voice-activity and pitch match against a brain-free control that feeds time-shifted latents to the same generator.

## Questions for the authors

- Are the 150 test fragments speech only, and separated in time from training segments?
- Is voice activity computed per 30-second window, as stated (Sec. III.E), when each reconstruction spans 0.9 s?

## Appendix: literature search

Window: prior = first public before 11 January 2022; [concurrent] 11 January 2022 to 11 January 2023; [later] after 11 January 2023. The target was presented at EMBC 2022 (Glasgow, 11–15 July 2022); no earlier version exists. Read in full or at the deciding passage besides the target: Akbari et al. 2019, Wang et al. 2020, Mesgarani and Chang 2012, Pasley et al. 2012, Fodor et al. 2024, Li et al. 2026.

- M04, heard-speech-reconstruction-stimulus-presentation. Inclusion rule: human studies that reconstruct an acoustic representation of heard speech or sound (spectrogram, modulation, acoustic features, vocoder parameters, or a pretrained latent decoded to audio) from neural recordings of any modality, classified by presentation at recording time (audio only versus a film or other audiovisual programme); production, attempted, mimed or imagined speech, envelope-only tracking and attention decoding, classification without an acoustic reconstruction, semantic or text decoding, encoding-only studies, reviews, datasets and non-human recordings excluded; versions merged by title; every work the target cites decided. Slot-filled: 7,345 unique studies; keyword match (main text): 64 unique studies; a film or movie keyword search of the main text of the whole collection: 43 matches, none an earlier reconstruction of a film soundtrack. Records decided: 336, each included or excluded. Prior studies: 11 unique, all classified; three outside the collection added from counterexample searches: Wang et al. 2020 [[6]](#ref-6), Wang, Wang and Flinker 2018 [[9]](#ref-9) and Santoro et al. 2017 (fMRI, real-life sounds); Holdgraf et al. 2016 fits encoding models only and is excluded. Stimulus among the 11: audio only 11, film or audiovisual 0. [Concurrent]: 1 besides the target [[10]](#ref-10). [Later]: 14 unique, two on film or movie trailers [[2]](#ref-2), [[3]](#ref-3). The group's cited film-dataset works are encoding studies, excluded. Known-item recall 1.0 (1 of 1).
- M06, heard-speech-reconstruction-target-representation. Inclusion rule: the same population; designs compared per study: a spectrogram, modulation or acoustic-feature target versus the latent code of a generative speech model pretrained on separate audio and decoded to sound by that model; decoder family counted by the headline decoder. Slot-filled: 7,345 unique studies; keyword match (main text): 64 unique studies. Target among the 11 prior studies: spectrogram, modulation or feature 9, pretrained generator latent 2 [[5]](#ref-5), [[6]](#ref-6); decoder linear 5, network 5, unclassified 1. Known-item recall 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Target. Presented at EMBC 2022, Glasgow, 11-15 July 2022; no earlier version. [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
2. <a id="ref-2"></a>Fodor, M. A., Csapó, T. G., Arthur, F. V. “Towards Decoding Brain Activity During Passive Listening of Speech.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2402.16996](https://doi.org/10.48550/arXiv.2402.16996). arXiv:[2402.16996](https://arxiv.org/abs/2402.16996). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-brain-activity-during-passive-listening-of-speech) [wiki: arxiv-2402.16996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.16996/article.md)
3. <a id="ref-3"></a>Patel, A. “Linear decoding models of rich audiovisual stimuli utilizing intracranial recordings.” *Master's thesis, The University of Texas at Austin*, 2025. <https://repositories.lib.utexas.edu/items/2dd8094d-e917-43f0-bb76-f25a386253a6> [later]
4. <a id="ref-4"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026, 14. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). First public as a bioRxiv preprint, 25 September 2025; version of record March 2026. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra) [wiki: pmc-12962650-dualpath](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-dualpath/article.md)
5. <a id="ref-5"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). First public as a bioRxiv preprint in June 2018. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
6. <a id="ref-6"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Chen, Z., Yu, L., Flinker, A., et al. “Stimulus Speech Decoding from Human Cortex with Generative Adversarial Network Transfer Learning.” *2020 IEEE 17th International Symposium on Biomedical Imaging (ISBI)*, 2020, 390-394. doi:[10.1109/ISBI45749.2020.9098589](https://doi.org/10.1109/ISBI45749.2020.9098589).
7. <a id="ref-7"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485, 233-236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)
8. <a id="ref-8"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md)
9. <a id="ref-9"></a>Wang, R., Wang, Y., Flinker, A. “Reconstructing Speech Stimuli From Human Auditory Cortex Activity Using a WaveNet Approach.” *2018 IEEE Signal Processing in Medicine and Biology Symposium (SPMB)*, 2018. doi:[10.48550/arXiv.1811.02694](https://doi.org/10.48550/arXiv.1811.02694). arXiv:[1811.02694](https://arxiv.org/abs/1811.02694).
10. <a id="ref-10"></a>Bellier, L., Llorens, A., Marciano, D., Gunduz, A., Schalk, G., Brunner, P., et al. “Music can be reconstructed from human auditory cortex activity using nonlinear decoding models.” *PLoS Biology*, 2023, 21(8), e3002176. doi:[10.1371/journal.pbio.3002176](https://doi.org/10.1371/journal.pbio.3002176). First public as a bioRxiv preprint, 28 January 2022 (doi:10.1101/2022.01.27.478085). [concurrent] [wiki: pmc-10427021-brain2music](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10427021-brain2music/article.md)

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
- [`components/M04/heard-speech-reconstruction-stimulus-presentation.csv`](../../components/M04/heard-speech-reconstruction-stimulus-presentation.csv): M04 topic "heard-speech-reconstruction-stimulus-presentation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/heard-speech-reconstruction-target-representation.csv`](../../components/M06/heard-speech-reconstruction-target-representation.csv): M06 topic "heard-speech-reconstruction-target-representation", every candidate paper with its decision (7345 slot-filled, 64 pattern match, usual design in 24, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A user-friendly headset for radar-based silent speech recognition](../a-user-friendly-headset-for-radar-based-silent-speech-recognition/) (2022). No matched benchmark: a radar headset reaches 76.50% on 40 words with sessions held out, vs 68.18% with tape and 79.5% for the group's earlier taped system; voicing is never stated.
- [Analysis of EEG frequency bands for Envisioned Speech Recognition](../analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition/) (2022). Level with the best earlier per-window accuracy on the Kumar EEG recordings (87.3/85.9/87.5%), but its band and lobe rankings come from a random split of windows that shares recordings.
- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees](../data-augmentation-for-end-to-end-silent-speech-recognition-for-laryngectomees/) (2022). No shared measure with earlier laryngectomee results: best patient error 56.79% and 29.85% with fine-tuning; the time masking that helps is borrowed from speech recognition, and rests on two patients.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [Decoding High-level Imagined Speech using Attention-based Deep Neural Networks](../decoding-high-level-imagined-speech-using-attention-based-deep-neural-networks/) (2022). No shared benchmark: 56.5% on four imagined syllables (lab's own data). Attention after EEGNet was new against prior imagined-speech EEG work and beats plain EEGNet; split and chance unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
