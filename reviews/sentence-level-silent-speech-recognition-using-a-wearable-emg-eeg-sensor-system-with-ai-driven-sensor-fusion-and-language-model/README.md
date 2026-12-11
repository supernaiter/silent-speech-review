# Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model

Satterlee, Zuo, Moon, Lee, Peterson, Kang. Sensors 25(19):6168, 2025. [doi:10.3390/s25196168](https://doi.org/10.3390/s25196168)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One participant; 1,500 word and 400 sentence recordings | Prompted words or sentences |  | ✕ Not reported (Speaking mode not stated.) |
| M02 Teacher signal | Sentence transcripts (alignment under M06) | Text labels |  | ● Standard (Labelling judged under M06.) |
| M03 Train / calibrate | Word pretraining, sentence retraining | Per-user training |  | ● Standard (One split.) |
| M04 Use-time act | Called non-vocalized (Sec. 5); procedure not described | Silent articulation |  | ✕ Not reported (No instruction or audio check reported.) |
| M05 Sensing | One EEG and one EMG channel, wireless | EEG fused with EMG in 2 of 4 earlier EEG-plus-EMG decoders | 2 of 4 | ● Standard (Same system as [@moon2024eegemg]; no EEG artifact control.) |
| M06 Decoding | Siamese CNN on windows labelled by word position | HMM or CTC in 25 of 33 earlier decoders | 25 of 33 | ▼ Behind (No earlier decoder labels windows by position (Appendix).) |
| M07 Runtime aids | Trigram fitted to the four test sentences | n-gram model in 17 of 25 | 17 of 25 | ● Standard (Turns decoding into a four-way choice.) |
| M08 Output | Word sequence, 10 words | Word sequence |  | ● Standard (Repeated words removed.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Prompted labels | Prompted text |  | ● Standard (–) |
| M12 Evaluation | One participant, one split | Held-out test per subject |  | ✕ Not reported (Fusion lead about two sentences.) |
| M13 Hardware & limits | Bluetooth board, host computer | Offline processing |  | ● Standard (No latency.) |

</details>

## Verdict

At publication the headline, 95.25% sentence accuracy on four command sentences from one participant [[1]](#ref-1), had no matched comparison and did not exceed what closed-set silent phrase decoding had already reached: 97.17% on 33 silent phrases across 15 subjects with a CTC decoder [[2]](#ref-2); no later matched result exists, and the nearest EEG-plus-EMG figure, the [concurrent] 95.3% across eight participants [[3]](#ref-3), is for 64 isolated words. The moving-window word segmentation (M06) is behind, since 25 of 33 earlier silent sentence-level EMG decoders (Appendix) decode continuous signals with a learned alignment, and the trigram language model (M07) is standard. The wearable repeats the group's uncited 2024 system [[4]](#ref-4). The language model was trained on the four test sentences (Sec. 4), so the corrected output is a four-way choice with a 25% chance level<!--calc-->. The fusion gain after correction, 95.25% against 93.33% for EMG alone (Table 2), is about two test sentences<!--calc-->, and the EEG channel has no muscle-activity control, so EEG is not shown to add neural information.

## Against the field, component by component

### M06 Processing: word segmentation in continuous signals

**Usual approach:** Of 33 earlier silent sentence-level decoders from surface EMG (Appendix), 20 decode the continuous signal with hidden Markov models (17 of them from one group's corpus line) [[5]](#ref-5), [[6]](#ref-6) and 5 with CTC [[2]](#ref-2); 7 synthesize speech frame by frame. None labels fixed windows by assumed word position (Appendix), the target's design: labels follow "the assumption of evenly spaced words" (Sec. 2.5.2).

**State of the art:** On a closed phrase set, 97.17% on 33 silent phrases, 15 subjects, CTC (2023) [[2]](#ref-2); on open vocabulary, 12.2% WER for one speaker with LLM rescoring (2024) [[7]](#ref-7). The target is 1.92 points below it on one-eighth as many phrases<!--calc-->.

The paper motivates the window with "prior studies have often relied on manual pauses between words" (Sec. 2.2); one AlterEgo system it cites (reference 26) did need pauses, but most of its references decode continuous EMG speech [[5]](#ref-5), including "more than 1200 continuous phrases" at 8.9% WER [[6]](#ref-6), and CTC already removes "the need to locate ambiguous label boundaries" [[2]](#ref-2). Training labels come from assumed even word spacing rather than a learned alignment, one fixed window is tuned to these ten words (Sec. 2.5.2), and removing repeated predictions (Sec. 3) would also delete a word the speaker repeats; the authors concede the spacing assumption may fail (Sec. 2.5.2). Verdict: behind the best comparable work [[2]](#ref-2). The fusion model ("PMLSF", Sec. 1) is neither described nor cited; the closest description is the group's [concurrent] EMG-piezoelectric fusion [[8]](#ref-8).

### M07 Use-time language model fitted to the test sentences

**Usual approach:** An n-gram model at decoding, in 17 of 25 earlier text-output silent EMG decoders (Appendix), typically a trigram trained on Broadcast News [[5]](#ref-5); the target trains its trigram on "the same set of military command phrases used in the experiments" (Sec. 4).

**State of the art:** On a closed phrase set, snapping the decoded sequence to the nearest of the 33 phrases by edit distance adds 1.51 points, to 97.17% (2023) [[2]](#ref-2); on open vocabulary, LLM rescoring reaches 12.2% WER (2024) [[7]](#ref-7).

Correction raises EMG from 73.41% to 93.33% and EEG from 52.16% to 87.83% (Table 2). Like Chen's match to its 33 phrases [[2]](#ref-2) and a grammar built from test-corpus sentences [[9]](#ref-9), it snaps output to the known sentence list, here four, so the 25% chance level<!--calc--> sets the scale. That language models "remain significantly underutilized in SSR research" (Sec. 1) does not hold against 17 of 25 earlier decoders using an n-gram model (Appendix). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One participant; 1,500 word and 400 sentence recordings | Prompted words or sentences | – | not reported |
| M02 Training-only supervision | Sentence transcripts (alignment under M06) | Text labels | – | standard |
| M03 Training and adaptation | Word pretraining, sentence retraining | Per-user training | – | standard |
| M04 Use-time action | Called non-vocalized (Sec. 5); procedure not described | Silent articulation | – | not reported |
| M05 Sensors | One EEG and one EMG channel, wireless | EEG fused with EMG in 2 of 4 earlier EEG-plus-EMG decoders (2) | – | standard |
| M06 Processing and decoding | Siamese CNN on windows labelled by word position | HMM or CTC in 25 of 33 earlier decoders (25) | 97.17%, 33 silent phrases [[2]](#ref-2) | behind |
| M07 Lexicon and LM | Trigram fitted to the four test sentences | n-gram model in 17 of 25 (17) | – | standard |
| M08 Output | Word sequence, 10 words | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted labels | Prompted text | – | standard |
| M12 Evaluation | One participant, one split | Held-out test per subject | – | not reported |
| M13 Device and cost | Bluetooth board, host computer | Offline processing | – | standard |

## Where the claims outrun the evidence

- **Larger systems.** "Comparable to or exceeding that of more complex systems" (Sec. 4) rests on comparisons such as citing Meltzner's word-level 91.1% recognition rate (8.9% WER, 2,200-word vocabulary) [[6]](#ref-6) as "accuracy in classifying English phrases" (Sec. 1), a harder task than choosing among four sentences.
- **Fusion.** Fusion at 93.30% against EMG at 73.41% before correction is called "slightly higher" (Sec. 3), and exceeds fusion's word-in-sentence accuracy of 91.24% (Table 2).
- **EEG channel.** The electrode sits above the ear (Sec. 2.1), over the temporalis muscle<!--calc-->, and is read as speech planning (Sec. 1) without a rest or jaw-movement control, although EEG during articulation is confounded by myoelectric activity [[10]](#ref-10).
- **Silent speech.** The paper calls the task silent and the signals non-vocalized (Sec. 2.2, Sec. 5), but Sec. 2.2 does not say how the participant was instructed or whether audio was checked, and calls Corpus B "natural speech".

The authors themselves list more participants, vocabulary and motion artifacts as future work (Sec. 5).

## What the field needs next

- M06: the window method against CTC on the same recordings, tested on word orders absent from training.
- M07: sentence accuracy with a language model not built from the test sentences, and chance stated.
- M05: an EEG site away from jaw muscles and a mouth-movement control.

## Questions for the authors

- Did the participant articulate silently or aloud, and was audio recorded?
- How many sentences were tested, and how is 95.25% obtained from them?
- What is the PMLSF architecture, and where was it first published?
- Was the trigram model trained on anything besides the four sentences?

## Appendix: literature search

- **M06, silent-emg-eeg-sentence-decoding-word-boundaries.** Inclusion rule: silent-speech decoders from surface EMG (alone or with EEG) that output word, syllable or character sequences or speech for phrases or sentences, classified by how word boundaries in continuous signals are handled; reviews, EEG perception studies, speech-to-EMG generation and system descriptions without results excluded; versions once; every sentence-level decoder the target cites added. Counts: slot-filled 7,345 unique studies scanned; pattern match 64 unique studies; filtered population 33 prior studies (30 from the keyword set, 3 from the target's citations; Alharbi 2024, EEG-only, excluded): HMM 20 (17 from one group's EMG-UKA line), CTC 5, frame-wise synthesis 7, isolated-word classification 1, fixed windows labelled by assumed word position 0 (confirmed, unique studies). Known-item recall 0.5 (3 of 6; the three missed works were added from the target's citations). Read: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4).
- **M07, emg-recognition-grammar-and-language-model.** Inclusion rule: the 25 text-output decoders of the M06 population, classified by the use-time language constraint named in the source. Counts: pattern match 64 unique studies; n-gram model 17, finite-state grammar 2 (one built from the test-corpus sentences), nearest phrase of a closed list by edit distance 1, vocabulary or lexicon only 4, n-gram with LLM rescoring 1 (confirmed). Known-item recall 0.67 for the topic keywords (Meltzner 2018 missed, added from the target's citations). Read: [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9), [[7]](#ref-7).
- **M05, eeg-emg-fusion-speech-decoding.** Inclusion rule: speech-content decoders recording scalp EEG with surface EMG of the speech muscles, classified by fusion versus artifact control and by channel count. Counts: pattern match 30 unique studies; filtered population 4 prior decoders: fused 2 [[11]](#ref-11), [[4]](#ref-4) (Moon 2024 states EEG-EMG input in its abstract but EEG-only data in Sec. 5), EMG as artifact control 2 [[10]](#ref-10) (confirmed). Known-item recall 1.0 with the target found under its PubMed Central entry (0.67 when the publisher entry is required). Read: [[11]](#ref-11), [[4]](#ref-4), [[10]](#ref-10), [[3]](#ref-3).
- Cut-off: prior means first public before 2025-04; [concurrent] 2025-04 to 2026-04.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emg-eeg-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emg-eeg-ssi/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
2. <a id="ref-2"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)
3. <a id="ref-3"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Proc. Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md)
4. <a id="ref-4"></a>Moon, K. S., Kang, J. S., Lee, S. Q., Thompson, J., Satterlee, N. “Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments.” *Sensors*, 2024, 24(13), 4125. doi:[10.3390/s24134125](https://doi.org/10.3390/s24134125). [wiki: doi-10.3390-s24134125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24134125/article.md) [wiki: pmc-11244127-eeg-emg-mouth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-eeg-emg-mouth/article.md) [wiki: pmc-11244127-mouthmotion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-mouthmotion/article.md)
5. <a id="ref-5"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
6. <a id="ref-6"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [concurrent] [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
9. <a id="ref-9"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
10. <a id="ref-10"></a>Sato, M., Hatakeyama, E., Inoue, M., Kabe, Y., Nobe, S., Yoshida, A., et al. “Delineating neural contributions to electroencephalogram-based speech decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056062. doi:[10.1088/1741-2552/aeb68d](https://doi.org/10.1088/1741-2552/aeb68d). First public as bioRxiv doi:10.1101/2024.05.09.591996 (May 2024). [wiki: doi-10.1101-2024.05.09.591996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.05.09.591996/article.md)
11. <a id="ref-11"></a>Li, H., Wang, M., Gao, H., Zhao, S., Li, G., Wang, Y. “Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography.” *Proc. Interspeech 2023*, 2023, 1184-1188. doi:[10.21437/Interspeech.2023-805](https://doi.org/10.21437/Interspeech.2023-805). [wiki: isca-li23l-eegemgssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l-eegemgssi/article.md) [wiki: isca-li23l_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l_interspeech/article.md)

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
- [`components/M05/eeg-emg-fusion-speech-decoding.csv`](../../components/M05/eeg-emg-fusion-speech-decoding.csv): M05 topic "eeg-emg-fusion-speech-decoding", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/silent-emg-eeg-sentence-decoding-word-boundaries.csv`](../../components/M06/silent-emg-eeg-sentence-decoding-word-boundaries.csv): M06 topic "silent-emg-eeg-sentence-decoding-word-boundaries", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/emg-recognition-grammar-and-language-model.csv`](../../components/M07/emg-recognition-grammar-and-language-model.csv): M07 topic "emg-recognition-grammar-and-language-model", every candidate paper with its decision (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors](../a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors/) (2025). 95.6% on eight silently mouthed letters had no matched precedent; the fusion-over-PZT and model gains are one to three test trials, and the wearer count is not stated.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
