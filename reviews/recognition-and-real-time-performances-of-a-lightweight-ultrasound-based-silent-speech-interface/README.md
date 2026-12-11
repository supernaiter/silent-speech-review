# Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model

Cai, Denby, Roussel, Dreyfus, Crevier-Buchman. Proc. Interspeech 2011, 1005–1008. [doi:10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 2 , 3 4 2   T I M I T   s e n t e n c e s ,   s i l e n t ,   o n e   s p e a k e r | Read sentences, one speaker |  | ● Standard (Phonetically balanced training text chosen so standard test corpora apply.) |
| M02 Teacher signal | P r o m p t   t e x t   o n l y ,   n o   a u d i o | Audio-aligned labels |  | ✕ Not reported (How the phone HMMs were bootstrapped without audio is not stated.) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t ,   m u l t i - s e s s i o n | Speaker-dependent |  | ● Standard (Interactive re-calibration between sessions from the group's earlier work.) |
| M04 Use-time act | S i l e n t   a r t i c u l a t i o n | Silent tests (EMG, ultrasound) |  | ● Standard (Training and WSJ0 test silent; Gigaword test mode not stated.) |
| M05 Sensing | H e l m e t   u l t r a s o u n d   +   i n f r a r e d   l i p   v i d e o ,   6 0   f p s | Group's 2010 helmet [@florescu2010silent] |  | ● Standard (Rates and resolutions unchanged; helmet weight not given.) |
| M06 Decoding | 3 0 + 3 0   D C T   v s   P C A ,   t r i p h o n e s | Of 7 prior ultrasound studies with text: PCA | 7 of 7 | ● Standard (DCT gain 5.1-8.5 points against a PCA basis from random frames; 3 prior without text.) |
| M07 Runtime aids | 5 k   b i g r a m ;   2 0 k   b i -   a n d   t r i g r a m | Of 29 prior: n-gram over 101-108 test words | 9 of 29 | ▲ Ahead (First silent sentence decoding at 5k and 20k words without acoustic input; closed vocabularies.) |
| M08 Output | W o r d   s e q u e n c e | Word or phone sequence |  | ● Standard (Synthesis from the text is proposed, not tested.) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline evaluation.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | 1 0 0   o f   3 3 0   W S J 0 ;   2 0 0   G i g a w o r d | Held-out read sentences |  | ● Standard (Selection criterion for the WSJ0 subset not stated.) |
| M12 Evaluation | W o r d s   c o r r e c t ,   o n e   s p e a k e r | WER, one or few speakers |  | ● Standard (Words correct omits 17 insertions (82.6% accuracy); does not change the comparison.) |
| M13 Hardware & limits | J u l i u s   0 . 4 2 - 0 . 6 6   r e a l   t i m e ,   d e c o d i n g   o n l y | Of 29 prior: no speed reported | 29 of 29 | ● Standard (Julius was built for real time; only decoding timed, hardware unstated.) |

</details>

## Verdict

At publication this was the first recognizer of silently articulated sentences, from articulator signals without acoustic input, to decode with a 5,000-word vocabulary: 84.16% of words correct on 100 WSJ0 sentences (Table 4) [[1]](#ref-1), 17.4% WER in a later rescoring [[2]](#ref-2) [later]; the best earlier silent result, 19.04% WER, averaged two EMG speakers whose test sessions were in training and decoded 108 words with a trigram of test perplexity 24.24 [[3]](#ref-3), and on the archived test the WER is now 6.17% [[4]](#ref-4) [later]. The language model (M07) carries the result and is ahead as a first demonstration: none of 29 earlier non-acoustic recognizers decoded more than 2,569 words or scored silent articulation above 108 (Appendix), and a task bigram instead of a word loop adds 35.6 points (Table 1)<!--calc-->. The DCT (M06) is standard, a common lip-reading front end [[5]](#ref-5), and its 5.1 to 8.5-point gain (Tables 1, 4)<!--calc--> is measured against a PCA basis from 500 random frames (Sec. 4.1). The real-time claim (M13) is standard: Julius (ref. 8) was built for real-time large-vocabulary decoding, Table 5 times only that step, and the group's concurrent online test needed seconds per short utterance [[6]](#ref-6) [concurrent]. The paper's "accuracy" ignores insertions: with 17 among 1,023 words, word accuracy is 82.6% [[2]](#ref-2)<!--calc-->.

## Against the field, component by component

### M07 Lexicon and language model: 5k and 20k n-grams on silent articulation

**Usual approach:** Of 29 earlier non-acoustic recognizers, 10 score words in sentences: 9 surface EMG systems decode the 101 to 108 words of their test sets [[7]](#ref-7), [[3]](#ref-3) (one also 2,102 words, audible test), and the group's 2009 thesis used a 2,271-word loop (56.9%, as cited in [[8]](#ref-8)). Its ultrasound phone recognizers used word loops of at most 2,569 words and ruled out a general language model [[9]](#ref-9).

**State of the art:** On the archived data, a DNN-HMM with autoencoder features and the same bigram reached 6.17% WER in 2019 [[4]](#ref-4) [later]; one speaker, closed vocabulary.

Outside the setting, with acoustic or voiced input, are murmur-microphone dictation at 93.9% word accuracy with 20k words [[10]](#ref-10) and lip reading of voiced speech with 10,400 words [[11]](#ref-11). Silent EMG stood at 19.04% and 54.52% WER [[12]](#ref-12) with other sensors, speakers and test sets, so no ranking is matched; the capability is new: 46 times the earlier silent vocabulary<!--calc-->. It repeats on both test corpora and feature sets (69.05% to 86.07%, Tables 1, 4), and a later GMM-HMM on the archive gave the same 17.4% [[2]](#ref-2). The language model does most of the work: a word loop gives 43.50% and 12.06% (Table 1), and a less task-specific bigram raises later triphone and DNN systems from 12.71% to 17.40% and from 6.45% to 11.44% WER [[2]](#ref-2); no perplexity or LM weight is reported (Sec. 5.1). Verdict: ahead.

### M06 Processing: DCT against PCA image features

**Usual approach:** Of 10 earlier ultrasound feature studies, all from this group, the 7 with text use PCA (EigenTongues, EigenLips) and none the DCT (Appendix); in lip reading the DCT was a common front end [[5]](#ref-5), [[11]](#ref-11).

**State of the art:** On the archived test, autoencoder features gave 6.24% against 6.45% for DCT at this paper's 30 coefficients per stream (6.17% at 60) in 2019 [[4]](#ref-4) [later], about two words of 1,023<!--calc-->.

The HMM size was tuned on PCA (Secs. 5.1, 5.2), but the PCA basis uses random frames where the group's concurrent paper selects a phonetically balanced subset [[8]](#ref-8) [concurrent]. "About 5%" (Sec. 5.2) is the WSJ0 gain; on Gigaword it is 7.86 and 8.54 points<!--calc-->. Verdict: standard.

### M13 Device and runtime: real-time factor

**Usual approach:** None of the 29 earlier recognizers reports a decoding time or latency (Appendix), though Julius, the paper's ref. 8, offered real-time large-vocabulary decoding in 2001.

**State of the art:** An intracortical prosthesis decoded silent attempted speech online at 24.7% WER with 125,000 words in 2023 [[13]](#ref-13) [later].

Julius runs at 0.42 to 0.66 of real time against 0.56 to 26.22 for HTK (Table 5), on unstated hardware, without capture or features; the concurrent ICPhS paper states its PC and reports 83% at 0.90 [[8]](#ref-8). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 2,342 TIMIT sentences, silent, one speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Prompt text only, no audio | Audio-aligned labels | – | not reported |
| M03 Training and adaptation | Speaker-dependent, multi-session | Speaker-dependent | – | standard |
| M04 Use-time action | Silent articulation | Silent tests (EMG, ultrasound) | – | standard |
| M05 Sensors | Helmet ultrasound + infrared lip video, 60 fps | Group's 2010 helmet [[14]](#ref-14) | – | standard |
| M06 Processing and decoding | 30+30 DCT vs PCA, triphones | Of 7 prior ultrasound studies with text: PCA (7) | 6.24% WER at 30 coefficients [[4]](#ref-4) | standard |
| M07 Lexicon and LM | 5k bigram; 20k bi- and trigram | Of 29 prior: n-gram over 101-108 test words (9) | 6.17% WER, same test [[4]](#ref-4) | ahead |
| M08 Output | Word sequence | Word or phone sequence | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | 100 of 330 WSJ0; 200 Gigaword | Held-out read sentences | – | standard |
| M12 Evaluation | Words correct, one speaker | WER, one or few speakers | – | standard |
| M13 Device and cost | Julius 0.42-0.66 real time, decoding only | Of 29 prior: no speed reported (29) | 24.7% WER online, 125k words [[13]](#ref-13) | standard |

## Where the claims outrun the evidence

- "Recognition Accuracy" (Tables 1, 4) is words correct; the archived output gives 862 of 1,023 (84.26%, not 84.16%) and 17.4% WER [[2]](#ref-2).
- Phone scores (Table 4) come from word decoding (Sec. 5.1), not free phone decoding as in [[9]](#ref-9); its caption names only WSJ0, yet it holds Gigaword rows.
- Julius accuracy is only "similar" (Sec. 5.4); the HTK speed-up hypothesis is untested (Sec. 5.3).
- Every test word is in the vocabulary: Gigaword sentences were selected for it, and the 100 "short" WSJ0 sentences have no stated criterion (Section 3).
- Synthesis from the recognized text (Sec. 6) is untested; results are for one speaker (Secs. 3, 6).

## What the field needs next

- M07: WER with insertions and perplexity; the closed vocabulary understates WER, as [[2]](#ref-2) notes, and a 65,000-word model on the archive gave 20.5% [[15]](#ref-15) [later].
- M13: time capture, features and decoding together, online, on stated hardware.
- M06: DCT against a phonetically balanced PCA basis on a second speaker.

## Questions for the authors

- How were the HMMs initialised without audio (Secs. 2, 3)?
- How were the 100 WSJ0 sentences chosen, and was the Gigaword set also articulated silently?
- On what hardware was Table 5 measured?

## Appendix: literature search

- M07, articulatory-signal-recognizer-vocabulary-and-language-model. Inclusion rule: recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound with or without lip video, surface EMG, EMA, permanent-magnet sensing, EPG, EEG, ECoG and intracortical recordings, the boundary used in the review of [[9]](#ref-9)) and report a recognition score, classified by scoring unit, decoding vocabulary and the language constraint named in the main text; recognizers taking an acoustic signal at test (murmur and tissue-conducted microphones, audio-visual recognition with audio), lip-video-only recognizers, synthesis without a recognizer, acquisition, phonetic and perception studies and reviews excluded; versions and repeat reports of one experiment merged; dated against 2011-08 (prior before 2011-02, [concurrent] 2011-02 to 2012-02). Counts: 119 slot-filled; 287 candidate studies including the target (pattern match plus a neural-modality title search, every one with a decision): 29 prior included, 26 prior excluded, 7 [concurrent] included, 5 [concurrent] excluded, 219 later. Usual design: n-gram decoding of 101 to 108 test-set words, 9 of 29 (all EMG, 8 naming the language model); the 2009 thesis (ref. 7, no source text) is the 10th word-scored study; 6 further ultrasound studies by the target group (5 phone-scored with a word network or loop of at most 2,569 words, 1 isolated-word); 2 neural word classifiers over small closed sets. Largest prior vocabularies: 2,569 words (vocalized ultrasound, phones scored), 2,102 (EMG, the audible-test systems of Sec. 5.1 of [[3]](#ref-3)), 1,817 (EMA and EPG, vocalized); silent articulation at most 108. Decoders the target cites: its refs. 3 to 6 included, the 2007 ICPhS report merged with the Interspeech 2007 experiment; its acquisition paper and Eigentongue mapping excluded. Read in full: [[3]](#ref-3), [[12]](#ref-12), [[9]](#ref-9), [[7]](#ref-7), [[10]](#ref-10) (prior); [[2]](#ref-2), [[4]](#ref-4), [[15]](#ref-15) (state of the art). Known-item recall 1.0 (7 seeds).
- M06, ultrasound-tongue-image-features. Inclusion rule: studies that compress ultrasound tongue images, with or without lip images, into feature vectors for recognition, synthesis or mapping; contour-only tracking, raw-image models without a feature stage and reviews excluded; versions and repeat reports once. Counts: 7,345 slot-filled; 39 unique studies (pattern match, all years): PCA 32, DCT 13, autoencoders 13. Before 2011-02: 10 unique studies, all by the target group; the 7 with source text all PCA, none DCT (pattern match); 3 without text (the 2004 and 2006 ICASSP mapping papers and the 2009 thesis), feature type not verified; [concurrent]: [[6]](#ref-6) (DCT and PCA), [[8]](#ref-8) and one mapping study (PCA). Read in full: [[5]](#ref-5), [[11]](#ref-11), [[8]](#ref-8) [concurrent], [[4]](#ref-4). Known-item recall 0.75 in the topic table; this review's 6 seeds 1.0.
- M13, articulatory-signal-recognizer-runtime. Inclusion rule: the M07 population, classified by whether the main text reports recognizer speed (real-time factor, decoding or processing time, latency) or an online test; later candidates are not classified, so the state of the art is taken from papers read in full. Counts: 6,075 slot-filled; 287 candidate studies including the target, 29 prior unique (pattern match). Usual design: no speed reported, 29 of 29; 7 of the 28 with text use the words real time, latency or online, for imaging, re-calibration, speech-activity detection or planned use. Read in full: [[14]](#ref-14) (prior); [[13]](#ref-13), [[16]](#ref-16) (state of the art). Known-item recall of the speed pattern 1.0 (5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Target. [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md)
2. <a id="ref-2"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge benchmark with deep learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). Later; rescoring of the target data as the Silent Speech Challenge archive. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md)
3. <a id="ref-3"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). Prior; best earlier silent sentence result; deciding prior for M07. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
4. <a id="ref-4"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *Proc. IEEE ICASSP 2019*, 2019, 7130-7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). Later; state of the art on the archived target data. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
5. <a id="ref-5"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; DCT as the lip-reading front end; deciding prior for M06. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
6. <a id="ref-6"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP)*, 2011. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> Concurrent; same group; online digit test. [concurrent] [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
7. <a id="ref-7"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; EMG sentence recognition with a 108-word decoding vocabulary. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
8. <a id="ref-8"></a>Cai, J., Hueber, T., Denby, B., Benaroya, E., Chollet, G., Roussel, P., et al. “A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface.” *Proc. 17th International Congress of Phonetic Sciences (ICPhS XVII)*, 2011. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2011/OnlineProceedings/RegularSession/Cai/Cai.pdf> Concurrent; same group; jackknife and Julius timing on another corpus. [concurrent] [wiki: conf-icphs2011-cai-visual-speech-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/conf-icphs2011-cai-visual-speech-recognition/article.md)
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; same group; word-loop decoding without a language model; deciding prior for M07. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
10. <a id="ref-10"></a>Heracleous, P., Hagita, N. “Non-Audible Murmur Recognition Based on Fusion of Audio and Visual Streams.” *Proc. Interspeech 2010*, 2010, 2706-2709. doi:[10.21437/Interspeech.2010-717](https://doi.org/10.21437/Interspeech.2010-717). Prior; boundary case (murmur microphone, acoustic signal at test). [wiki: isca-heracleous10-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10-nam/article.md)
11. <a id="ref-11"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Proc. Eurospeech 2001*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; boundary case (lip video of voiced speech); DCT visual front end. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
12. <a id="ref-12"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Prior; silent EMG sentence recognition; deciding prior for M07. [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md)
13. <a id="ref-13"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later; online large-vocabulary decoding of silent attempted speech; state of the art for M13. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
14. <a id="ref-14"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; same group; portable helmet acquisition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
15. <a id="ref-15"></a>Kimura, N., Su, Z., Saeki, T. “End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge.” *Proc. Interspeech 2020*, 2020, 1025-1026. <https://www.isca-archive.org/interspeech_2020/kimura20_interspeech.html> Later; archived target test with a 65,000-word language model. [later] [wiki: isca-kimura20-sschallenge](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20-sschallenge/article.md)
16. <a id="ref-16"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Later; closest online articulatory-sensor example for M13 (closed phrase set). [later] [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)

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
- [`components/M06/ultrasound-tongue-image-features.csv`](../../components/M06/ultrasound-tongue-image-features.csv): M06 topic "ultrasound-tongue-image-features", every candidate paper with its decision (7345 slot-filled, 39 pattern match, usual design in 32, 3 read in full)
- [`components/M07/articulatory-signal-recognizer-vocabulary-and-language-model.csv`](../../components/M07/articulatory-signal-recognizer-vocabulary-and-language-model.csv): M07 topic "articulatory-signal-recognizer-vocabulary-and-language-model", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M13/articulatory-signal-recognizer-runtime.csv`](../../components/M13/articulatory-signal-recognizer-runtime.csv): M13 topic "articulatory-signal-recognizer-runtime", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Ultrasound & tongue imaging

- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.
- [Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface](../continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int/) (2012). Level with the group's 2011 result on the same corpus (5.60 vs 5.6 dB); the new mapping beats a re-run of the older method by about 0.3 dB, but no more after decoding errors than with correct phones.
- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
