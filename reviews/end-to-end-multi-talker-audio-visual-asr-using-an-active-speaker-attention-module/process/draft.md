# End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module

Richard Rose, Olivier Siohan. Interspeech 2022, pp. 2828-2832. DOI: [10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). arXiv: [2204.00652](https://arxiv.org/abs/2204.00652)

## Verdict

On the group's two-talker YouTube overlap test the visual context attention model reaches 14.1% WER against 14.5% for the group's 2021 audio-visual multi-talker design rebuilt with the same transformer encoders [[1]](#ref-1), [[2]](#ref-2), a 3% relative lead from one run each that this review counts as level with the best; no later system reports on this test set. Most of the gain over the 2021 system is the encoder swap, 17.4% to 14.5%, with the attention module adding the last 0.4 points (Tables 1-2)<!--calc-->. Both changed components are standard: one decoding pass per mouth track ties transcripts to faces as 8 of the 10 earlier audio-visual recognizers of simultaneous talkers already did (Appendix), and frame-level face activity read off a recognizer's attention was measured by the same group in 2021 [[3]](#ref-3), a paper the target does not cite. The matched baseline is missing: like VCAM, the 2021 direct-input variant gives each channel one face, and it beat attention weighting, 16.2% against 17.2% [[2]](#ref-2), yet only the weaker variant is rerun. The title claim, text assigned to the correct face, goes unscored in Secs. 3-4, which give no wrong-face rate and no rule for matching hypotheses to references.

## Against the field, component by component

### M06 Processing and decoding: attention over one mouth track per pass

**Usual approach:** of 10 earlier audio-visual recognizers of simultaneous talkers (Appendix), 8 run one pass per talker conditioned on its lips or location [[4]](#ref-4), [[5]](#ref-5), and 2 train one model on the mixture with a label sequence per talker [[2]](#ref-2), [[6]](#ref-6). The paper joins the two: the 2021 mask model, decoded once per mouth track, each audio frame attending over all frames of that track (Sec. 2.2).

**State of the art:** the paper's own 14.1% WER (2022) is still the best on its test set. Later face-attributed work uses LRS3 mixtures and face-attributed WER, where the latest system reports 27.9% for two utterances (2026) [[7]](#ref-7) [later], not comparable.

In 2021 the direct-input variant beat attention across faces by about 6% relative [[2]](#ref-2)<!--calc-->; VCAM also conditions each pass on one face (Sec. 1), so its 3% gain over the rerun attention model (Table 1) may come from per-face conditioning rather than attention across time. The encoder swap, about 16 percent relative by the authors' figure (Table 2), is about five times that gain<!--calc-->. Verdict: standard, a recombination of two earlier designs whose margin is not shown to exceed run-to-run spread.

### M08 Output: transcripts tied to faces, activity per frame

**Usual approach:** 8 of the 10 earlier systems return one transcript per queried face or location [[4]](#ref-4), [[5]](#ref-5), Wu et al. fix the output order by the lip streams [[6]](#ref-6), and only the group's 2021 model left transcripts unassigned [[2]](#ref-2) (Appendix). The "label ambiguity" of the abstract is an audio-only problem, solved here as target-speaker recognizers solved it. The addition is a per-face, per-frame activity score thresholded from attention: 95.8% mAP, 27.7% of frames overlapped (Sec. 4).

**State of the art:** nothing later on this test set; on LRS3 mixtures one model emits face tags and timestamps with the transcripts, 27.9% face-attributed WER (2026) [[7]](#ref-7) [later].

None of the 10 earlier recognizers scores per-face activity (Appendix), but Braga and Siohan read frame-level face selection off a recognizer's attention, 0.88 top-1 accuracy with two face tracks when another utterance overlapped the target [[3]](#ref-3). The target extends this from one transcribed talker to two, with no other detector on its frames; the authors call the task "far more constrained than other ASD tasks" (Sec. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced YouTube video, two utterances mixed with 1-5 s overlap | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | A transcript per talker | Paired transcripts | – | standard |
| M03 Training and adaptation | 20k hours, half mixtures, half single-talker with a silent second face | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, two talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one mouth track per face | Per-talker lip video | – | standard |
| M06 Processing and decoding | Mask-based transducer decoded once per mouth track, audio attends over that track's frames | One pass per talker conditioned on its face (8) | 14.1% WER, this paper, 2022; no later result on this test set [[1]](#ref-1) | standard |
| M07 Lexicon and LM | Transducer prediction network; no external LM stated | Recognizer's own decoder | – | standard |
| M08 Output | One transcript per mouth track; frame activity from attention weights | One transcript per queried face (8) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Pairwise YouTube mixtures; silent stretches filled with unsynchronized frames | Simulated mixtures of single-talker recordings | – | standard |
| M12 Evaluation | WER, one run each; two-talker scoring rule not stated | WER with a stated scoring rule | – | not reported |
| M13 Device and cost | No cost figures | Cost figures where deployment is implied | – | not reported |

## Where the claims outrun the evidence

- **Credit for the module.** The abstract claims gains over "previously reported audio-only and audio-visual multi-talker ASR systems", which used LSTM encoders (Table 2); with matched encoders the gain is 0.4 points over the weaker 2021 variant<!--calc-->.
- **Attribution unmeasured.** Tables 1-2 do not say whether hypotheses meet references by permutation, as in 2021 [[2]](#ref-2), or by face.
- **Activity on built video.** Silent stretches are repeated frames "not synchronized with the audio" (Sec. 3.1), so the 95.8% mAP, and the diarization claim of Sec. 5, can be earned by detecting asynchrony in constructed mixtures; no genuinely silent face is tested, as the authors partly concede (Sec. 4).
- **Inconsistency.** Sec. 2.2 cites a "two pass training procedure described in Section 2.1"; Sec. 2.1 has none.

## What the field needs next

- M06: VCAM against the direct-input variant with the same encoders and repeated runs.
- M08: face-attributed WER, a wrong-face rate, and a standard active speaker detector on the same frames.
- M11: recorded overlapped conversation with silent visible faces, as the authors plan for meetings (Sec. 5).

## Questions for the authors

- Is the overlap WER scored by minimum permutation or against the decoded face's reference?
- How often is a transcript produced for the wrong mouth track?
- What is the run-to-run spread of the 0.4-point gap?
- What is the two-pass training of Sec. 2.2?
- Are test speakers disjoint from the 20k training hours?

## Appendix: literature search

**M06, multi-talker-av-recognition-fusion-of-all-faces.** Inclusion rule: audio-visual speech recognizers whose test input contains two or more simultaneous talkers and that transcribe at least one of them as a named talker, with visual input from the talkers (lips, face position or identity), merged by real title, plus every decoder the target cites; classified by one pass per talker conditioned on that talker's face or location against one model trained on the mixture with a label sequence per talker; separation or enhancement scored only with an external recognizer, separation without transcription, recognition in non-speech noise, multi-person video with one talker at a time, audio-only multi-talker recognizers and datasets excluded. Counts: 101 unique studies with keyword matches in titles or main text (reference lists removed), every one with an include or exclude decision. Dated against 2022-04 (arXiv v1; prior up to 2021-09, [concurrent] 2021-10 to 2022-10): 10 included studies are prior, 1 [concurrent] [[8]](#ref-8), 10 [later]. Usual design before the target: per-talker recognition, 8 of 10 (pattern match, all matches classified; 7 conditioned on lips, 1 on face location and identity); joint model over the mixture, 2 of 10 [[2]](#ref-2), [[6]](#ref-6). Read at the matching passage: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5) (prior); [[7]](#ref-7) (later, other data). The target's 28 references were decided in full: its four overlapped-speech audio-visual recognizers are included; audio-only multi-talker recognizers, single-talker audio-visual recognizers, separation work, datasets and the active speaker dataset are excluded. Known-item recall: 1.0 (4 of 4 cited recognizers with a record in the collection).

**M08, multi-talker-av-recognition-face-attributed-output.** Inclusion rule: the M06 population for this target, classified by how each transcript is tied to a talker (queried face or location, output order fixed by the face streams, or minimum-permutation scoring without a face) and by whether the recognizer also reports frame-level activity per face; active speaker detection without transcription and multi-person video with one talker at a time excluded and named when they decide a verdict. Counts: 101 unique studies with keyword matches, as above. Usual design before the target: one transcript per queried face or location, 8 of 10 (pattern match); output order fixed by lip streams, 1 of 10; permutation-scored without a face, 1 of 10; frame-level activity per face from the recognizer, 0 of 10. Main-text keyword check over the whole collection (active speaker, speaker detection, speaking face or speaker selection terms with overlap and recognition terms): 261 records, 165 dated up to 2022 or undated, each decided; the recognizers among them are the group's 2021 paper, single-talker recognizers that use speaking-face selection for data curation, and one multi-person recognizer with one talker at a time [concurrent]; none scores activity of two transcribed talkers. Outside the population, read at Sec. 1, Sec. 3.1 and Table 1: [[3]](#ref-3) (prior). Known-item recall: 1.0, as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module.bib](end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module.bib).

1. <a id="ref-1"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). arXiv:[2204.00652](https://arxiv.org/abs/2204.00652). Target. [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
2. <a id="ref-2"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Prior; same group, the design the target extends. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-for-overlapping-speech) [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
3. <a id="ref-3"></a>Braga, O., Siohan, O. “A Closer Look at Audio-Visual Multi-Person Speech Recognition and Active Speaker Selection.” *Proc. IEEE ICASSP*, 2021, 6863-6867. doi:[10.1109/ICASSP39728.2021.9414160](https://doi.org/10.1109/ICASSP39728.2021.9414160). arXiv:[2205.05684](https://arxiv.org/abs/2205.05684). Prior; same group, frame-level face selection from the recognizer's attention, one transcribed talker.
4. <a id="ref-4"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; one transcript per queried face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments) [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
5. <a id="ref-5"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; one transcript per queried face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
6. <a id="ref-6"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior; joint model, output order fixed by the lip streams. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
7. <a id="ref-7"></a>Makishima, N., Yamada, S., Yamane, T., Ihori, M., Tanaka, T., Suzuki, S., et al. “Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants.” *Proc. Interspeech*, 2026, 6229-6233. doi:[10.21437/Interspeech.2026-1592](https://doi.org/10.21437/Interspeech.2026-1592). Later; face-tagged transcripts with timestamps on LRS3 mixtures. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-audio-visual-modeling-to-recognize-which-face-spoke-when-and-what-in-scenarios-with-on-and-o) [wiki: isca-makishima26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-makishima26b_interspeech/article.md)
8. <a id="ref-8"></a>Li, G., Yu, J., Deng, J., Liu, X., Meng, H. “Audio-Visual Multi-Channel Speech Separation, Dereverberation and Recognition.” *Proc. IEEE ICASSP*, 2022, 6042-6046. doi:[10.1109/ICASSP43922.2022.9747237](https://doi.org/10.1109/ICASSP43922.2022.9747237). arXiv:[2204.01977](https://arxiv.org/abs/2204.01977). Concurrent; one transcript per queried face. [concurrent] [wiki: arxiv-2204.01977](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01977/article.md)
