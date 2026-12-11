# End-to-end audio-visual speech recognition for overlapping speech

Richard Rose, Olivier Siohan, Anshuman Tripathi, Otavio Braga. Interspeech 2021, pp. 3016-3020. DOI: [10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621)

## Verdict

At publication this was the first audio-visual system to transcribe both talkers of an overlapped mixture with one jointly trained model (Appendix): 17.2% permutation-minimum WER with attention over both faces, against 20.7% without video, on a two-talker YouTube test set [[1]](#ref-1); no earlier result exists on that set, and today the best on the group's rebuilt test of the same kind is 14.1% [[2]](#ref-2) [later]. The changed component is ahead by design: all 3 earlier audio-visual recognizers of overlapped speech condition one recognizer on one target face [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), while Wu et al. presented a joint design at the same conference [[6]](#ref-6) [concurrent]. The video gain was repeated by the group on a new test set (21.4% to 17.4%) [[2]](#ref-2). Its source is not isolated: each talker's silent stretches are filled with repeated, unsynchronized frames in training and test (Sec. 3.1; Sec. 4), so the face stream also signals who is talking when. The claim that video helps more with two talkers than with one (17% against 6.7%) compares different systems and starting points.

## Against the field, component by component

### M06 Processing and decoding: one transducer for both talkers

**Usual approach:** all 3 earlier audio-visual recognizers of overlapped speech are target-speaker systems run once per face (Appendix): mouth pixels of "the target speaker" into a hybrid recognizer [[3]](#ref-3), or the target's lips steering a separation mask or beamformer [[4]](#ref-4), [[5]](#ref-5). The paper trains one transducer on the mixture with a label sequence per talker and a mask loss (Sec. 2.1), adding each talker's mouth track per channel or an audio-queried attention over both (Sec. 2.2), on the group's single-talker audio-visual transducer [[7]](#ref-7).

**State of the art:** 14.1% WER with transformer-transducer encoders and visual context attention on a rebuilt 3601-utterance two-talker YouTube test, where the 2021 design with LSTM encoders scores 17.4% [[2]](#ref-2) [later]; the test sets differ, so that 17.4% row, not 17.2% here, is the matched comparison. Wu et al. report almost 50% relative reduction over audio-only multi-talker recognition on LRS2 mixtures [[6]](#ref-6) [concurrent], on other data.

Verdict: ahead by design; none of the 3 earlier systems trains one model with a transcript per talker (Appendix). The gain holds outside this paper: 21.4% to 17.4% in the follow-up, about 19% relative against 17% here [[2]](#ref-2)<!--calc-->. Giving each channel its own face (16.2%) beats attention (17.2%) by about 6% relative, a row the authors mark as assuming error-free active speaker detection (Sec. 4.2)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced YouTube speech video, two single-talker utterances mixed with 1-5 s overlap | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts from caption confidence islands; overlap start and end from the mixing script feed the mask loss | Paired transcripts | – | standard |
| M03 Training and adaptation | End-to-end training on 18k hours of simulated overlap, summed per-channel transducer losses plus mask loss | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, two overlapping talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one 128x128 mouth track per talker | Per-talker lip video with single- or multi-channel audio | – | standard |
| M06 Processing and decoding | One multi-talker transducer over the mixture with a channel per talker; each talker's mouth track per channel or audio-queried attention over both | Target-speaker recognizer conditioned on one face, run per face (3) | 14.1% WER, rebuilt two-talker YouTube test, transformer transducer with visual context attention [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | Transducer prediction network; no external language model described | Recognizer's own decoder | – | standard |
| M08 Output | Two transcripts per mixture, one per channel index, scored by the better reference assignment | One transcript per queried target face | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Human-transcribed YouTube utterances mixed in pairs; silent video filled with repeated, unsynchronized frames | Simulated mixtures of single-talker recordings | – | standard |
| M12 Evaluation | prWER on 3135 test mixtures, one run each | WER on simulated mixtures | – | standard |
| M13 Device and cost | No parameter count, compute or latency | Cost figures where deployment is implied | – | not reported |

## Where the claims outrun the evidence

- **Lip content or activity cue.** Silent video is "ﬁlled with forward-backward repetitions" of speaking frames (Sec. 3.1), test mixtures included (Sec. 4), so asynchrony alone tells each channel when its talker is active. The flat audio-visual WER across overlap (Fig. 3) fits that cue as well as lip reading; no frozen, shuffled or real non-speaking frames are tested. On single-talker clips the follow-up's multi-talker model loses 6.1% relative to a single-channel model with a second face shown and 9.8% with one face, a case absent from its training [[2]](#ref-2).
- **"Bigger impact" than single-talker recognition (Sec. 5).** The baselines start at 20.7% and 14.8% (Tables 1-2), video removes 3.5 points against 1.0, and in the two-talker case it also tells each channel which talker to follow<!--calc-->. The comparison does not separate that role from lip content.
- **Attribution is not scored.** prWER takes the better of the two reference assignments (Sec. 3.2), and the attention variant decodes by channel index without naming the face of each transcript (Sec. 2.1-2.2); "speaker disambiguation" is shown only as lower word error.
- **Inconsistency.** Sec. 2.1 trains all parameters "with the CTC loss function", while Tables 1-2 use transducer losses.

## What the field needs next

- M06: the same models with filler frames replaced by frozen, shuffled or genuine non-speaking video.
- M08: face-attributed WER for the attention variant.
- M11: a shared audio-visual test of natural overlapped conversation; a year later the group knew of no public corpus [[2]](#ref-2).

## Questions for the authors

- How many speakers and videos are in the 3135-utterance test set, and are they disjoint from training?
- How is each attention-variant transcript assigned to a face, and how often is the wrong face selected?
- Was an external language model used, and is the CTC loss in Sec. 2.1 the transducer loss?
- What is the run-to-run spread for the 1.0-point gap between direct and attention input?

## Appendix: literature search

**M06, multi-talker-av-recognition-fusion-of-all-faces.** Inclusion rule: audio-visual speech recognizers whose test input contains two or more simultaneously transcribed talkers and whose transcripts are tied to talkers, merged by real title, plus every decoder the target cites; classified by joint multi-talker training (one label sequence per talker) against target-speaker recognition conditioned on one face; separation without transcription, single-talker recognition with background speech, multi-person video with one talker at a time, audio-only multi-talker recognizers and datasets excluded. Counts: 101 unique studies with keyword matches in titles or main text (reference lists removed), every one with an include or exclude decision; dated against 2021-08, 3 included studies are prior, 1 [concurrent], 12 [later]. Usual design before the target: target-speaker recognition conditioned on one face, 3 of 3 (pattern match, all matches classified); joint multi-talker model, 0 of 3. Read at the matching passage: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (prior), [[2]](#ref-2) (state of the art), [[6]](#ref-6) (abstract). The target's reference list was decided in full: its two overlapped-speech audio-visual recognizers are included; audio-only multi-talker recognizers, single-talker audio-visual recognizers, separation work and the group's multi-person recognizer for non-overlapping speech are excluded. Known-item recall: 1.0 (2 of 2 cited overlapped-speech audio-visual recognizers).

## References

Numbered by first citation. BibTeX in the same order and keys: [end-to-end-audio-visual-speech-recognition-for-overlapping-speech.bib](end-to-end-audio-visual-speech-recognition-for-overlapping-speech.bib).

1. <a id="ref-1"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Target. [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
2. <a id="ref-2"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Later; same group, rebuilt test set. [later] [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
3. <a id="ref-3"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; target-speaker recognizer. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
4. <a id="ref-4"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; target-speaker recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
5. <a id="ref-5"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Proc. Interspeech*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). Prior; target-speaker recognizer. [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
6. <a id="ref-6"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Concurrent; joint audio-visual multi-talker recognizer on LRS2 mixtures. [concurrent] [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
7. <a id="ref-7"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *Proc. IEEE ASRU*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; single-talker audio-visual transducer of the same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
