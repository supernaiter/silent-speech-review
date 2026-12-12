# Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data

Denis Babani, Tomoki Toda, Hiroshi Saruwatari, Kiyohiro Shikano. Proc. IEEE ICASSP 2011, pp. 5224-5227, 2011. [doi:10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read murmur, 42 training and 41 test speakers; 298 normal-speech speakers | Read sentences |  | ● Standard (Overlap of training and test speakers not stated (Table 1).) |
| M02 Teacher signal | Transcripts for training | Transcript labels |  | ● Standard (Adaptation labels for test speakers not stated.) |
| M03 Train / calibrate | SAT initialised with normal speech mapped into the murmur model by constrained MLLR, optionally factorized; MAP update in the thesis | Normal-speech initial model, then retraining or adaptation | 20 of 22 | ● Standard (Jou 2004 retrained and ran SAT on transformed normal speech [@jou2004softwhisper]; new mapping estimator, one test set.) |
| M04 Use-time act | Non-audible murmur | Unvoiced dictation (whisper, murmur) |  | ● Standard (Speaking mode of [@toda2009technologies].) |
| M05 Sensing | NAM microphone below the ear | Group's NAM microphone |  | ● Standard (Sensor of [@toda2009technologies].) |
| M06 Decoding | MFCC, 3,300 tied-state triphones, 16 Gaussians | HMM recognizer |  | ● Standard (Toolkit HMM decoder.) |
| M07 Runtime aids | 63k-word dictionary, bigram | Large-vocabulary dictation |  | ● Standard (Bigram where the 2009 baseline used a trigram [@toda2009technologies].) |
| M08 Output | Text | Text |  | ● Standard (Word transcript.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (Reference text of read sentences.) |
| M12 Evaluation | One test set, 95% intervals; baseline iterations scored on test | One held-out test set |  | ● Standard (Iteration counts of the proposed variants not stated.) |
| M13 Hardware & limits | Laboratory NAM microphone | Skin-contact microphone |  | ● Standard (Sensor of [@toda2009technologies].) |

</details>

## Verdict

At first public the best system reached about 71.2% word accuracy on Japanese murmur dictation by 41 test speakers (63k-word dictionary, bigram), with a MAP update added to the factorized variant in the first author's thesis (Fig. 19 there, no interval); the ICASSP paper reports only the variants without MAP, the best at about 70.6% [[1]](#ref-1), 1.8 points above its own conventional speaker adaptive training (SAT) at 68.8% (Fig. 5)<!--calc-->. The closest earlier figure, 72.58% for conventional SAT over 58 speakers [[2]](#ref-2), used another protocol (trigram, six-fold cross-validation), so there is no shared measure, and none of the 130 later entries in the Appendix reports this task. The changed component, how normal speech enters the murmur model (M03), is standard: Jou et al. had retrained and run SAT on normal speech transformed into the target domain [[3]](#ref-3), cited only as a throat-microphone example (Sec. 1). New among the 22 earlier studies (Appendix) is the estimator: the normal-to-murmur mapping is the SAT transform itself, learned without parallel recordings; its gain, on one test set, has 95% intervals that barely separate (Fig. 5). The factorized transforms add about 0.2 points inside overlapping intervals, a gain the authors call slight (Sec. 5.2)<!--calc-->; the 1,115 unseen triphones offered as the reason are not isolated (Sec. 5.2).

## Against the field, component by component

### M03 Training: normal-speech data mapped into the murmur model

**Usual approach:** 20 of 22 earlier recognizers of whispered, murmured or body-conducted speech start from a normal-speech model and retrain or adapt it with target-mode data (Appendix), such as iterative MLLR [[4]](#ref-4); 2 of 22 train on target-mode data alone [[5]](#ref-5). 3 of 22 use SAT, including this paper's baseline [[2]](#ref-2), [[6]](#ref-6). 1 of 22 transforms normal-speech training data into the target domain: Jou et al. regress Broadcast News features into simulated throat-microphone features, retrain, and run feature-space SAT on them [[3]](#ref-3). The paper instead uses 84.4 hours of normal speech (298 speakers), mapped by constrained MLLR transforms against the murmur canonical model, to initialise SAT on 15.5 hours of murmur (42 speakers, Table 1).

**State of the art:** No later study reports multi-speaker murmur dictation (Appendix), so about 71.2% (thesis) and 70.6% (ICASSP), both 2011, remain the latest; conventional SAT reached 72.58% over 58 speakers in 2009 with a trigram model and six-fold cross-validation [[2]](#ref-2), conditions the paper says differ from its own (Sec. 5.1, footnote). The idea returned for whisper as pseudo-whisper generated from neutral speech [[7]](#ref-7) [later].

Jou et al. estimated their regression on simultaneous close-talking and throat recordings of normal speech, so it changed the channel only, and they also retrained on data passed through a fixed low-pass filter [[3]](#ref-3). Here the mapping is the SAT transform itself, estimated without parallel data and covering the change from voiced speech to murmur; none of the 22 earlier studies does this (Appendix). The paper credits murmur-to-speech conversion instead (Sec. 1).

From 68.8% to about 70.4% (Sec. 4.1 variant) and 70.6% (factorized) is a 5 to 6% relative cut in word errors<!--calc-->; intervals of about ±0.8 points put the Sec. 4.1 variant just clear of the baseline and the two variants on top of each other (Fig. 5). Since joint updating pulls the model towards normal speech (Fig. 4, Sec. 4.3), the final models are conventional SAT on murmur from another starting point; neither untransformed normal speech in the same schedule nor the group's pooled multi-style training [[2]](#ref-2) is compared.

Verdict: standard. The estimator is new (0 of 22, Appendix), but the idea dates from 2004 and the gain is shown on one test set with no per-speaker results or second corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur, 42 training and 41 test speakers; 298 normal-speech speakers | Read sentences | – | standard |
| M02 Training-only supervision | Transcripts for training | Transcript labels | – | standard |
| M03 Training and adaptation | SAT initialised with normal speech mapped into the murmur model by constrained MLLR, optionally factorized; MAP update in the thesis | Normal-speech initial model, then retraining or adaptation (20) | – | standard |
| M04 Use-time action | Non-audible murmur | Unvoiced dictation (whisper, murmur) | – | standard |
| M05 Sensors | NAM microphone below the ear | Group's NAM microphone | – | standard |
| M06 Processing and decoding | MFCC, 3,300 tied-state triphones, 16 Gaussians | HMM recognizer | – | standard |
| M07 Lexicon and LM | 63k-word dictionary, bigram | Large-vocabulary dictation | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | One test set, 95% intervals; baseline iterations scored on test | One held-out test set | – | standard |
| M13 Device and cost | Laboratory NAM microphone | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Originality (Abstract, Sec. 1): transformed normal-speech training data appear in the paper's reference 2 [[3]](#ref-3), 1 of the 22 earlier studies (Appendix), not discussed as a precedent.
- "Approximately 2%" (Abstract): the bars in Fig. 5 give about 1.6 and 1.8 points<!--calc-->.
- "Significant improvements" (Sec. 5.2): the Sec. 4.1 interval nearly touches the baseline's; the factorized gain lies inside overlapping intervals.
- Best variant omitted: the thesis's MAP variant (about 71.2%, Fig. 19 there) is absent from the ICASSP paper and carries no interval, so its 0.6-point lead over 70.6% is unsupported<!--calc-->.
- Unseen triphones as "one of the major factors" (Sec. 5.2) and scarce murmur data as the limit of SAT (Abstract; Sec. 3.2): asserted; neither unseen states nor the amount of murmur data is varied.
- Baseline: the 68.8% is the best SAT iteration on the test data (thesis Sec. 6.2, Fig. 17), favouring the baseline.

## What the field needs next

- M03: the same schedule with untransformed normal speech and with a parallel-data regression as in [[3]](#ref-3).
- M03 and M01: murmur from 5, 10 and 42 training speakers, to see whether the gain grows as murmur data shrink.
- M12: speaker-disjoint split, iterations fixed on held-out speakers, paired per-speaker test.

## Questions for the authors

- Do the 41 test speakers overlap the 42 training speakers?
- How many utterances per test speaker served for adaptation, with transcripts or not, and are they disjoint from the scored ones?
- How many SAT iterations were run for each proposed variant, and on which data were they chosen?
- Why is Jou et al. 2004 not discussed as a precedent?

## Appendix: literature search

Target first public 2011-02 (the first author's master's thesis, which reports these experiments plus a MAP variant; ICASSP 2011-05; three collection records merged). Standing at first public uses the thesis MAP bar (Fig. 19 there); the ICASSP subset is given beside it. Prior: first public before 2010-08; [concurrent]: 2010-08 to 2011-08; [later]: after 2011-08. Standing compares the target's Fig. 5 bars (read from the figure) with Sec. 5.1 of [[2]](#ref-2).

- M03, normal-speech-model-transfer-to-unvoiced-or-body-conducted-input (topic table). Inclusion rule: recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal-speech models by retraining, MAP- or MLLR-family adaptation or SAT, or train on target-mode data alone; design compared is how normal-speech data enter the target-mode model; conversion without a recognizer, enhancement and feature-normalization front ends, EMG recognizers and reviews excluded; versions of one study count once. Counts: slot-filled 1,526 unique studies; keyword matches 155 unique studies (177 entries), every entry dated and decided; known items Tatara 2002, Itoh 2001 (design from its abstract) and the target's reference 7 (IEEE TASLP, early access 2009-12, prior). Prior: 22 unique studies. Normal-speech initial model then retraining or adaptation 20 of 22 (keyword-match tier, unique studies); target-mode or target-channel data only 2 of 22; SAT 3 of 22; normal-speech training data transformed into the target domain and retrained 1 of 22 [[3]](#ref-3); normal-to-target mapping estimated without parallel recordings as the SAT transform itself 0 of 22. [concurrent]: 1 unique study. [later]: 130 entries, none reporting multi-speaker murmur dictation. Excluded before 2011-08: 12 entries. Whole-collection main-text search for pseudo-whisper or pseudo-murmur, transformed, converted or simulated normal speech, and synthetic whisper terms together with whisper, murmur or conducted-sensor terms: 31 records, 5 first public before 2010-08, of which only the two records of [[3]](#ref-3) share the design. Read: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6) (abstract and SAT chapter), [[7]](#ref-7) (abstract). Known-item recall 0.83 (5 of 6 seeds; Tatara 2002 missed).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Babani, D., Toda, T., Saruwatari, H., Shikano, K. “Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2011)*, 2011, 5224-5227. doi:[10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535). Target; the first author's NAIST master's thesis of 2011-02-02 reports these experiments plus a MAP variant. [wiki: icassp2011-babani-transformed-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2011-babani-transformed-nam-sat/article.md) [wiki: naist-babani-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-babani-nam-sat/article.md) [wiki: oa-W2270281106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2270281106/article.md)
2. <a id="ref-2"></a>Toda, T., Nakamura, K., Nagai, T., Kaino, T., Nakajima, Y., Shikano, K. “Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone.” *Proc. INTERSPEECH 2009*, 2009, 632-635. doi:[10.21437/Interspeech.2009-224](https://doi.org/10.21437/Interspeech.2009-224). Prior; same group; cited by the target as its conventional SAT; 72.58% averaged over 58 speakers. [wiki: doi-10.21437-interspeech.2009-224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2009-224/article.md) [wiki: isca-toda09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda09_interspeech/article.md)
3. <a id="ref-3"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; cited by the target as a throat-microphone example; Broadcast News data transformed into simulated throat-microphone features for retraining; FSA-SAT. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
4. <a id="ref-4"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; same group; cited by the target; iterative MLLR from normal-speech models. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
5. <a id="ref-5"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; whisper model trained on whispered speech only. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
6. <a id="ref-6"></a>Nagai, T. “Accuracy Improvement of Acoustic Models for Non-Audible Murmur Recognition.” *Master's thesis NAIST-IS-MT0751084, Nara Institute of Science and Technology*, 2009. <https://naist.repo.nii.ac.jp/record/7147/files/R006649.pdf> Prior; same group; SAT with NAM data of other speakers. [wiki: naist-msc2009-nagai-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2009-nagai-nam-sat/article.md)
7. <a id="ref-7"></a>Ghaffarzadegan, S., Boril, H., Hansen, J. H. L. “Model and Feature Based Compensation for Whispered Speech Recognition.” *Proc. INTERSPEECH 2014*, 2014, 2420-2424. doi:[10.21437/Interspeech.2014-232](https://doi.org/10.21437/Interspeech.2014-232). Pseudo-whisper generated from neutral speech for recognizer adaptation. [later] [wiki: isca-ghaffarzadegan14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghaffarzadegan14_interspeech/article.md)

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
- [`components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](../../components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv): M03 topic "normal-speech-model-transfer-to-unvoiced-or-body-conducted-input", every candidate paper with its decision (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Improvement to a NAM-captured whisper-to-speech system](../improvement-to-a-nam-captured-whisper-to-speech-system/) (2010). First whisper-to-speech converter with face input and a longer F0 window (F0 error 10.90% to 9.15% on one speaker); the face gain is small and its listening test is not significant.
- [Predicting F0 and voicing from NAM-captured whispered speech](../predicting-f0-and-voicing-from-nam-captured-whispered-speech/) (2008). No comparable prior figure: 6.8% vs 9.2% voicing error against the authors' re-run baseline, one speaker, split unstated; a trained voicing classifier, but the F0 gain is mostly on training data.
- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
