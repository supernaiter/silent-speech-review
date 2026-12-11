# Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation

Panikos Heracleous, Yoshitaka Nakajima, Akinobu Lee, Hiroshi Saruwatari, Kiyohiro Shikano. IEEE ASRU 2003, pp. 73-76, 2003. [doi:10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406)

## Verdict

At publication the headline, 88.62% word accuracy on Japanese 20k-word murmur dictation from 350 adaptation utterances [[1]](#ref-1), sat below the group's earlier 90.83% on a 72-utterance test of the same design, from monophones retrained on 2,100 murmur files of one male speaker [[2]](#ref-2); the best murmur dictation result today is 93.9% (silicone microphone, 48 clean test utterances, 2005) [later], where the stethoscopic microphone used here gave 88.9% [[3]](#ref-3). The one changed component, the transfer from normal-speech models (M03), is standard: MLLR adaptation of normal-speech models to unvoiced speech had been reported for whisper in 2001 [[4]](#ref-4), a work the paper does not cite, and what is new is repeating the adaptation pass on the same data. That repetition is the real finding, lifting the tied-mixture model from 65.34% to 88.62% (Fig. 8), and others took it up within a year [[5]](#ref-5), [[6]](#ref-6) [later]. It buys data, not accuracy: 2.21 points below retraining with one sixth of the murmur data<!--calc-->. The weakest claim is that murmur and normal speech end "comparable" (Sec. 3.3): 88.62% against 95.7% leaves murmur with 2.6 times the error rate<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: iterative MLLR from normal-speech models

**Usual approach:** All 3 earlier recognizers of unvoiced speech with a known transfer design train an acoustic model on target-mode speech (Appendix): monophones retrained on 2,100 murmur files from one speaker [[2]](#ref-2), a whisper model from 4,000 sentences of 80 speakers [[7]](#ref-7), and whisper models in [[4]](#ref-4), who also adapted normal-speech models to whisper with MLLR and found them worse (56% against 60% syllable accuracy, abstract). The paper adapts instead, repeating the MLLR pass on the same 350 utterances.

**State of the art:** 93.9% word accuracy on speaker-dependent 20k-word murmur dictation, silicone NAM microphone, MLLR combined with MAP over several iterations, 350 adaptation and 48 clean test utterances, one male speaker, 2005 [later] [[3]](#ref-3). With this paper's stethoscopic microphone it reports 88.9%.

Unadapted tied-mixture models score -0.81% (Fig. 8), a mismatch worse than the 27% that normal-speech models gave on whisper [[7]](#ref-7). One MLLR pass with 350 utterances reaches 65.34%; six passes reach 88.62%, cutting errors by two thirds<!--calc--> (Fig. 8). Monophones show the same pattern, 43.47% to 71.09% with 200 utterances (Figs. 4 and 5). None of the 3 earlier studies reports repeated adaptation passes (Appendix).

Against retraining with the same model type, iterative MLLR on monophones (71.09%, 200 utterances) stays far below monophones retrained on 2,100 files (90.83%) [[2]](#ref-2); the headline closes the gap only by also switching to a 3,000-state tied-mixture model. The group's [later] paper isolates the starting point: with 710 adaptation utterances and six iterations, normal-speech initial models reached 90.3% against 89.7% from murmur-retrained ones, and 93.5% with MAP added [[5]](#ref-5).

The authors show that iteration hurts normal speech, falling from 95.4% after one pass to 93.8% after six (Fig. 12, Sec. 3.3). The likely cause is that repeated passes fit the adaptation data; for murmur the large mismatch would hide that, and no held-out set checks it. Jou et al. ran supervised MLLR to about 50 iterations on throat-microphone whisper [[6]](#ref-6) [later], and Nakamura et al. used it for body-transmitted artificial speech, 6.4% to 64.7% [[8]](#ref-8) [later]. Verdict: standard: MLLR transfer to unvoiced speech predates the paper, and on the matched test the result stays below retraining.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read utterances in murmur; speaker count not stated | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Supervised adaptation; transcript source not stated | Transcript labels | – | standard |
| M03 Training and adaptation | Normal-speech HMMs, MLLR repeated six times on 350 utterances | Model trained on target-mode speech (3) | 93.9%, silicone NAM microphone, MLLR and MAP, 2005 [[3]](#ref-3) | standard |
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

- "Comparable" (Sec. 3.3): the authors credit the gap to normal speech's higher starting point; it remains 88.62% against 95.7%.
- Stopping rule. Sec. 2 iterates "until no further improvement" but names no selection data, so the count was judged on the 72 test utterances (monophones: 71.09% at five passes, 70.36% at six, Fig. 5). The effect is under one point (87.81% at five passes, Fig. 8), and the tied-mixture curve still rises at six, so saturation is not shown.
- Tied-mixture versus monophone (Sec. 3.2). The headline pair differs in data, passes and transform (350, six, means and variances against 200, five). At one pass and 350 utterances the gap remains, 65.34% against 41.55% (Figs. 4 and 7), but with 128 against 32 regression classes.
- Figures disagree: five passes give 87.81% in Fig. 8 and 87.6% in Fig. 12; the normal-speech start in Fig. 9, a class-count test, is called a one-utterance result (Sec. 3.3).

## What the field needs next

- M03: retraining against iterative MLLR at equal murmur data and the same model type, with the iteration count chosen on held-out utterances.
- M03: the same comparison over several speakers; [[2]](#ref-2) used one speaker and this paper states no speaker count.
- M12: per-condition accuracy with the noise level stated; the 72 utterances pool quiet, music and TV news (Sec. 3).

## Questions for the authors

- How many speakers recorded the adaptation and test data, and in how many sessions?
- Are the 72 test utterances the same as in [[2]](#ref-2), and are their sentences absent from the 350 adaptation utterances?
- Which regression-class count produced 88.62%?
- How can accuracy be negative (-0.81%): is it word accuracy with insertions counted?
- Which data decided when the iterations stop?

## Appendix: literature search

Target first public 2003-12 (ASRU 2003). Prior: first public before 2003-06; [concurrent]: 2003-06 to 2004-06; [later]: after 2004-06. The Eurospeech 2003 report of the ICASSP 2003 experiment is merged with it; [concurrent]: 0 other studies. Standing compares the target with [[2]](#ref-2), whose Table 1 reports 72 test utterances in the same three conditions with the same toolkit; the target does not state whether its test utterances or speaker are the same.

- M03, normal-speech-model-transfer-to-unvoiced-or-body-conducted-input (topic table, appended). Inclusion rule: recognizers for whispered, murmured or body-conducted speech that retrain, MAP- or MLLR-adapt or train from scratch; design compared is the transfer method, repetition of the adaptation pass and the amount of target-mode data; conversion without a recognizer, enhancement front ends and reviews excluded; versions of one study count once. Counts: slot-filled 1,526 unique studies; keyword matches 155 unique studies (177 entries), every entry dated and decided (79 years taken from the identifier). Prior: 3 unique studies with a known design (2 in the keyword matches plus the known items [[7]](#ref-7) and [[4]](#ref-4), the latter from its abstract): model trained on target-mode speech 3 of 3, MLLR adaptation of a normal-speech model 1 of 3, repeated adaptation passes 0 of 3. [concurrent]: none. [later] studies iterating the adaptation: [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[8]](#ref-8). Whole-collection main-text search for adaptation terms (MLLR, MAP, speaker or model adaptation) together with whisper, murmur, non-audible or conducted-sensor terms: 48 records, none first public before the target. Read: [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 0.83 (5 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a.bib](accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Target. [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
2. <a id="ref-2"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; cited by the target; retrained NAM monophones; the Eurospeech 2003 report of the same experiment is merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same group; best NAM dictation result. [later] [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
4. <a id="ref-4"></a>Itoh, T., Takeda, K., Itakura, F. “Acoustic Analysis and Recognition of Whispered Speech.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2001)*, 2001, 429-432. doi:[10.1109/ASRU.2001.1034676](https://doi.org/10.1109/ASRU.2001.1034676). Prior; not cited by the target; MLLR adaptation of normal-speech HMMs to whisper (abstract).
5. <a id="ref-5"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; iterative MLLR and MAP from normal-speech and NAM-retrained models. [later] [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Throat-microphone soft whisper; iterated supervised MLLR. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
7. <a id="ref-7"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; not cited by the target; whispered-speech 20K dictation. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
8. <a id="ref-8"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Proc. INTERSPEECH 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). Same institute; iterative MLLR for body-transmitted artificial speech. [later] [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)
