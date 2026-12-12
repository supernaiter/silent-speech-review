# Voice activity detection based on fusion of audio and visual information

Shin'ichi Takeuchi, Takashi Hashiba, Satoshi Tamura, Satoru Hayamizu. AVSP 2009 (International Conference on Auditory-Visual Speech Processing), Norwich, 2009, pp. 151-154. [ISCA Archive](https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html)

## Verdict

There is no shared measure to rank this detector on: its best mean of false acceptance and false rejection, 4.7% in clean speech with trained feature fusion and 8.0% in white noise at 0 dB with untrained decision fusion (Tables 3, 9) [[1]](#ref-1), has no earlier counterpart on this 11-speaker digit corpus, the nearest earlier scored detectors being visual-only: 90% correct silence detection at 5% false detection on one speaker [[2]](#ref-2) and 97.14% detection at 3.56% false alarm on 7 people [[3]](#ref-3); the group's later study on the same corpus tests noise only at 5 dB and reports 0.4% false acceptance and 14.0% false rejection in clean speech for its baseline [[4]](#ref-4). Its changed component, four audio-visual fusion variants over lip optical flow (M06), is standard: fusion was a usual design among 11 earlier visual or audio-visual speech activity detectors (Appendix), and the paper's ranking of the variants does not hold across its own noise conditions. Frame scoring against labels (M12) is also standard, but the fusion weights and thresholds were picked per test condition from the best results, which undoes the claim that untrained fusion wins when training and test conditions differ. The written summaries contradict the tables in three places (Secs. 3.2.4, 3.3), and the combined system recommended in Sec. 4 is not tested.

## Against the field, component by component

### M06 Processing: fusion level and trained versus untrained detectors

**Usual approach:** Of 11 earlier visual or audio-visual speech activity detectors (Appendix), 5 are visual-only [[3]](#ref-3), [[2]](#ref-2); 3 fuse audio and visual cues, among them Asano et al.'s fusion of a microphone array and a camera [[5]](#ref-5), which the paper cites; 2 gate a live recogniser with a lip-movement check [[6]](#ref-6); 1 drives source separation. The paper adds a side-by-side test of feature against decision fusion, each trained or untrained (Sec. 2).

**State of the art:** No later study reports this corpus at 10 or 0 dB; the same group's boosted fusion (2010) tests 5 dB only and gives a clean-speech baseline mean of 7.2% [[4]](#ref-4), above this paper's 4.7%<!--calc-->.

In white noise at 0 dB, untrained OR decision fusion (8.0%, Table 9) beats both feature fusions (9.2%, Table 4; 19.4%, Table 3), against the abstract's "feature fusion methods to generally be more effective". In music at 0 dB the trained fusion runs with audio weight 0.0 (Table 3), so it is a visual-only model: 20.5% against 21.2% for the separate visual model (Table 7). That optical-flow branch at 15 fps (Table 2) is the weak part; Siatras et al. report 3.56% false alarm at 97.14% detection [[3]](#ref-3), on 7 broadcast speakers without a speaker split, so the gap is a pointer, not a ranking. Standard: fusion was already a usual design (Appendix).

### M12 Evaluation: weights and thresholds chosen on the test conditions

**Usual approach:** Of 4 earlier detectors with a stated evaluation, 2 score frames against reference labels [[3]](#ref-3), [[2]](#ref-2) and 2 judge only downstream or functional success [[6]](#ref-6) (Appendix). The paper scores frames and holds speakers out for its trained models (Sec. 3.2.1), which neither label-scored prior does (Appendix).

**State of the art:** Rivet et al. (2007) avoid choosing a threshold by reporting ROC curves [[2]](#ref-2); later frame scoring on held-out GRID speakers (2019) reaches 92.2% [[7]](#ref-7).

The audio weights "are set experimentally using the best result from previous experiments" (Sec. 3.2.2), the thresholds are set "empirically given the best value of previous experiments" (Sec. 3.2.4), and the trained model's audio weight moves with each test condition, from 0.9 clean to 0.0 in music at 0 dB (Table 3). No development data are named. This undoes "For differing training and test conditions, the model-free method (F-w/o) performs better" (Sec. 3.3): the trained detector sees clean data only (Sec. 2.1) while the untrained one gets a weight and threshold per condition. The authors expect trained models to win "if training is done correctly" (Sec. 2). Standard in kind; the selection is the finding.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced continuous digits | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | Speech and non-speech frame labels for the trained models | Speech labels for trained detectors | – | standard |
| M03 Training and adaptation | HMMs trained on clean data, 10 of 11 speakers; untrained thresholds | Trained per corpus | – | standard |
| M04 Use-time action | Voiced connected digits, 11 male speakers | Voiced read speech | – | standard |
| M05 Sensors | DV camera at about 1 m, 180x120 at 15 fps; lapel microphone | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Feature or decision fusion of audio with lip optical flow, trained or untrained | Of 11 prior: visual-only detector (5) | – | standard |
| M07 Lexicon and LM | None | None for speech activity detection | – | not applicable |
| M08 Output | Frame speech/non-speech decisions | Frame or segment decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Speech/non-speech frames, marking method not stated | Hand-marked frames | – | not reported |
| M12 Evaluation | Frame false acceptance and rejection; weights picked per test condition | Of 4 prior with a stated evaluation: scored against speech labels (2) | – | standard |
| M13 Device and cost | Offline; no runtime reported | Mostly offline | – | standard |

## Where the claims outrun the evidence

- Sec. 3.3 calls F-w in low noise and F-w/o in high noise "The worst performing systems evaluated here"; Fig. 3 and Sec. 4 treat them as the best.
- Sec. 3.3 names D-w(OR) best in false acceptance; Table 6 gives it the highest (24.7% clean, 91.7% in white noise at 0 dB).
- Sec. 3.2.4 says AND "tends to perform better (see Table 9)", but Table 9 is OR, at 6.9% to 28.2%, below AND in Table 8 (26.1% to 27.1%).
- Table 9, music at 0 dB: 28.5% and 28.5% average to 28.2%<!--calc-->.
- The abstract's model-free advantage for decision fusion fails for AND: 12.5% trained (Table 5) against 26.1% untrained (Table 8) in clean speech.

## What the field needs next

- M12: choose weights and thresholds on held-out speakers, or report ROC curves per condition [[2]](#ref-2).
- M06: train the model-based detector on multi-condition data before comparing it with untrained fusion under noise.
- M05: degrade the video as well as the audio, as the authors plan (Sec. 4).

## Questions for the authors

- On which data were the audio weights and thresholds chosen?
- Were the untrained variants scored on the same held-out speaker folds?
- How were reference speech frames marked (Sec. 3.1 gives only a 40% share)?

## Appendix: literature search

Window: prior before 2009-03; [concurrent] 2009-03 to 2010-03; [later] after 2010-03 (first public 2009-09, AVSP 2009). One population serves both topics.

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that detect speech versus non-speech from lip or face video, alone or fused with audio, where the visual branch takes part in the decision; versions of one paper merged; works the target cites included even when outside the collection. Excluded: acoustic-only detectors, acoustic event detection, other sensors, synchrony detection, audio-visual recognisers without a speech activity detector, perception studies, corpora. Counts: 7,345 unique studies slot-filled at M06; the topic table's keyword matches (main text) cover 119 unique studies (142 candidates), and 9 candidates were added from reference lists and a title search, plus 7 works from the target's reference list. Decisions (versions counted): 8 include, 3 concurrent, 51 later, 88 exclude, 1 target. Prior population: 11 unique studies, 5 in the collection (Siatras et al. 2006, two papers by Rivet et al. 2007, Lee et al. 2007, Schacht et al. 2007) and 6 outside it (Liu and Wang 2004, Sodoyer et al. 2006, Almajai and Milner 2008, Iyengar and Neti 2001, Libal et al. 2007, Asano et al. 2004). Visual-only, 5 of 11; audio-visual fusion, 3 of 11; visual gate on a live recogniser, 2 of 11; detector driving source separation, 1 of 11 (confirmed). Same-group earlier detectors: 0. Concurrent: Almajai and Milner 2009 (AVSP and Interspeech). Read: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6); later [[4]](#ref-4), [[7]](#ref-7). Known-item recall: 1.0 (8 of 8 visual or audio-visual speech activity studies up to 2010-09 found by a title search).

**M12 non-acoustic-speech-activity-evaluation-protocol.** Inclusion rule: same population and window; design compared is whether the detector output is scored against reference speech/non-speech labels or judged only through a downstream task or functional success rates. Counts: 6,960 unique studies slot-filled at M12; keyword matches (main text) 119 unique studies. Of the 11 prior studies, 4 have a stated evaluation; the 6 outside the collection and Schacht et al. 2007 (abstract only) are unlabelled. Scored against reference labels, 2 of 4; downstream or functional success only, 2 of 4; threshold-free ROC scoring, 1 of 4; held-out speakers, 0 of 4 (confirmed). Read with the condition: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [voice-activity-detection-based-on-fusion-of-audio-and-visual-information.bib](voice-activity-detection-based-on-fusion-of-audio-and-visual-information.bib).

1. <a id="ref-1"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Target. AVSP 2009, Norwich, UK. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
2. <a id="ref-2"></a>Rivet, B., Aubrey, A., Girin, L., Hicks, Y., Jutten, C., Chambers, J. “Development and comparison of two approaches for visual speech analysis with application to voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/rivet07b_avsp.html> Prior; two visual-only detectors scored by ROC against frame labels, one speaker; not cited by the target. [wiki: isca-rivet07b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b_avsp/article.md) [wiki: isca-rivet07b-vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b-vvad/article.md)
3. <a id="ref-3"></a>Siatras, S., Nikolaidis, N., Pitas, I. “Visual speech detection using mouth region intensities.” *Proc. European Signal Processing Conference (EUSIPCO 2006)*, 2006. doi:[10.5281/zenodo.40178](https://doi.org/10.5281/zenodo.40178). Prior; visual-only detector scored against manually marked frames, 7 individuals; not cited by the target. [wiki: doi-10.5281-zenodo.40178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.40178/article.md)
4. <a id="ref-4"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Decision fusion by boosting method for multi-modal voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/takeuchi10_avsp.html> Later; same group and corpus, noise at 5 dB. [later] [wiki: isca-takeuchi10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi10_avsp/article.md)
5. <a id="ref-5"></a>Asano, F., Yamamoto, K., Hara, I., Ogata, J., Yoshimura, T., Motomura, Y., et al. “Detection and separation of speech event using audio and video information fusion and its application to robust speech interface.” *EURASIP Journal on Applied Signal Processing*, 2004, 2004(11), 1727-1738. doi:[10.1155/S1110865704402303](https://doi.org/10.1155/S1110865704402303). Prior; audio-visual speech event detection with a microphone array and a camera; cited by the target as [2].
6. <a id="ref-6"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating the speech activity detector of a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
7. <a id="ref-7"></a>Sharma, T., Aralikatti, R., Margam, D. K., Thanda, A., Roy, S., Kandala, P. A., et al. “Real time online visual end point detection using unidirectional LSTM.” *Proc. Interspeech 2019*, 2019, 2000-2004. doi:[10.21437/Interspeech.2019-3253](https://doi.org/10.21437/Interspeech.2019-3253). Later; visual detector on GRID with held-out speakers. [later] [wiki: isca-sharma19b_vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b_vvad/article.md) [wiki: isca-sharma19b-vepd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b-vepd/article.md)
