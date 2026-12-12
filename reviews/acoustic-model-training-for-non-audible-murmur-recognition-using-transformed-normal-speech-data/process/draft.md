# Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data

Denis Babani, Tomoki Toda, Hiroshi Saruwatari, Kiyohiro Shikano. Proc. IEEE ICASSP 2011, pp. 5224-5227, 2011. [doi:10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535)

## Verdict

At publication the best system reached about 70.6% word accuracy [[1]](#ref-1) on Japanese murmur dictation by 41 test speakers (63k-word dictionary, bigram), 1.8 points above its own conventional speaker adaptive training (SAT) at 68.8% (Fig. 5); the closest earlier figure, 72.58% for conventional SAT over 58 speakers [[2]](#ref-2), used another protocol (trigram, six-fold cross-validation), so there is no shared measure, and no later study reports this task<!--calc-->. The one changed component, how normal speech enters the murmur model (M03), is standard: retraining on normal-speech data transformed into the target domain goes back to Jou et al. [[3]](#ref-3), cited only as a throat-microphone example (Sec. 1). New among the 21 earlier studies (Appendix) is only the estimator: the mapping is learned without parallel recordings, inside SAT, and covers speaking style as well as channel; its gain, on one corpus, has 95% intervals that barely separate (Fig. 5). The factorized style transforms add about 0.2 points inside overlapping intervals, a gain the authors call slight (Sec. 5.2)<!--calc-->. The explanation offered, that 1,115 triphones unseen in murmur data finally get updated (Sec. 5.2), is untested: no control passes untransformed normal speech through the same schedule.

## Against the field, component by component

### M03 Training: normal-speech data mapped into the murmur model

**Usual approach:** 19 of 21 earlier recognizers of whispered, murmured or body-conducted speech start from a normal-speech model and retrain or adapt it with target-mode data (Appendix), such as iterative MLLR [[4]](#ref-4); 2 of 21 train on target-mode data alone [[5]](#ref-5). 3 of 21 use SAT, among them the group's canonical model trained on murmur of other speakers [[2]](#ref-2), [[6]](#ref-6), this paper's baseline. 1 of 21 transforms normal-speech training data into the target domain: Jou et al. map Broadcast News features by phone-wise regression into simulated throat-microphone features and retrain [[3]](#ref-3). The paper instead learns the mapping as constrained MLLR transforms against the murmur canonical model and uses 84.4 hours of mapped normal speech (298 speakers) to initialise SAT on 15.5 hours of murmur (42 speakers, Table 1).

**State of the art:** No later study reports multi-speaker murmur dictation, so about 70.6% (2011) is the latest value; conventional SAT reached 72.58% over 58 speakers in 2009 with a trigram model and six-fold cross-validation [[2]](#ref-2), conditions the paper says differ from its own (Sec. 5.1, footnote). The idea returned for whisper as pseudo-whisper generated from neutral speech [[7]](#ref-7) [later].

Jou et al. estimated their regression on simultaneous close-talking and throat recordings of normal speech, so it changed the channel only [[3]](#ref-3). Babani et al. need no parallel data and let the transforms absorb the change from voiced speech to murmur too; none of the 21 earlier studies estimates such a mapping without parallel recordings or inside SAT (Appendix). The paper credits murmur-to-speech conversion instead (Sec. 1).

From 68.8% to about 70.4% (Sec. 4.1 variant) and 70.6% (factorized) is a 5 to 6% relative cut in word errors<!--calc-->; intervals of about 0.7 points put the Sec. 4.1 variant just clear of the baseline and the two variants on top of each other (Fig. 5).

The authors report that joint updating with both data pulls the model towards normal speech and lowers murmur accuracy (Fig. 4, Sec. 4.3), and say the mapping is imperfect. The final models are thus conventional SAT on murmur from another starting point, and neither untransformed normal speech in the same schedule nor the group's pooled multi-style training [[2]](#ref-2) is compared.

Verdict: standard. A 2004 idea with a better-founded estimator, its benefit resting on one test set with near-touching intervals.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur, 42 training and 41 test speakers; 298 normal-speech speakers | Read sentences | – | standard |
| M02 Training-only supervision | Transcripts for training | Transcript labels | – | standard |
| M03 Training and adaptation | SAT initialised with normal speech mapped into the murmur model by constrained MLLR, optionally factorized | Normal-speech initial model, then retraining or adaptation (19) | – | standard |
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

- Originality (Abstract, Sec. 1): transformed normal-speech training data for a body-conducted recognizer appear in the paper's reference 2 [[3]](#ref-3), 1 of the 21 earlier studies (Appendix), not discussed as a precedent.
- "Approximately 2%" (Abstract): the bars in Fig. 5 give about 1.6 and 1.8 points<!--calc-->.
- "Significant improvements" (Sec. 5.2): the Sec. 4.1 interval nearly touches the baseline's; the factorized gain lies inside overlapping intervals.
- Unseen triphones as "one of the major factors" (Sec. 5.2): asserted, not measured.
- Baseline: the 68.8% is the best of several SAT iterations scored on the test data (thesis Sec. 6.2, Fig. 17), which favours the baseline; the best system still sits below the 72.58% of 2009 under the other protocol [[2]](#ref-2).
- Motivation (Abstract; Sec. 3.2): SAT is said to be limited by scarce murmur data, yet no experiment varies that amount.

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

Target first public 2011-02 (the first author's master's thesis reporting the same experiments; ICASSP 2011-05; three collection records merged). Prior: first public before 2010-08; [concurrent]: 2010-08 to 2011-08; [later]: after 2011-08. Standing compares the target's Fig. 5 bars (read from the figure) with Sec. 5.1 of [[2]](#ref-2).

- M03, normal-speech-model-transfer-to-unvoiced-or-body-conducted-input (topic table, appended). Inclusion rule: recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal-speech models by retraining, MAP- or MLLR-family adaptation or SAT, or train on target-mode data alone; design compared is how normal-speech data enter the target-mode model; conversion without a recognizer, enhancement and feature-normalization front ends, EMG recognizers and reviews excluded; versions of one study count once. Counts: slot-filled 1,526 unique studies; keyword matches 155 unique studies (177 entries), every entry dated and decided; known items Tatara 2002, Itoh 2001 (design from its abstract) and the target's reference 7 (IEEE TASLP 2010, [concurrent]). Prior: 21 unique studies. Normal-speech initial model then retraining or adaptation 19 of 21 (keyword-match tier, unique studies); target-mode or target-channel data only 2 of 21; SAT 3 of 21; normal-speech training data transformed into the target domain and retrained 1 of 21 [[3]](#ref-3); such a transform estimated without parallel recordings or inside SAT 0 of 21. [concurrent]: 2 unique studies. Excluded before 2011-08: 12 entries. Whole-collection main-text search for pseudo-whisper or pseudo-murmur, transformed, converted or simulated normal speech, and synthetic whisper terms together with whisper, murmur or conducted-sensor terms: 31 records, 5 first public before 2010-08, of which only the two records of [[3]](#ref-3) share the design. Read: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6) (abstract and SAT chapter), [[7]](#ref-7) (abstract). Known-item recall 0.83 (5 of 6 seeds; Tatara 2002 missed).

## References

Numbered by first citation. BibTeX in the same order and keys: [acoustic-model-training-for-non-audible-murmur-recognition-using-transformed-normal-speech-data.bib](acoustic-model-training-for-non-audible-murmur-recognition-using-transformed-normal-speech-data.bib).

1. <a id="ref-1"></a>Babani, D., Toda, T., Saruwatari, H., Shikano, K. “Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2011)*, 2011, 5224-5227. doi:[10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535). Target; the same experiments are reported in the first author's NAIST master's thesis of 2011-02-02. [wiki: icassp2011-babani-transformed-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2011-babani-transformed-nam-sat/article.md) [wiki: naist-babani-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-babani-nam-sat/article.md) [wiki: oa-W2270281106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2270281106/article.md)
2. <a id="ref-2"></a>Toda, T., Nakamura, K., Nagai, T., Kaino, T., Nakajima, Y., Shikano, K. “Technologies for Processing Body-Conducted Speech Detected with Non-Audible Murmur Microphone.” *Proc. INTERSPEECH 2009*, 2009, 632-635. doi:[10.21437/Interspeech.2009-224](https://doi.org/10.21437/Interspeech.2009-224). Prior; same group; cited by the target as its conventional SAT; 72.58% averaged over 58 speakers. [wiki: doi-10.21437-interspeech.2009-224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2009-224/article.md) [wiki: isca-toda09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda09_interspeech/article.md)
3. <a id="ref-3"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; cited by the target as a throat-microphone example; Broadcast News data transformed into simulated throat-microphone features for retraining; FSA-SAT. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
4. <a id="ref-4"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; same group; cited by the target; iterative MLLR from normal-speech models. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
5. <a id="ref-5"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; whisper model trained on whispered speech only. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
6. <a id="ref-6"></a>Nagai, T. “Accuracy Improvement of Acoustic Models for Non-Audible Murmur Recognition.” *Master's thesis NAIST-IS-MT0751084, Nara Institute of Science and Technology*, 2009. <https://naist.repo.nii.ac.jp/record/7147/files/R006649.pdf> Prior; same group; SAT with NAM data of other speakers. [wiki: naist-msc2009-nagai-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2009-nagai-nam-sat/article.md)
7. <a id="ref-7"></a>Ghaffarzadegan, S., Boril, H., Hansen, J. H. L. “Model and Feature Based Compensation for Whispered Speech Recognition.” *Proc. INTERSPEECH 2014*, 2014, 2420-2424. doi:[10.21437/Interspeech.2014-232](https://doi.org/10.21437/Interspeech.2014-232). Later; pseudo-whisper generated from neutral speech for recognizer adaptation. [later] [wiki: isca-ghaffarzadegan14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghaffarzadegan14_interspeech/article.md)
