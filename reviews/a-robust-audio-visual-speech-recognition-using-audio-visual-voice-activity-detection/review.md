# A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection

Satoshi Tamura, Masato Ishikawa, Takashi Hashiba, Shin'ichi Takeuchi, Satoru Hayamizu. Interspeech 2010, Makuhari, 2010, pp. 2694-2697. doi:[10.21437/Interspeech.2010-714](https://doi.org/10.21437/Interspeech.2010-714)

## Verdict

No shared measure ranks this system: its digit accuracy of 66.89% in music and 78.81% in white noise at 5 dB, 3.3 and 1.4 points above the same audio-visual recogniser without a detector (Table 3; the text truncates to 3.2) [[1]](#ref-1)<!--calc-->, has no earlier counterpart on this 11-speaker corpus, and the closest earlier system, Yoshida et al.'s 2009 robot recogniser, reports 9.9- and 16.7-point gains (with and without a microphone array) over an unnamed baseline on its own word task [[2]](#ref-2); no later work reports this measure. Its one changed component, the group's audio-visual detector [[3]](#ref-3) before multi-stream HMM recognition (M06), is standard: Yoshida et al. had already placed an audio-visual detection layer in front of an audio-visual recogniser in December 2009 [[2]](#ref-2), the only one of 17 earlier detectors with this design (Appendix), which refutes the paper's novelty claim (Sec. 1). Its lasting contribution is the bound: manual labels are worth 12.18 points in music but 1.67 in white noise<!--calc-->. The headline is the best of six variants on the same test data, the one the group's detector paper favoured for mismatched noise [[3]](#ref-3); its weights were tuned on unnamed data (Sec. 4.3), and the 1.4-point white-noise gain carries no spread or test. The white-noise gains in the text also disagree with Table 3.

## Against the field, component by component

### M06 Processing: audio-visual detector in front of audio-visual recognition

**Usual approach:** Of 17 earlier visual or audio-visual speech activity detectors (Appendix), 9 are scored alone with no recogniser behind them, among them the group's own six variants [[3]](#ref-3); 3 drive enhancement or separation; 4 gate a recogniser that decodes audio only, such as Lee et al.'s lip-movement check [[4]](#ref-4). One, Yoshida et al. 2009, feeds an audio-visual recogniser [[2]](#ref-2), the paper's design. The paper cites neither Lee nor Yoshida (Appendix).

**State of the art:** No earlier or later study reports recognition behind an audio-visual detector on this corpus (Appendix). In 2010 the [concurrent] two-layer robot system of Yoshida et al. reports 68.0% word correct with full-resolution video (63.2% and 62.4% at one-third and one-fifth resolution) against 60.9% audio-only at 5 dB music, on isolated words from 10 speakers [[5]](#ref-5), a different task.

The detector comes from the group's earlier paper (Sec. 2); the winner thresholds log power plus mouth optical-flow variance at "an average of frame data" (Sec. 2.1.2, Table 1), which, if taken over the file as the text implies, is not causal and suits a corpus with about 16 speech and 17 non-speech regions per file (Sec. 4.1). What the paper adds is the bound in Table 3: manual labels lift the recogniser from 63.61% to 75.79% in music and from 77.41% to 79.08% in white noise, and the proposed detector recovers 27% and 84% of those gaps<!--calc-->. An audio-only detector in front of the same recogniser loses accuracy (62.98% and 76.10%, Table 2), as the authors note (Sec. 4.2); against it the gains are 3.91 and 2.71 points<!--calc-->. Standard: the design existed before [[2]](#ref-2), and no matched earlier result is beaten.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced digit strings, clean recordings | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | Human speech-interval labels for the bound and model-based detectors | Speech labels for trained detectors | – | standard |
| M03 Training and adaptation | HMMs trained leave-one-out; detector and stream weights tuned for best result | Trained per corpus | – | standard |
| M04 Use-time action | Voiced connected digits | Voiced read speech | – | standard |
| M05 Sensors | Mouth camera 180x120 at 15 fps; audio with noise added digitally | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Model-free audio-visual detector (log power plus mouth optical-flow variance, file-mean threshold) before multi-stream HMM recognition | Of 17 prior: detector scored alone (9) | – | standard |
| M07 Lexicon and LM | Digit strings of 2 to 6 digits | Small vocabulary | – | standard |
| M08 Output | Recognised digit string | Recognised words or speech/non-speech decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit transcripts; human speech-interval labels | Prompted text; hand-marked speech intervals | – | standard |
| M12 Evaluation | Digit accuracy at 5 dB music and white noise, leave-one-out, no spread | Accuracy at fixed SNRs | – | standard |
| M13 Device and cost | Threshold at the mean of frame scores, apparently per file | Mostly offline | – | standard |

## Where the claims outrun the evidence

- Priority. Yoshida et al. 2009 [[2]](#ref-2), one of 17 earlier detectors (Appendix), already combined the two, against the paper's priority claim in Sec. 1; their [concurrent] paper at the same conference also cites an earlier audio-visual detector feeding an audio decoder [[5]](#ref-5), as do two further 2010 papers of that group (Appendix).
- Selection on test data. Variant (1a) is best "in both environments" (Sec. 4.3) of six reported on the same test data, with no correction for the choice; it is the variant the group's detector study favoured for mismatched noise [[3]](#ref-3). Detector weights were set "to achieve the best VAD performance" (Sec. 4.3) and stream weights "manually optimized" (Sec. 4.2) on data the paper does not name. With the model-based variants below the no-detector recogniser and the decision-fusion ones called inadequate by the authors (Sec. 4.4), the conclusion rests on that one variant; in white noise its gain is 1.4 points, a 6.2% relative error reduction<!--calc-->, with no spread or test.
- Inconsistent numbers. Secs. 4.2-4.3 give white-noise gains over audio-only recognition of 9.1, 10.8 and 10.5 points; Table 3's audio-only 68.78% gives 8.63, 10.30 and 10.03<!--calc-->. The text matches a baseline near 68.3%<!--calc-->; the music figures agree with the table to truncation.
- Scope. One SNR, two added noises, digits, 11 male speakers and clean mouth video (Sec. 4.1); the authors name visually corrupted and real environments as future work (Sec. 5).

## What the field needs next

- M06: a causal threshold from past frames, compared with the file-mean rule and with the detector of Yoshida et al. [[2]](#ref-2) on the same corpus.
- M12: detector variant and weights chosen on held-out speakers, with per-speaker accuracy and a paired test against the no-detector recogniser, over several SNRs.

## Questions for the authors

- Is "leave-one-out" leave-one-speaker-out, as in the group's detector paper [[3]](#ref-3), and were detector and stream weights set inside each fold?
- What are the accuracies of the five other variants, shown only as bars in Fig. 4?
- Which audio-only baseline gives the white-noise gains in Secs. 4.2-4.3?

## Appendix: literature search

Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03 (first public 2010-09, Interspeech 2010).

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that detect speech versus non-speech from lip or face video, alone or fused with audio, where the visual branch takes part in the decision; versions merged; works the target cites and detectors in the reference lists of the [concurrent] works read are included. Excluded: acoustic-only detectors (also when they feed an audio-visual recogniser), other sensors, synchrony detection, audio-visual recognisers without a detector, perception studies, corpora. Design compared: what the detector output feeds. Counts: 7,345 unique studies slot-filled at M06; keyword matches (main text) 119 unique studies (142 candidates); 7 candidates added from reference lists and a title search. Decisions: 8 prior in the collection, 9 prior outside it, 6 [concurrent] (one outside the collection), 44 later, 80 excluded, target 2 versions. Prior population 17 unique studies, all labelled: scored alone 9, enhancement or separation 3, gating a recogniser that decodes audio only 4, audio-visual detector before an audio-visual recogniser 1 [[2]](#ref-2). Usual design: scored alone, 9 of 17 (confirmed). Excluded: Asano et al. 2004, whose visual branch is stereo person tracking without lip or face video, as Yoshida et al. 2010 note. [Concurrent] with the same group's design: Yoshida et al. 2010 at Interspeech [[5]](#ref-5) and AVSP (robot recogniser with an audio-visual detector), and Yoshida, Nakadai and Okuno, IEA-AIE 2010 (audio-visual detection for speech recognition, from its title). Outside the collection: Liu and Wang 2004, Sodoyer et al. 2006 and 2009, Libal et al. 2007, Almajai and Milner 2008 (target ref. 6), Iyengar and Neti 2001, de Cuetos et al. 2000, Murai et al. 2003, Yoshida et al. 2009. Labels: paper text for the collection studies and Almajai and Milner 2008; abstracts for de Cuetos, Iyengar, Sodoyer 2009 and Yoshida 2009; Navarathna et al. 2010 for Liu, Sodoyer 2006 and Libal; Yoshida et al. 2010 for Murai. Read with the condition: [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5); [[2]](#ref-2) at its abstract. Excluded from the target's references: acoustic-only detectors (refs. 1, 2), audio-visual recognisers or corpora without a detector (refs. 3, 4, 5, 8), optical-flow lipreading (ref. 9). The target does not cite Lee et al. or Yoshida et al. Known-item recall: 8 of 8 visual or audio-visual detectors up to 2010 found by a title search are among the candidates (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tamura, S., Ishikawa, M., Hashiba, T., Takeuchi, S., Hayamizu, S. “A robust audio-visual speech recognition using audio-visual voice activity detection.” *Proc. Interspeech 2010*, 2010, 2694-2697. doi:[10.21437/Interspeech.2010-714](https://doi.org/10.21437/Interspeech.2010-714). Target. Interspeech 2010, Makuhari, Japan. [wiki: isca-tamura10c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c/article.md) [wiki: isca-tamura10c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c_interspeech/article.md)
2. <a id="ref-2"></a>Yoshida, T., Nakadai, K., Okuno, H. G. “Automatic speech recognition improved by two-layered audio-visual integration for robot audition.” *Proc. 9th IEEE-RAS International Conference on Humanoid Robots (Humanoids 2009)*, 2009, 604-609. doi:[10.1109/ICHR.2009.5379586](https://doi.org/10.1109/ICHR.2009.5379586). Prior; audio-visual detection layer in front of audio-visual recognition; not cited by the target.
3. <a id="ref-3"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Prior; same group; the six detector variants, scored alone; cited by the target as [7]. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
4. <a id="ref-4"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating a recogniser that decodes audio; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
5. <a id="ref-5"></a>Yoshida, T., Nakadai, K. “Two-layered audio-visual integration in voice activity detection and automatic speech recognition for robots.” *Proc. Interspeech 2010*, 2010, 2702-2705. doi:[10.21437/Interspeech.2010-716](https://doi.org/10.21437/Interspeech.2010-716). Concurrent; audio-visual detector and audio-visual recogniser on a robot. [concurrent] [wiki: isca-yoshida10-twolayer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10-twolayer/article.md)
