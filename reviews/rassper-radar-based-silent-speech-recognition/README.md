# RaSSpeR: Radar-based Silent Speech Recognition

David Ferreira, Samuel Silva, Francisco Curado, António Teixeira. Proc. Interspeech 2021, 646–650. [DOI](https://doi.org/10.21437/Interspeech.2021-1413)


**Section:** [Radar, RF & Wi-Fi](../../README.md#radar-rf--wi-fi)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 60 prompted repetitions per word | Prompted repetitions |  | ● Standard (One session per speaker.) |
| M02 Teacher signal | Prompt labels, no audio | Prompt labels |  | ● Standard (No audio channel described.) |
| M03 Train / calibrate | Per-speaker models | Speaker-dependent training |  | ● Standard (Speaker-independent models deferred to future work.) |
| M04 Use-time act | Words at a normal rhythm; silent or voiced not stated | Silent articulation |  | ✕ Not reported (Voicing never stated.) |
| M05 Sensing | FMCW radar board at about 15 cm, frontal, head unfixed | UWB or IR-UWB reflection radar near the mouth | 2 of 4 | ▲ Ahead (First FMCW radar word recognizer among 4 earlier RF recognizers; accuracy not above the IR-UWB prior.) |
| M06 Decoding | 2-s velocity image, five classical classifiers | Engineered features with template matching | 2 of 4 | ● Standard (Range dropped without a test.) |
| M07 Runtime aids | None | No lexicon or LM |  | – Not applicable (Closed-set classification.) |
| M08 Output | 13 isolated words | Closed-set word labels |  | ● Standard (Chance level not reported.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word; failed recordings removed | Prompted labels |  | ● Standard (Validation removed missed slots only.) |
| M12 Evaluation | Per-speaker 5-fold CV within one session | Within speaker, one session | 2 of 4 | ● Standard (Classifier ranking reverses for one speaker; cross-modality comparison omits 93.8%.) |
| M13 Hardware & limits | Evaluation board, offline processing | Offline prototype |  | ● Standard (Portability asserted, not measured.) |

</details>

## Verdict

The paper's 0.826 mean accuracy on 13 Portuguese words from 3 speakers [[1]](#ref-1) has no matched earlier result; the closest prior, contactless IR-UWB radar, reached about 85% on 10 silently spoken words [[2]](#ref-2), and the best later result under a similar within-speaker protocol is 88.95% on 25 silent words from 4 speakers [[3]](#ref-3). The change that matters is the sensor (M05), a commodity FMCW board at about 15 cm, and it is ahead by design: none of the 4 earlier RF speech recognizers used FMCW (Appendix), and a 2020 study of silent commands with a 120 GHz radar ran no recognition test [[4]](#ref-4), [[5]](#ref-5). The front end (M06), velocity images into five classical classifiers, is standard and drops range on a qualitative argument (§3.4). The paper does not say whether the words were mouthed or voiced (§3.2, §5). Its comparisons are not supported (M12): Bagging's lead over Random Forest reverses for Speaker 2 and without the author-speaker (Table 1), and the comparison with other modalities on the same corpus leaves out the 93.8% multimodal result the paper itself reports (§2). On the same data, the [concurrent] extension shows one speaker falling from 82.20% to 65.77% three months later and held-out speakers ranging from 43.40% to 81.80% [[6]](#ref-6).

## Against the field, component by component

### M05 Sensors: radar waveform and placement

**Usual approach:** Four earlier RF speech recognizers are known (Appendix): contactless UWB reflection radar 1–2 cm from the mouth [[7]](#ref-7) or at 10–16 cm [[2]](#ref-2), antennas on the skin [[8]](#ref-8) and Wi-Fi sensing [[9]](#ref-9); none used FMCW. The paper uses a TI AWR1642 FMCW board at about 15 cm, frontal, head unfixed (§3.1).

**State of the art:** [later] (2023) contactless IR-UWB reaches 88.95% on 25 silent words, 4 speakers, per-speaker leave-one-out [[3]](#ref-3); with sessions held out, 91.1% on 50 words for one participant (2025) [[10]](#ref-10).

FMCW chips are cheap and common (§1), and this is the first FMCW radar word recognizer among the earlier works in the Appendix. Wen et al. tracked displacement during silent commands with a 120 GHz interferometric radar but ran no recognition [[4]](#ref-4), [[5]](#ref-5), a prior the paper does not cite. The gain is practicality, not accuracy; range and orientation stay fixed, as the authors concede (§3.1, §6). Verdict: ahead by design, repeated over 3 speakers.

### M06 Processing: velocity image and classifier

**Usual approach:** Engineered radar features with template matching, in 2 of the 4 earlier recognizers (Appendix); the IR-UWB study used distance and amplitude with DTW [[2]](#ref-2). The paper uses a 2-s velocity image from the board's clustered point cloud, range discarded, with five classical classifiers (§3.4).

**State of the art:** [later] (2025) a temporal convolutional network on minimally processed IR-UWB frames: 91.1% against 74.0% for hand-crafted features, one participant [[10]](#ref-10).

Range is dropped because "small distance differences between recordings of the same word would produce substantially different representations" (§3.4); no result tests distance. The fixed 2-s window ignores word duration (§3.4.1). Verdict: standard.

### M12 Evaluation: what 0.826 measures

**Usual approach:** Within-speaker testing inside one session, in 2 of the 4 earlier recognizers (Appendix), as in 2016 [[2]](#ref-2); here, per-speaker 5-fold cross-validation over 60 repetitions per word (§3.3, §3.4.1).

**State of the art:** [later] (2025) with whole sessions held out, 91.1% on 50 words, one participant [[10]](#ref-10).

Two named conclusions are not supported. "The best results, obtained using Bagging" (Abstract): Table 1 gives Bagging 0.826 and Random Forest 0.816, but Random Forest is higher for Speaker 2 (0.760 against 0.740), and without the author-speaker it averages 0.783 against 0.781<!--calc-->; the winner was picked from five classifiers without held-out selection data. The "comparable or superior" claim (§5) sets 0.826 against 75%, 71.4%, 72.6% and 83% from other modalities with no speakers, sessions or splits stated, and leaves out the 93.8% that §2 reports for the multimodal combination on the same corpus. Chance, 7.7%<!--calc-->, is not reported. In the [concurrent] extension, tested three months later, Bagging fell from 91.50% to 81.79% for Speaker 1 and from 82.20% to 65.77% for Speaker 3 [[6]](#ref-6). Verdict: standard, the default of the time.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 60 prompted repetitions per word | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels, no audio | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker models | Speaker-dependent training | – | standard |
| M04 Use-time action | Words at a normal rhythm; silent or voiced not stated | Silent articulation | – | not reported |
| M05 Sensors | FMCW radar board at about 15 cm, frontal, head unfixed | UWB or IR-UWB reflection radar near the mouth (2) | 88.95%, 25 silent words, 4 speakers, within speaker [[3]](#ref-3) (2023) | ahead |
| M06 Processing and decoding | 2-s velocity image, five classical classifiers | Engineered features with template matching (2) | 88.95%, 25 silent words, 4 speakers [[3]](#ref-3) (2023) | standard |
| M07 Lexicon and LM | None | No lexicon or LM | – | not applicable |
| M08 Output | 13 isolated words | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted word; failed recordings removed | Prompted labels | – | standard |
| M12 Evaluation | Per-speaker 5-fold CV within one session | Within speaker, one session (2) | Held-out sessions: 91.1%, 50 words, one participant [[10]](#ref-10) (2025) | standard |
| M13 Device and cost | Evaluation board, offline processing | Offline prototype | – | standard |

## Where the claims outrun the evidence

- Silent production is assumed, not shown: participants were "only asked to speak at a normal rhythm" (§3.2) and Speakers 2 and 3 were told only to speak normally (§5); no audio check is described, unlike the silently spoken words of 2016 [[2]](#ref-2).
- §2 gives 71.4% for the Video and Depth combination; §5 gives 71.4% for Video alone.

## What the field needs next

- M04: record audio with every radar trial and report voiced, mouthed and whispered words separately.
- M12: test FMCW recognition on held-out sessions and speakers with seeds and chance level [[6]](#ref-6).
- M06: compare distance, velocity and both, and a learned front end on raw frames.
- M05: vary range and head orientation with the MIMO beamforming the authors propose (§3.1).

## Questions for the authors

- Were the words voiced, whispered or mouthed, and was audio recorded?
- Did all five classifiers share the same folds, and were the folds stratified by word?
- What are the input size of the velocity image and the classifier hyperparameters?
- How were the sEMG, Video, Depth and ultrasonic Doppler numbers in §5 obtained?

## Appendix: literature search

**Population (all topics).** Inclusion rule: recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), versions merged by title. Excluded: acoustic sonar, throat microphones, neural telemetry, articulator characterization or movement detection without speech items (including Wen et al. 2020), voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology: prior before 2021-02, concurrent 2021-02 to 2022-02, later after. Whole-collection totals, not design counts: slot-filled 7,329 (M05), 7,345 (M06) and 6,960 (M12) unique studies; keyword matches 35 unique studies. Population: 64 candidate records, 28 included records, 16 included studies besides the target: 4 prior, 1 concurrent, 11 later. Three prior studies have no source text in the collection and are labelled from later papers that describe them: Eid and Wallace 2009 [[5]](#ref-5), Birkholz et al. 2018 [[11]](#ref-11), Wang et al. 2016 (title only, [[12]](#ref-12)). Known-item recall 1.0 (4 seeds).

**M05, contactless-radar-word-recognition-sensor.** Inclusion rule: the population above. Design compared: radar waveform and placement. Usual design: contactless UWB or IR-UWB reflection radar near the mouth, 2 of 4 prior studies (confirmed); antennas on the skin 1; Wi-Fi 1; FMCW 0 of 4. Read in full: [[2]](#ref-2), [[10]](#ref-10); at the passage: [[3]](#ref-3), [[5]](#ref-5), [[11]](#ref-11).

**M06, radar-word-recognition-features-and-classifier.** Inclusion rule: the population above. Design compared: input representation and classifier. Usual design: engineered features with template matching, 2 of 4 prior studies (confirmed); not described for 2; learned network 0. Known-item recall 1.0. Read in full: [[2]](#ref-2), [[10]](#ref-10); at the passage: [[3]](#ref-3).

**M12, radar-word-recognition-test-protocol.** Inclusion rule: the population above. Design compared: whether sessions or speakers are held out. Usual design: within speaker inside one session, 2 of 4 prior studies (confirmed); not described for 2; held-out session 0, held-out speaker 0. Known-item recall 1.0. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “RaSSpeR: Radar-based Silent Speech Recognition.” *Proc. Interspeech 2021*, 2021, 646–650. doi:[10.21437/Interspeech.2021-1413](https://doi.org/10.21437/Interspeech.2021-1413). [wiki: isca-ferreira21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21_interspeech/article.md) [wiki: isca-ferreira21-rassper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21-rassper/article.md)
2. <a id="ref-2"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
3. <a id="ref-3"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844–144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
4. <a id="ref-4"></a>Wen, L., Gu, C., Mao, J. “Silent Speech Recognition based on Short-Range Millimeter-Wave Sensing.” *IEEE/MTT-S International Microwave Symposium (IMS)*, 2020, 779–782. doi:[10.1109/IMS30576.2020.9223988](https://doi.org/10.1109/IMS30576.2020.9223988).
5. <a id="ref-5"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
6. <a id="ref-6"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [concurrent] [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
7. <a id="ref-7"></a>Eid, A. M., Wallace, J. W. “Ultrawideband Speech Sensing.” *IEEE Antennas and Wireless Propagation Letters*, 2009, 8, 1414–1417. doi:[10.1109/LAWP.2010.2040574](https://doi.org/10.1109/LAWP.2010.2040574).
8. <a id="ref-8"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404–2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
9. <a id="ref-9"></a>Wang, G., Zou, Y., Zhou, Z., Wu, K., Ni, L. M. “We Can Hear You with Wi-Fi!.” *IEEE Transactions on Mobile Computing*, 2016, 15(11), 2907–2920. doi:[10.1109/TMC.2016.2517630](https://doi.org/10.1109/TMC.2016.2517630).
10. <a id="ref-10"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
11. <a id="ref-11"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835–4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [later] [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
12. <a id="ref-12"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [later] [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md) [wiki: pmc-9452506-rflip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflip/article.md)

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
- [`components/M05/contactless-radar-word-recognition-sensor.csv`](../../components/M05/contactless-radar-word-recognition-sensor.csv): M05 topic "contactless-radar-word-recognition-sensor", every candidate paper with its decision (7329 slot-filled, 35 pattern match, usual design in 2, 6 read in full)
- [`components/M06/radar-word-recognition-features-and-classifier.csv`](../../components/M06/radar-word-recognition-features-and-classifier.csv): M06 topic "radar-word-recognition-features-and-classifier", every candidate paper with its decision (7345 slot-filled, 35 pattern match, usual design in 2, 4 read in full)
- [`components/M12/radar-word-recognition-test-protocol.csv`](../../components/M12/radar-word-recognition-test-protocol.csv): M12 topic "radar-word-recognition-test-protocol", every candidate paper with its decision (6960 slot-filled, 35 pattern match, usual design in 2, 4 read in full)


## More reviews in Radar, RF & Wi-Fi

- [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/) (2022). Chin-aimed radar and an envelope + GMM-HMM front end are standard; the binary rest-vs-touch task shows some closed-mouth movement, not tongue-specific sensing.
- [IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases](../ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases/) (2023). FERASEC is a standard engineered radar front end with a large gain over 2016 features; phoneme novelty holds only for consonant syllables, and evaluation is within-speaker.
- [IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks](../ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol/) (2025). Level with the best 50-word radar result (91.1%, one person, held-out sessions); learning beats the group's hand-crafted features, but whether words were mouthed or voiced is unstated.
- [Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces](../multimodal-silent-recognition-of-phonemes-using-radar-and-optopalatographic-silent-speech-interf/) (2025). Level with the best earlier radar phoneme result (90.06% vs 89%); adding a palate sensor to radar buys about one point, as palate data did for EMA in 2006, and silent speech is not shown.
- [Articulatory movements influence electromagnetic wave transmission through the vocal tract](../articulatory-movements-influence-electromagnetic-wave-transmission-through-the-vocal-tract/) (2026). Physical modeling and measurement of contact RF transmission through the vocal tract for three sustained vowels in two participants; simulations qualitatively agree with measurements below about 3 GHz.
- [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/) (2026). Wi-Fi backscatter lip sensing and subword sentence output are standard; open-sentence decoding is untested, with no sentence-disjoint split and 36.87% WER.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
