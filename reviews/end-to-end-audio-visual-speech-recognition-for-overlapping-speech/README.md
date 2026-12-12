# End-to-end audio-visual speech recognition for overlapping speech

Richard Rose, Olivier Siohan, Anshuman Tripathi, Otavio Braga. Interspeech 2021, pp. 3016-3020. DOI: [10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced YouTube speech video, two single-talker utterances mixed with 1-5 s overlap | Voiced audio-visual corpora |  | ● Standard (Simulated overlap of single-talker recordings.) |
| M02 Teacher signal | Transcripts from caption confidence islands; overlap start and end from the mixing script feed the mask loss | Paired transcripts |  | ● Standard (Overlap timing used in training only.) |
| M03 Train / calibrate | End-to-end training on 18k hours of simulated overlap, summed per-channel transducer losses plus mask loss | Supervised training on simulated mixtures |  | ● Standard (Sec. 2.1 names the CTC loss for a transducer model.) |
| M04 Use-time act | Overt speech, two overlapping talkers, offline | Overt speech, offline |  | ● Standard (Two talkers only.) |
| M05 Sensing | Single-channel audio; one 128x128 mouth track per talker | Per-talker lip video with single- or multi-channel audio |  | ● Standard (Mouth tracks assumed synchronized for both talkers.) |
| M06 Decoding | One multi-talker transducer over the mixture with a channel per talker; each talker's mouth track per channel or audio-queried attention over both | Per-talker recognition, one pass per talker conditioned on its lips or face location | 8 of 8 | ▲ Ahead (No earlier audio-visual system trains one model with a transcript per talker (Appendix); Wu et al. 2021 [concurrent].) |
| M07 Runtime aids | Transducer prediction network; no external language model described | Recognizer's own decoder |  | ● Standard (No language model stated.) |
| M08 Output | Two transcripts per mixture, one per channel index, scored by the better reference assignment | One transcript per queried target face |  | ● Standard (Attention variant does not tie transcripts to faces.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Human-transcribed YouTube utterances mixed in pairs; silent video filled with repeated, unsynchronized frames | Simulated mixtures of single-talker recordings |  | ● Standard (Filler frames mark speaking activity.) |
| M12 Evaluation | prWER on 3135 test mixtures, one run each | WER on simulated mixtures |  | ● Standard (prWER within 1% relative of cpWER.) |
| M13 Hardware & limits | No parameter count, compute or latency | Cost figures where deployment is implied |  | ✕ Not reported (None given.) |

</details>

## Verdict

The authors call this the first end-to-end multi-talker recognizer with video (Sec. 5), and that holds (Appendix): 17.2% permutation-minimum WER with attention over both faces, against 20.7% without video, on a two-talker YouTube test set [[1]](#ref-1); no earlier result exists on that set, and today the best on the group's rebuilt test of the same kind is 14.1% [[2]](#ref-2) [later]. Their wider Sec. 1 claim, the first to decode overlapping speakers with audio and video, does not hold: all 8 earlier audio-visual recognizers of simultaneous talkers ran one pass per talker, from Nakadai et al.'s three-talker robot [[3]](#ref-3) to the target-speaker systems the paper cites [[4]](#ref-4), [[5]](#ref-5). The changed component is therefore ahead by design, with Wu et al. presenting a joint design at the same conference [[6]](#ref-6) [concurrent]. The video gain was repeated by the group with new training and test sets built the same way (21.4% to 17.4%) [[2]](#ref-2). What drives it is not isolated: silent stretches of each face are filled with repeated frames that are out of sync with the audio (Sec. 3.1), and test mixtures are formed the same way (Sec. 4), so the model could locate each talker's speech from asynchrony<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: one transducer for both talkers

**Usual approach:** all 8 earlier audio-visual recognizers of simultaneous talkers recognize one talker per pass (Appendix): 7 condition on that talker's lips, from GRID target-speaker recognizers [[7]](#ref-7), [[8]](#ref-8) and mouth pixels [[4]](#ref-4) to lip-steered enhancement or separation [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5), [[11]](#ref-11); 1 separates three talkers by direction and attributes results by face localization and recognition [[3]](#ref-3). The paper trains one transducer on the mixture with a label sequence per talker and a mask loss (Sec. 2.1), adding each talker's mouth track per channel or an audio-queried attention over both (Sec. 2.2), on the group's single-talker audio-visual transducer [[12]](#ref-12).

**State of the art:** 14.1% WER with transformer-transducer encoders and visual context attention on a rebuilt 3601-utterance test set and a different training set, where the 2021 design with LSTM encoders scores 17.4% [[2]](#ref-2) [later]; that 17.4% row, not 17.2% here, is the matched comparison. Wu et al. report almost 50% relative reduction over audio-only multi-talker recognition on LRS2 mixtures [[6]](#ref-6) [concurrent], on other data.

Verdict: ahead by design; 0 of the 8 earlier systems trains one model with a transcript per talker (Appendix). The follow-up repeats the gain, 21.4% to 17.4%, about 19% relative against 17% here, but with the same filler frames [[2]](#ref-2)<!--calc-->. Giving each channel its own face (16.2%) beats attention (17.2%) by about 6% relative, a row the authors mark as assuming error-free active speaker detection (Sec. 4.2)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced YouTube speech video, two single-talker utterances mixed with 1-5 s overlap | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts from caption confidence islands; overlap start and end from the mixing script feed the mask loss | Paired transcripts | – | standard |
| M03 Training and adaptation | End-to-end training on 18k hours of simulated overlap, summed per-channel transducer losses plus mask loss | Supervised training on simulated mixtures | – | standard |
| M04 Use-time action | Overt speech, two overlapping talkers, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; one 128x128 mouth track per talker | Per-talker lip video with single- or multi-channel audio | – | standard |
| M06 Processing and decoding | One multi-talker transducer over the mixture with a channel per talker; each talker's mouth track per channel or audio-queried attention over both | Per-talker recognition, one pass per talker conditioned on its lips or face location (8) | 14.1% WER, rebuilt two-talker YouTube test and different training set, transformer transducer with visual context attention [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | Transducer prediction network; no external language model described | Recognizer's own decoder | – | standard |
| M08 Output | Two transcripts per mixture, one per channel index, scored by the better reference assignment | One transcript per queried target face | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Human-transcribed YouTube utterances mixed in pairs; silent video filled with repeated, unsynchronized frames | Simulated mixtures of single-talker recordings | – | standard |
| M12 Evaluation | prWER on 3135 test mixtures, one run each | WER on simulated mixtures | – | standard |
| M13 Device and cost | No parameter count, compute or latency | Cost figures where deployment is implied | – | not reported |

## Where the claims outrun the evidence

- **Lip content or activity cue.** The filler frames provide "video features from the same speaker" that are "not synchronized with the audio" (Sec. 3.1). A model whose attention is an audio-video inner product (Sec. 2.2) could use that asynchrony to tell when each talker is active; the flat audio-visual WER across overlap (Fig. 3) fits that as well as lip reading, and no frozen, shuffled or real non-speaking frames are tested<!--calc-->.
- **"Bigger impact" than single-talker recognition (Sec. 5).** The baselines start at 20.7% and 14.8% (Tables 1-2), video removes 3.5 points against 1.0, and with two talkers it also tells each channel which talker to follow<!--calc-->. The comparison does not separate that role from lip content.
- **Attribution is not scored.** prWER takes the better of the two reference assignments (Sec. 3.2), and the attention variant decodes by channel index (Sec. 2.1-2.2); as the group notes a year later, such models "cannot assign the label strings to the correct speakers" [[2]](#ref-2).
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

**M06, multi-talker-av-recognition-fusion-of-all-faces.** Inclusion rule: audio-visual speech recognizers whose test input contains two or more simultaneous talkers and that transcribe at least one of them as a named talker, using the talkers' lips, face position or identity, merged by real title, plus every decoder the target cites; classified by joint multi-talker training (one label sequence per talker) against per-talker recognition; enhancement or separation scored only with an external recognizer (for example Afouras et al. 2018), separation without transcription, recognition in non-speech noise, multi-person video with one talker at a time, audio-only multi-talker recognizers and datasets excluded. Counts: 101 unique studies with keyword matches in titles or main text (reference lists removed), every one with an include or exclude decision; widened terms (competing, simultaneous, interfering or target speaker, separation challenge, two-talker, overlapped speech, multi-talker, cocktail) over 164 records up to 2021, every one decided. Dated against 2021-08: 8 included studies are prior (7 in the collection, plus the journal version of Yu et al. from its arXiv abstract [[11]](#ref-11)), 1 [concurrent], 12 [later]. Usual design before the target: per-talker recognition, 8 of 8 (pattern match, all matches classified; 7 conditioned on lips, 1 on face location and identity); joint multi-talker model, 0 of 8. Read at the matching passage: [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5) (prior), [[2]](#ref-2) (state of the art), [[6]](#ref-6) (abstract). The target's reference list was decided in full: its two overlapped-speech audio-visual recognizers are included; audio-only multi-talker recognizers, single-talker audio-visual recognizers, separation work and the group's multi-person recognizer for non-overlapping speech are excluded. Known-item recall: 1.0 for the target's two cited recognizers (2 of 2) and for the 7 earlier studies in the collection after widening; the first term set found 3 of those 7.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Proc. Interspeech*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Target. [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
2. <a id="ref-2"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Proc. Interspeech*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Later; same group, rebuilt test set. [later] [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md) [wiki: isca-rose22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22_interspeech/article.md)
3. <a id="ref-3"></a>Nakadai, K., Matsuura, D., Okuno, H. G., Tsujino, H. “Improvement of Three Simultaneous Speech Recognition By Using AV Integration and Scattering Theory for Humanoid.” *Proc. Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/nakadai03_avsp.html> Prior; per-talker recognition of three simultaneous talkers with face localization and recognition. [wiki: avsp-nakadai03-humanoidavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-nakadai03-humanoidavsr/article.md)
4. <a id="ref-4"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; target-speaker recognizer. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
5. <a id="ref-5"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Proc. Interspeech*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). Prior; target-speaker recognizer. [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
6. <a id="ref-6"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Proc. Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Concurrent; joint audio-visual multi-talker recognizer on LRS2 mixtures. [concurrent] [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
7. <a id="ref-7"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Proc. Interspeech*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior; target-speaker recognizer. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
8. <a id="ref-8"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Proc. Auditory-Visual Speech Processing (AVSP)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; target-speaker recognizer. [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
9. <a id="ref-9"></a>Pasa, L., Morrone, G., Badino, L. “An Analysis of Speech Enhancement and Recognition Losses in Limited Resources Multi-Talker Single Channel Audio-Visual ASR.” *arXiv preprint*, 2019. arXiv:[1904.08248](https://arxiv.org/abs/1904.08248). Prior; target-speaker recognizer. [wiki: arxiv-1904.08248](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.08248/article.md)
10. <a id="ref-10"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; target-speaker recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
11. <a id="ref-11"></a>Yu, J., Zhang, S., Wu, B., Liu, S., Hu, S., Geng, M., et al. “Audio-visual Multi-channel Integration and Recognition of Overlapped Speech.” *arXiv preprint*, 2020. arXiv:[2011.07755](https://arxiv.org/abs/2011.07755). Prior; journal version of the multi-channel system, no record in the collection.
12. <a id="ref-12"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *Proc. IEEE ASRU*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; single-talker audio-visual transducer of the same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)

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
- [`components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv`](../../components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv): M06 topic "multi-talker-av-recognition-fusion-of-all-faces", every candidate paper with its decision (7403 slot-filled, 101 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
