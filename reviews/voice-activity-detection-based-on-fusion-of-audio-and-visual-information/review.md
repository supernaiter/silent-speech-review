# Voice activity detection based on fusion of audio and visual information

Shin'ichi Takeuchi, Takashi Hashiba, Satoshi Tamura, Satoru Hayamizu. AVSP 2009 (International Conference on Auditory-Visual Speech Processing), Norwich, 2009, pp. 151-154. [ISCA Archive](https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html)

## Verdict

There is no shared measure to rank this detector on: its best mean of false acceptance and false rejection, 4.7% in clean speech with trained feature fusion and 8.0% in white noise at 0 dB with untrained decision fusion (Tables 3, 9) [[1]](#ref-1), has no earlier counterpart on this 11-speaker digit corpus; the nearest earlier audio-visual detector, which the paper cites, reports frame accuracy above 97% in white noise down to -20 dB when trained and tested on one GRID speaker, a different measure, corpus and speaker condition [[2]](#ref-2); the group's later same-corpus study tests noise only at 5 dB and stays near a 7% clean-speech mean [[3]](#ref-3). Its changed component, four audio-visual fusion variants over lip optical flow (M06), is standard: Almajai and Milner already weighted audio and visual streams by noise condition, fusion is 4 of 13 earlier designs (Appendix), and the paper's added side-by-side test gives a ranking that changes with the noise condition. Its claim that untrained fusion wins when training and test conditions differ is not established, because its trained and untrained feature fusions also differ in their features (Secs. 2.1, 2.2), and the untrained one loses in clean speech and white noise at 10 dB (Tables 3, 4). Weights and thresholds were taken from the best test results (Secs. 3.2.2, 3.2.4), so all reported errors are optimistic, and the written summaries contradict the tables in three places (Secs. 3.2.4, 3.3).

## Against the field, component by component

### M06 Processing: fusion level and trained versus untrained detectors

**Usual approach:** Of 13 earlier visual or audio-visual speech activity detectors (Appendix), 6 are visual-only [[4]](#ref-4), [[5]](#ref-5); 4 fuse audio and visual cues, among them Asano et al. [[6]](#ref-6) and Almajai and Milner, who weight audio and visual GMM streams per SNR, learned on training data [[2]](#ref-2); 2 gate a live recogniser with a lip-movement check [[7]](#ref-7); 1 drives source separation. The paper adds a side-by-side test of feature against decision fusion, each trained or untrained (Sec. 2); its per-condition audio weight (Table 3) follows Almajai and Milner's idea but is set from test results.

**State of the art:** No later study reports this corpus at 10 or 0 dB. The same group's AdaBoost fusion (2010) tests 5 dB only; in clean speech its best settings, e.g. 1.8% false acceptance and 12.1% false rejection, stay near a 7% mean [[3]](#ref-3), above this paper's 4.7%<!--calc-->.

In white noise at 0 dB, untrained OR decision fusion (8.0%, Table 9) beats both feature fusions (9.2%, Table 4; 19.4%, Table 3), against the abstract's "feature fusion methods to generally be more effective". In music at 0 dB the trained fusion runs with audio weight 0.0 (Table 3), so it is a visual-only model: 20.5% against 21.2% for the separate visual model (Table 7). The conclusion "For differing training and test conditions, the model-free method (F-w/o) performs better" (Sec. 3.3) compares a trained fusion of cepstra or power with optical-flow mean and variance (Sec. 2.1) against an untrained fusion of power and flow variance with a running-average threshold (Secs. 2.2, 3.2.2), so features and training are confounded; the untrained one also loses in clean speech (6.7% against 4.7%) and white noise at 10 dB (6.8% against 6.4%). The authors expect trained models to win "if training is done correctly" (Sec. 2). The visual branch is the weak part, 21.2% alone; Almajai and Milner had already shown visual-only accuracy falling from 97% to 72% on an unseen speaker [[2]](#ref-2). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced continuous digits | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | Speech and non-speech frame labels for the trained models | Speech labels for trained detectors | – | standard |
| M03 Training and adaptation | HMMs trained on clean data, 10 of 11 speakers; untrained thresholds | Trained per corpus | – | standard |
| M04 Use-time action | Voiced connected digits, 11 male speakers | Voiced read speech | – | standard |
| M05 Sensors | DV camera at about 1 m, 180x120 at 15 fps; lapel microphone | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Feature or decision fusion of audio with lip optical flow, trained or untrained | Of 13 prior: visual-only detector (6) | – | standard |
| M07 Lexicon and LM | None | None for speech activity detection | – | not applicable |
| M08 Output | Frame speech/non-speech decisions | Frame or segment decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Speech/non-speech frames, marking method not stated | Hand-marked frames | – | not reported |
| M12 Evaluation | Frame false acceptance and rejection; speakers held out for trained models; weights picked from test results | Of 5 prior with a stated evaluation: scored against speech labels (3) | – | standard |
| M13 Device and cost | Offline; no runtime reported | Mostly offline | – | standard |

## Where the claims outrun the evidence

- Audio weights "are set experimentally using the best result from previous experiments" (Sec. 3.2.2) and decision thresholds "empirically given the best value of previous experiments" (Sec. 3.2.4), with no development data named; the trained model's weight moves from 0.9 clean to 0.0 in music at 0 dB (Table 3). Every error is optimistic, most for the trained fusion; Almajai and Milner learned their weight on training data [[2]](#ref-2).
- Sec. 3.3 calls F-w in low noise and F-w/o in high noise "The worst performing systems evaluated here"; Fig. 3 and Sec. 4 treat them as the best.
- Sec. 3.3 names D-w(OR) best in false acceptance; Table 6 gives it the highest (24.7% clean, 91.7% in white noise at 0 dB).
- Sec. 3.2.4 says AND "tends to perform better (see Table 9)", but Table 9 is OR, below AND (Table 8) in four of five conditions; at music 0 dB OR is 28.2% against 27.1%.
- Table 9, music at 0 dB: 28.5% and 28.5% average to 28.2%<!--calc-->.
- The abstract's model-free advantage for decision fusion fails for AND: 12.5% trained (Table 5) against 26.1% untrained (Table 8) in clean speech.

## What the field needs next

- M12: choose weights and thresholds on training or held-out speakers [[2]](#ref-2), or report ROC curves per condition [[5]](#ref-5).
- M06: compare trained and untrained fusion on the same features, with the trained model on multi-condition data.
- M05: degrade the video as well as the audio, as the authors plan (Sec. 4).

## Questions for the authors

- On which data were the audio weights and thresholds chosen?
- Were the untrained variants scored on the same held-out speaker folds?
- How were reference speech frames marked (Sec. 3.1 gives only a 40% share)?

## Appendix: literature search

Window: prior before 2009-03; [concurrent] 2009-03 to 2010-03; [later] after 2010-03 (first public 2009-09, AVSP 2009). One population serves both topics.

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that detect speech versus non-speech from lip or face video, alone or fused with audio, where the visual branch takes part in the decision; versions of one paper merged (Aubrey et al., EUSIPCO 2007, with Rivet et al., AVSP 2007); works the target cites included even when outside the collection. Excluded: acoustic-only detectors, acoustic event detection, other sensors, synchrony detection, audio-visual recognisers without a speech activity detector, perception studies, corpora. Counts: 7,345 unique studies slot-filled at M06; the topic table's keyword matches (main text) cover 119 unique studies (142 candidates), and 9 candidates were added from reference lists and a title search, plus 7 works from the target's reference list and 2 further earlier detectors outside the collection. Decisions on collection candidates (versions counted): 8 include, 3 concurrent, 51 later, 88 exclude, 1 target. Prior population: 13 unique studies, 5 in the collection (Siatras et al. 2006, two papers by Rivet et al. 2007, Lee et al. 2007, Schacht et al. 2007) and 8 outside it (Liu and Wang 2004, Sodoyer et al. 2006 and 2009, Almajai and Milner 2008, Iyengar and Neti 2001, Libal et al. 2007, Asano et al. 2004, de Cuetos et al. 2000). Visual-only, 6 of 13; audio-visual fusion, 4 of 13; visual gate on a live recogniser, 2 of 13; detector driving source separation, 1 of 13 (confirmed). Condition-dependent audio-visual weight: 1 of the 4 fusion priors. Same-group earlier detectors: 0. Concurrent: Almajai and Milner 2009 (AVSP and Interspeech). Read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2); later [[3]](#ref-3). Known-item recall: 1.0 (8 of 8 visual or audio-visual speech activity studies up to 2010-09 found by a title search).

**M12 non-acoustic-speech-activity-evaluation-protocol.** Inclusion rule: same population and window; design compared is whether the detector output is scored against reference speech/non-speech labels or judged only through a downstream task or functional success rates. Counts: 6,960 unique studies slot-filled at M12; keyword matches (main text) 119 unique studies. Of the 13 prior studies, 5 have a stated evaluation; 7 outside the collection and Schacht et al. 2007 (abstract only) are unlabelled. Scored against reference labels, 3 of 5; downstream or functional success only, 2 of 5; threshold-free ROC scoring, 1 of 5; held-out speakers, 1 of 5; fusion weight chosen on training data, 1 of 5 (confirmed). Read with the condition: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Target. AVSP 2009, Norwich, UK. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
2. <a id="ref-2"></a>Almajai, I., Milner, B. “Using audio-visual features for robust voice activity detection in clean and noisy speech.” *Proc. 16th European Signal Processing Conference (EUSIPCO 2008)*, 2008. <https://openlibrary.eurasip.org/download/?l=2008_1569105306> Prior; audio-visual detector with an SNR-dependent stream weight learned on training data, GRID, white noise; cited by the target as [4]. EUSIPCO 2008, Lausanne.
3. <a id="ref-3"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Decision fusion by boosting method for multi-modal voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/takeuchi10_avsp.html> Later; same group and corpus, AdaBoost decision fusion, noise at 5 dB. [later] [wiki: isca-takeuchi10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi10_avsp/article.md)
4. <a id="ref-4"></a>Siatras, S., Nikolaidis, N., Pitas, I. “Visual speech detection using mouth region intensities.” *Proc. European Signal Processing Conference (EUSIPCO 2006)*, 2006. doi:[10.5281/zenodo.40178](https://doi.org/10.5281/zenodo.40178). Prior; visual-only detector scored against manually marked frames, 7 individuals; not cited by the target. [wiki: doi-10.5281-zenodo.40178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.40178/article.md)
5. <a id="ref-5"></a>Rivet, B., Aubrey, A., Girin, L., Hicks, Y., Jutten, C., Chambers, J. “Development and comparison of two approaches for visual speech analysis with application to voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/rivet07b_avsp.html> Prior; two visual-only detectors scored by ROC against frame labels, one speaker; not cited by the target. [wiki: isca-rivet07b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b_avsp/article.md) [wiki: isca-rivet07b-vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b-vvad/article.md)
6. <a id="ref-6"></a>Asano, F., Yamamoto, K., Hara, I., Ogata, J., Yoshimura, T., Motomura, Y., et al. “Detection and separation of speech event using audio and video information fusion and its application to robust speech interface.” *EURASIP Journal on Applied Signal Processing*, 2004, 2004(11), 1727-1738. doi:[10.1155/S1110865704402303](https://doi.org/10.1155/S1110865704402303). Prior; audio-visual speech event detection with a microphone array and a camera; cited by the target as [2].
7. <a id="ref-7"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating the speech activity detector of a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
