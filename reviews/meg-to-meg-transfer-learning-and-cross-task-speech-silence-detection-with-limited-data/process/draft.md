# MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data

de Zuazo, Verbeni, Navas, Saratxaga, Bourguignon, Molinaro. arXiv preprint, 2026. [arXiv:2602.18253](https://arxiv.org/abs/2602.18253)

## Verdict

On its private 18-speaker Spanish data no earlier result exists, so the pretrained model's listening scores [[1]](#ref-1) (79.0% accuracy, 87.7 F1, 68.7 AUC, Table 1) have no shared measure at publication or today; the nearest earlier result, self-supervised MEG-to-MEG pretraining for listening speech detection, raised AUC from 0.519 to 0.621 on another dataset [[2]](#ref-2). The changed component, pretraining plus cross-task transfer (M03), is standard: that study and 4 of 33 earlier neural speech detectors that crossed speech modes (Appendix) leave the "first" claims (Abstract; Sec. 1) true only for perception-production transfer within MEG. The abstract's "1-4%" in-task gains, like the prose gains of Sec. 4.1, are relative changes, unlabelled as such: 0.6 to 2.8 accuracy points in Table 1<!--calc-->. The evaluation (M12) is the weak point: as speech-class F1, 15 of the 16 perception and cross-task F1 values in Tables 1-3 sit below what an always-"speech" output would score<!--calc-->. Only AUC, 54.0 to 61.6 across task pairs (Tables 2-3), shows cross-task signal, so "reliable cross-task decoding between perception and production" (Abstract) is not established.

## Against the field, component by component

### M03 Training: MEG-to-MEG pretraining and cross-task transfer

**Usual approach:** 27 of 33 earlier neural speech detectors train and test within one participant and one speech mode (Appendix), as NeuroVAD did for overt speech in MEG [[3]](#ref-3). The paper pretrains on over 50 hours from one English listener and fine-tunes on about 5 minutes per task per speaker (Sec. 3.1).

**State of the art:** Since 2024, self-supervised pretraining on other people's MEG lifts listening speech detection from AUC 0.519 to 0.621 on Armeni [[2]](#ref-2); here listening AUC moves from 64.0 to 68.7 (Table 1) on unmatched data.

Sec. 2 says transfer learning "has not been demonstrated for MEG-based speech decoding"; LibriBrain, the pretraining dataset, cites that study as "cross-dataset pre-training" [[4]](#ref-4). Cross-mode detector transfer is older: sEEG detectors across overt, mouthed and imagined speech [[5]](#ref-5), ECoG detectors trained on perceived speech detecting imagined speech in 3 subjects [[6]](#ref-6), and production-trained ECoG detectors run during listening [[7]](#ref-7). None of the 4 earlier MEG detectors paired perception and production (Appendix): a known design on a new signal. In-task gains are 2.8, 0.9 and 0.6 accuracy points for listening, playback and production<!--calc-->, the latter two not significant (p = 0.163, 0.304); the authors themselves note that reliable gains "emerged primarily in cross-task decoding" (Sec. 5), where gains reach 4.6 points<!--calc-->. Verdict: standard.

### M12 Evaluation: chance level, metric and split

**Usual approach:** LibriBrain's MEG speech detector is scored against a random baseline that follows the label frequencies: F1 0.8989 against 0.7848, balanced accuracy 0.7082 against 0.4990, 10 seeds [[4]](#ref-4). The paper tests "against chance" (Sec. 4.2) without giving the level, although speech fills 74.8% to 78.6% of frames (Sec. 3.1).

**State of the art:** LibriBrain (2025): 0.8644 AUROC against 0.5000 for its random baseline [[4]](#ref-4).

The methods name "F1-macro, balanced accuracy, and AUC-macro" (Sec. 3.3), but with 78.6% speech frames and 76.2 in the Accu. column of Table 1, macro F1 is bounded near 81 whichever accuracy is meant, so the reported 85.5 must be speech-class F1<!--calc-->. An always-"speech" output then scores 88.0 F1 on listening, 85.6 on playback and 86.1 on production frames<!--calc-->. Only production in-task (89.7, 90.3) and pretrained listen-to-playback (86.5) clear that level in Tables 1-3; production to listening reaches 80.1 at best. The frame-level random split (Sec. 3.3) also shares neighbouring windows between training and test for in-task models only. Verdict: not reported; above chance holds against 50%, not against the label prior, which undoes the abstract's cross-task conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, own-voice playback and reading aloud | One task per detector | – | standard |
| M02 Training-only supervision | Voice-activity labels; soft targets by speech fraction | Speech/non-speech labels from audio | – | standard |
| M03 Training and adaptation | Supervised pretraining on one deep English listener; about 5 min per task fine-tuning; six cross-task pairs | Within-participant, within-mode training (27) | AUC 0.621 after self-supervised MEG pretraining, Armeni listening (2024) [[2]](#ref-2) | standard |
| M04 Use-time action | Perception and overt production | Overt or attempted speech | – | standard |
| M05 Sensors | 306-channel MEG, 250 Hz | MEG or intracranial arrays | – | standard |
| M06 Processing and decoding | MEGConformer on 0.5 s raw windows | Per-study classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or silence per window | Speech or silence states | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Private 18-speaker Spanish data; random 70/15/15 frame split | Within-recording splits | – | standard |
| M12 Evaluation | Wilcoxon tests against an unstated chance level; metric names inconsistent | Frequency-matched baseline in LibriBrain | F1 0.8989 vs 0.7848 frequency-matched baseline, LibriBrain listening [[4]](#ref-4) | not reported |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- "the first demonstration of transfer learning and cross-task decoding for MEG-based speech models" (Abstract) is contradicted by earlier MEG pretraining for speech detection [[2]](#ref-2) (Appendix), which the paper does not cite.
- "improvements were observed throughout" (Sec. 4.3), yet playback AUC falls from 67.7 to 67.2 and listen-to-production AUC from 57.9 to 57.3 (Tables 1, 3).
- Above-chance production-to-listening decoding "confirms" shared representations (Sec. 4.3); reading aloud includes hearing one's own voice, and in ECoG this overlap makes production-trained detectors fire during perception [[7]](#ref-7), a BCI failure mode rather than support.

## What the field needs next

- M12: label prior, balanced accuracy and an all-speech baseline for every task (Sec. 3.1 gives the priors), with contiguous-block splits.
- M03: a curve over fine-tuning minutes with and without pretraining, against self-supervised multi-subject pretraining [[2]](#ref-2) at the same budget.
- M04: production-trained detectors scored for false alarms during listening, and attempted or imagined speech.

## Questions for the authors

- Which metric does each column of Tables 1-3 report?
- Against what chance level were the tests run?
- How is a 0.5-second test window labelled speech?
- For cross-task models, is the checkpoint chosen on source-task or target-task validation data?

## Appendix: literature search

- M03 neural-speech-detector-transfer. Inclusion rule: detectors that decide speech present versus absent over time from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical), any speech mode; topic-table population re-dated to the target: prior = first public before 2025-08-20, [concurrent] 2025-08-20 to 2026-08-20, [later] after. Added Jayalath et al. 2024 [[2]](#ref-2), named in the LibriBrain introduction and not in the collection; every work the target cites was screened, and MEG word, phone or image decoders that use transfer without detecting speech were excluded. Designs compared: within-participant, within-mode training only; transfer across speech modes; testing on participants absent from training or pretraining elsewhere. Slot-filled 1,526 unique studies; keyword matches 22 unique studies. Prior population 40 (33 classified, 7 without source text unclassified). Within-participant, within-mode only: 27 of 33. Across speech modes: 4 of 33 (Soroush et al. 2022 [[5]](#ref-5), de Borman et al. 2024 [[6]](#ref-6), Bras et al. 2024, Silva et al. 2025 [[7]](#ref-7)). Unseen participants or pretraining elsewhere: 3 of 33 (Sharon and Murthy 2020 [[8]](#ref-8), de Borman et al. 2024, Jayalath et al. 2024). MEG detectors: 4 of 33 (NeuroVAD [[3]](#ref-3), Jayalath et al. 2024, LibriBrain [[4]](#ref-4), PNPL competition 2025), none crossing perception and production. Read at the matching passage: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0 (2 of 2 earlier speech detectors the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [meg-to-meg-transfer-learning-and-cross-task-speech-silence-detection-with-limited-data.bib](meg-to-meg-transfer-learning-and-cross-task-speech-silence-detection-with-limited-data.bib).

1. <a id="ref-1"></a>de Zuazo, X., Verbeni, V., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.18253](https://doi.org/10.48550/arXiv.2602.18253). arXiv:[2602.18253](https://arxiv.org/abs/2602.18253). Target; arXiv v1 (2026-02-20). [wiki: arxiv-2602.18253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.18253/article.md)
2. <a id="ref-2"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *Proc. 42nd International Conference on Machine Learning (ICML 2025)*, 2025. doi:[10.48550/arXiv.2406.04328](https://doi.org/10.48550/arXiv.2406.04328). arXiv:[2406.04328](https://arxiv.org/abs/2406.04328). Prior; arXiv v1 2024-06-06.
3. <a id="ref-3"></a>Dash, D., Ferrari, P., Dutta, S., Wang, J. “NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals.” *Sensors*, 2020, 20(8), 2248. doi:[10.3390/s20082248](https://doi.org/10.3390/s20082248). [wiki: pmc-7218843-neurovad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7218843-neurovad/article.md) [wiki: doi-10.3390-s20082248](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20082248/article.md)
4. <a id="ref-4"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.02098](https://doi.org/10.48550/arXiv.2506.02098). arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
5. <a id="ref-5"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; journal version NeuroImage 2023. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
6. <a id="ref-6"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
7. <a id="ref-7"></a>Silva, A. B., Liu, J. R., Anderson, V. R., Kurtz-Miott, C. M., Hallinan, I. P., Littlejohn, K. T., et al. “Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding.” *Journal of Neural Engineering*, 2025. doi:[10.1088/1741-2552/adf50e](https://doi.org/10.1088/1741-2552/adf50e). Prior; medRxiv preprint 2025-04. [wiki: pmc-12337102-sharedmotor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12337102-sharedmotor/article.md) [wiki: pmc-12337102-sharedpercept](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12337102-sharedpercept/article.md) [wiki: doi-10.1088-1741-2552-adf50e](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adf50e/article.md) [wiki: doi-10.1088-1741-2552.adf50e](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.adf50e/article.md) [wiki: doi-10.1101-2025.04.24.25326368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.04.24.25326368/article.md)
8. <a id="ref-8"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
