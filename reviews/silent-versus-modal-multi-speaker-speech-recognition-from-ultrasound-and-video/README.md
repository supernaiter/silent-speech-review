# Silent versus modal multi-speaker speech recognition from ultrasound and video

Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. · Interspeech 2021 · 2021 · [doi:10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23) · [arXiv:2103.00333](https://arxiv.org/abs/2103.00333)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Modal read prompts, all 82 speakers | Overt speech |  | ● Standard (Silent speech is never used for training.) |
| M02 Teacher signal | Audio force-aligned phone labels for a visual bottleneck | Audio-derived labels |  | ● Standard (49 phone classes from modal audio alignment.) |
| M03 Train / calibrate | SAT with fMLLR; unsupervised adaptation on each test set | (f)MLLR or speaker adaptive training, of 13 earlier adaptation studies | 9 of 13 | ● Standard (Adapted and scored on the same test set.) |
| M04 Use-time act | Modal-trained decoder tested on silent and modal, prompt-matched | Overt-only training tested on silent, of 11 earlier overt-to-silent studies | 5 of 11 | ▲ Ahead (First sentence-level test beyond 8 speakers (Appendix).) |
| M05 Sensing | Midsagittal ultrasound about 80 fps plus lip video | Ultrasound imaging |  | ● Standard (TaL corpus hardware.) |
| M06 Decoding | Phone-supervised CNN bottleneck, Kaldi TDNN | DNN-HMM, of 6 ultrasound recognizers from 2016 on | 4 of 6 | ● Standard (DNN-HMM usual by 2016-2019; GMM-HMM 10 of 16 over all earlier years.) |
| M07 Runtime aids | In-domain bigram LM on a prompt superset | – |  | ● Standard (Prompt superset contains every test sentence.) |
| M08 Output | Word sequence | Text |  | ● Standard (Scored by WER.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline corpus study.) |
| M10 Correction | None | None |  | – Not applicable (Offline corpus study.) |
| M11 Eval reference | Prompt text, matched across modes | Prompt or transcript text |  | ● Standard (Same sentences read silently and aloud.) |
| M12 Evaluation | WER on seen speakers; no repeated runs | WER |  | ● Standard (No speaker held out; no seeds or tests.) |
| M13 Hardware & limits | Offline, laboratory probe | Laboratory setup |  | – Not applicable (No deployment claim.) |

</details>

## Verdict

At publication this was the first word error rate for silent sentences decoded by one recognizer trained on modal speech of 82 speakers, 70.21% silent against 39.79% modal on prompt-matched TaL80 sets [[1]](#ref-1), with no earlier result on a comparable task (Appendix); today the best silent-sentence recognition result on this corpus is 47.15% silent against 26.87% voiced, on a filtered 1,179-utterance test set [[2]](#ref-2) [later]. The modal-to-silent test is ahead by scale: none of the 11 earlier studies that apply an overt-trained decoder to silent speech tests sentence recognition with more than 8 speakers (Appendix). Adaptation is standard: (f)MLLR or speaker adaptive training is used in 9 of 13 earlier adaptation studies (Appendix), and unsupervised adaptation dates from 2014 [[3]](#ref-3). The unsupervised-adaptation claim rests on 0.37- to 1.96-point TaL80 gains on the adapted test set with no repeated runs, while modal WER rises. Every test speaker was seen in training (Sec. 3.1).

## Against the field, component by component

### M04 Use-time action: modal training, silent test

**Usual approach:** of 11 earlier studies that test an overt-trained decoder on silent speech, across ultrasound, EMG, video and ECoG, 4 use it as a baseline beside silent-trained models and 5 train on overt speech only (Appendix). The paper takes overt-only training to 82 speakers and prompt-matched sentences (Sec. 3.1).

**State of the art:** in 2023, 47.15% silent and 26.87% voiced WER on TaL80 with voiced-only training and fMLLR, on 1,179 filtered test utterances, with the best LM weight chosen at decoding [[2]](#ref-2) [later]; that is 23.06 points below this paper's 70.21% on a different test set<!--calc-->.

The closest prior sentence design used 8 EMG speakers, 50 sentences per session and a 108-word test vocabulary [[4]](#ref-4); the largest prior cohort classified 10 digits from video with 53 participants (8.3-point drop from normal to silent) and 10 phrases with 39 (8.5 points) [[5]](#ref-5); the ultrasound precedents had 4 speakers with isolated words [[6]](#ref-6) and 2 speakers [[7]](#ref-7). The authors note the single-speaker past (Sec. 1). The same group's corpus paper, three months earlier, discarded the silent prompts [[8]](#ref-8) [concurrent]; TaL speech reconstruction [[9]](#ref-9) [concurrent] and one-speaker EMG [[10]](#ref-10) [concurrent] showed the same drop. Verdict: ahead under the first-demonstration rule, by scale and task, not accuracy: a 70.21% silent WER is a measured gap, not a usable recognizer.

### M03 Training and adaptation: fMLLR and unsupervised adaptation

**Usual approach:** (f)MLLR or speaker adaptive training in an HMM recognizer, 9 of 13 earlier adaptation studies on non-acoustic signals (Appendix), as in [[11]](#ref-11); the paper follows it (Sec. 3.3).

**State of the art:** in 2023, fMLLR lowered TaL80 silent WER from 62.60 to 47.15, 24.7% relative [[2]](#ref-2) [later]<!--calc-->. Here fMLLR takes it from 77.79 to 70.21, 9.7% relative (Table 1)<!--calc-->.

Wand and Schultz adapted on separate confidence-weighted sentences and reported a paired t-test as WER fell from 34.9% to 30.2% [[3]](#ref-3). This paper adapts all parameters on each test set and scores that same set (Sec. 3.3), with no weighting, stopping rule or test, and holds out no speaker, where Wang and Hahm held out each of 5 [[11]](#ref-11). Verdict: standard, on a weaker protocol than the 2014 prior.

### M06 Processing: ultrasound recognizer

**Usual approach:** DNN-HMM at the target's time, in 4 of 6 ultrasound recognizers from 2016 on (Appendix), such as a Silent Speech Challenge system at 6.17% WER [[12]](#ref-12); the paper's Kaldi TDNN follows it, while end-to-end recognition appeared concurrently [[13]](#ref-13) [concurrent].

**State of the art:** for multi-speaker silent sentences, 47.15% WER in 2023 [[2]](#ref-2) [later]; the 6.17% figure is single-speaker (Sec. 1 of the paper) and does not compare. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Modal read prompts, all 82 speakers | Overt speech | – | standard |
| M02 Training-only supervision | Audio force-aligned phone labels for a visual bottleneck | Audio-derived labels | – | standard |
| M03 Training and adaptation | SAT with fMLLR; unsupervised adaptation on each test set | (f)MLLR or speaker adaptive training, of 13 earlier adaptation studies (9) | 15.45-point fMLLR gain, TaL80 silent, 2023 [[2]](#ref-2) [later] | standard |
| M04 Use-time action | Modal-trained decoder tested on silent and modal, prompt-matched | Overt-only training tested on silent, of 11 earlier overt-to-silent studies (5) | 47.15% silent WER, filtered TaL80, 2023 [[2]](#ref-2) [later] | ahead |
| M05 Sensors | Midsagittal ultrasound about 80 fps plus lip video | Ultrasound imaging | – | standard |
| M06 Processing and decoding | Phone-supervised CNN bottleneck, Kaldi TDNN | DNN-HMM, of 6 ultrasound recognizers from 2016 on (4) | 47.15% silent WER, TaL80, 2023 [[2]](#ref-2) [later] | standard |
| M07 Lexicon and LM | In-domain bigram LM on a prompt superset | – | – | standard |
| M08 Output | Word sequence | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text, matched across modes | Prompt or transcript text | – | standard |
| M12 Evaluation | WER on seen speakers; no repeated runs | WER | – | standard |
| M13 Device and cost | Offline, laboratory probe | Laboratory setup | – | not applicable |

## Where the claims outrun the evidence

- Training uses all 82 speakers (Sec. 3.1), so the claimed value for speaker-independent recognition (Sec. 4) has no held-out-speaker test behind it.
- The abstract's unsupervised-adaptation gains are 0.37 to 3.36 points (Table 1), on the scored test set, with no repeated runs or significance test, and TaL1 test sets of 106 utterances. Both techniques raise modal WER (fMLLR 39.34 to 39.79; adaptation +2.42 and +1.58 on TaL80), as the authors concede (Sec. 3.3).
- The bigram LM is trained on a superset of the corpus prompts (Sec. 3.3), so it contains every test sentence (Sec. 3.1), as does the LM of [[2]](#ref-2) [later]: absolute WERs are optimistic.
- "Do not directly correlate with WER" rests on r = -0.009 and r = -0.1682 across 81 speakers (Sec. 4) without intervals; per utterance, trajectory distance explains R² 0.060 of the WER difference [[2]](#ref-2) [later], too weak to confirm the authors' missed-target idea (Sec. 4).

## What the field needs next

- M04: a speaker-held-out TaL80 split with prompt-matched silent and modal tests.
- M01: modal-only against mixed modal-silent training at fixed data size, the remedy the authors propose (Sec. 4).
- M03: fMLLR and unsupervised adaptation with adaptation data disjoint from the scored set, and repeated runs.

## Questions for the authors

- How many adaptation epochs, and what stopping rule?
- Which TaL1 sessions form the test sets, and are they excluded from training?
- What is the WER spread across seeds and across the 145 sampled TaL1 utterances?

## Appendix: literature search

Chronology: prior = first public before 2020-08 (the target was first public 2021-02, arXiv v1); [concurrent] = 2020-08 to 2021-08; [later] = after. Versions of one study are merged; same-group papers count as separate studies.

- M04 overt-to-silent-transfer. Inclusion rule: decoders trained only on overt speech and applied to silent, mouthed, inner or imagined speech without retraining, any signal; audible-only baselines inside silent-trained studies count; alignment-only use excluded. Slot-filled 5,595 unique studies; keyword matches 33 unique studies; 11 prior studies included: [[14]](#ref-14), [[15]](#ref-15), [[6]](#ref-6), [[4]](#ref-4), [[16]](#ref-16), [[17]](#ref-17), [[7]](#ref-7), [[18]](#ref-18), [[5]](#ref-5), [[19]](#ref-19), [[20]](#ref-20). Design among the 11: overt-trained model as a baseline beside silent-trained models 4 ([[14]](#ref-14), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5)); overt-only training 5 ([[15]](#ref-15), [[17]](#ref-17), [[7]](#ref-7), [[19]](#ref-19), [[20]](#ref-20)); not resolved 2. Largest prior cohorts: 8 speakers for sentence recognition [[4]](#ref-4); 53 participants for 10-digit classification [[5]](#ref-5); the others are single-speaker, session-level or isolated-word studies. Excluded: [[21]](#ref-21) (vocalized only), [[22]](#ref-22) (trained and tested on mime speech), [[23]](#ref-23) (no silent test); [[24]](#ref-24) is [later]. Concurrent: [[10]](#ref-10), [[9]](#ref-9) (the target's reference 29), [[8]](#ref-8). Read in full: [[6]](#ref-6), [[2]](#ref-2) [later], target. Read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) [concurrent]. Known-item recall 0.67 (2 of 3 seeds; the topic's earlier seed set 1.0, 6 of 6).
- M03 articulatory-recognizer-speaker-adaptation. Inclusion rule: recognizers that decode text or classes from non-acoustic speech signals (EMA, EMG, ultrasound, lip video, neural recordings) with speaker, session or mode adaptation against an unadapted condition; acoustic-only and body-conducted microphone systems, synthesis, phonetics without a recognizer, reviews and full supervised retraining excluded. Slot-filled 1,526 unique studies; keyword matches 48 unique studies; an include or exclude decision on every candidate leaves 13 prior studies (two audio-visual systems with audio input excluded). Design, checked in each method section: (f)MLLR or speaker adaptive training 9, Procrustes matching only 1, domain-adversarial or other speaker adaptation 2, session normalization 1. Read in full: [[3]](#ref-3), [[11]](#ref-11), [[2]](#ref-2) [later], target. Known-item recall 1.0 (4 of 4 seeds).
- M06 ultrasound-tongue-speech-recognition. Inclusion rule: recognition of phones, words or sentences from ultrasound tongue images, with or without lip video, with an error or accuracy score. Slot-filled 7,345 unique studies; keyword matches 38 unique studies; 16 prior studies included, two of them cited by the target and added. Decoders among the 16: GMM-HMM 10, DNN-HMM 4, DTW 1, an external recognizer on synthesized audio 1; among the 6 first public from 2016 on: DNN-HMM 4, GMM-HMM 1, external recognizer 1. Concurrent: [[13]](#ref-13) (end-to-end). Read in full: [[12]](#ref-12), [[2]](#ref-2) [later], target. Read at the matching passage: [[8]](#ref-8) [concurrent]. Known-item recall 1.0 (4 of 4 seeds; the topic's earlier seed set 0.67).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus modal multi-speaker speech recognition from ultrasound and video.” *Proc. Interspeech 2021*, 2021, 641–645. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md)
2. <a id="ref-2"></a>Beeson, R., Richmond, K. “Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video.” *Proc. Interspeech 2023*, 2023, 1149–1153. doi:[10.21437/Interspeech.2023-1966](https://doi.org/10.21437/Interspeech.2023-1966). [later] [wiki: isca-beeson23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23_interspeech/article.md) [wiki: isca-beeson23-articssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23-articssr/article.md) [wiki: doi-10.21437-interspeech.2023-1966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2023-1966/article.md)
3. <a id="ref-3"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189–1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
4. <a id="ref-4"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proceedings of the 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22–31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
5. <a id="ref-5"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
6. <a id="ref-6"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md)
7. <a id="ref-7"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
8. <a id="ref-8"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *IEEE Spoken Language Technology Workshop (SLT)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). [concurrent] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
9. <a id="ref-9"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2021, 35(16), 14402–14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). [concurrent]
10. <a id="ref-10"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
11. <a id="ref-11"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415–2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md) [wiki: isca-wang15g-spkindep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g-spkindep/article.md)
12. <a id="ref-12"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 7130–7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
13. <a id="ref-13"></a>Kimura, N., Su, Z., Saeki, T. “End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge.” *Proc. Interspeech 2020 (Show and Tell)*, 2020. <https://www.isca-archive.org/interspeech_2020/kimura20_interspeech.html> [concurrent] [wiki: isca-kimura20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20_interspeech/article.md)
14. <a id="ref-14"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
15. <a id="ref-15"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
16. <a id="ref-16"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
17. <a id="ref-17"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
18. <a id="ref-18"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12). doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
19. <a id="ref-19"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
20. <a id="ref-20"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md)
21. <a id="ref-21"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proceedings of the 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001. <https://archive.org/details/DTIC_ADA410037> [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
22. <a id="ref-22"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech recognition using EMG; mime speech recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
23. <a id="ref-23"></a>Tao, F., Busso, C. “Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech.” *Proc. Interspeech 2014*, 2014. <https://www.isca-archive.org/interspeech_2014/tao14_interspeech.pdf> [wiki: isca-tao14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14_interspeech/article.md)
24. <a id="ref-24"></a>Lee, S., Lee, Y., Kim, S., Ko, B., Lee, S. “Towards Neural Decoding of Imagined Speech based on Spoken Speech.” *arXiv preprint*, 2022. arXiv:[2212.02047](https://arxiv.org/abs/2212.02047). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech) [wiki: arxiv-2212.02047](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02047/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation-2026-12-11.md`](evaluation-2026-12-11.md): independent evaluation by a second reviewer
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/articulatory-recognizer-speaker-adaptation.csv`](../../components/M03/articulatory-recognizer-speaker-adaptation.csv): M03 topic "articulatory-recognizer-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 48 pattern match, usual design in 27, 4 read in full)
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M06/ultrasound-tongue-speech-recognition.csv`](../../components/M06/ultrasound-tongue-speech-recognition.csv): M06 topic "ultrasound-tongue-speech-recognition", every candidate paper with its decision (7345 slot-filled, 38 pattern match, usual design in 15, 5 read in full)


## More reviews in Ultrasound & tongue imaging

- [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/) (2021). Age output from tongue ultrasound is new but unproven: the random frame split shares children between training and validation, so speaker identity can explain the gain.
- [Improving Neural Silent Speech Interface Models by Adversarial Training](../improving-neural-silent-speech-interface-models-by-adversarial-training/) (2021). Standard on the adversarial loss: it predates the paper in video-to-speech and its gains are small, with no variance reported; behind on evaluation: no listening test.
- [Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces](../neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces/) (2021). Standard on embedding conditioning (2.4% relative MSE gain on seen speakers); behind on speaker recognition, which never separates speaker from recording session.
- [Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input](../speech-synthesis-from-text-and-ultrasound-tongue-image-based-articulatory-input/) (2021). Text+ultrasound input to DNN-TTS is standard: test MCD falls 0.015-0.229 dB on 8 speakers; BAP, voicing worsen on test, F0 correlation improves; no listening test.
- [TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis](../talnet-voice-reconstruction-from-tongue-and-lip-articulation-with-transfer-learning-from-text-to-spe/) (2021). First multi-speaker tongue-and-lip voice reconstruction on TaL80 (36.5% WER vs 53.5% baseline); the text-to-speech decoder transfer is new, but its gain also needs scheduled sampling.
- [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/) (2021). Frame-wise ultrasound CNN VAD and audio-VAD labels are standard; one-speaker file-split test is behind held-out-speaker VAD work; 85% is 11 points over majority.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
