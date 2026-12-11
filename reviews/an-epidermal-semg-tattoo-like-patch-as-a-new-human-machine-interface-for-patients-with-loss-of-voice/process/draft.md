# An epidermal sEMG tattoo-like patch as a new human–machine interface for patients with loss of voice

Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., Chen, T., Zhang, H., Sun, L., Lee, C. · Microsystems & Nanoengineering 6:16 · 2020 · [doi:10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5)

## Verdict

At publication the paper's 89.04% on five action and 92.33% on six emotion instructions, from one tester and three channels [[1]](#ref-1), sat below the best earlier wearable closed-set sEMG result, 92.01% on ten silent digits over 10 participants with 7 channels [[2]](#ref-2), and below 95.13% on 65 subvocal words over nine speakers [[3]](#ref-3); today a headphone textile-EMG system reaches 96% on ten silent words [[4]](#ref-4) and the same group 92.64% on 110 words [[5]](#ref-5). The sensor (M05) is standard: none of the 12 earlier closed-set sEMG classifiers from other groups uses a conformal skin patch (Appendix), but the group's own January 2019 conference paper had already recognized words from an epidermal jaw patch [[6]](#ref-6), and the patch is never compared with conventional electrodes on recognition. The evaluation (M12) is behind typical practice: 11 of 12 earlier classifiers test two or more speakers (Appendix); this paper tests one tester of unstated voice status. The strongest overreach is the title: no person with voice loss is tested, although laryngectomy users were recorded with sEMG in 2017 [[7]](#ref-7). Live single-channel control runs at 77.6% and 83.6%, so real-time reliability for patients remains unsupported.

## Against the field, component by component

### M05 Sensors: epidermal patch, three channels

**Usual approach:** all 12 earlier closed-set sEMG speech classifiers in the population use conventional gel, bar or worn-device electrodes (Appendix), usually with more channels: eleven bar sensors [[8]](#ref-8), 7 channels in a worn device [[2]](#ref-2). The paper uses a patch under 10 μm thick with three channels.

**State of the art:** 96% on ten silent words with textile EMG electrodes in headphones, four subjects pooled in a random split [[4]](#ref-4) (2025, [later]); for a skin patch, the same group's tattoo-like electrodes reach 92.64% on 110 words under tenfold cross-validation [[5]](#ref-5) (2021, [later]).

The claim that facial and jaw sEMG is "very difficult to acquire" with traditional electrodes (Introduction) does not survive the field: with conventional sensors, nine speakers reached 95.13% on 65 subvocal words [[3]](#ref-3). The patch is characterized mechanically, but no impedance, SNR or accuracy comparison with gel electrodes on the same tester is reported (Results and discussion), so any recognition gain from the patch is unmeasured. The authors concede that more channels cost comfort; the best single channel gives 80.9% against 89.6% for three on the action set (Fig. 6a). Verdict standard: the same group's MEMS 2019 abstract already reports an epidermal sEMG jaw patch with four-layer wavelet decomposition and about 71.7% on three words [[6]](#ref-6); against other groups the construction is new but lacks an electrode control.

### M12 Evaluation: one tester, no patient

**Usual approach:** 11 of 12 earlier classifiers test two or more speakers, each trained and tested on their own recordings (Appendix); AlterEgo tested 10 participants [[2]](#ref-2), and Deng et al. tested five speakers with moderate to severe speech impairment [[9]](#ref-9). This paper: one tester, tenfold cross-validation, no session split.

**State of the art:** for the user group the title names, the closest result is continuous recognition: eight people after total laryngectomy, 8 sEMG sensors, a 2,500-word vocabulary, mean WER 11.4% [[7]](#ref-7) (2017, prior). No closed-set classifier in the population tests laryngectomy users (Appendix).

The missing users undo a named conclusion: the paper presents an interface "for patients with loss of voice", yet signals "are collected when the tester speaks silently" (Introduction). Impaired speakers differ on this task: for disordered speakers, mouthed-word accuracy was "much lower" than vocalized [[9]](#ref-9). Session dependence is the second confound: on 65 silent words, accuracy fell from 80.77% to 38.85% on a held-out session [[3]](#ref-3); nothing here separates sessions. Behind, against typical practice; best comparable work read: AlterEgo [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 30 cued silent repetitions per instruction | Per-user cued repetitions | – | standard |
| M02 Training-only supervision | Instruction labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-tester LDA | Per-user training | – | standard |
| M04 Use-time action | Silent articulation of 11 instructions | Silent or overt | – | standard |
| M05 Sensors | Epidermal patch under 10 μm, 3 channels | Conventional electrodes (12) | 96%, 10 words, textile EMG [[4]](#ref-4) (2025) | standard |
| M06 Processing and decoding | Wavelet denoising, wavelet and AR features, LDA | Handcrafted features and a classifier | – | standard |
| M07 Lexicon and LM | None (closed 5- or 6-class decision) | Lexicon or LM | – | standard |
| M08 Output | Car control, speaker playback, avatar | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | standard |
| M10 Correction | No correction step | Mostly absent | – | standard |
| M11 Reference construction | Prompted instruction labels | Prompt labels | – | standard |
| M12 Evaluation | One tester; tenfold CV | Two or more speakers tested (11) | – | behind |
| M13 Device and cost | Patch on one tester; no wear or patient test | Mostly not tested | – | standard |

## Where the claims outrun the evidence

- The Abstract gives 89.04% and 92.33%, the Results 89.6 ± 0.6% and 92.7 ± 0.5% for the combined channels (Fig. 6); what the ± spans is not stated.
- The live single-channel confusion matrices report 77.6% (actions) and 83.6% (emotions) (Fig. 7a; Fig. 8a); Front is scored "100% for 50 trials", which does not match the 30 trials per label in the dataset.
- Chance is 20% for five classes and 16.7% for six<!--calc-->; neither chance nor a simple baseline is reported (Fig. 6; Fig. 7; Fig. 8).
- Denoising and features are chosen on evaluation accuracy (Fig. 5) with no separate selection set.
- Wavelet features for sEMG speech recognition predate the paper [[3]](#ref-3), as does its own patch-plus-wavelet pipeline [[6]](#ref-6); neither is cited (References).

## What the field needs next

- M05: the patch against gel electrodes on the same users, words and days, reporting impedance, SNR and accuracy.
- M12: several laryngectomy users with a held-out session, against a healthy group at matched class count.
- M08: online accuracy and latency of live control over a full session.

## Questions for the authors

- How many testers were recorded, and did any have voice loss or a laryngectomy?
- Were the 30 trials per instruction recorded in one session, and where do the 50 live trials in Fig. 7a come from?
- What do the ± values in Fig. 6 span: folds, repeats or seeds?
- How does this patch differ from the one in the 2019 MEMS paper?

## Appendix: literature search

Dated population (one setting across slots): surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands, first public before 2019-09 (target first public 2020-03-09; [concurrent] 2019-09 to 2020-09; [later] after 2020-09). Eleven members come from the population of the M05 topic table below, checked per member; AlterEgo [[2]](#ref-2), absent from that population, is added after its source text was checked; 12 unique prior studies after merging versions. Excluded: continuous recognizers (including [[7]](#ref-7), named separately as the laryngectomy precedent), EMG-to-speech synthesis, non-decoders, reviews; [concurrent] 2 (2020-01, 2020-07) and [later] work. Cited by the target without source text in the collection: Morse et al. (10 words, four channels), Jorgensen et al. 2003 (six words), Lee 2008 (60 words); electrodes and speakers unresolved, so they are not counted. Same-group prior outside the 12: [[6]](#ref-6), abstract checked, not cited by the target.

- **M05, conformal-facial-emg-electrodes-for-silent-speech.** Inclusion rule: sEMG closed-set speech classifiers, classified by electrode construction (thin conformal skin patch against conventional gel, bar, disc, grid or worn-device electrodes); non-EMG wearables excluded. Counts: slot-filled 7,329 unique studies; pattern match 5 unique studies. Dated population 12 (pattern match, passages read): conventional or worn-device electrodes 12, conformal skin patch 0, unclassified 0; same-group patch 1 outside the population. Read: [[3]](#ref-3), [[8]](#ref-8), [[2]](#ref-2); state of the art [[4]](#ref-4), [[5]](#ref-5). Known-item recall of this population against the topic table population: 11 of 12<!--calc-->.
- **M12, wearable-sensor-word-test-split.** Inclusion rule: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; here the dated sEMG population above, classified by speakers tested and by speech-impaired users. Counts: slot-filled 6,960 unique studies; pattern match 143 unique studies. Dated population 12: two or more speakers 11, one speaker 1; speech-impaired users 1 [[9]](#ref-9). Read: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[7]](#ref-7). Stored known-item recall for the topic's original seeds: 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice.bib](an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice.bib).

1. <a id="ref-1"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
2. <a id="ref-2"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
3. <a id="ref-3"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
4. <a id="ref-4"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
5. <a id="ref-5"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
6. <a id="ref-6"></a>Dong, W., Zhang, H., Liu, H., Chen, T., Sun, L. “A Super-Flexible and High-Sensitive Epidermal sEMG Electrode Patch for Silent Speech Recognition.” *2019 IEEE 32nd International Conference on Micro Electro Mechanical Systems (MEMS)*, 2019, 565-568. doi:[10.1109/MEMSYS.2019.8870672](https://doi.org/10.1109/MEMSYS.2019.8870672).
7. <a id="ref-7"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
8. <a id="ref-8"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
9. <a id="ref-9"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
