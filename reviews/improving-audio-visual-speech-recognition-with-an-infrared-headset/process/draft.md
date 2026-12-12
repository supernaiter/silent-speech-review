# Improving Audio-Visual Speech Recognition with an Infrared Headset

Jing Huang, Gerasimos Potamianos, Chalapathy Neti. Proc. ISCA Workshop on Audio-Visual Speech Processing (AVSP 2003), St. Jorioz, pp. 175-178. 2003. [ISCA Archive](https://www.isca-archive.org/avsp_2003/huang03_avsp.html)

## Verdict

At publication this was the first recognizer to read many speakers through a worn mouth camera without lip make-up, reaching 22.08% visual-only digit WER against 31.68% for studio full-face video at matched training size (Table 2) [[1]](#ref-1); the only earlier worn-camera recognizer among 50 priors (Appendix) needed blue lip make-up and recognized 54 isolated nonsense words [[2]](#ref-2), and no later result is matched: the group's later headset work used a speaker-independent split, with 34.1% visual-only WER [[3]](#ref-3). The camera is ahead as a first demonstration; the rest is the group's existing system. The headset gain holds in babble noise, where the four audio-only baselines lie within three points of each other and audio-visual WER falls by 54% relative on the headset against 34% in the studio<!--calc-->. The design does not identify the cause: subjects, sessions, light, compression and tracking all change together. In clean audio the headset microphone is worse (3.36% against 1.19% audio-only WER), so the 25.6% relative audio-visual gain repairs a weaker baseline and still ends above studio audio alone. The claimed computing savings and the close-up preference are unsupported.

## Against the field, component by component

### M05 Sensors: worn infrared mouth camera

**Usual approach:** 42 of 50 earlier audio-visual or visual-only recognizers filmed the speaker with a fixed camera and no worn device, one restrained the head with a helmet [[4]](#ref-4), and one used a worn camera (Appendix). Systems that let the speaker move handled it by face tracking [[5]](#ref-5) or by modelling natural images without make-up or a head camera [[6]](#ref-6), [[7]](#ref-7). The paper replaces tracking with a boom camera lit by two infrared diodes behind a visible-light filter, sent wirelessly (Sec. 1), and crops a fixed mouth region (Sec. 2).

**State of the art:** no later worn-camera result is matched. The same group's 2009 headset study splits 107 speakers 87/20 and reports 34.1% visual-only and 1.4% audio-visual WER for its baseline [[3]](#ref-3); being speaker-independent, it is not comparable with this paper's multi-speaker sets.

Head-mounted cameras were not new. In 1994 Duchnowski et al. wrote that earlier audio-visual experiments "relied on such simplifications as head-mounted cameras" [[8]](#ref-8), and the authors credit the larger device of [[2]](#ref-2) (Sec. 1). That device filmed lips "made-up in blue" for isolated-word recognition [[2]](#ref-2). None of the other 49 earlier recognizers names a worn camera in its main text (Appendix). The new capability is make-up-free mouth video independent of room light from 55 speakers, benchmarked by one system against full-face video at matched training size (1,518 against 1,540 training utterances, Table 1). Verdict **ahead** (first demonstration).

The comparison does not isolate why the headset wins: the sets differ in subjects (50, 109 and 55; Sec. 3), compression, light (visible against infrared) and tracking against a fixed crop. Training size explains little: the concurrent same-group studio run on its full training set gives 29.46% visual-only WER [[9]](#ref-9), about 2 points from the 31.68% here, while the headset gain is 9.6 points<!--calc-->. No subject was recorded with both cameras, so speaker differences remain an open cause.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Word transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Maximum-likelihood HMMs per corpus, multi-speaker; studio and office sets cut to headset size | Supervised training per corpus | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Worn infrared headset camera on the mouth, wireless, no lip make-up; compared with studio and office full-face video | Fixed camera, no worn device, of 50 earlier recognizers (42) | – | ahead |
| M06 Processing and decoding | Fixed crop of the mouth region, DCT, LDA/MLLT; feature fusion | Tracked mouth region; feature or decision fusion | – | standard |
| M07 Lexicon and LM | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar | – | standard |
| M08 Output | Digit word strings | Words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit transcripts | Prompted transcripts | – | standard |
| M12 Evaluation | WER per set on one split; added babble at about 7 dB; no significance tests | WER per condition, additive noise | – | standard |
| M13 Device and cost | Wireless headset; computation and speed savings claimed but not measured | No cost figures | – | not reported |

## Where the claims outrun the evidence

- "The infrared headset dramatically improves visual-only ASR and boosts the contribution of the visual modality" (Sec. 5). In clean audio the headset microphone is the weak link: the headset audio-visual result, 2.50%, stays above studio audio alone, 1.19% (Table 2). The authors themselves blame bootstrapping from a studio-like system, wireless transmission and breathing noise (Sec. 4). In babble, with comparable audio-only baselines, the claim holds.
- "Including more of the facial area is not beneficial for such data" (Sec. 4) rests on 22.08% against 25.44% visual-only WER. The same 55 speakers give 3.36% and 2.02% audio-only WER in the two recordings, a 66% relative difference with no change in the audio path<!--calc-->, so session variation is as large as the view effect; in babble the wide view gives the better audio-visual WER, 10.11% against 11.06%.
- "Reducing computation and increasing the speed in AV-ASR implementations" (Sec. 5) is asserted without a timing, cost or tracking-failure figure.
- No significance tests, word counts or repeated splits are given; each test set holds 381 to 439 utterances (Table 1).

## What the field needs next

- M05: record the same speakers with a worn mouth camera and a fixed full-face camera at once, and compare visible and infrared light at the same camera position, so that camera, light and speaker are separated.
- M13: measure face-tracking cost and failure rate against the fixed crop.
- M06: test the authors' planned mouth-opening and tongue-visibility features (Sec. 5) with the decision fusion the group used for its studio and office data [[9]](#ref-9).

## Questions for the authors

- How many digits does each test set contain, and how many errors separate audio-only and audio-visual results in clean audio?
- Do any subjects appear in more than one corpus?
- Were the close-up and wide-view sets recorded in one session?
- How often did face tracking fail on the studio and office sets?

## Appendix: literature search

Target first public 2003-09 (AVSP 2003, St. Jorioz, 4-7 September 2003). Prior before 2003-03; [concurrent] 2003-03 to 2004-03; [later] after.

- M05, topic av-recognition-recording-environment, extended with camera-mounting labels. Inclusion rule: automatic speech recognizers that take video of the speaker's face or mouth (audio-visual or visual-only), output speech units and report a recognition result, first public up to 2004 and dated against the target, plus every recognizer the target cites; one label per study for how the camera is held: worn camera fixed on the mouth; fixed camera with the head restrained; fixed camera with no worn device named in the main text; not determined. A helmet that only restrains the head while a separate camera films the face counts as head restrained. Population: slot-filled 7,329 unique studies; keyword matches 212 candidate studies after merging versions, every one decided; 49 prior recognizers plus Adjoudani et al. 1997 from the target reference list, 50 prior, 6 without source text. Per-study labels, prior: fixed camera with no worn device 42 of 50 (pattern match tier); head restrained by a helmet 1 [[4]](#ref-4); worn camera on the mouth 1 [[2]](#ref-2); not determined 6. Usual design: fixed camera with no worn device, 42 of 50. Worn-device keyword step (head-mounted, helmet, headcam, headset, head-worn) over the main text of every record up to 2004: 22 records hit, each decided at the matching passage; none besides the target evaluates a recognizer on worn-camera video; [[8]](#ref-8) and [[6]](#ref-6) name head cameras only as used by others or avoided; worn cameras outside recognition: Gagne et al. 1998 (headset camera for human lipreading), Elisei et al. 2001 and Odisio and Bailly 2003 (face tracking). Target references: 8, all decided (6 included, 2 excluded). [concurrent]: [[9]](#ref-9). [later]: [[3]](#ref-3). Read: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3). Known-item recall 0.67 (2 of 3 recognizers cited by the target and held in the collection found by the record search; Dupont and Luettin 2000 taken from the reference list).

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-audio-visual-speech-recognition-with-an-infrared-headset.bib](improving-audio-visual-speech-recognition-with-an-infrared-headset.bib).

1. <a id="ref-1"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Proc. ISCA Tutorial and Research Workshop on Audio-Visual Speech Processing (AVSP 2003)*, 2003, 175-178. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Target. [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
2. <a id="ref-2"></a>Adjoudani, A., Guiard-Marigny, T., Le Goff, B., Reveret, L., Benoit, C. “A Multimedia Platform for Audio-Visual Speech Processing.” *Proc. 5th European Conference on Speech Communication and Technology (Eurospeech 1997)*, 1997, 1671-1674. doi:[10.21437/Eurospeech.1997-476](https://doi.org/10.21437/Eurospeech.1997-476). Prior; head-mounted microcamera on blue-painted lips, isolated-word audio-visual recognition.
3. <a id="ref-3"></a>Huang, J., Visweswariah, K. “Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition.” *Proc. Interspeech 2009*, 2009, 1379-1382. doi:[10.21437/Interspeech.2009-426](https://doi.org/10.21437/Interspeech.2009-426). Later; same infrared headset, speaker-independent 87/20 split. [later] [wiki: isca-huang09b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_interspeech/article.md) [wiki: isca-huang09b-cdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b-cdt/article.md) [wiki: isca-huang09b_combineddt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_combineddt/article.md) [wiki: isca-huang09b_msavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_msavsr/article.md)
4. <a id="ref-4"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-Based Video Features for Audio-Visual Speech Recognition.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; head restrained by a helmet, separate camera, face markers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
5. <a id="ref-5"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; face tracking for free movement in a room. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
6. <a id="ref-6"></a>Daubias, P., Deléglise, P. “Lip-reading Based on a Fully Automatic Statistical Model.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-122](https://doi.org/10.21437/ICSLP.2002-122). Prior; natural images without make-up, markers or head camera. [wiki: isca-daubias02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-daubias02_icslp/article.md)
7. <a id="ref-7"></a>Lee, J., Kim, J. “An Efficient Lipreading Method Using the Symmetry of Lip.” *Proc. 7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; 70 talkers recorded in a natural environment, fixed camera. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
8. <a id="ref-8"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; describes earlier work relying on head-mounted cameras. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Concurrent; same group, studio and office sets with full training data. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
