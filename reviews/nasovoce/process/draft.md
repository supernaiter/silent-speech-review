# NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction

Rekimoto, J., Nishimura, Y., Yang, B. · CHI '26 · 2026 · [DOI](https://doi.org/10.1145/3772318.3791397) · [arXiv:2603.10324](https://arxiv.org/abs/2603.10324)

## Verdict

At first public (March 2026) the headline had no shared measure with earlier whisper wearables, and has none today (Appendix): about 14% whispered word error rate (WER) at 0 dB SNR (Fig. 7; off-the-shelf Whisper Large-v2, not fine-tuned, four speakers, noise mixed into the microphone only) [[1]](#ref-1) stands beside mostly below 10% WER for an in-ear earbud with noise played at about 80 dB(A), one speaker [[2]](#ref-2), and around 90% word accuracy for a non-audible murmur (NAM) microphone with television news playing, one speaker [[3]](#ref-3). Both changed components are standard: the nose-pad microphone plus vibration sensor (M05) follows a 2018 nose-pad sensor [[4]](#ref-4) and the dual-input enhancer before a frozen recognizer (M06) follows fusion for recognition [[5]](#ref-5), refuting the §2 claim that no prior work fused the two for recognition. Neither is ahead: worn sensors recognized whisper by 2004 [[6]](#ref-6), and the fusion gain is measured against the raw microphone (§5.1). The evaluation (M12) is behind the best comparable work and undoes the §5.1 conclusion of reliable whispered recognition under noise, because the vibration channel never sees the noise (Eq. 1). In mild noise fusion costs accuracy: whispered WER rises from about 4.5% to 7% at 20 dB SNR (Fig. 7).

## Against the field, component by component

### M05 Sensors: conducted sensor site and whispered input

**Usual approach:** Of 123 studies pairing a conducted sensor with an air microphone (Appendix), 71 place it on the neck and 23 at the ear, and 82 name whispered or murmured input; none names a nose pad, though the paper concedes a 2018 nose-pad vibration sensor on glasses [[4]](#ref-4) (§2).

**State of the art:** None of the whispered studies read shares the paper's protocol (Appendix). The closest, an in-ear earbud with noise played in the room, keeps whispered WER mostly below 10% [[2]](#ref-2) (2025).

A throat microphone recognized soft whisper at 32.9% WER after adaptation, quiet room [[6]](#ref-6), and a NAM microphone held around 90% word accuracy on 20K-word dictation with noise in the room [[3]](#ref-3), against the §1 claim that throat or skull sensors miss whisper; the authors expect the pair to work on the throat too (§6). With one site measured, the nose pad is a form factor, not a shown advantage. Verdict: standard.

### M06 Processing: fusion of air and conducted channels

**Usual approach:** Of 68 studies feeding both channels into one model (Appendix), 42 name recognition and 32 enhancement or conversion; the paper takes the enhancement branch.

**State of the art:** With noise added to the air microphone only at 0 dB SNR, a standard plus throat microphone cut WER from 95.6% to 52.6% in 2004, 45% relative<!--calc--> [[5]](#ref-5); the paper's normal-speech WER at 0 dB falls from about 29% to 17.5% (Fig. 7), about 40% relative<!--calc-->: a similar gain, the lower level owed to the recognizer.

The 2015 murmur study trained each single channel its own model on the same data [[7]](#ref-7). Here the enhancer, trained on 104 hours (§4.1), is compared with raw single channels (Secs. 5.1-5.3), so the gain mixes fusion with enhancement; under the strongest noise the raw vibration channel beats the fused output on PESQ and STOI (§5.2). Verdict: standard.

### M12 Evaluation: noise protocol

**Usual approach:** Of the same 123 studies, 44 name noise physically present while recording and 15 noise added digitally (Appendix).

**State of the art:** Noise played at the ear, whispered WER per level up to about 80 dB(A) [[2]](#ref-2) (2025).

Because noise reaches only the microphone (Eq. 1, Fig. 6), the flat vibration-channel WER and the floor under the fused output are set by the test design. Conducted sensors do pick up loud noise [[5]](#ref-5), [[3]](#ref-3); the authors concede whispered enhancement degrades considerably under noise (§6). Verdict: behind the best comparable work: three earlier whisper or murmur wearables measured recognition with noise in the room [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), one of them the authors' own mask.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read English corpus text | Recorded speech production | – | standard |
| M02 Training-only supervision | Clean mic audio target; frozen-recognizer distillation | Paired clean-audio target | – | standard |
| M03 Training and adaptation | Pooled 45 speakers, 104 h; noise mixed -10 to 10 dB | Pooled training with simulated noise | – | standard |
| M04 Use-time action | Normal and whispered speech | Overt or whispered speech | – | standard |
| M05 Sensors | Mic plus vibration sensor on nose pad | Conducted sensor on the neck (71) | – | standard |
| M06 Processing and decoding | Dual-input enhancer before recognizer | Two-channel fusion for recognition (42) | 0 dB SNR, noise on air mic only: WER 95.6% to 52.6% with throat mic [[5]](#ref-5) (2004) | standard |
| M07 Lexicon and LM | Off-the-shelf Whisper Large-v2, frozen | Recognizer with lexicon or language model | – | standard |
| M08 Output | Enhanced audio and recognized text | Audio or text | – | standard |
| M09 Confirmation | Not described | None | – | not applicable |
| M10 Correction | Not described | None | – | not applicable |
| M11 Reference construction | Clean references stated; test transcripts not | Corpus transcripts as references | – | not reported |
| M12 Evaluation | Digital noise on mic only; field tests qualitative | Noise physically present (44) | Whispered WER mostly below 10%, noise played up to 80 dB(A) [[2]](#ref-2) (2025) | behind |
| M13 Device and cost | Glasses prototype, not streaming | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- "Reliably recognize whispered speech even under noisy conditions" (§5.1) rests on digital noise with no point values, dispersion or test (Fig. 7).
- The §5.4 summary of higher accuracy than the microphone "under diverse noise conditions" contradicts Fig. 7 at 20 and 10 dB SNR for whisper.
- The nasal bridge is said to beat earphones and neckbands (§7); neither is measured.
- The MUSHRA gain (68.7 versus 37.6 at 0 dB, Fig. 9) is over the noisy microphone, not an enhanced one.

## What the field needs next

- M12: whispered WER with noise played around the wearer, beside an in-ear earbud [[2]](#ref-2) on the same speakers.
- M05: nose, throat and ear canal on the same speakers.
- M06: microphone-only and vibration-only enhancers trained on the same 104 hours.

## Questions for the authors

- How do the 1,000 items relate to the 800 test utterances, and how many were whispered?
- Do the dB labels in Figs. 7 to 9 denote SNR or noise level?
- Which sentences form the test set, and how was the checkpoint selected?

## Appendix: literature search

Target first public 2026-03 (arXiv 2603.10324 v1); prior means first public before 2025-09, [concurrent] 2025-09 to 2026-09. Target values are read from the plotted points of Fig. 7 (to about half a point); those of [[8]](#ref-8) from its Fig. 14. Standing compares the target with the whispered or murmur studies read below; none shares its speakers, vocabulary, recognizer and noise protocol. Of the topic studies first public after 2026-03, none reports whispered recognition from a worn conducted sensor.

- M05, body-conducted-sensor-with-air-microphone. Inclusion rule: speech studies that record a skin-, bone- or tissue-conducted sensor from the talker together with an air microphone; design compared is the body site and whether whispered or murmured input is used; sensors only named in related work still match (upper bound); versions count once. Counts: slot-filled 7,329 unique studies for M05; keyword matches 123 unique studies (134 entries). Designs: body site neck 71, ear 23, face 20 (slot-filled); whispered or murmured input 82, neck or throat 61, ear 38, nose pad or nasal bridge 0 (keyword matches, main text). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 0.83 (5 of 6 seeds).
- M06, air-and-body-conducted-channel-fusion. Inclusion rule: speech studies that feed an air-microphone channel and a conducted channel from the same talker into one model or feature mapping; voice-activity-only use counts by keyword only; versions count once. Counts: slot-filled 7,345 unique studies for M06; keyword matches 68 unique studies (72 entries). Designs (keyword matches, main text): whispered or murmured wording 43, recognition 42, enhancement or conversion 32, deep-network fusion 23. Read in full: [[5]](#ref-5), [[7]](#ref-7). Known-item recall 0.75 (3 of 4 seeds).
- M12, body-conducted-sensor-noise-test-protocol. Inclusion rule: the M05 population; design compared is whether quantitative noise tests expose the conducted sensor to the noise or add noise digitally to the air channel only; a paper naming both is counted under each; qualitative field recordings do not count. Counts: slot-filled 6,960 unique studies for M12; keyword matches 123 unique studies. Designs (keyword matches, main text): noise physically present 44, statistical test or dispersion named 37, noise added digitally 15. Read in full: [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 0.75 (3 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [nasovoce.bib](nasovoce.bib).

1. <a id="ref-1"></a>Rekimoto, J., Nishimura, Y., Yang, B. “NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction.” *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*, 2026. doi:[10.1145/3772318.3791397](https://doi.org/10.1145/3772318.3791397). arXiv:[2603.10324](https://arxiv.org/abs/2603.10324). Target. Read as arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nasovoce) [wiki: arxiv-2603.10324](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.10324/article.md)
2. <a id="ref-2"></a>Fukumoto, M. “Whisphone: Whispering Input Earbuds.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.01636](https://doi.org/10.48550/arXiv.2501.01636). arXiv:[2501.01636](https://arxiv.org/abs/2501.01636). Prior; closest whispered result for M05; state of the art for M12. [wiki: arxiv-2501.01636](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.01636/article.md)
3. <a id="ref-3"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1–8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Prior; deciding prior for M05 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md)
4. <a id="ref-4"></a>Cordourier Maruri, H. A., Lopez-Meyer, P., Huang, J., Beltman, W. M., Nachman, L., Lu, H. “V-Speech: Noise-Robust Speech Capturing Glasses Using Vibration Sensors.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2018, 2(4), 180. doi:[10.1145/3287058](https://doi.org/10.1145/3287058). Prior; nose-pad vibration sensor conceded by the target (Sec. 2); characterised as the target describes it.
5. <a id="ref-5"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Prior; deciding prior for M06 and M12; state of the art for M06. [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
7. <a id="ref-7"></a>Tajiri, Y., Tanaka, K., Toda, T., Neubig, G., Sakti, S., Nakamura, S. “Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments.” *Proc. INTERSPEECH 2015*, 2015, 2769–2773. doi:[10.21437/Interspeech.2015-583](https://doi.org/10.21437/Interspeech.2015-583). Prior; deciding prior for M06 and M12. [wiki: doi-10.21437-interspeech.2015-583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-583/article.md)
8. <a id="ref-8"></a>Hiraki, H., Kanazawa, S., Miura, T., Yoshida, M., Mochimaru, M., Rekimoto, J. “WhisperMask: A Noise Suppressive Mask-Type Microphone for Whisper Speech.” *Proceedings of the Augmented Humans International Conference (AHs 2024)*, 2024. doi:[10.1145/3652920.3652925](https://doi.org/10.1145/3652920.3652925). arXiv:[2408.12500](https://arxiv.org/abs/2408.12500). Prior; same senior author as the target; deciding prior for M12. [wiki: arxiv-2408.12500](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.12500/article.md)
