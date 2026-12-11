# Reconstructing voice identity from noninvasive auditory cortex recordings

Lamothe, Thoret, Trapeau, Giordano, Sein, Takerkart, Ayache, Artières, Belin. eLife 13: RP98047, 2026 (bioRxiv 2024). [doi:10.7554/eLife.98047](https://doi.org/10.7554/eLife.98047)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening with a one-back button task | Passive listening |  | ● Standard (As in the lineage.) |
| M02 Teacher signal | Stimulus latent from an externally trained autoencoder | Paired stimulus target |  | ● Standard (External corpus.) |
| M03 Train / calibrate | Per participant and region ridge regression | Per-subject training |  | ● Standard (Separate fits.) |
| M04 Use-time act | Listening to 250 ms voice clips | Listening to presented speech |  | ● Standard (As in the lineage.) |
| M05 Sensing | fMRI, three participants | Intracranial recording |  | ● Standard (Non-invasive reconstruction predates it.) |
| M06 Decoding | Linear map into a 128-dimensional voice autoencoder latent | Spectrogram, modulation or feature target | 8 of 11 | ● Standard (Pretrained latent targets predate it.) |
| M07 Runtime aids | None | No language model |  | ● Standard (Not used.) |
| M08 Output | Griffin-Lim audio from decoded spectrograms | Spectrogram inverted to audio |  | ● Standard (No neural vocoder.) |
| M09 Confirmation | None (offline) | Offline study |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | Offline study |  | – Not applicable (Offline.) |
| M11 Eval reference | Six high-energy test stimuli, averaged repeats | Presented stimulus as reference |  | ● Standard (Selection favours the test.) |
| M12 Evaluation | Machine and listener speaker tests on reconstructions | Correlation or identification without a speaker test | 9 of 10 | ▲ Ahead (First identity test on reconstructions (by design).) |
| M13 Hardware & limits | Offline 3 T scanner sessions | Offline laboratory recording |  | ● Standard (As in the lineage.) |

</details>

## Verdict

At first public (February 2024) this was the first test of speaker identity carried by sound reconstructed from non-invasive recordings; in the version of record, 17-way identification from posterior voice-area (pTVA) reconstructions reaches 16.18% against 5.88% chance and listeners discriminate speakers at 63.33% against 50% [[1]](#ref-1), while the nearest earlier reconstruction result is invasive and gender-only, 80% listener gender from ECoG [[2]](#ref-2), and no later non-invasive study reports a matched test on reconstructions (Appendix). The evaluation (M12) is ahead by design, as the first speaker-identity test on reconstructions, after the same group's fMRI identity classification without reconstruction [[3]](#ref-3); the decoding target (M06), a pretrained voice latent, is standard, as 3 of 11 earlier reconstructions decoded into one (Appendix). Machine significance is overstated: the tests count 40 classifier initializations as samples, and the pTVA identity score is about 3 of 18 stimuli, p = 0.09 by a binomial test at the stimulus level<!--calc-->. Pooled voice areas do not beat primary auditory cortex (A1) for listener identity (53.54% against 60.28%), though pTVA alone (63.33%) and the classifiers (A1 at chance, 5.81%) still favour pTVA.

## Against the field, component by component

### M12 Evaluation: speaker-identity tests on reconstructions

**Usual approach:** 9 of the 10 earlier heard-sound reconstruction studies with source text score correlation or identification among stimuli with no speaker test (Appendix), as in [[4]](#ref-4) and, for fMRI, [[5]](#ref-5); only Akbari et al. ask listeners for speaker gender [[2]](#ref-2).

**State of the art:** no later non-invasive study tests speaker identity on reconstructions (Appendix); the nearest, Mizuno and Nakashika (2026) [later], probe EEG encoder states of one listener, a different measure, at 7.18% against 5.56% chance [[6]](#ref-6).

Verdict: ahead by design, as the first speaker-identity test on reconstructions; the size of the effect is contested below. None of the 10 earlier reconstruction studies tests identity (Appendix); the closest priors are invasive and gender-only [[2]](#ref-2), non-invasive without a speaker test [[5]](#ref-5), or classify the talker from ECoG [[7]](#ref-7) or fMRI patterns of 40 participants and 3 speakers [[3]](#ref-3) without reconstructing sound. The priority claim (Discussion) holds in that narrow sense; the Introduction omits Akbari's 80% vocoder gender result.

A public reviewer (eLife review) noted that initializations of a convex logistic regression "were likely not entirely independent"; the revision changed only the latent-space tests (author response). Left-pTVA gender is 66.67 ± 0.02% with t = 4,590 (Appendix 1, machine gender-decoding table); per stimulus, 63.89% gender is about 11.5 of 18, short of the 13 a binomial test needs, and counting the two hemispheres as 36 items gives p of about 0.02 for identity, which double-counts each stimulus<!--calc-->. The listener tests also count each listener twice, t(17) from 9 listeners and t(25) from 13, with the 18 stimuli fixed. Their A1 score rests on the left hemisphere, 72.22% against 48.33% on the right (Appendix 1, listener identity-discrimination table), and aTVA (51.01%) and mTVA (46.29%) fall below A1 (60.28%), so the Discussion's "better gender, age, and identity classification than those based on A1" holds for pTVA, not for the voice areas as a group.

### M06 Processing and decoding: voice latent target

**Usual approach:** 8 of 11 earlier heard-sound reconstructions decode a spectrogram, modulation or acoustic-feature target; 3 decode a pretrained latent rendered by a generator, from ECoG [[2]](#ref-2), [[8]](#ref-8) or fMRI [[5]](#ref-5), and 4 of 11 are non-invasive [[9]](#ref-9), [[10]](#ref-10) (Appendix). The departure is a 128-dimensional autoencoder trained on 182,000 voice clips from 405 speakers.

**State of the art:** to 2026, no later non-invasive reconstruction reports a matched identity result (Appendix).

Before brain data the latent adds no identity: linear classifiers reach 38.40% (119-way) on it and 40.52% on the linear code (Fig. 1e); encoding favours the linear code in three of four regions (Results). The latent wins on decoded identity (16.18% against 9.48% in pTVA) and naturalness, so the claim that nonlinear transformation is required (Discussion) rests on reconstructions, not brain fit. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening with a one-back button task | Passive listening | – | standard |
| M02 Training-only supervision | Stimulus latent from an externally trained autoencoder | Paired stimulus target | – | standard |
| M03 Training and adaptation | Per participant and region ridge regression | Per-subject training | – | standard |
| M04 Use-time action | Listening to 250 ms voice clips | Listening to presented speech | – | standard |
| M05 Sensors | fMRI, three participants | Intracranial recording | – | standard |
| M06 Processing and decoding | Linear map into a 128-dimensional voice autoencoder latent | Spectrogram, modulation or feature target (8) | – | standard |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | Griffin-Lim audio from decoded spectrograms | Spectrogram inverted to audio | – | standard |
| M09 Confirmation | None (offline) | Offline study | – | not applicable |
| M10 Correction | None (offline) | Offline study | – | not applicable |
| M11 Reference construction | Six high-energy test stimuli, averaged repeats | Presented stimulus as reference | – | standard |
| M12 Evaluation | Machine and listener speaker tests on reconstructions | Correlation or identification without a speaker test (9) | – | ahead |
| M13 Device and cost | Offline 3 T scanner sessions | Offline laboratory recording | – | standard |

## Where the claims outrun the evidence

- Gender values disagree: listener gender is 61.75% (pTVA) and 55.77% (A1) in the Results, 63.06% and 54.17% in the Appendix 1 listener ROI-versus-A1 table.
- Test stimuli: six per participant, chosen among high-energy sounds "likely corresponding to vowels" and averaged over 60 repetitions, 25 for participant 3 (Methods; Fig. 4a); no single-trial result.
- Pitch: a public reviewer notes that a latent component in Fig. 1b "appears to reflect absolute pitch height"; no pitch-only baseline is tested.

## What the field needs next

- M12: identity tests with stimulus-level statistics and single-trial scores.
- M12: a pitch-and-formant baseline decoded from the same voxels.

## Questions for the authors

- Were other clips of the test speakers in the decoder training set?
- What differs between the 20 initializations of a convex logistic regression, and how many of the 18 test stimuli were classified correctly?
- Which listener gender values are correct?
- Were any of the reported numbers changed from the first preprint?

## Appendix: literature search

- **M12 / heard-sound-reconstruction-speaker-identity-test** (new topic). Inclusion rule: human studies that reconstruct an acoustic representation of heard speech or sound (spectrogram, modulation, acoustic features, vocoder parameters, or a pretrained latent decoded to audio) from neural recordings of any modality and evaluate it; production, imagery, envelope-only tracking, attention decoding, classification without reconstruction, encoding-only studies, reviews, datasets and non-human recordings excluded; versions merged by title; works the target cites added; same-group fMRI identity classification without reconstruction [[3]](#ref-3) noted outside the population. Candidates: the keyword matches of the M12 reconstruction-evaluation and M06 heard-speech-target topic tables plus index searches for fMRI reconstruction and speaker terms: 263 keys, 204 unique titles, a decision for each; slot-filled 6,960 unique studies. Prior (first public before 2023-08-28): 11 unique studies, 10 with source text (Santoro et al. has none); [concurrent] 2; [later] 9. Prior design counts (pattern match): correlation or identification without a speaker test 9 of 10; listener judgments 2 of 10; speaker-attribute test 1 of 10; speaker-identity test 0 of 10. Later: speaker probing of encoder states plus speaker-encoder similarity of reconstructions 1 of 9 [[6]](#ref-6); identification test on reconstructions 0 of 9. Term check over all included texts (speaker identity, similarity, verification, discrimination, gender, speaker embedding): other hits are background sentences, a conditioning input, or classification from neural responses [[7]](#ref-7). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3), [[6]](#ref-6). Pattern match 204 unique studies. Known-item recall 1.0 (2 of 2 cited reconstruction studies in the collection).
- **M06 / heard-speech-reconstruction-target-representation** (topic table extended). Inclusion rule: the same population and rule as above. Counts: slot-filled 7,345 unique studies; pattern match 64 unique studies. Prior design counts (pattern match): spectrogram, modulation or acoustic-feature target 8 of 11; pretrained latent rendered by a generator 3 of 11; recording intracranial 7, MEG 1, EEG 1, fMRI 2 of 11. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lamothe, C., Thoret, E., Trapeau, R., Giordano, B. L., Sein, J., Takerkart, S., et al. “Reconstructing voice identity from noninvasive auditory cortex recordings.” *eLife*, 2026, 13, RP98047. doi:[10.7554/eLife.98047](https://doi.org/10.7554/eLife.98047). Target. Version of record; first public as bioRxiv 10.1101/2024.02.27.582302 (2024-02-28). [wiki: pmc-12782554-voiceid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12782554-voiceid/article.md)
2. <a id="ref-2"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Prior; deciding prior for M12 (listener gender of reconstructions). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
3. <a id="ref-3"></a>Aglieri, V., Cagna, B., Velly, L., Takerkart, S., Belin, P. “FMRI-based identity classification accuracy in left temporal and frontal regions predicts speaker recognition performance.” *Scientific Reports*, 2021, 11, 489. doi:[10.1038/s41598-020-79922-7](https://doi.org/10.1038/s41598-020-79922-7). Prior, same group; speaker identity classified from fMRI patterns without reconstruction; cited by the target. [wiki: pmc-7803954-fmriid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7803954-fmriid/article.md)
4. <a id="ref-4"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). Prior; heard-speech reconstruction cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md)
5. <a id="ref-5"></a>Park, J., Tsukamoto, M., Tanaka, M., Kamitani, Y. “Natural sounds can be reconstructed from human neuroimaging data using deep neural network representation.” *PLoS Biology*, 2025, 23(7), e3003293. doi:[10.1371/journal.pbio.3003293](https://doi.org/10.1371/journal.pbio.3003293). arXiv:[2306.11629](https://arxiv.org/abs/2306.11629). Prior (arXiv 2306.11629, 2023-06-20); fMRI natural-sound reconstruction; deciding prior for M05, M06 and M12. [wiki: pmc-12313072-natsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12313072-natsound/article.md) [wiki: pmc-12313072-natsoundrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12313072-natsoundrecon/article.md)
6. <a id="ref-6"></a>Mizuno, T., Nakashika, T. “Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding.” *Proc. APSIPA ASC 2026*, 2026. arXiv:[2608.16360](https://arxiv.org/abs/2608.16360). Later; state of the art for speaker identity from non-invasive heard-speech decoding. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/contrastive-learning-with-variational-regularization-for-multi-session-eeg-to-speech-decoding) [wiki: arxiv-2608.16360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16360/article.md)
7. <a id="ref-7"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485(7397), 233-236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). Prior; speaker identity decoded from ECoG responses. [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)
8. <a id="ref-8"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *Proc. 44th Annual International Conference of the IEEE EMBC*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Prior; latent target of a pretrained speech generator. [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
9. <a id="ref-9"></a>Faisal, A., Nora, A., Seol, J., Renvall, H., Salmelin, R. “Kernel Convolution Model for Decoding Sounds from Time-Varying Neural Responses.” *2015 International Workshop on Pattern Recognition in NeuroImaging (PRNI)*, 2015, 49-52. doi:[10.1109/PRNI.2015.10](https://doi.org/10.1109/PRNI.2015.10). arXiv:[1507.05869](https://arxiv.org/abs/1507.05869). Prior; MEG spectrogram reconstruction of heard sounds. [wiki: arxiv-1507.05869](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1507.05869/article.md)
10. <a id="ref-10"></a>Santoro, R., Moerel, M., De Martino, F., Valente, G., Ugurbil, K., Yacoub, E., et al. “Reconstructing the spectrotemporal modulations of real-life sounds from fMRI response patterns.” *Proceedings of the National Academy of Sciences*, 2017, 114(18), 4799-4804. doi:[10.1073/pnas.1617622114](https://doi.org/10.1073/pnas.1617622114). Prior; cited by the target; fMRI reconstruction of modulation spectra.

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
- [`components/M06/heard-speech-reconstruction-target-representation.csv`](../../components/M06/heard-speech-reconstruction-target-representation.csv): M06 topic "heard-speech-reconstruction-target-representation", every candidate paper with its decision (7345 slot-filled, 64 pattern match, usual design in 24, 4 read in full)
- [`components/M12/heard-sound-reconstruction-speaker-identity-test.csv`](../../components/M12/heard-sound-reconstruction-speaker-identity-test.csv): M12 topic "heard-sound-reconstruction-speaker-identity-test", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
