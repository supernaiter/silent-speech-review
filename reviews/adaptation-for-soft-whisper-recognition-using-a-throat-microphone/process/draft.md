# Adaptation for Soft Whisper Recognition Using a Throat Microphone

Jou, S.-C., Schultz, T., Waibel, A. · Interspeech 2004 – ICSLP · 2004 · [doi:10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565)

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02), using paired close-talking and throat recordings of normal speech to simulate throat-channel training data, and the model transfer (M03), stacking MLLR, FSA, speaker-adaptive training and adaptation pooled over the four test speakers. Both are standard. M03 follows the normal-speech-model adaptation of 2 of 3 prior studies and ends with the many-iteration MLLR of [[2]](#ref-2); M02 appears in 0 of 3 prior recognizers (Appendix) but is shown once. The drop from 99.3% to 32.9% WER rests on about 420 test words (inference), and every recipe and iteration count was chosen on that test set, a practice the follow-up concedes [[3]](#ref-3). The throat microphone is chosen for noise robustness (§3.1), which is never tested.

## Against the field, component by component

### M02 Training-only supervision: paired channels to simulate throat data

**Usual approach:** transcribed target-mode utterances only, 3 of 3 prior whisper and murmur recognizers (pattern match, unique studies, Appendix) [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). The paper adds paired close-talking and throat normal speech, fits one linear regression per phone and maps Broadcast News features into the throat channel (§3.4).

**State of the art:** in 2019, [later] distillation with about 6 hours of paired throat and close-talk speech (11 male speakers) reaches 12.9% CER on 6 male test speakers, Japanese voiced speech, from 14.3% for a throat-only model [[6]](#ref-6).

The target cites an air and bone microphone pair [[7]](#ref-7); [concurrent] work maps throat plus standard features to clean ones with a stereo-trained filter, both microphones worn at test [[8]](#ref-8). The target reverses the direction. Controls are sound: downsampling 60.5%, sigmoidal filtering 54.5%, LMR 49.8% (Tables 4–6). But §3.4 does not say whose speech fitted the transforms, the only paired corpus described is the test speakers' (§2.2), and voiced-phone transforms are applied to whisper. Verdict: standard; one test set, no spread reported.

### M03 Training and adaptation: normal-speech model to throat whisper

**Usual approach:** retrain or adapt a normal-speech HMM with target-mode data, 2 of 3 prior studies, one speaker each (pattern match, unique studies, Appendix) [[5]](#ref-5), [[2]](#ref-2). The paper adds FSA, FSA-SAT and a step pooled over its four speakers (§3.5–3.6).

**State of the art:** in 2024, a [later] self-supervised normal-speech model fine-tuned on 17 plus 3 hours reaches 9.22% WER on whispered Irish-English through an air microphone, with the same speakers' normal speech of identical texts in training [[9]](#ref-9); for murmur, [later] MLLR on 350 utterances gives 93.9% word accuracy, one speaker [[10]](#ref-10).

The last step, many-iteration MLLR, is the cited prior's recipe (§3.7) [[2]](#ref-2) and alone moves 36.9% to 32.9% (Table 10). Pooling over the test speakers (41.4% to 36.9%) yields a closed-set system; no held-out speaker is tested. Per speaker, supervised MLLR leaves 41.9% to 82.9% (Table 3), a spread larger than any later aggregate gain (inference), and no later result is per speaker. Verdict: standard.

### M04 Use-time action: soft whisper through a throat microphone

**Usual approach:** large-vocabulary HMM dictation of whisper or murmur, 3 of 6 prior unvoiced-speech recognizers (pattern match, unique studies, Appendix) [[4]](#ref-4), [[5]](#ref-5). The paper moves whisper to a throat microphone, in English.

**State of the art:** in 2024, an untuned general recognizer scores 18.8% WER on whispered Irish-English through an air microphone, 16.69% on normal speech [[9]](#ref-9).

After MLLR, soft whisper scores 29.0–30.5% through the close-talking and 58.8–60.0% through the throat microphone (Table 2): the sensor doubles the error (inference). "Soft" is not quantified (§1, footnote 1). Verdict: standard.

### M12 Evaluation: quiet room, closed speakers, selection on test

**Usual approach:** noise physically present, the 2 prior conducted-sensor studies, without levels (pattern match, unique studies, Appendix) [[5]](#ref-5). The paper tests in a quiet room only (§2.2).

**State of the art:** in 2025, a [later] whisper interface keeps WER mostly below 10% with noise up to 80 dB(A) present, on fixed phrases [[11]](#ref-11); NAM dictation falls from 83.7% to 53.3% word accuracy at 60 dBA [later] [[12]](#ref-12).

Two earlier ledger studies are fewer than the behind rule needs: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | BN corpus; 38 sentences per speaker | Read speech | – | standard |
| M02 Training-only supervision | Paired-channel phone-wise LMR | Target-mode transcripts only, of 3 prior (pattern match 3) | [[6]](#ref-6) (2019): 12.9% CER | standard |
| M03 Training and adaptation | MLLR, FSA, SAT, pooled speakers | Normal-speech HMM adapted, of 3 prior (pattern match 2) | [[9]](#ref-9) (2024): 9.22% WER | standard |
| M04 Use-time action | Soft whisper, throat microphone | Whisper or murmur LVCSR, of 6 prior (pattern match 3) | [[9]](#ref-9) (2024): 18.8% WER untuned | standard |
| M05 Sensors | Piezoelectric throat microphone | Air or skin-contact microphone | – | standard |
| M06 Processing and decoding | JRTk HMM, MFCC, LDA | HMM recognizer | – | standard |
| M07 Lexicon and LM | 40k lexicon, trigram | Toolkit LM | – | standard |
| M08 Output | Words | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read prompts | Prompt text | – | standard |
| M12 Evaluation | Quiet room, closed speakers | Noise present, of 2 prior (pattern match 2) | [[11]](#ref-11) (2025): WER mostly <10% at 80 dB(A) | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- Every soft-whisper throat WER in Tables 2–10 is a whole number of errors out of 420 words, every Table 3 cell out of 105 (inference): FSA-SAT over FSA (Table 7) is one word, 40 to 50 MLLR iterations (Table 9) two (inference). No spread is reported; the follow-up says smaller gains on this set are not significant [[3]](#ref-3).
- Feature stage (Table 6), MLLR variant and iteration count (Table 9) are chosen by test WER with no development set (§3), as the follow-up states for its own choice [[3]](#ref-3).
- The same system is 32.9% here (Table 10) and 33.8% as the follow-up's baseline [[3]](#ref-3), unexplained.

## What the field needs next

1. M12: held-out speakers, a development set, per-speaker WER with intervals.
2. M02: transforms fitted on speakers outside the test set and on whispered pairs, compared with test-time mapping [[8]](#ref-8) and distillation [[6]](#ref-6).
3. M12: throat and close-talking channels tested together in noise at stated levels.

## Questions for the authors

- Whose normal speech, and which sentences, fitted the phone transforms?
- Did all speakers read the same 12 test sentences, and how many words is the test set?
- Were the test texts in the language-model training data?
- How was WER aggregated over speakers?

## Appendix: literature search

Window: prior before 2004-04, [concurrent] 2004-04 to 2005-04, [later] after 2005-04. Versions of one study count once.

**M02 paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.** Inclusion rule: the M03 population below (recognizers of whispered, murmured or body-conducted speech that train or adapt an acoustic model); design compared is training-only supervision: transcribed target-mode utterances only, or also simultaneously recorded air and conducted channels used to learn a channel mapping or simulate target-channel training data; a test-time mapping with both microphones counts as paired data, not as simulated training data. Ledger counts: 31 slot-filled; 155 pattern match (unique studies), 29 more folders by full text. Usual design at the time: transcribed target-mode utterances only, 3 of 3 prior (pattern match, unique studies). Full-text mention counts (upper bounds): prior 3 studies, paired channels 0, mapping 0; [concurrent] 7, paired 0, mapping 2 [[8]](#ref-8), [[3]](#ref-3); [later] 162, paired 22, mapping 21, both 7. 29 recall-sample snippets: none before 2004-04. Cited by the target outside the population: [[7]](#ref-7). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2) (prior), [[6]](#ref-6) (state of the art). Known-item recall 1.0 (3 of 3).

**M03 normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.** Inclusion rule: recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal-speech models by retraining, MAP, MLLR-family adaptation or speaker-adaptive training, or train on the target mode from scratch; conversion without a recognizer, enhancement-only front ends and reviews excluded. Ledger counts: 1,526 slot-filled; 155 pattern match (unique studies). Usual design at the time: normal-speech HMM retrained or adapted, 2 of 3 prior (pattern match, unique studies); one unclassified prior (Itoh et al. 2001). [concurrent]: 7. Read in full: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4) (prior), [[3]](#ref-3) ([concurrent]), [[9]](#ref-9), [[10]](#ref-10) (state of the art). Known-item recall 0.83.

**M04 unvoiced-speech-recognition.** Inclusion rule: recognizers that decode text from speech without vocal-fold vibration (whisper, murmur, mimed or silent articulation) from any signal; imagined speech, mode classifiers, conversion without a recognizer and reviews excluded. Ledger counts: 5,595 slot-filled; 506 pattern match (unique studies), 62 more folders by full text. Usual design at the time: large-vocabulary HMM dictation of whisper or murmur, 3 of 6 prior (pattern match, unique studies); the others are mimed EMG vowels, Dutch lipreading with pooled whisper, and Itoh et al. 2001. [concurrent]: 6. Read in full: [[4]](#ref-4), [[5]](#ref-5) (prior), [[9]](#ref-9) (state of the art). Known-item recall 1.0.

**M12 body-conducted-sensor-noise-test-protocol.** Inclusion rule: recognizers using a body-conducted sensor together with an air microphone; design compared is whether quantitative noise tests expose the conducted sensor to the noise or add noise digitally to the air channel only. Ledger counts: 6,960 slot-filled; 123 pattern match (unique studies). Usual design at the time: noise physically present, 2 of 2 prior, no level stated (pattern match, unique studies); all years: physically present 44, added digitally 15 (pattern match, mention counts). Read in full: [[5]](#ref-5) (prior), [[8]](#ref-8) ([concurrent]), [[11]](#ref-11), [[12]](#ref-12) (state of the art). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptation-for-soft-whisper-recognition-using-a-throat-microphone.bib](adaptation-for-soft-whisper-recognition-using-a-throat-microphone.bib).

1. <a id="ref-1"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Target. [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE ASRU 2003*, 2003, 73-76. <https://naist.repo.nii.ac.jp/record/4483/files/ASRU_2003_73.pdf> Same-field prior; cited by the target. [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
3. <a id="ref-3"></a>Jou, S., Schultz, T., Waibel, A. “Whispery Speech Recognition Using Adapted Articulatory Features.” *Proc. IEEE ICASSP 2005*, 2005, I-1009-I-1012. doi:[10.1109/ICASSP.2005.1415287](https://doi.org/10.1109/ICASSP.2005.1415287). Same authors and data. [concurrent] [wiki: isca-whispery05](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-whispery05/article.md)
4. <a id="ref-4"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; whispered-speech dictation. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
5. <a id="ref-5"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; NAM microphone recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md)
6. <a id="ref-6"></a>Suzuki, T., Ogata, J., Tsunakawa, T., Nishida, M., Nishimura, M. “Knowledge Distillation for Throat Microphone Speech Recognition.” *Proc. Interspeech 2019*, 2019, 461-465. doi:[10.21437/Interspeech.2019-1597](https://doi.org/10.21437/Interspeech.2019-1597). Paired throat and close-talk data for training. [later] [wiki: isca-suzuki19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-suzuki19_interspeech/article.md)
7. <a id="ref-7"></a>Zheng, Y., Liu, Z., Zhang, Z., Sinclair, M., Droppo, J., Deng, L., et al. “Air- and Bone-Conductive Integrated Microphones for Robust Speech Detection and Enhancement.” *Proc. IEEE ASRU 2003*, 2003, 249-254. doi:[10.1109/ASRU.2003.1318449](https://doi.org/10.1109/ASRU.2003.1318449). Prior; cited by the target.
8. <a id="ref-8"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Throat plus standard microphone with a stereo-trained feature mapping. [concurrent] [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md) [wiki: isca-graciarena04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04-interspeech/article.md)
9. <a id="ref-9"></a>Farhadipour, A., Asadi, H., Dellwo, V. “Leveraging Self-Supervised Models for Automatic Whispered Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.21211](https://doi.org/10.48550/arXiv.2407.21211). arXiv:[2407.21211](https://arxiv.org/abs/2407.21211). Whispered-speech recognition from normal-speech models. [later] [wiki: arxiv-2407.21211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21211/article.md)
10. <a id="ref-10"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005. <https://naist.repo.nii.ac.jp/records/4824> Same field; NAM dictation after MLLR. [later] [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
11. <a id="ref-11"></a>Fukumoto, M. “Whisphone: Whispering Input Earbuds.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.01636](https://doi.org/10.48550/arXiv.2501.01636). arXiv:[2501.01636](https://arxiv.org/abs/2501.01636). Whisper input with noise present at recording. [later] [wiki: arxiv-2501.01636](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.01636/article.md)
12. <a id="ref-12"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). NAM dictation with noise played during recording. [later] [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)
