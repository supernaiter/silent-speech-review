# Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone

Panikos Heracleous, Yoshitaka Nakajima, Akinobu Lee, Hiroshi Saruwatari, Kiyohiro Shikano. Proc. 12th European Signal Processing Conference (EUSIPCO 2004), Vienna, 2004, pp. 329-332. [hdl:10061/7976](https://hdl.handle.net/10061/7976)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences, both modes, speaker-dependent | Read sentences |  | ● Standard (Speaker count not stated.) |
| M02 Teacher signal | Transcripts | Transcripts |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Iterative MLLR from normal-speech HMMs | MLLR from normal-speech HMMs |  | ● Standard (From the group's 2003 murmur work; close-talking comparison adapted with less data.) |
| M04 Use-time act | GMM selection or parallel recognizers | One speaking mode per recognizer | 7 of 5,595 | ▲ Ahead (First system to accept both modes; selection correct on 54 of 54 test utterances, one test set.) |
| M05 Sensing | Stethoscopic NAM microphone, both modes | Group NAM microphone, murmur only | 3 of 7,329 | ● Standard (Noise lead over the close-talking microphone not separable from unequal adaptation.) |
| M06 Decoding | Tied-mixture HMMs, MFCC, Julius | HMM recognizer |  | ● Standard (Unchanged.) |
| M07 Runtime aids | 20k-word dictation | Toolkit language model |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read text | Prompt text |  | ● Standard (Unchanged.) |
| M12 Evaluation | 54-72 test utterances, noise level not stated | Small speaker-dependent tests |  | ● Standard (No per-mode accuracy for the integration test.) |
| M13 Hardware & limits | Skin microphone behind the ear | Skin-contact microphone |  | ● Standard (Unchanged.) |

</details>

## Verdict

Published in September 2004, the paper was the first system to recognize both audible speech and non-audible murmur through one microphone, at 92.1% average word accuracy on 54 test utterances of speaker-dependent 20k-word Japanese dictation [[1]](#ref-1); none of the 7 earlier recognizers of whispered, murmured or body-conducted speech accepted both modes (Appendix), and the only later report of this task, the authors' journal published online in 2006, repeats 92.1% [[2]](#ref-2) [later]. Mode selection (M04) is ahead as a first demonstration, without repetition across speakers or test sets: the GMM selector and the parallel recognizers each pick the right model set for all 54 utterances (Sec. 3.1, Figs. 9-10; Table 3), a design that returned 18<!--calc--> years later as a neural normal/whisper classifier [[3]](#ref-3) [later]. Using the NAM microphone for audible speech (M05) is standard: throat-microphone and earplug recognizers already targeted audible speech in noise [[4]](#ref-4), [[5]](#ref-5), and the claimed 1.0-1.5-point advantage over a close-talking microphone cannot be separated from unequal adaptation (350 against 100 utterances, 4 against 1 iterations, 128 against 32 classes; Sec. 2). The 92.1% is the accuracy of two mode-specific recognizers under error-free selection, and every result is speaker-dependent (Sec. 4).

## Against the field, component by component

### M04 Use-time action: audible speech and murmur in one system

**Usual approach:** all 7 earlier recognizers handle one speaking mode per system (Appendix), including the group's murmur recognizers [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) and the closest design, Tatara et al. [[9]](#ref-9), whose normal and whispered models were chosen per experiment; their normal model recognized whispered speech at 27% against 74% for the whispered model (Table 3 there). The paper chooses the mode per utterance, by two GMMs or by the higher-scoring of two parallel hypotheses (Sec. 3.1-3.2).

**State of the art:** 92.1% average word accuracy, 2004 [[1]](#ref-1), repeated in the group's journal (online 2006), whose single combined model set reaches 91.4% (Sec. 6.3 there) [[2]](#ref-2) [later].

No earlier record in any signal, and none of the 6 [concurrent] recognizers, accepts both modes in one system (Appendix). The two selectors are two methods on one test set of speaker-dependent models (Sec. 4), not a repetition across speakers; zero errors in 54 trials still allows a selection error rate of up to 5.4%<!--calc--> at 95% confidence, and the GMM training data are not given (Sec. 3.1). Why selection matters appears only later: murmur models score 4.7% on the audible test utterances and 90.4% on the murmur ones (Sec. 6.1 there) [[2]](#ref-2) [later]. Later air-microphone descendants are a normal/whisper classifier at 96.7% (Sec. 5.2) [[3]](#ref-3) and one recognizer fine-tuned on both modes [[10]](#ref-10).

### M05 Sensors: NAM microphone for audible speech

**Usual approach:** of the 5 earlier recognizers with a body-conducted sensor, 2 recognized audible speech in noise, with a throat microphone beside a standard microphone [[4]](#ref-4), extended in [[11]](#ref-11) [concurrent], or with an earplug [[5]](#ref-5); 3 were the group's murmur-only systems (Appendix). The paper uses the NAM microphone alone, against a close-talking microphone (Table 2).

**State of the art:** no later study measures audible dictation through a NAM microphone; the group's journal (online 2006) reprints the table (Table 3 there) [[2]](#ref-2) [later], so the 2004 values stand.

In quiet the NAM microphone is 0.6<!--calc--> points below the close-talking one (93.8% against 94.4%), which the authors attribute to body transmission (Sec. 2); with TV news and music it leads by 1.5 and 1.0 points<!--calc--> (Table 2). In word errors, the close-talking error grows from 5.6% to 8.3% under TV news, 48% relative, the NAM error from 6.2% to 6.8%, 10% relative<!--calc-->. The sides are not matched: NAM models are adapted with 350 utterances, 128 regression classes and 4 MLLR iterations, close-talking models with 100 utterances, 32 classes and one iteration (Sec. 2). Verdict standard: conducted sensors for audible speech in noise predate the paper (Appendix), and the noise lead cannot be separated from the unequal adaptation (Sec. 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, both modes, speaker-dependent | Read sentences | – | standard |
| M02 Training-only supervision | Transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Iterative MLLR from normal-speech HMMs | MLLR from normal-speech HMMs | – | standard |
| M04 Use-time action | GMM selection or parallel recognizers | One speaking mode per recognizer (7) | 92.1% average, repeated 2006 [[2]](#ref-2) | ahead |
| M05 Sensors | Stethoscopic NAM microphone, both modes | Group NAM microphone, murmur only (3) | – | standard |
| M06 Processing and decoding | Tied-mixture HMMs, MFCC, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | 20k-word dictation | Toolkit language model | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read text | Prompt text | – | standard |
| M12 Evaluation | 54-72 test utterances, noise level not stated | Small speaker-dependent tests | – | standard |
| M13 Device and cost | Skin microphone behind the ear | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- "Especially, in noisy environments this is a very important advantage" (Sec. 2): a 1.0-1.5-point lead on 72 utterances over three conditions (Table 1), with unequal adaptation, does not show it; "the decreases is not significant" (Sec. 2) has no test behind it.
- The abstract credits 92.1% to integration, but with error-free selection it is the mode-specific recognizers' average and no per-mode accuracy is given (Sec. 3.1-3.2); the later 90.4% for murmur [[2]](#ref-2) [later] puts audible speech near 93.5% if the average is per utterance<!--calc-->.
- The audible test set is described in the same words as the murmur tests of Sec. 1 and of [[8]](#ref-8), "72 NAM utterances" in quiet, music and TV news (Sec. 2, Table 1), so it is unclear whether these are new audible recordings.
- The paper cites no whisper-recognition work (References), although Tatara et al. had measured the mode-mismatch cost [[9]](#ref-9).

## What the field needs next

- M04: selection on unseen speakers and with switches inside a session, reporting selection errors and per-mode accuracy, against one model trained on both modes, which the group's combined set came within 0.7<!--calc--> points of [[2]](#ref-2).
- M05: NAM and close-talking channels recorded at once and adapted with the same utterances, iterations and classes, at stated noise levels.

## Questions for the authors

- How many speakers recorded the adaptation, test and integration data?
- What were the noise levels, and how were the 72 test utterances divided among conditions?

## Appendix: literature search

Population (both topics): speech recognizers whose test input is a skin-, bone- or tissue-conducted acoustic sensor in any speaking mode, or an acoustic recording of whisper or murmur, merged by real title, plus every work the target cites; 67 candidates, every one decided. Dated at the target's first public month, 2004-09: prior = before 2004-03, [concurrent] = 2004-03 to 2005-03. Graciarena 2003 [[4]](#ref-4), Strand 2003 [[5]](#ref-5) and Itoh 2001 have no record in the collection and are decided on the citing papers' descriptions [[12]](#ref-12) [later].

- M04 audible-and-murmur-mode-integration. Inclusion rule: the population above, classified by whether one system accepts audible and unvoiced input at test and decides between them; recognizing each mode in separate experiments does not count. Slot-filled 5,595 unique studies; pattern match 39 candidates in the topic table, extended to 67 with later whisper recognizers, normal/whisper detection and classification works, and references 3 to 7 of the target. Prior: 7 included (one mode per system 6; separate normal and whispered models chosen per test 1; both modes in one system 0), 8 excluded (enhancement, classification without a recognizer, EMG, and the target's method, corpus and toolkit references). [concurrent]: 6 included, all one mode; 2 excluded. [later]: 27 included (both modes with a mode decision 2, one recognizer for both modes without a decision 4, one mode at test or per test 20, not classified 1); 15 excluded; 1 date unresolved, excluded. Main-text keyword scan for normal, audible or voiced speech beside whisper, murmur, silent, mouthed or unvoiced speech, and for speaking-mode detection or classification, over every record dated 2005 or earlier or undated, any signal: 207 records with hits; all 16 prior-era hits decided, none with the same design. Known-item recall 1.0 (2 of 2 recognizers the target cites). Read: [[9]](#ref-9), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10).
- M05 body-conducted-sensor-speech-recognition. Inclusion rule: the dated population above, restricted to the 5 prior recognizers with a body-conducted sensor, classified by the speaking mode recognized through the sensor and whether a standard microphone is combined. Slot-filled 7,329 unique studies; pattern match 82 candidates in the topic table. Prior: murmur through the NAM microphone 3; audible speech in noise through a throat microphone beside a standard microphone or an earplug 2; audible speech through a NAM microphone 0. Known-item recall 1.0 (2 of 2 body-conducted recognizers the target cites). Read: [[11]](#ref-11) [concurrent], [[8]](#ref-8), [[12]](#ref-12), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. 12th European Signal Processing Conference (EUSIPCO 2004)*, 2004, 329-332. <https://hdl.handle.net/10061/7976> Target. EUSIPCO 2004, Vienna, 6-10 September 2004; no DOI registered. [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)
2. <a id="ref-2"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Later; same group; published online 27 September 2006 in Volume 2007; repeats the integration results and adds a combined model set. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md) [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md)
3. <a id="ref-3"></a>Rekimoto, J. “DualVoice: Speech Interaction that Discriminates between Normal and Whispered Voice Input.” *Proc. ACM Symposium on User Interface Software and Technology (UIST 2022)*, 2022, 1-10. doi:[10.1145/3526113.3545685](https://doi.org/10.1145/3526113.3545685). arXiv:[2208.10499](https://arxiv.org/abs/2208.10499). Later; normal/whisper classifier in front of a whisper recognizer. [later] [wiki: arxiv-2208.10499](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.10499/article.md) [wiki: doi-10.1145-3526113.3545685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3526113.3545685/article.md)
4. <a id="ref-4"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; throat microphone combined with a standard microphone for normal speech in noise; described in its 2004 follow-up.
5. <a id="ref-5"></a>Strand, O. M., Holter, T., Egeberg, A., Stensby, S. “On the Feasibility of ASR in Extreme Noise Using the PARAT Earplug Communication Terminal.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 315-320. doi:[10.1109/ASRU.2003.1318460](https://doi.org/10.1109/ASRU.2003.1318460). Prior; in-ear earplug sensor for normal speech in extreme noise; no copy in the collection.
6. <a id="ref-6"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, V-708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; target ref. [1]; murmur-only recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md)
7. <a id="ref-7"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 2601-2604. doi:[10.21437/Eurospeech.2003-717](https://doi.org/10.21437/Eurospeech.2003-717). Prior; same group; murmur-only recognizer, separate paper from the ICASSP 2003 report. [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
8. <a id="ref-8"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; target ref. [2]; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
9. <a id="ref-9"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; separate normal and whispered models with a cross-mode test. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
10. <a id="ref-10"></a>Farhadipour, A., Asadi, H., Dellwo, V. “Leveraging Self-Supervised Models for Automatic Whispered Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2407.21211](https://arxiv.org/abs/2407.21211). Later; one recognizer fine-tuned on whispered and normal speech. [later] [wiki: arxiv-2407.21211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21211/article.md)
11. <a id="ref-11"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 809-812. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Concurrent; extends the 2003 throat-microphone letter. [concurrent] [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
12. <a id="ref-12"></a>Heracleous, P., Nakajima, Y., Shikano, K. “Tissue-Conductive Unvoiced Speech Recognition in Clean and Noisy Environments.” *Proc. 10th International Conference Speech and Computer (SPECOM 2005)*, 2005. <https://naist.repo.nii.ac.jp/records/4825> Later; same group; describes throat-microphone and earplug recognizers. [later] [wiki: naist-4825](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4825/article.md) [wiki: naist-specom2005-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-specom2005-nam/article.md) [wiki: oa-W2281035153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2281035153/article.md)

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
- [`components/M04/audible-and-murmur-mode-integration.csv`](../../components/M04/audible-and-murmur-mode-integration.csv): M04 topic "audible-and-murmur-mode-integration", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M05/body-conducted-sensor-speech-recognition.csv`](../../components/M05/body-conducted-sensor-speech-recognition.csv): M05 topic "body-conducted-sensor-speech-recognition", every candidate paper with its decision (7329 slot-filled, 82 pattern match, usual design in 2, 6 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone](../non-audible-murmur-nam-speech-recognition-using-a-stethoscopic-nam-microphone/) (2004). Level with retraining when published (93.5% vs 93.33% word accuracy on murmur dictation, different tests); a second adaptation step (MAP) adds a real gain; noise untested; best today 93.9%.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.
- [Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation](../accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a/) (2003). Below retraining when published (88.62% vs 90.83% word accuracy on murmur dictation) with a sixth of the data; repeating the adaptation pass is the real gain; best today 93.9%.
- [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/) (2003). Skin-contact NAM microphone, murmur mode and HMM re-estimation are standard: one speaker; the noise-immunity claim contradicts the paper's own Table 1.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
