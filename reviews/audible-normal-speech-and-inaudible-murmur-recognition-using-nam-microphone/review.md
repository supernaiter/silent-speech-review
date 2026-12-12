# Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone

Panikos Heracleous, Yoshitaka Nakajima, Akinobu Lee, Hiroshi Saruwatari, Kiyohiro Shikano. Proc. 12th European Signal Processing Conference (EUSIPCO 2004), Vienna, 2004, pp. 329-332. [hdl:10061/7976](https://hdl.handle.net/10061/7976)

## Verdict

Published in September 2004, the paper was the first recognizer to accept both audible speech and non-audible murmur through one microphone, at 92.1% average word accuracy on 54 test utterances of speaker-dependent 20k-word Japanese dictation [[1]](#ref-1); none of the 6 earlier recognizers of whispered, murmured or body-conducted speech accepted both modes (Appendix), and the only later report of this task, the authors' 2006 journal, repeats 92.1% [[2]](#ref-2) [later]. Mode selection (M04) is ahead as a first demonstration: the GMM selector and the parallel recognizers each pick the right model set for all 54 utterances (Table 3), a design that returned 18<!--calc--> years later as a neural normal/whisper classifier [[3]](#ref-3) [later]. Using the NAM microphone for audible speech (M05) is standard: throat-microphone and earplug recognizers already targeted audible speech in noise [[4]](#ref-4), [[5]](#ref-5), and the claimed advantage over a close-talking microphone rests on 1.0-1.5-point leads from models adapted with 3.5<!--calc--> times as many utterances and four times as many iterations and regression classes (Sec. 2). The 92.1% is the accuracy of two mode-specific recognizers under error-free selection, and every result is speaker-dependent (Sec. 4).

## Against the field, component by component

### M04 Use-time action: audible speech and murmur in one system

**Usual approach:** all 6 earlier recognizers handle one speaking mode per system (Appendix), including the group's murmur recognizers [[6]](#ref-6), [[7]](#ref-7) and the closest design, Tatara et al. [[8]](#ref-8), whose normal and whispered models were chosen per experiment; their normal model recognized whispered speech at 27% against 74% for the whispered model (Table 3 there). The paper chooses the mode per utterance, by two GMMs or by the higher-scoring of two parallel hypotheses (Sec. 3.1-3.2).

**State of the art:** 92.1% average word accuracy, 2004 [[1]](#ref-1), repeated in the group's 2006 journal, whose single combined model set reaches 91.4% (Sec. 6.3 there) [[2]](#ref-2) [later].

No earlier record in any signal, and none of the 6 [concurrent] recognizers, accepts both modes in one system (Appendix). The verdict's repetition is two independent selectors without error on the same 54 utterances (Table 3, Figs. 9-10); zero errors in 54 trials still allows a selection error rate of up to 5.6%<!--calc--> at 95% confidence, and the GMM training data are not given (Sec. 3.1). Why selection matters appears only later: murmur models score 4.7% on the audible test utterances and 90.4% on the murmur ones (Sec. 6.1 there) [[2]](#ref-2) [later]. The authors concede, unmeasured, the delay of GMM matching and the cost of two recognizers (Sec. 3.1-3.2). On air microphones the design has two [later] descendants: a normal/whisper classifier at 96.7% (Sec. 5.2) [[3]](#ref-3) and one recognizer fine-tuned on both modes [[9]](#ref-9).

### M05 Sensors: NAM microphone for audible speech

**Usual approach:** of the 4 earlier recognizers with a body-conducted sensor, 2 recognized audible speech in noise with a throat microphone [[4]](#ref-4) or an earplug [[5]](#ref-5) combined with a standard microphone, and 2 were the group's murmur-only systems (Appendix). The paper uses the NAM microphone alone, against a close-talking microphone (Table 2).

**State of the art:** no later study measures audible dictation through a NAM microphone; the 2006 journal reprints the table (Table 3 there) [[2]](#ref-2) [later], so 93.8% in quiet, 93.2% with TV news and 92.9% with music remain the reference.

In quiet the NAM microphone is 0.6<!--calc--> points below the close-talking one (93.8% against 94.4%), which the authors attribute to body transmission (Sec. 2); with TV news and music it leads by 1.5 and 1.0 points<!--calc--> (Table 2). In word errors, the close-talking error grows from 5.6% to 8.3% under TV news, 48% relative, the NAM error from 6.2% to 6.8%, 10% relative<!--calc-->. The sides are not matched: NAM models are adapted with 350 utterances, 128 regression classes and 4 MLLR iterations, close-talking models with 100 utterances, 32 classes and one iteration (Sec. 2). Verdict standard: conducted sensors for audible speech in noise predate the paper (Appendix), and adaptation favours the NAM side on every count (Sec. 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, both modes, speaker-dependent | Read sentences | – | standard |
| M02 Training-only supervision | Transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Iterative MLLR from normal-speech HMMs | MLLR from normal-speech HMMs | – | standard |
| M04 Use-time action | GMM selection or parallel recognizers | One speaking mode per recognizer (6) | 92.1% average, repeated 2006 [[2]](#ref-2) | ahead |
| M05 Sensors | Stethoscopic NAM microphone, both modes | Conducted sensor plus air microphone, audible speech (2) | – | standard |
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
- The abstract credits 92.1% to integration, but with error-free selection it is the mode-specific recognizers' average, and no per-mode accuracy is given (Sec. 3.1-3.2).
- The audible-speech test set is described as "72 NAM utterances" in quiet, music and TV news (Sec. 2, Table 1), the words of the group's 2003 murmur test (Sec. 3 there) [[7]](#ref-7); the paper never states that these are audible utterances.
- The paper cites no whisper-recognition work (References), although Tatara et al. had measured the mode-mismatch cost [[8]](#ref-8).

## What the field needs next

- M04: selection on unseen speakers and with switches inside a session, reporting selection errors and per-mode accuracy, against one model trained on both modes, which the group's combined set came within 0.7<!--calc--> points of [[2]](#ref-2).
- M05: NAM and close-talking channels recorded at once and adapted with the same utterances, iterations and classes, at stated noise levels.

## Questions for the authors

- How many speakers recorded the adaptation, test and integration data?
- What were the noise levels, and how were the 72 test utterances divided among conditions?
- What data trained the GMMs, and were the 54 test utterances excluded?

## Appendix: literature search

Population (both topics): speech recognizers whose test input is a skin-, bone- or tissue-conducted acoustic sensor in any speaking mode, or an acoustic recording of whisper or murmur, merged by real title, plus every work the target cites; 66 candidates, every one decided. Dated at the target's first public month, 2004-09: prior = before 2004-03, [concurrent] = 2004-03 to 2005-03. Graciarena 2003 [[4]](#ref-4), Strand 2003 [[5]](#ref-5) and Itoh 2001 have no record in the collection and are decided on the citing papers' descriptions [[10]](#ref-10) [later].

- M04 audible-and-murmur-mode-integration. Inclusion rule: the population above, classified by whether one system accepts audible and unvoiced input at test and decides between them; recognizing each mode in separate experiments does not count. Slot-filled 5,595 unique studies; pattern match 39 candidates in the topic table, extended to 66 with later whisper recognizers, normal/whisper detection and classification works, and references 3 to 7 of the target. Prior: 6 included (one mode per system 5; separate normal and whispered models chosen per test 1; both modes in one system 0), 8 excluded (enhancement, classification without a recognizer, EMG, and the target's method, corpus and toolkit references). [concurrent]: 6 included, all one mode; 2 excluded. [later]: 27 included (both modes with a mode decision 2, one recognizer for both modes without a decision 4, one mode at test or per test 20, not classified 1); 15 excluded; 1 date unresolved, excluded. Main-text keyword scan for normal, audible or voiced speech beside whisper, murmur, silent, mouthed or unvoiced speech, and for speaking-mode detection or classification, over every record dated 2005 or earlier or undated, any signal: 207 records with hits; all 16 prior-era hits decided, none with the same design. Known-item recall 1.0 (2 of 2 recognizers the target cites). Read: [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9).
- M05 body-conducted-sensor-speech-recognition. Inclusion rule: the dated population above, restricted to the 4 prior recognizers with a body-conducted sensor, classified by the speaking mode recognized through the sensor and whether a standard microphone is combined. Slot-filled 7,329 unique studies; pattern match 82 candidates in the topic table. Prior: murmur through the NAM microphone 2; audible speech in noise through a throat microphone or earplug combined with a standard microphone 2; audible speech through a NAM microphone 0. Known-item recall 1.0 (2 of 2 body-conducted recognizers the target cites). Read: [[7]](#ref-7), [[10]](#ref-10), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. 12th European Signal Processing Conference (EUSIPCO 2004)*, 2004, 329-332. <https://hdl.handle.net/10061/7976> Target. EUSIPCO 2004, Vienna, 6-10 September 2004; no DOI registered. [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)
2. <a id="ref-2"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Later; same group; repeats the integration results and adds a combined model set. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md) [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md)
3. <a id="ref-3"></a>Rekimoto, J. “DualVoice: Speech Interaction that Discriminates between Normal and Whispered Voice Input.” *Proc. ACM Symposium on User Interface Software and Technology (UIST 2022)*, 2022, 1-10. doi:[10.1145/3526113.3545685](https://doi.org/10.1145/3526113.3545685). arXiv:[2208.10499](https://arxiv.org/abs/2208.10499). Later; normal/whisper classifier in front of a whisper recognizer. [later] [wiki: arxiv-2208.10499](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.10499/article.md) [wiki: doi-10.1145-3526113.3545685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3526113.3545685/article.md)
4. <a id="ref-4"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; throat microphone with a standard microphone for normal speech in noise.
5. <a id="ref-5"></a>Strand, O. M., Holter, T., Egeberg, A., Stensby, S. “On the Feasibility of ASR in Extreme Noise Using the PARAT Earplug Communication Terminal.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 315-320. doi:[10.1109/ASRU.2003.1318460](https://doi.org/10.1109/ASRU.2003.1318460). Prior; earplug sensor for normal speech in extreme noise.
6. <a id="ref-6"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, V-708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; target ref. [1]; murmur-only recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
7. <a id="ref-7"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; target ref. [2]; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
8. <a id="ref-8"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; separate normal and whispered models with a cross-mode test. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
9. <a id="ref-9"></a>Farhadipour, A., Asadi, H., Dellwo, V. “Leveraging Self-Supervised Models for Automatic Whispered Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2407.21211](https://arxiv.org/abs/2407.21211). Later; one recognizer fine-tuned on whispered and normal speech. [later] [wiki: arxiv-2407.21211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21211/article.md)
10. <a id="ref-10"></a>Heracleous, P., Nakajima, Y., Shikano, K. “Tissue-Conductive Unvoiced Speech Recognition in Clean and Noisy Environments.” *Proc. 10th International Conference Speech and Computer (SPECOM 2005)*, 2005. <https://naist.repo.nii.ac.jp/records/4825> Later; same group; describes throat-microphone and earplug recognizers. [later] [wiki: naist-4825](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4825/article.md) [wiki: naist-specom2005-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-specom2005-nam/article.md) [wiki: oa-W2281035153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2281035153/article.md)
