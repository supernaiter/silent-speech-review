# Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor

Panikos Heracleous, Tomomi Kaino, Hiroshi Saruwatari, Kiyohiro Shikano. EURASIP Journal on Advances in Signal Processing, Volume 2007, Article ID 94068 (published online September 2006). [doi:10.1155/2007/94068](https://doi.org/10.1155/2007/94068)

## Verdict

When it appeared in September 2006, the paper's 93.9% word accuracy on 20k-word Japanese murmur dictation (one male speaker, 48 test utterances, silicon NAM microphone) [[1]](#ref-1) was level with the best, because it is the same experiment the authors reported in October 2005 [[2]](#ref-2); it stood 0.4 points above their stethoscopic 93.5% on 24 test utterances [[3]](#ref-3)<!--calc-->, and no later recognizer in the Appendix population beats it under this condition. All three changed components are standard: the silicon sensor (M05) and the two best ways of switching between audible speech and murmur (M04) were published in 2004-2005 [[4]](#ref-4), [[5]](#ref-5), and the one new design, training on Lombard murmur (M03), is shown on one speaker with four times the data of its control. The strongest overreach is the abstract's claim of noise robustness: the paper's own live-noise test drops from 83.7% to 53.3% at 60 dBA, a 36% relative loss<!--calc-->. Every experiment uses one speaker, as the authors concede (Sec. 7).

## Against the field, component by component

### M03 Training: Lombard-condition training

**Usual approach:** 15 of 18 earlier recognizers of body-conducted or unvoiced speech train or adapt on speech recorded in quiet and 2 add noise digitally [[6]](#ref-6), [[7]](#ref-7); none trains on speech produced while the talker hears noise (Appendix). The group's Lombard paper had proposed "adaptation of clean acoustic models to several Lombard conditions" only as future work [[8]](#ref-8); this paper trains on Lombard murmur.

**State of the art:** no later recognizer in the population trains on Lombard murmur (Appendix); in 2011 NAM training moved to clean data from many speakers, tested on 41 speakers [[9]](#ref-9) [later].

The common multi-level model averages 74.9% over the 50, 60 and 70 dBA Lombard tests, against a mean of 67.8% for the matched models of Table 2<!--calc-->. The sides are not matched: the common model trains on four sets of 50 utterances, each matched model on one. The authors concede the gain "has the same effect" as more adaptation data (Sec. 4.2), and at 70 dBA the common model is below the matched one (69.9% against 72.9%, Fig. 14, Table 2). Verdict standard: new in the population, but shown once, on one speaker and 24 test utterances per level.

### M04 Use-time action: audible speech and murmur in one recognizer

**Usual approach:** 17 of 18 earlier recognizers accept one speaking mode (Appendix); the exception is the group's EUSIPCO 2004 system, which already selects between audible and murmur models with a GMM or runs two recognizers in parallel, both at 92.1% [[5]](#ref-5).

**State of the art:** 92.1% average word accuracy over audible and murmur test utterances, 2004 [[5]](#ref-5).

The paper repeats both methods at 92.1% (Sec. 6.1-6.2) and adds a combined model set at 91.4% (Sec. 6.3), 0.7 points lower<!--calc--> on 24 murmur and 30 audible test utterances from unnamed speakers. The authors note that it depends on the ratio of audible to murmur training data (Sec. 6.3). Verdict standard.

### M05 Sensors: soft-silicone NAM microphone

**Usual approach:** 11 of 16 earlier body-conducted recognizers use the group's NAM microphone behind the ear, 5 stethoscopic and 6 soft-silicone; 4 use a throat microphone [[10]](#ref-10), [[7]](#ref-7) and 1 an earplug (Appendix). The silicone sensor and its gain over the stethoscopic type date from September 2005 [[4]](#ref-4).

**State of the art:** 93.9%, 2005 [[2]](#ref-2), the result this paper repeats.

On one speaker and the same 350 adaptation and 48 test utterances, the silicon sensor reaches 93.9% against 88.9% for the stethoscope (Sec. 3.1), 45% fewer word errors<!--calc-->: a matched comparison, but one speaker. Superimposed noise leaves accuracy near clean levels (Sec. 3.1), live noise does not (Sec. 3.2), which the authors attribute to the Lombard reflex (Sec. 4). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur sentences, one speaker per experiment | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Sentence transcripts, supervised adaptation | Transcript labels | – | standard |
| M03 Training and adaptation | Iterative MLLR+MAP; Lombard-level and common models | Training in quiet only (15 of 18) (15) | – | standard |
| M04 Use-time action | GMM, parallel or combined audible and murmur models | One speaking mode (17 of 18) (17) | 92.1% average, audible plus murmur [[5]](#ref-5) | standard |
| M05 Sensors | Silicone and stethoscopic NAM microphones | Group NAM microphone (11 of 16) (11) | 93.9%, SD 20k murmur dictation [[2]](#ref-2) | standard |
| M06 Processing and decoding | Tied-mixture HMMs (3,000 states), MFCC, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | 20k vocabulary, newspaper trigram | Toolkit language model | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read sentence text, study-collected | Prompt text | – | standard |
| M12 Evaluation | 24-48 test utterances, live noise, no repeated runs | Small speaker-dependent tests | – | standard |
| M13 Device and cost | Skin microphone behind the ear | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Noise robustness (Abstract). With noise played in the room, office noise gives 68.4% at 50 dBA and 46.5% at 60 dBA, and the four-noise average falls from 83.7% to 53.3% (Sec. 3.2). The authors' caveat that this needs further investigation (Sec. 3.2) is missing from the abstract. Superimposed noise omits the talker's reaction to noise, which Sec. 4 shows to be the main loss.
- Audible speech through the NAM microphone (Table 3). The NAM model is adapted with 350 utterances, four MLLR iterations and 128 classes; the close-talking model with 100 utterances, one iteration and 32 classes, tuned "after several experiments" with no held-out set named (Sec. 5). The 1.5- and 1.0-point leads under TV news and music<!--calc--> compare unequal adaptation on 72 utterances with no stated split by condition.
- Inconsistency (Sec. 4). The clean 50-utterance model scores 67.3% in Sec. 4.1 and 82.7% in Sec. 4.2.
- Repeated results. The 93.9% and 88.9% results, the live-noise numbers and the GMM and parallel results appeared in 2004-2005 [[2]](#ref-2), [[5]](#ref-5), unmarked as such.

## What the field needs next

- M03: Lombard-condition training on several speakers, with a matched-model control given the same number of training utterances.
- M05: murmur recorded at once through NAM and close-talking microphones under calibrated live noise, with equal adaptation.
- M04: mode switching within a session, on unseen speakers.

## Questions for the authors

- Which speakers recorded the integration test set of Sec. 6 and the audible-speech test of Sec. 5?
- Did speaker or test set change between Sec. 4.1 and Sec. 4.2?
- What does a matched Lombard model score with as many training utterances as the common model?

## Appendix: literature search

Population (all topics): 41 candidate studies after merging versions by real title, every one decided; 18 prior recognizers included (16 with a body-conducted sensor), 1 [concurrent], 12 [later], 10 excluded (enhancement, conversion, speaker recognition, mode classification, a one-page abstract, a compiling thesis, and EMG mime recognition as a non-acoustic signal). Prior = first public before 2006-03 (target published online 2006-09); [concurrent] = 2006-03 to 2007-03. Graciarena 2003 [[6]](#ref-6), Itoh 2001 and Strand 2003 have no record in the collection and are decided on the citing papers' descriptions. Inclusion rule for the population: speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor in any speaking mode, or an acoustic recording of whisper or murmur, plus every recognizer the target cites.

- M05 murmur-dictation-body-conducted-sensor-type. Inclusion rule: the population above, body-conducted sensors only, classified by sensor. Slot-filled 7,329 unique studies; pattern match 41 candidates; prior 16: soft-silicone NAM 6, stethoscopic NAM 5, throat microphone 2, throat with standard microphone 2, earplug 1. Read: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[11]](#ref-11), [[9]](#ref-9).
- M04 audible-and-murmur-mode-integration. Inclusion rule: the population above, classified by whether one system accepts audible and unvoiced input at test. Slot-filled 5,595; pattern match 41; prior 18: one mode 17, both modes 1 [[5]](#ref-5). Main-text keyword scan for audible or normal speech beside murmur or whisper over the collection, every prior hit decided. Read: [[5]](#ref-5).
- M03 lombard-condition-training-for-murmur-recognition. Inclusion rule: the population above, classified by the speaking condition of the training data. Slot-filled 1,526; pattern match 41; prior 18: quiet only 15, digitally added noise 2, not described 1, Lombard speech 0. Main-text keyword scan for "Lombard" over the collection, every prior hit decided. Read: [[8]](#ref-8), [[12]](#ref-12), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor.bib](unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor.bib).

1. <a id="ref-1"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Target. Published online 27 September 2006 in Volume 2007. [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md) [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same group; first report of the 93.9% silicon-NAM result repeated in the target. [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
3. <a id="ref-3"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; 93.5% stethoscopic NAM dictation. [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
4. <a id="ref-4"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Remodeling of the Sensor for Non-Audible Murmur (NAM).” *Proc. INTERSPEECH 2005*, 2005, 389-392. doi:[10.21437/Interspeech.2005-215](https://doi.org/10.21437/Interspeech.2005-215). Soft-silicone NAM microphones with recognition results. [wiki: doi-10.21437-interspeech.2005-215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2005-215/article.md) [wiki: isca-nakajima05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima05_interspeech/article.md)
5. <a id="ref-5"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. EUSIPCO 2004*, 2004. <https://naist.repo.nii.ac.jp/records/4544> Same group; GMM and parallel integration of audible speech and murmur. [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)
6. <a id="ref-6"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; decided on its description in [[7]](#ref-7) and the target reference list.
7. <a id="ref-7"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Prior; throat plus standard microphone in noise. [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
8. <a id="ref-8"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Investigating the Role of the Lombard Reflex in Non-Audible Murmur (NAM) Recognition.” *Proc. INTERSPEECH 2005*, 2005, 2649-2652. doi:[10.21437/Interspeech.2005-251](https://doi.org/10.21437/Interspeech.2005-251). Same group; Lombard murmur used for testing only. [wiki: isca-heracleous05b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05b_interspeech/article.md)
9. <a id="ref-9"></a>Babani, D., Toda, T., Saruwatari, H., Shikano, K. “Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data.” *Proc. IEEE ICASSP 2011*, 2011, 5224-5227. doi:[10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535). Later; multi-speaker NAM recognition. [later] [wiki: icassp2011-babani-transformed-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2011-babani-transformed-nam-sat/article.md) [wiki: oa-W2270281106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2270281106/article.md) [wiki: naist-babani-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-babani-nam-sat/article.md)
10. <a id="ref-10"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; throat-microphone soft whisper recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
11. <a id="ref-11"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Same group; 93.3% stethoscopic NAM dictation; Japanese 2004 and English 2006 versions merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)
12. <a id="ref-12"></a>Takenae, K. “Non-Audible Murmur (NAM) Recognition in Noisy Environments.” *Master's thesis NAIST-IS-MT0351077, Nara Institute of Science and Technology*, 2005. <https://naist.repo.nii.ac.jp/record/5876/files/2005_1006.pdf> Same laboratory; NAM versus close-talking microphone in noise. [wiki: naist-msc2005-takenae-nam-noise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2005-takenae-nam-noise/article.md)
