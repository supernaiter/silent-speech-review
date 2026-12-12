# Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone

Panikos Heracleous, Yoshitaka Nakajima, Akinobu Lee, Hiroshi Saruwatari, Kiyohiro Shikano. Proc. INTERSPEECH 2004 - ICSLP, pp. 1469-1472, 2004. [doi:10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read murmur, one male speaker | Read sentences, one speaker |  | ● Standard (Speakers of the retraining data not stated (Sec. 2.1).) |
| M02 Teacher signal | Supervised adaptation with transcripts | Transcript labels |  | ● Standard (Label source not described.) |
| M03 Train / calibrate | MAP, or MLLR then MAP, repeated on 710 utterances | Model trained on target-mode speech | 3 of 4 | ● Standard (Ties retraining [@nakajima2003icassp]; MAP beats MLLR at equal data (Figures 8 and 10).) |
| M04 Use-time act | Non-audible murmur | Unvoiced dictation (whisper, murmur) |  | ● Standard (Speaking mode of [@nakajima2003icassp].) |
| M05 Sensing | Stethoscopic NAM microphone | Group's NAM microphone |  | ● Standard (Sensor of [@nakajima2003icassp]; noise robustness not tested.) |
| M06 Decoding | MFCC, 3,000-state tied-mixture HMMs, Julius | HMM recognizer |  | ● Standard (Toolkit decoder.) |
| M07 Runtime aids | Julius 20k Japanese dictation toolkit | Toolkit lexicon and LM |  | ● Standard (Language model not described.) |
| M08 Output | Text | Text |  | ● Standard (Word transcript.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (Reference text of read sentences.) |
| M12 Evaluation | 24 clean test utterances; passes judged on test | 24 test sentences per condition, one speaker |  | ● Standard (No held-out set for the stopping rule (Sec. 1).) |
| M13 Hardware & limits | Laboratory microphone prototype | Skin-contact microphone |  | ● Standard (Sensor of [@nakajima2003icassp].) |

</details>

## Verdict

At publication the headline, 93.5% word accuracy on speaker-dependent Japanese 20k-word dictation of murmur through the stethoscopic microphone (one male speaker, 24 clean test utterances) [[1]](#ref-1), was level with the group's earlier 93.33% on another 24-sentence quiet test from monophones retrained on 2,100 murmur files [[2]](#ref-2); today the best murmur dictation result is 93.9% with a silicone NAM microphone (48 clean test utterances, 2005) [[3]](#ref-3), and no later study in the Appendix reports more with the stethoscopic microphone. The one changed component, the transfer from normal-speech models (M03), is standard: it adds repeated MAP to the group's own iterative MLLR [[4]](#ref-4), and its 0.17-point lead over retraining is one or two words<!--calc-->. The real finding sits inside the paper: at equal data and six passes, MAP beats MLLR from murmur-retrained models, 93.5% against 89.7% (Figures 8 and 10). Robustness to noise, claimed in the abstract, is not tested: all data are clean (Sec. 2.1).

## Against the field, component by component

### M03 Training and adaptation: MAP and MLLR from normal-speech or murmur-retrained models

**Usual approach:** 3 of the 4 earlier recognizers of unvoiced speech train a model on target-mode speech (Appendix): monophones retrained on 2,100 murmur files of one speaker [[2]](#ref-2), a whisper model from 4,000 sentences of 80 speakers [[5]](#ref-5), and whisper models in [[6]](#ref-6). 2 of the 4 adapt normal-speech models with MLLR, the group's six-pass MLLR (88.62% from 350 utterances, test pooled over quiet, music and TV news) [[4]](#ref-4) and [[6]](#ref-6); none of the 4 uses MAP (Appendix). The paper adds repeated MAP, alone or after MLLR.

**State of the art:** 93.9% word accuracy on the same dictation task with a silicone NAM microphone, MLLR combined with MAP, 350 adaptation and 48 clean test utterances of one male speaker, 2005 [[3]](#ref-3), repeated in [[7]](#ref-7); the same study gives the stethoscopic microphone 88.9%. The target is 0.4 points below, with another sensor and test<!--calc-->.

Against retraining, the margin is noise on different tests: the 2003 quiet row has about 360 words (0.28% insertions is one word), while the values in Figs. 7-12 need a test of at least about 600 words, so the two 24-sentence tests differ and 0.17 points is one or two words<!--calc-->.

The headline path is not data-matched with retraining: it retrains on 1,800 murmur utterances and adapts with 710 more (Sec. 2.1), 2,510 against 2,100<!--calc-->. The group's 2006 description of its male speaker's corpus gives 1,255 newspaper sentences read twice, also 2,510 [[8]](#ref-8) [concurrent], so both sets are very likely his<!--calc-->. The normal-speech path uses only the 710: MLLR then MAP reaches 92.7% at six passes (93.5% at four, Fig. 11), 0.6 points below retraining on a different test with about a third of the data<!--calc-->.

MLLR from normal-speech models gives 90.3% here (710 utterances, clean test, Fig. 7) against 88.62% in 2003 (350 utterances, pooled test) [[4]](#ref-4); the rise is smaller than the gap between quiet and pooled accuracy in the 2003 retraining table (93.33% against 90.83%) [[2]](#ref-2), so doubling the data shows no gain beyond the change of test<!--calc-->.

Within the paper the MAP step holds at equal data and six passes. From normal-speech models, MLLR then MAP cuts word errors by a quarter against MLLR alone (92.7% against 90.3%, Figures 7 and 11)<!--calc-->. From murmur-retrained models, MAP cuts them by 37% against MLLR (93.5% against 89.7%, Figures 8 and 10)<!--calc-->. The initial models matter for MAP, as the authors say (83.2% from normal-speech priors, Sec. 2.3). For repeating passes the paper credits iterative MLLR on normal speech [[9]](#ref-9) (Sec. 1); Jou et al. iterated MLLR on throat-microphone whisper [[10]](#ref-10) [concurrent].

Verdict: standard. MLLR and MAP are the speaker-adaptation methods the paper itself cites (its references 3 to 5); applied to murmur they tie retraining rather than beat it, on one speaker with passes chosen on the test.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur, one male speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Supervised adaptation with transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | MAP, or MLLR then MAP, repeated on 710 utterances | Model trained on target-mode speech (3) | 93.9% with a silicone microphone (stethoscopic 88.9%), other test, 2005 [[3]](#ref-3) | standard |
| M04 Use-time action | Non-audible murmur | Unvoiced dictation (whisper, murmur) | – | standard |
| M05 Sensors | Stethoscopic NAM microphone | Group's NAM microphone | – | standard |
| M06 Processing and decoding | MFCC, 3,000-state tied-mixture HMMs, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | Julius 20k Japanese dictation toolkit | Toolkit lexicon and LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | 24 clean test utterances; passes judged on test | 24 test sentences per condition, one speaker | – | standard |
| M13 Device and cost | Laboratory microphone prototype | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Noise (Abstract): all data are clean (Sec. 2.1), while the group's 2003 table shows accuracy falling from 93.33% in quiet to 90.00% with music [[2]](#ref-2), half as many errors again<!--calc-->.
- Combined against MAP (Sec. 2.4): "equal performance" from murmur-retrained models, yet at six passes MLLR then MAP gives 92.4% against 93.5% (Figures 10 and 12), 17% more word errors<!--calc-->.
- MAP with more data (Sec. 2.3): said to overtake MLLR; no experiment in Secs. 2.2-2.4 varies the adaptation data.
- Pass selection (Sec. 1): adaptation repeats "until no further improvement" with no held-out set. The abstract's 93.5% for MLLR plus MAP is the four-pass peak of Fig. 11, 0.8 points above its six-pass value<!--calc-->; MAP from murmur-retrained models holds 93.5% at five and six passes (Fig. 10).
- "Speaker-independent" (Sec. 2.2) labels models retrained on 1,800 murmur utterances, most likely of the test speaker [[8]](#ref-8); unadapted they reach 65.7%, far below the 93.33% of monophones retrained on 2,100 files [[2]](#ref-2).

## What the field needs next

- M03: retraining, iterative MLLR and MLLR then MAP at equal murmur data on one held-out test, passes fixed on a development set.
- M01 and M03: the comparison over several speakers, as planned (Sec. 3).
- M12: murmur in noise against an air microphone on the same sentences.

## Questions for the authors

- Were the 1,800 retraining utterances the test speaker's, and why are those models called speaker-independent?
- Are the 24 test sentences absent from the 710 adaptation and 1,800 retraining utterances?
- Which data decided the number of passes and the MAP scaling factor, and how many words do the 24 test utterances hold?

## Appendix: literature search

Target first public 2004-10 (Interspeech 2004 - ICSLP; the two collection records of this paper count as one). Prior: first public before 2004-04; [concurrent]: 2004-04 to 2005-04; [later]: after 2005-04. Standing compares the target with the quiet row of Table 1 in [[2]](#ref-2) (24 open-test sentences, one male speaker, same toolkit); the tests differ: about 360 words there, at least about 600 implied by the target's figure values<!--calc-->.

- M03, normal-speech-model-transfer-to-unvoiced-or-body-conducted-input (topic table, appended). Inclusion rule: recognizers for whispered, murmured or body-conducted speech that retrain, MAP- or MLLR-adapt or train from scratch; design compared is the transfer method, repetition of the adaptation pass and the amount of target-mode data; conversion without a recognizer, enhancement front ends and reviews excluded; versions of one study count once. Counts: slot-filled 1,526 unique studies; keyword matches 155 unique studies (177 entries), every entry dated and decided. Prior: 4 unique studies with a known design (the 2003 ICASSP study with its Eurospeech report merged, [[4]](#ref-4), and the known items [[5]](#ref-5) and [[6]](#ref-6), the latter from its abstract): model trained on target-mode speech 3 of 4, MLLR adaptation of a normal-speech model 2 of 4, repeated adaptation passes 1 of the 3 with a known pass count, MAP adaptation 0 of 4. Outside the population, iterative MLLR on normal speech [[9]](#ref-9). [concurrent]: 7 unique studies, among them [[10]](#ref-10). [later] study reporting a higher murmur dictation value: [[3]](#ref-3), repeated in [[7]](#ref-7) (silicone microphone). Whole-collection main-text search for MAP adaptation terms together with whisper, murmur, non-audible or conducted-sensor terms: 30 records, none first public before 2004-04 (years taken from the identifier where the record has none). Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7); [[8]](#ref-8) at its corpus description. Known-item recall 0.80 (4 of 5 seeds; Tatara 2002 missed); 0.83 for the earlier six-seed set of this topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Target. [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
2. <a id="ref-2"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, 5, V-708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; cited by the target; monophones retrained on 2,100 murmur files of one male speaker; the Eurospeech 2003 report of the same experiment is merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Applications of NAM Microphones in Speech Recognition for Privacy in Human-Machine Communication.” *Proc. INTERSPEECH 2005*, 2005, 3041-3044. doi:[10.21437/Interspeech.2005-149](https://doi.org/10.21437/Interspeech.2005-149). Same group; first report of the 93.9% silicone-microphone result. [later] [wiki: isca-heracleous05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05_interspeech/article.md)
4. <a id="ref-4"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; same group; cited by the target; iterative MLLR from normal-speech models. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
5. <a id="ref-5"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; not cited by the target; whisper model trained from 4,000 sentences. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
6. <a id="ref-6"></a>Itoh, T., Takeda, K., Itakura, F. “Acoustic Analysis and Recognition of Whispered Speech.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2001)*, 2001, 429-432. doi:[10.1109/ASRU.2001.1034676](https://doi.org/10.1109/ASRU.2001.1034676). Prior; not cited by the target; whisper-trained HMMs and MLLR-adapted normal-speech HMMs (abstract).
7. <a id="ref-7"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same group; best murmur dictation result (silicone NAM microphone). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy) [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
8. <a id="ref-8"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-4. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Same group; English version of the 2004 IEICE paper; describes the male speaker's murmur corpus. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)
9. <a id="ref-9"></a>Woodland, P. C., Pye, D., Gales, M. J. F. “Iterative Unsupervised Adaptation Using Maximum Likelihood Linear Regression.” *Proc. ICSLP 1996*, 1996, 1133-1136. doi:[10.21437/ICSLP.1996-252](https://doi.org/10.21437/ICSLP.1996-252). Prior; cited by the target; iterative unsupervised MLLR on normal speech.
10. <a id="ref-10"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Same conference; throat-microphone soft whisper; iterated supervised MLLR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)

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
- [`components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](../../components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv): M03 topic "normal-speech-model-transfer-to-unvoiced-or-body-conducted-input", every candidate paper with its decision (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/) (2004). First system to recognize both audible speech and murmur from one skin microphone (92.1%, 2004), never re-tested by another group; its noise advantage over a close-talking microphone is confounded.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.
- [Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation](../accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a/) (2003). Below retraining when published (88.62% vs 90.83% word accuracy on murmur dictation) with a sixth of the data; repeating the adaptation pass is the real gain; best today 93.9%.
- [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/) (2003). Skin-contact NAM microphone, murmur mode and HMM re-estimation are standard: one speaker; the noise-immunity claim contradicts the paper's own Table 1.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
