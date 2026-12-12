# A user-friendly headset for radar-based silent speech recognition

Pouriya Amini Digehsara, João Vítor Possamai de Menezes, Christoph Wagner, Michael Bärhold, Petr Schaffer, Dirk Plettemeier, Peter Birkholz. Proc. Interspeech 2022, 4835–4839. [DOI](https://doi.org/10.21437/Interspeech.2022-10090)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 10 repetitions of 40 words in each of 8 sessions | Prompted repetitions |  | ● Standard (Four sessions per holder.) |
| M02 Teacher signal | Prompt labels; audio recorded alongside | Prompt labels |  | ● Standard (Audio recorded with every session.) |
| M03 Train / calibrate | Per-speaker BiLSTM trained on 3 sessions of the same holder; no normalization or adaptation | Speaker-dependent training |  | ● Standard (Adaptation recovered 76.2% to 87.1% in sEMG [@maierhein2005session].) |
| M04 Use-time act | Voiced or mouthed not stated | Mixed: voiced in the group's taped radar protocol, silent in contactless radar |  | ✕ Not reported (Audio recorded; speaking mode never stated.) |
| M05 Sensing | 3D-printed 69 g headset holding two cheek antennas, 1–6 GHz SFCW, replacing tape | Contactless radar or RF sensing at a distance | 5 of 8 | ● Standard (No earlier RF recognizer used a worn mount; head-worn fixtures are usual for other worn sensors, and the group proposed one earlier.) |
| M06 Decoding | Magnitude of the cheek-to-cheek spectrum and its delta, one-layer BiLSTM | Spectral features with a recurrent classifier |  | ● Standard (Same front end as the group's concurrent study.) |
| M07 Runtime aids | None | No lexicon or LM |  | – Not applicable (Closed-set classification.) |
| M08 Output | 40 isolated German words | Closed-set word labels |  | ● Standard (Chance level not reported.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word; segmentation by detectSpeech | Prompted labels |  | ● Standard (Segmented signal not named.) |
| M12 Evaluation | Leave-one-session-out after remounting, 4 sessions per holder, 5 speakers, 20 repeats of the train/validation split | Within speaker, one session | 3 of 8 | ● Standard (The group's own remount protocol from 2022; the headset gain rests on one speaker.) |
| M13 Hardware & limits | Custom SFCW board at 100 Hz; 69 g headset, printable parts public | Laboratory hardware |  | ● Standard (Comfort not measured beyond no reported discomfort.) |

</details>

## Verdict

The headset's 76.50% held-out-session accuracy on 40 words over five speakers [[1]](#ref-1) has no matched earlier benchmark: the protocol-matched prior, the same group's taped system with the identical feature set, reached 79.5% on 50 words for two speakers (§5; 88.87% with per-subject feature sets [[2]](#ref-2)), a contactless FMCW radar averaged 73.84% over three speakers on 13 words across sessions [[3]](#ref-3), and today a contactless radar reaches 91.1% on 50 words with sessions held out, for one participant [[4]](#ref-4)<!--calc-->. The one changed component is the antenna holder (M05), a 69 g 3D-printed headset that replaces adhesive tape; it is standard, because a head-worn fixture is the field's usual answer to sensor repositioning, as the authors themselves say (§1), and the group's earlier paper had already proposed putting its radar into a headset [[2]](#ref-2). The test protocol (M12), leave-one-session-out after remounting, is the group's own protocol from that paper, still rare in radar, and standard. The abstract's claim, that headset repositioning is "not worse" than tape, holds; reading the 8.32-point gain as better stability does not, because one speaker carries half of it (Table 3). The paper never says whether the words were voiced or mouthed, and it records audio alongside the radar (§3.2).

## Against the field, component by component

### M05 Sensors: how the face antennas are held

**Usual approach:** Five of the 8 earlier RF word or phoneme recognizers sense at a distance with no contact (Appendix), as in contactless IR-UWB [[5]](#ref-5) and FMCW radar [[3]](#ref-3); the three that put antennas on the skin all come from this group, two of them held by adhesive tape [[6]](#ref-6), [[2]](#ref-2). The paper replaces tape with a 69 g headset holding two cheek antennas (§2).

**State of the art:** [later] (2025) contactless IR-UWB with sessions held out reaches 91.1% on 50 words, one participant [[4]](#ref-4); with nothing on the face, it does not test a holder.

None of the 8 earlier RF recognizers used a head-worn mount (Appendix), but the idea is old elsewhere: the authors cite headsets for ultrasound, glasses for magnets and a gypsum mask for sEMG (§1), and the group's earlier taped study had proposed integrating the hardware "into some form of headset" [[2]](#ref-2). The sEMG mask was a positioning template, reported from earlier experiments not shown in that paper as slightly better "than using tape measure", and it still left "an across-sessions deviation of up to 5mm" [[7]](#ref-7). The headset keeps the cheek-to-cheek path, which that study found more informative than cheek-to-chin [[2]](#ref-2), so dropping the chin antenna is sound. The paper asserts that the antennas "always come to rest on the same part of the face" (§2) but never measures placement error; stability is inferred from accuracy alone. Verdict: standard.

### M04 Production: voiced or mouthed

**Usual approach:** Mixed: the group's taped radar protocol, which this paper follows ("according to [8, 17]", §3.2), recorded voiced words, and its results "currently apply to vocalized recordings" [[2]](#ref-2); the contactless prior used silently spoken words [[5]](#ref-5).

**State of the art:** – (as of 2026).

The paper records radar and audio "simultaneously" and segments words with MATLAB's detectSpeech (§3.2), a function that operates on audio; the speaking mode is never stated. If the words were voiced and segmented from audio, the 76.50% measures a silent speech interface on speech it would not see in use<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 10 repetitions of 40 words in each of 8 sessions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels; audio recorded alongside | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker BiLSTM trained on 3 sessions of the same holder; no normalization or adaptation | Speaker-dependent training | – | standard |
| M04 Use-time action | Voiced or mouthed not stated | Mixed: voiced in the group's taped radar protocol, silent in contactless radar | – | not reported |
| M05 Sensors | 3D-printed 69 g headset holding two cheek antennas, 1–6 GHz SFCW, replacing tape | Contactless radar or RF sensing at a distance (5) | – | standard |
| M06 Processing and decoding | Magnitude of the cheek-to-cheek spectrum and its delta, one-layer BiLSTM | Spectral features with a recurrent classifier | – | standard |
| M07 Lexicon and LM | None | No lexicon or LM | – | not applicable |
| M08 Output | 40 isolated German words | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted word; segmentation by detectSpeech | Prompted labels | – | standard |
| M12 Evaluation | Leave-one-session-out after remounting, 4 sessions per holder, 5 speakers, 20 repeats of the train/validation split | Within speaker, one session (3) | Held-out sessions: 91.1%, 50 words, one participant, contactless, 16 training sessions of one token per word [[4]](#ref-4) (2025) | standard |
| M13 Device and cost | Custom SFCW board at 100 Hz; 69 g headset, printable parts public | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- The gain rests on speaker 3. Per-speaker gains are 10.40, −0.61, 21.50, 7.44 and 2.87 points (Table 3)<!--calc-->; without speaker 3 the mean gain falls from 8.32 to 5.03 points, 72.74% against 67.72%<!--calc-->. A paired t-test over the five speakers gives t(4) = 2.19, p = 0.094 (two-sided; a sign test on 5 speakers cannot reach p < 0.05)<!--calc-->. The authors themselves stop at "not worse" (Abstract) and concede that speaker factors are "yet unknown" (§5).
- The tape baseline does not reproduce the earlier taped result: 68.18% here against 79.5% in [[2]](#ref-2) (§5), a weak stand-in for the earlier method; §5 also mixes vocabularies, speakers and sensors.
- The reported feature set was chosen because it "achieved the highest mean accuracy" (§4), apparently on test sessions; it may inflate both levels and the gap, and the gap under the other feature sets is not reported.
- §4 gives the tape mean as 68.1%, the Abstract and Table 3 as 68.18%.

## What the field needs next

- M05: measure antenna displacement between remounts for headset and tape, and relate it to accuracy per speaker.
- M04: record the same corpus voiced and mouthed with the headset and segment from radar alone.
- M03: add session normalization or adaptation, which recovered 76.2% to 87.1% in sEMG [[7]](#ref-7).
- M12: more speakers with counterbalanced session order and a paired test of headset against tape.

## Questions for the authors

- Were the words voiced, whispered or mouthed, and which signal did detectSpeech segment?
- Sessions alternated between headset and tape (Abstract): which came first, and how many days separated sessions?
- Was the feature set chosen on validation or on test accuracy?

## Appendix: literature search

**Population (both topics).** Inclusion rule: recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), versions merged by title, plus every work the target cites. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and cited works that use other signals or have no recognizer. Chronology from 2022-09-18: prior before 2022-03-18, concurrent to 2023-03-18, later after. Population: 72 candidate records, 31 included records, 19 included studies besides the target: 8 prior, 2 concurrent, 9 later. Six studies have no source text in the collection and are labelled from the passages that cite them: Eid and Wallace 2009 and Birkholz et al. 2018 [[2]](#ref-2), [[1]](#ref-1), Amini Digehsara et al. 2021 [[1]](#ref-1), Wang et al. 2016 [[8]](#ref-8), and two later ICASSP 2025 radar studies from the target's group, on antenna placement (eight subjects) and on continuous phonemes, whose holder and test split the citing passage does not give [[9]](#ref-9).

**M05, rf-articulator-sensing-placement.** Inclusion rule: the population above. Whole-collection totals, not design counts: slot-filled 7,329 unique studies; keyword matches 33 unique studies, main text. Design compared: where the RF antennas sit and what holds them. Usual design: contactless at a distance, 5 of 8 prior studies (confirmed); skin-contact antennas held by tape 2 (both from the target's group); skin-contact, holder not stated 1; worn mount 0 of 8. Known-item recall in this review 1.0 (2 seeds: Shin and Seo 2016 and Wagner et al. 2022, the RF recognizers the target cites that are in the collection); stored in the topic table, 0.75 (4 seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7) (sEMG, outside the population), [[4]](#ref-4).

**M12, radar-word-recognition-test-protocol.** Inclusion rule: the population above. Whole-collection totals, not design counts: slot-filled 6,960 unique studies; keyword matches 35 unique studies, main text. Design compared: whether sessions are held out and antennas remounted. Usual design: within speaker inside one session, 3 of 8 prior studies (confirmed); held-out session without remounting 1 (contactless); held-out session after remounting taped skin antennas 1 (the group's own system [[2]](#ref-2)); not stated 3. Known-item recall in this review 1.0 (same 2 seeds); stored in the topic table, 1.0 (4 seeds). Read in full: as for M05.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835–4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
2. <a id="ref-2"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
3. <a id="ref-3"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
4. <a id="ref-4"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
5. <a id="ref-5"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-contactless-silent-speech-recognition-based-on-detection-of-active-and-visible-articulators) [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
6. <a id="ref-6"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404–2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
7. <a id="ref-7"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session independent non-audible speech recognition using surface electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331–336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
8. <a id="ref-8"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [concurrent] [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md) [wiki: pmc-9452506-rflip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflip/article.md)
9. <a id="ref-9"></a>Blandin, R., Laabs, M., von Bünau, R., Lloyd, B., Farcito, S., Nikolayev, D., et al. “Articulatory movements influence electromagnetic wave transmission through the vocal tract.” *arXiv preprint*, 2026. arXiv:[2604.19362](https://arxiv.org/abs/2604.19362). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-movements-influence-electromagnetic-wave-transmission-through-the-vocal-tract) [wiki: arxiv-2604.19362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.19362/article.md)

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
- [`components/M05/rf-articulator-sensing-placement.csv`](../../components/M05/rf-articulator-sensing-placement.csv): M05 topic "rf-articulator-sensing-placement", every candidate paper with its decision (7329 slot-filled, 33 pattern match, usual design in 21, 1 read in full)
- [`components/M12/radar-word-recognition-test-protocol.csv`](../../components/M12/radar-word-recognition-test-protocol.csv): M12 topic "radar-word-recognition-test-protocol", every candidate paper with its decision (6960 slot-filled, 35 pattern match, usual design in 2, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Analysis of EEG frequency bands for Envisioned Speech Recognition](../analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition/) (2022). Level with the best earlier per-window accuracy on the Kumar EEG recordings (87.3/85.9/87.5%), but its band and lobe rankings come from a random split of windows that shares recordings.
- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees](../data-augmentation-for-end-to-end-silent-speech-recognition-for-laryngectomees/) (2022). No shared measure with earlier laryngectomee results: best patient error 56.79% and 29.85% with fine-tuning; the time masking that helps is borrowed from speech recognition, and rests on two patients.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [Decoding High-level Imagined Speech using Attention-based Deep Neural Networks](../decoding-high-level-imagined-speech-using-attention-based-deep-neural-networks/) (2022). No shared benchmark: 56.5% on four imagined syllables (lab's own data). Attention after EEGNet was new against prior imagined-speech EEG work and beats plain EEGNet; split and chance unstated.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
