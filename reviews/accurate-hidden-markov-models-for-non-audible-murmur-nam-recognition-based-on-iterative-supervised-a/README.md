# Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation

Panikos Heracleous, Yoshitaka Nakajima, Akinobu Lee, Hiroshi Saruwatari, Kiyohiro Shikano. IEEE ASRU 2003, pp. 73-76, 2003. [doi:10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read utterances in murmur; speaker count not stated | Read sentences, one speaker |  | ● Standard (Speaker count and sessions not stated (Sec. 3).) |
| M02 Teacher signal | Supervised adaptation; transcript source not stated | Transcript labels |  | ● Standard (Labels of the adaptation utterances are not described (Abstract, Sec. 4).) |
| M03 Train / calibrate | Normal-speech HMMs, MLLR repeated six times on 350 utterances | Model trained on target-mode speech | 3 of 3 | ● Standard (Repetition lifts 65.34% to 88.62%; repeated MLLR known for normal speech [@woodland1996iterative]; retraining on 2,100 files gave 90.83% [@nakajima2003icassp].) |
| M04 Use-time act | Non-audible murmur | Unvoiced dictation (whisper, murmur) |  | ● Standard (The group's speaking mode [@nakajima2003icassp].) |
| M05 Sensing | Stethoscopic NAM microphone | Group's NAM microphone |  | ● Standard (Same sensor as [@nakajima2003icassp].) |
| M06 Decoding | MFCC, monophone or 3,000-state tied-mixture HMMs, Julius | HMM recognizer |  | ● Standard (Toolkit decoder.) |
| M07 Runtime aids | Julius 20k Japanese dictation toolkit | Toolkit lexicon and LM |  | ● Standard (Language-model configuration not stated (Sec. 3).) |
| M08 Output | Text | Text |  | ● Standard (Word transcript.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (Reference text of read sentences.) |
| M12 Evaluation | 72 pooled test utterances; iteration count judged on test | Same 72-utterance test design |  | ● Standard (Selection on the test set moves the headline by about one point (87.61% at five passes, Fig. 8); no per-condition results.) |
| M13 Hardware & limits | Laboratory microphone prototype | Skin-contact microphone |  | ● Standard (Attachment for daily use left open (Sec. 4).) |

</details>

## Verdict

At publication the headline, 88.62% word accuracy on Japanese 20k-word murmur dictation from 350 adaptation utterances [[1]](#ref-1), sat below the group's earlier 90.83% on a 72-utterance test of the same design, from monophones retrained on 2,100 murmur files of one speaker [[2]](#ref-2); the best murmur dictation results today are 93.9% (silicone microphone, 48 clean test utterances, 2005) [[3]](#ref-3) and, with the stethoscopic microphone used here, 93.5% (710 adaptation and 24 clean test utterances, 2004) [[4]](#ref-4) [later]. The one changed component, the transfer from normal-speech models (M03), is standard: MLLR adaptation of normal-speech models to unvoiced speech had been reported for whisper in 2001 [[5]](#ref-5), a work the paper does not cite, and repeated MLLR passes were known for normal speech [[6]](#ref-6); what is new is applying them to the normal-to-murmur mismatch. That application is the real finding, lifting the tied-mixture model from 65.34% to 88.62% (Fig. 8), taken up within a year [[4]](#ref-4), [[7]](#ref-7) [later]. It buys data, not accuracy: 2.21 points below retraining with one sixth of the murmur data<!--calc-->. The weakest claim is the hedged comparability of the best murmur and normal-speech results (Sec. 3.3): 88.62% against 95.7% leaves murmur with 2.6 times the error rate<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: iterative MLLR from normal-speech models

**Usual approach:** All 3 earlier recognizers of unvoiced speech with a known transfer design train an acoustic model on target-mode speech (Appendix): monophones retrained on 2,100 murmur files from one speaker [[2]](#ref-2), a whisper model from 4,000 sentences of 80 speakers [[8]](#ref-8), and whisper models in [[5]](#ref-5), who also adapted normal-speech models to whisper with MLLR and found them worse (56% against 60% syllable accuracy, abstract). The paper adapts instead, repeating MLLR on the same 350 utterances.

**State of the art:** 93.9% word accuracy on speaker-dependent 20k-word murmur dictation, silicone NAM microphone, iterated MLLR and MAP, 350 adaptation and 48 clean test utterances, 2005 [later] [[3]](#ref-3). With the stethoscopic microphone the best is 93.5% (710 adaptation, 24 clean test utterances, 2004) [later] [[4]](#ref-4); neither shares the pooled 72-utterance test.

Unadapted tied-mixture models score -0.81% (Fig. 8), echoing the 27% that normal-speech models gave on whisper (different metric and speakers) [[8]](#ref-8). One MLLR pass with 350 utterances reaches 65.34%; six passes reach 88.62%, cutting errors by two thirds<!--calc--> (Fig. 8). Monophones show the same pattern, 43.47% to 71.09% with 200 utterances (Figs. 4 and 5). None of the 2 earlier unvoiced-speech studies with a known pass count repeats the adaptation (Appendix); the group later called its method similar to iterative MLLR for normal speech [[6]](#ref-6) (Sec. 1 of [[4]](#ref-4)).

With the model type held, iterative MLLR on monophones (71.09%, 200 utterances) stays far below monophones retrained on 2,100 files (90.83%) [[2]](#ref-2); the headline narrows the gap only by also moving to a 3,000-state tied-mixture model. With 710 adaptation utterances and six passes, normal-speech initial models later reached 90.3% against 89.7% from murmur-retrained ones, and 93.5% with MAP added, peaking at four passes (92.7% at six) [[4]](#ref-4).

The authors show that iteration hurts normal speech, falling from 95.4% after one pass to 93.8% after six (Fig. 12, Sec. 3.3). Repeated passes likely fit the adaptation data, which the murmur mismatch would hide; no held-out set checks it. Later, Jou et al. ran supervised MLLR to about 50 iterations on throat-microphone whisper [[7]](#ref-7) [later]. Verdict: standard: MLLR transfer to unvoiced speech and repeated MLLR passes both predate the paper, and on the same 72-utterance test design the result stays below retraining.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read utterances in murmur; speaker count not stated | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Supervised adaptation; transcript source not stated | Transcript labels | – | standard |
| M03 Training and adaptation | Normal-speech HMMs, MLLR repeated six times on 350 utterances | Model trained on target-mode speech (3) | 93.9%, silicone microphone, 48 clean test utterances, 2005 [[3]](#ref-3); 93.5% with the stethoscopic microphone, 24 clean test utterances, 2004 [[4]](#ref-4) | standard |
| M04 Use-time action | Non-audible murmur | Unvoiced dictation (whisper, murmur) | – | standard |
| M05 Sensors | Stethoscopic NAM microphone | Group's NAM microphone | – | standard |
| M06 Processing and decoding | MFCC, monophone or 3,000-state tied-mixture HMMs, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | Julius 20k Japanese dictation toolkit | Toolkit lexicon and LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | 72 pooled test utterances; iteration count judged on test | Same 72-utterance test design | – | standard |
| M13 Device and cost | Laboratory microphone prototype | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Sec. 3.3: the best results "might be considered to be comparable", the gap credited to normal speech's higher starting point; it remains 88.62% against 95.7%.
- Stopping rule. Sec. 2 iterates "until no further improvement" but names no selection data, so the count was judged on the 72 test utterances (monophones: 71.09% at five passes, 70.36% at six, Fig. 5). For the headline the effect is about one point (87.61% at five passes, Fig. 8), and the curve still rises at six, so saturation is not shown.
- Tied-mixture versus monophone (Sec. 3.2): the headline pair differs in data and passes (350 and six against 200 and five); at one pass and 350 utterances the gap remains, 65.34% against 41.55% (Figs. 4 and 7), but with 128 against 32 regression classes.
- The normal-speech start in Fig. 9, a class-count test with 25 utterances, is called a one-utterance result (Sec. 3.3).

## What the field needs next

- M03: retraining against iterative MLLR at equal data and model type, passes chosen on held-out utterances.
- M03: the same comparison over several speakers; [[2]](#ref-2) used one speaker and this paper states no speaker count.
- M12: per-condition accuracy with noise levels; the 72 utterances pool three conditions (Sec. 3).

## Questions for the authors

- How many speakers and sessions supplied the adaptation and test data?
- Are the 72 test utterances the same as in [[2]](#ref-2), and are their sentences absent from the 350 adaptation utterances?
- Which regression-class count produced 88.62%, and how does accuracy go negative (-0.81%)?
- Which data decided when iterations stop?

## Appendix: literature search

Target first public 2003-12 (ASRU 2003). Prior: first public before 2003-06; [concurrent]: 2003-06 to 2004-06; [later]: after 2004-06. The Eurospeech 2003 report of the ICASSP 2003 experiment is merged with it; [concurrent]: 0 other studies. Standing compares the target with [[2]](#ref-2), whose Table 1 reports 72 test utterances in the same three conditions with the same toolkit; the target does not state whether its test utterances or speaker are the same.

- M03, normal-speech-model-transfer-to-unvoiced-or-body-conducted-input (topic table, appended). Inclusion rule: recognizers for whispered, murmured or body-conducted speech that retrain, MAP- or MLLR-adapt or train from scratch; design compared is the transfer method, repetition of the adaptation pass and the amount of target-mode data; conversion without a recognizer, enhancement front ends and reviews excluded; versions of one study count once. Counts: slot-filled 1,526 unique studies; keyword matches 155 unique studies (177 entries), every entry dated and decided (79 years taken from the identifier). Prior: 3 unique studies with a known design (2 in the keyword matches plus the known items [[8]](#ref-8) and [[5]](#ref-5), the latter from its abstract): model trained on target-mode speech 3 of 3, MLLR adaptation of a normal-speech model 1 of 3, repeated adaptation passes 0 of the 2 with a known pass count (Itoh 2001 unknown). Outside the population, iterative MLLR on normal speech [[6]](#ref-6). [concurrent]: none. [later] studies iterating the adaptation: [[4]](#ref-4), [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9). Whole-collection main-text search for adaptation terms (MLLR, MAP, speaker or model adaptation) together with whisper, murmur, non-audible or conducted-sensor terms: 48 records, none first public before the target. Read: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9). Known-item recall 0.83 (5 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Target. [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
2. <a id="ref-2"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; cited by the target; retrained NAM monophones; the Eurospeech 2003 report of the same experiment is merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same group; best NAM dictation result. [later] [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
4. <a id="ref-4"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; iterative MLLR and MAP from normal-speech and NAM-retrained models. [later] [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
5. <a id="ref-5"></a>Itoh, T., Takeda, K., Itakura, F. “Acoustic Analysis and Recognition of Whispered Speech.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2001)*, 2001, 429-432. doi:[10.1109/ASRU.2001.1034676](https://doi.org/10.1109/ASRU.2001.1034676). Prior; not cited by the target; MLLR adaptation of normal-speech HMMs to whisper (abstract).
6. <a id="ref-6"></a>Woodland, P. C., Pye, D., Gales, M. J. F. “Iterative Unsupervised Adaptation Using Maximum Likelihood Linear Regression.” *Proc. ICSLP 1996*, 1996, 1133-1136. doi:[10.21437/ICSLP.1996-252](https://doi.org/10.21437/ICSLP.1996-252). Prior; iterative MLLR on normal speech; cited by the group's Interspeech 2004 paper, not by the target.
7. <a id="ref-7"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Throat-microphone soft whisper; iterated supervised MLLR. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
8. <a id="ref-8"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; not cited by the target; whispered-speech 20K dictation. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
9. <a id="ref-9"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Proc. INTERSPEECH 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). Same institute; iterative MLLR for body-transmitted artificial speech. [later] [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)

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

- [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/) (2003). Skin-contact NAM microphone, murmur mode and HMM re-estimation are standard: one speaker; the noise-immunity claim contradicts the paper's own Table 1.
- [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/) (2004). First system to recognize both audible speech and murmur from one skin microphone (92.1%, 2004), never re-tested by another group; its noise advantage over a close-talking microphone is confounded.
- [Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone](../non-audible-murmur-nam-speech-recognition-using-a-stethoscopic-nam-microphone/) (2004). Level with retraining when published (93.5% vs 93.33% word accuracy on murmur dictation, different tests); a second adaptation step (MAP) adds a real gain; noise untested; best today 93.9%.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
