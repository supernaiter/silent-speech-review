# Towards Decoding Brain Activity During Passive Listening of Speech

Milan Andras Fodor, Tamás Gábor Csapó, Frigyes Viktor Arthur. arXiv preprint, 2024. arXiv: [2402.16996](https://arxiv.org/abs/2402.16996)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive film viewing, six 30-s speech blocks | Passive listening |  | ● Standard (Training and use share the same listening task.) |
| M02 Teacher signal | 80-bin mel of the stimulus | Stimulus spectrogram |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Per-subject, contiguous 80/10/10 split, 10 runs | Per-subject held-out segments |  | ● Standard (Selection on the reported split is taken up under M12.) |
| M04 Use-time act | Audiovisual dubbed film | Audio-only, of 11 prior | 10 of 11 | ● Standard (The departure from audio-only stimuli was made first on a full-length film by the dataset group [@berezutskaya2022towards].) |
| M05 Sensing | Clinical ECoG/sEEG, 6 selected patients | Clinical intracranial electrodes |  | ● Standard (One occipital patient serves as the placement control.) |
| M06 Decoding | 1-120 Hz envelope; FC-DNN or 2D-CNN | Separate high-gamma input, of 8 intracranial prior | 8 of 8 | ▼ Behind (No separate high-frequency input although subjects and lag were chosen on that band; network decoders were already used [@akbari2019towards; @bellier2023music].) |
| M07 Runtime aids | None | None |  | – Not applicable (Acoustic reconstruction without a lexicon.) |
| M08 Output | Mel; Griffin-Lim audio | Spectrogram to audio |  | ● Standard (The authors report the audio as not comprehensible.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus mel, 150 ms lag | Lag-aligned stimulus |  | ● Standard (The authors name alignment as their main limiting factor.) |
| M12 Evaluation | Minimum validation MSE; informal listening | Similarity or intelligibility score, of 11 prior | 10 of 11 | ▼ Behind (No untouched test score, run spread or shuffled baseline; the claim of performance on unseen data fails for the 2D-CNN.) |
| M13 Hardware & limits | Offline; code public | Offline |  | ● Standard (Notebooks are public.) |

</details>

## Verdict

At first public (February 2024) the paper reports only a validation mean squared error (best 0.652, standardized mel) for speech its authors found incomprehensible [[1]](#ref-1), a measure no earlier reconstruction uses, so its standing cannot be ranked; the closest film study, on another film with 9 pooled subjects, reached log-mel r = 0.64 ± 0.07 with an equally unintelligible direct decoder [[2]](#ref-2), and today clean TIMIT sentences reach mel R² 0.824 and an 18.9% Whisper word error rate via a pretrained synthesis pathway [[3]](#ref-3). Film listening is standard, since that prior used it first; the neural input is behind, one 1–120 Hz envelope where all 8 earlier intracranial reconstructions use a separate high-gamma envelope (Appendix). The evaluation is behind: every number is the lowest validation error over epochs on a split that also stops training (public code), which undoes the claim of performance on unseen data (Sec. 4.1). The electrode-placement conclusion (Sec. 5.2) is unsupported: one occipital control, no spread over the 10 runs, and the control only 0.013 behind subject 46 under the FC-DNN (Tables 1–2)<!--calc-->. Listened speech is called "relatively unexplored" (Sec. 2), against 12 earlier heard-sound reconstructions (Appendix).

## Against the field, component by component

### M04 Use-time action: heard speech during a dubbed film

**Usual approach:** 10 of 11 classified earlier reconstructions present audio only, as words, sentences, stories, phones or sounds [[4]](#ref-4), [[5]](#ref-5) (Appendix); the paper decodes the soundtrack of an audiovisual film from an open dataset [[6]](#ref-6).

**State of the art:** The only other film study (2022), on another film with 9 pooled subjects, reached log-mel r = 0.64 [[2]](#ref-2); no later one appears (Appendix).

The dataset's group made this departure 19 months earlier<!--calc-->, uncited by the paper. The public notebooks use about 180 s of film speech per subject, about 18 s each for validation and test (FC-DNN) or one 36 s block for both (2D-CNN)<!--calc-->. Verdict: standard, because a read prior used the design first.

### M06 Processing: neural input and decoder

**Usual approach:** All 8 earlier intracranial reconstructions feed a high-gamma or high-frequency envelope as its own input, such as 70–150 Hz [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7) or 65–200 Hz [[2]](#ref-2); 6 of 11 earlier decoders are linear, 5 are networks (Appendix). The paper feeds one 1–120 Hz Hilbert envelope (Sec. 3.5.3) to a small FC-DNN or 2D-CNN.

**State of the art:** On film, a ResNet on a 65–200 Hz input reached r = 0.64 in 2022 [[2]](#ref-2); on clean sentences, [later] work reached mel-spectrogram R² 0.824 in 2025 [[3]](#ref-3).

Network decoders already existed, including an MLP on a 70–150 Hz input [[5]](#ref-5), [[7]](#ref-7), so the decoder is standard. The input contradicts the paper's own selection: subjects and the 150 ms lag were chosen on the high-frequency band (Sec. 3.4; Fig. 4), 60–120 Hz in the dataset paper [[6]](#ref-6), yet the decoder gets one envelope likely dominated, given the falling iEEG spectrum, by low frequencies; the public FC-DNN notebook filters at 1–70 Hz. Verdict: behind; a separate high-frequency envelope is used by all 8 earlier intracranial reconstructions, best comparable [[2]](#ref-2).

### M12 Evaluation: scores selected on the reported split

**Usual approach:** 10 of 11 classified earlier reconstructions score similarity, identification or intelligibility (Appendix), on data kept out of fitting: r = 0.28 [[4]](#ref-4), r = 0.60 [[8]](#ref-8), 75% listener digit recognition [[5]](#ref-5). The paper reports mean squared error only (Tables 1–2).

**State of the art:** On film, test-set correlation against 1000 shuffled surrogates (2022) [[2]](#ref-2); [later], Whisper word error rate on a 10% test split (2025) [[3]](#ref-3).

The 2D-CNN passes its held-out 20% as validation data for early stopping and checkpointing, and reports the minimum error over epochs (public code); no shuffled baseline or spread over the 10 runs (Sec. 3.6.3) is given. This undoes the claim that validation MSE measures performance "on unseen data" (Sec. 4.1) and leaves the placement conclusion of Sec. 5.2 unsupported: the occipital control, subject 13, is worst under both decoders (0.8052; 0.8781), but under the FC-DNN it trails subject 46 (0.7923) by only 0.013<!--calc-->, and subject 60 is best under the FC-DNN (0.6520) but second-worst under the 2D-CNN (0.7922), where subject 46 is best (0.6920) (Tables 1–2). Verdict: behind; four read priors score on data not used for fitting or selection [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive film viewing, six 30-s speech blocks | Passive listening | – | standard |
| M02 Training-only supervision | 80-bin mel of the stimulus | Stimulus spectrogram | – | standard |
| M03 Training and adaptation | Per-subject, contiguous 80/10/10 split, 10 runs | Per-subject held-out segments | – | standard |
| M04 Use-time action | Audiovisual dubbed film | Audio-only, of 11 prior (10) | Other film, pooled subjects: log-mel r = 0.64 [[2]](#ref-2) | standard |
| M05 Sensors | Clinical ECoG/sEEG, 6 selected patients | Clinical intracranial electrodes | – | standard |
| M06 Processing and decoding | 1-120 Hz envelope; FC-DNN or 2D-CNN | Separate high-gamma input, of 8 intracranial prior (8) | Other film: 65-200 Hz input, r = 0.64 [[2]](#ref-2) | behind |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel; Griffin-Lim audio | Spectrogram to audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus mel, 150 ms lag | Lag-aligned stimulus | – | standard |
| M12 Evaluation | Minimum validation MSE; informal listening | Similarity or intelligibility score, of 11 prior (10) | Other film: test-set r vs shuffles [[2]](#ref-2) | behind |
| M13 Device and cost | Offline; code public | Offline | – | standard |

## Where the claims outrun the evidence

- Sec. 5.1 cites "the reduction of test loss in a consistent manner", but Tables 1–2 hold no test loss; the authors call the similarity "not satisfactory" (Sec. 4.3).
- Sec. 5.1 says the Akbari et al. study reported "challenges in generating realistic spectrograms and clear synthesized speech"; it reported 75% listener digit recognition [[5]](#ref-5), and the reference list gives it twice, once under other authors (References).
- Sec. 4.1 names subject 43 for the lowest training loss; Table 1 gives subject 38 0.0210, subject 43 0.0336.

## What the field needs next

- M12: held-out film speech never used for stopping, scored by mel correlation against time-shifted surrogates [[2]](#ref-2).
- M06: an input ablation of 60–120 Hz versus low frequencies, as in [[5]](#ref-5).
- M05: placement tested over every patient in the dataset with run spread.

## Questions for the authors

- Which notebook and band (1–70 Hz or 1–120 Hz) produced Tables 1 and 2?
- What are the test-set errors and the spread over the 10 runs?
- What error does a time-shifted iEEG control reach?

## Appendix: literature search

Window: prior = first public before 26 August 2023; [concurrent] 26 August 2023 to 26 August 2024; [later] after 26 August 2024. The target was first public as arXiv v1 on 26 February 2024; no later version exists. Read in full or at the deciding passage besides the target: Bellier et al. 2023, Berezutskaya et al. 2022, Akbari et al. 2019, Pasley et al. 2012, Mesgarani and Chang 2012, Li et al. 2026. The public code (commit 106d5eb, January 2024) was read for splits, bands and the reported value.

- M06, heard-speech-reconstruction-target-representation. Inclusion rule: human studies that reconstruct an acoustic representation of heard speech or sound (spectrogram, modulation, acoustic features, vocoder parameters, or a pretrained latent decoded to audio) from neural recordings of any modality (ECoG, sEEG, intracortical, MEG, EEG, fMRI); production, attempted, mimed or imagined speech, envelope-only tracking and attention decoding, classification without an acoustic reconstruction, encoding-only studies, reviews, datasets and non-human recordings excluded; versions merged by title; every work the target cites decided; decoder family counted once per study by its headline decoder. Slot-filled: 7,345 unique studies; keyword match (main text): 64 unique studies. Records decided: 279 (the topic population re-windowed to this target plus every work the target cites), each included or excluded. Prior studies: 12 unique, 11 classified, 8 intracranial, including Bellier et al. 2023 [[7]](#ref-7), added from a counterexample search of heard-sound decoders; unclassified 1 (fMRI, no source text). [Concurrent]: 3 including the target. [Later]: 9, none on film listening [[3]](#ref-3). Designs among the 11 classified prior studies: stimulus audiovisual film 1 [[2]](#ref-2), audio-only 10; intracranial input with a separate high-gamma or high-frequency envelope 8 of 8, single broadband envelope 0 of 8; decoder linear 6, network 5; reconstruction scored by similarity, identification or intelligibility 10, by a spectral distance only 1. The same group's works cited by the target (ultrasound and lip articulatory-to-acoustic mapping, EEG-to-ultrasound during production) and its [concurrent] sEEG production synthesis are outside the population. The dataset or its film is named in 17 collection papers; none is an earlier acoustic reconstruction from it. Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fodor, M. A., Csapó, T. G., Arthur, F. V. “Towards Decoding Brain Activity During Passive Listening of Speech.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2402.16996](https://doi.org/10.48550/arXiv.2402.16996). arXiv:[2402.16996](https://arxiv.org/abs/2402.16996). Target. arXiv v1, 26 February 2024 (the only version); submitted to Beszédtudomány – Speech Science. [wiki: arxiv-2402.16996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.16996/article.md)
2. <a id="ref-2"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
3. <a id="ref-3"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026, 14. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). First public as a bioRxiv preprint, 25 September 2025; reviewed preprint October 2025; version of record March 2026. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra) [wiki: pmc-12962650-dualpath](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-dualpath/article.md)
4. <a id="ref-4"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md)
5. <a id="ref-5"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). First public as a bioRxiv preprint in June 2018. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
6. <a id="ref-6"></a>Berezutskaya, J., Vansteensel, M. J., Aarnoutse, E. J., Freudenburg, Z. V., Piantoni, G., Branco, M. P., et al. “Open multimodal iEEG-fMRI dataset from naturalistic stimulation with a short audiovisual film.” *Scientific Data*, 2022, 9, 91. doi:[10.1038/s41597-022-01173-0](https://doi.org/10.1038/s41597-022-01173-0). [wiki: pmc-8938409-ieegfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8938409-ieegfmri/article.md)
7. <a id="ref-7"></a>Bellier, L., Llorens, A., Marciano, D., Gunduz, A., Schalk, G., Brunner, P., et al. “Music can be reconstructed from human auditory cortex activity using nonlinear decoding models.” *PLoS Biology*, 2023, 21(8), e3002176. doi:[10.1371/journal.pbio.3002176](https://doi.org/10.1371/journal.pbio.3002176). First public as a bioRxiv preprint, 28 January 2022 (doi:10.1101/2022.01.27.478085). [wiki: pmc-10427021-brain2music](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10427021-brain2music/article.md)
8. <a id="ref-8"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485, 233-236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)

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


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
