# An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech

Yuchen Lin, Shifan Yu, Lei Liu, Huasen Wang, Yuhui Wang, Mengting Jiang, Gantang Su, Yue Yu, Hongyu Chen, Yanhao Luo, Zijian Huang, Chenwei Li, Junzhi Yu, Ziquan Guo, Yuhan Su, Zhong Chen, Lichao Yang, Zhenyu Zhao, Qingliang Liao, Yuanjin Zheng, Xinqin Liao. Nature Communications 17, 7182, 2026. [doi:10.1038/s41467-026-74035-7](https://doi.org/10.1038/s41467-026-74035-7)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted silent repetitions, 20 per phrase | Prompted repetitions |  | ● Standard (Ten subjects for recognition, five for robustness tests (Methods).) |
| M02 Teacher signal | Phrase class labels | Class labels |  | ● Standard (Two-channel EMG used only as a correlation reference.) |
| M03 Train / calibrate | Per-user update of 3.7 s; within-speaker and held-out-speaker training | Per-speaker training |  | ● Standard (Held-out-speaker runs only in the supplement.) |
| M04 Use-time act | Silent articulation by ten males aged 24 to 28 | Silent articulation by healthy speakers |  | ● Standard (Claimed for aphasic users; no participant with a speech disorder is reported.) |
| M05 Sensing | Embroidered surface-wave line round the neck, 2.4 GHz carrier phase | Contactless radar or Wi-Fi; prior n = 17 | 10 of 17 | ▲ Ahead (Neck-aimed radar came earlier (GEMS 2008); no earlier recognizer guides a surface wave along a garment (Appendix).) |
| M06 Decoding | Down-sampling to 200 Hz, three-layer CNN | Neural network classifier |  | ● Standard (Compared with GRU, CNN-BiGRU, ViT and Conformer on its own data.) |
| M07 Runtime aids | None, closed set of 5 to 20 classes | None (closed set) |  | – Not applicable (Authors concede vocabulary expansion remains open.) |
| M08 Output | Phrase class | Word or phrase class |  | ● Standard (Drives a robotic-arm demonstration.) |
| M09 Confirmation | Recognized phrase shown and executed by a robotic arm | None |  | ● Standard (Demonstration only, no error handling reported.) |
| M10 Correction | None | None |  | – Not applicable (Closed-set offline evaluation.) |
| M11 Eval reference | Prompted phrase labels; sentences are phrases plus please | Prompted labels |  | ● Standard (Supplementary Table 3.) |
| M12 Evaluation | 98.7% on five phrases, split not stated; ten held-out speakers in the supplement | Within-speaker split |  | ● Standard (Headline differs between main text (98.7%) and Supplementary Table 1 (98.3%).) |
| M13 Hardware & limits | Scarf cabled to a bench radio; 24 h wear, 10,000 bends | Laboratory prototype |  | ● Standard (Robustness ratios use the authors' own microphone and film as references.) |

</details>

## Verdict

The scarf [[1]](#ref-1) reports 98.7% on five silent phrases with no test split in the main text and about 96% on 10 to 20 commands with each of ten speakers held out (Supplementary Fig. 27); no earlier system shares its commands or protocol: the nearest neck-worn textile reached 95.25% on 20 words from three participants, split and production mode unstated [[2]](#ref-2), and worn face antennas 99.17% on 50 silent words within speakers [[3]](#ref-3), both unchanged since. The one changed component is the sensor, an embroidered spoof-surface-plasmon line round the neck read as the phase of a 2.4 GHz carrier; radar aimed at the throat already recognized spoken digits [[4]](#ref-4), so it is ahead by design only for guiding a surface wave along a garment, which none of 17 earlier radio-frequency speech recognizers did (Appendix). Its benefit over those systems is not shown: the reference list and Supplementary Table 1 cite none of them, and its headline robustness ratios are taken against the authors' own microphone and piezoelectric film (Supplementary Note 3). The 46.4 dB interference rejection is its best condition: per-subject means are 35.71 to 37.13 dB (Supplementary Table 2), below the 38 dB the paper calls the best other device, and the 591.8% margin is a power ratio over a phase-amplitude measure<!--calc-->. No participant with aphasia or a voice disorder took part: the recognition speakers are ten males aged 24 to 28, and the person shown in the aphasia demonstrations of Supplementary Figs. 21 and 29 is, as Methods states, one of the authors.

## Against the field, component by component

### M05 Sensors: worn radio-frequency sensing of articulation

**Usual approach:** of 17 earlier radio-frequency speech recognizers, 10 sense the face from a distance, such as impulse radar 10 to 16 cm away [[5]](#ref-5) or FMCW radar [[6]](#ref-6), 6 wear the radio element on the face, as antennas on the cheeks and chin [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8) or a textile RFID tag in a mask [[9]](#ref-9), and 1 aims radar at the throat [[4]](#ref-4); none guides a surface wave along a garment (Appendix). The scarf reads one 2.4 GHz carrier phase (Methods), not a 1–6 GHz spectrum between face antennas [[3]](#ref-3).

**State of the art:** worn antennas reach, since 2022, 99.17% on 50 silent words with every session in training and 88.87% on unseen sessions, two speakers modeled separately [[3]](#ref-3); with speakers held out, contactless radar reaches 81.80% on 13 words spoken aloud [[6]](#ref-6). The scarf's 5 to 20 commands differ from both, its 20 classes being ten phrases with and without "please", so the gap has no sign, then or now.

The carrier comes from metamaterial textiles built for on-body wireless links [[10]](#ref-10) (Supplementary Table 1); the new design is such a line as the speech sensor, where the read priors use face antennas or a mask tag read from a distance, 93.0% on five spoken words [[9]](#ref-9). Verdict: ahead, by design. Face antennas already encode articulation [[3]](#ref-3); their weakness is refitting: a headset holding them gave 76.50% across sessions against 68.18% with tape [[8]](#ref-8). A garment targets that, yet no refit test is reported, and no accuracy is given for the microphone, film or EMG reference on the same phrases (Figs. 3-4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted silent repetitions, 20 per phrase | Prompted repetitions | – | standard |
| M02 Training-only supervision | Phrase class labels | Class labels | – | standard |
| M03 Training and adaptation | Per-user update of 3.7 s; within-speaker and held-out-speaker training | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation by ten males aged 24 to 28 | Silent articulation by healthy speakers | – | standard |
| M05 Sensors | Embroidered surface-wave line round the neck, 2.4 GHz carrier phase | Contactless radar or Wi-Fi; prior n = 17 (10) | – | ahead |
| M06 Processing and decoding | Down-sampling to 200 Hz, three-layer CNN | Neural network classifier | – | standard |
| M07 Lexicon and LM | None, closed set of 5 to 20 classes | None (closed set) | – | not applicable |
| M08 Output | Phrase class | Word or phrase class | – | standard |
| M09 Confirmation | Recognized phrase shown and executed by a robotic arm | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted phrase labels; sentences are phrases plus please | Prompted labels | – | standard |
| M12 Evaluation | 98.7% on five phrases, split not stated; ten held-out speakers in the supplement | Within-speaker split | – | standard |
| M13 Device and cost | Scarf cabled to a bench radio; 24 h wear, 10,000 bends | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- **Aphasia.** The paper decodes "silent speech generated when aphasiacs attempt to vocalize" (Introduction), but aphasia is a language disorder, not a loss of the vocal organs, and no participant is reported to have either (Supplementary Figs. 26-27). An earlier neck-worn textile system was already evaluated with five stroke patients with dysarthria [[11]](#ref-11); the scarf neither cites it nor tests any patient. The authors call the sample preliminary and plan larger cohorts (Methods).
- **Robustness against other wearables.** The 24,300% is the film's motion artifact over the scarf's (Supplementary Note 3); per-subject means run from 19,159.61% to 26,364.18% (Supplementary Table 2), so the comparison with "200 to 500%" for other devices mixes references. On the paper's 20 log10 scale an 8.4 dB gap over 38 dB is a factor of 2.63<!--calc-->.
- **Which 98.7%.** It follows training and validation curves for five phrases (Fig. 5d) with no test split, while Supplementary Table 1 lists 98.3%. Supplementary Fig. 26b reports some held-out volunteers, task unnamed, at around 90% accuracy with Macro F1 around 97%; with 20 samples per class per subject (Supplementary Table 3), Macro F1 cannot exceed 94.7%<!--calc-->.
- **Sentences.** The ten "sentences" are the ten phrases plus "please" (Supplementary Table 3), not the "structurally richer sentences" claimed (Supplementary Fig. 27).

## What the field needs next

- M05: the scarf and cheek-and-chin antennas on the same speakers and commands, each refitted between sessions.
- M12: one headline from a stated split, with per-speaker held-out accuracy as numbers.
- M04: attempted speech from people with laryngectomy or dysarthria.
- M13: an on-body transceiver instead of the cabled bench radio (Methods).

## Questions for the authors

- Which data, split and task give 98.7% (main text) and 98.3% (Supplementary Table 1)?
- Which task, and which per-speaker held-out accuracy and Macro F1 values, lie behind Supplementary Figs. 26b and 27?
- Did any participant have a speech, voice or language disorder?
- Was the scarf refitted between recordings, and on different days?

## Appendix: literature search

Setting: recognizers that classify speech items (phonemes, words, phrases or sentences) from radar or other radio-frequency sensing of the face, neck or articulators, silent or voiced; versions merged by title; same-group papers count as separate designs; reviews, datasets without a recognizer, articulator characterization without recognition and voiced-audio recovery excluded. Prior = first public before 2025-12, preprints included (target published 2026-06-04); [concurrent] 2025-12 to 2026-12.

- **M05 / contactless-radar-word-recognition-sensor.** Inclusion rule (topic table): recognition of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), first public at any date. Counts: 7,329 slot-filled (papers with any sensor entry, not topic-specific); 35 unique studies by keyword matches in the topic table, 36 in this review's run with surface-wave, surface-plasmon and metamaterial-textile terms added. Dated population: 17 earlier unique studies, first public 2008 to 2025-09: aimed at the throat 1 ([[4]](#ref-4), GEMS, voiced digits); contactless 10 (Eid and Wallace 2009; Wang et al. 2016; [[5]](#ref-5); Ferreira et al. 2021; [[6]](#ref-6); Hameed et al. 2022; [[12]](#ref-12); a programmable metasurface 2024; Lee and Yu 2025), worn 6 (antennas on the face 5: [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8), Vitor Menezes et al. 2022, Menezes et al. 2025; textile RFID tag on a mask 1: [[9]](#ref-9)); guided surface wave 0 of 17. Usual design: contactless sensing, 10 of 17 (confirmed, unique studies). Concurrent: two contactless Wi-Fi systems (2026). Main-text keyword matches for surface plasmon, surface wave, metamaterial textile, radiomyography or near-field coherent sensing: 11 papers, the target in three versions, one radio-frequency hand-gesture study (excluded, not speech) and seven non-speech papers. Target reference list (52 entries) and Supplementary Table 1 (9 entries): no radio-frequency speech recognizer. Read in full or at the matching passage: [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[12]](#ref-12), [[5]](#ref-5) (topic table), [[11]](#ref-11), [[2]](#ref-2) (neck-worn textile comparator, outside this topic), [[4]](#ref-4). Known-item recall, this review's five seeds (two worn-antenna, one RFID-mask, two contactless studies): 5 of 5 (1.0); the topic table's earlier seed set: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lin, Y., Yu, S., Liu, L., Wang, H., Wang, Y., Jiang, M., et al. “An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech.” *Nature Communications*, 2026, 17, 7182. doi:[10.1038/s41467-026-74035-7](https://doi.org/10.1038/s41467-026-74035-7). Target. [wiki: doi-10.1038-s41467-026-74035-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-026-74035-7/article.md) [wiki: pmc-13396449-etextile](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13396449-etextile/article.md) [wiki: pmc-13396449-insensortextile](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13396449-insensortextile/article.md)
2. <a id="ref-2"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive textile strain sensors redefine wearable silent speech interfaces with high machine learning efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
3. <a id="ref-3"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
4. <a id="ref-4"></a>Jellyman, K. A., Liu, W. M., Mason, J. S. D., Evans, N. W. D. “An assessment of speech related information contained in GEMS signals.” *Proc. 16th European Signal Processing Conference (EUSIPCO 2008)*, 2008. <https://www.eurecom.edu/publication/2535/download/mm-evanni-080825.pdf>
5. <a id="ref-5"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
6. <a id="ref-6"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md) [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md)
7. <a id="ref-7"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404-2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609). Cited by later radar studies in this population; no source text in the collection.
8. <a id="ref-8"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835-4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
9. <a id="ref-9"></a>Hameed, H., Lubna, Usman, M., Kazim, J. U. R., Assaleh, K., Arshad, K., et al. “Artificial intelligence enabled smart mask for speech recognition for future hearing devices.” *Scientific Reports*, 2024, 14, 30112. doi:[10.1038/s41598-024-81904-y](https://doi.org/10.1038/s41598-024-81904-y). [wiki: pmc-11614889-rfid-smart-mask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11614889-rfid-smart-mask/article.md) [wiki: doi-10.1038-s41598-024-81904-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-81904-y/article.md)
10. <a id="ref-10"></a>Tian, X., Lee, P. M., Tan, Y. J., Wu, T. L. Y., Yao, H., Zhang, M., et al. “Wireless body sensor networks based on metamaterial textiles.” *Nature Electronics*, 2019, 2(6), 243-251. doi:[10.1038/s41928-019-0257-7](https://doi.org/10.1038/s41928-019-0257-7). Cited by the target as ref. 30.
11. <a id="ref-11"></a>Tang, C., Gao, S., Li, C., Yi, W., Jin, Y., Zhai, X., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). [wiki: pmc-12816716-intelligent-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12816716-intelligent-throat/article.md) [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md)
12. <a id="ref-12"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844-144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)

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


## More reviews in Other sensors

- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
