# Adaptation for Soft Whisper Recognition Using a Throat Microphone

Jou, S.-C., Schultz, T., Waibel, A. · Interspeech 2004 – ICSLP · 2004 · [doi:10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | BN corpus; 38 sentences per speaker | Read speech |  | ● Standard (Normal and soft whisper read per speaker.) |
| M02 Teacher signal | Paired-channel phone-wise LMR | Target-mode transcripts only, of 5 prior | 3 of 5 | ● Standard (2 prior paired mappings need both microphones at test; none simulates training data.) |
| M03 Train / calibrate | MLLR, FSA, SAT, pooled speakers | Normal-speech HMM adapted, of 3 prior with known design | 2 of 3 | ● Standard (Pooled over the 4 test speakers from LMR on (Sec. 3).) |
| M04 Use-time act | Soft whisper, throat microphone | Whisper or murmur LVCSR, of 5 prior with known design | 3 of 5 | ● Standard (Loudness of soft whisper not given.) |
| M05 Sensing | Piezoelectric throat microphone | Air or skin-contact microphone |  | ● Standard (Close-talking channel recorded alongside.) |
| M06 Decoding | JRTk HMM, MFCC, LDA | HMM recognizer |  | ● Standard (Baseline lineage.) |
| M07 Runtime aids | 40k lexicon, trigram | Toolkit LM |  | ● Standard (Test perplexity 231.75.) |
| M08 Output | Words | Text |  | ● Standard (–) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts | Prompt text |  | ● Standard (Test word count not stated.) |
| M12 Evaluation | Quiet room, closed speakers | Noise test, of 5 prior | 5 of 5 | ▼ Behind (5 of 5 prior tested noise; target quiet room only.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | ● Standard (Mobile use is motivation only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02), using paired close-talking and throat recordings of normal speech to simulate throat-channel training data, and the model transfer (M03), stacking MLLR, FSA, speaker-adaptive training and adaptation pooled over the four test speakers. Both are standard: M03 follows the normal-speech adaptation of 2 of 3 prior studies and ends with the iterative MLLR of [[2]](#ref-2); M02 reverses the direction of prior stereo-trained mappings [[3]](#ref-3), [[4]](#ref-4) but is shown once. The evaluation (M12) is behind: every earlier conducted-sensor recognizer tested noise, while the authors chose the throat microphone for its "potential advantage of noise robustness" (§3.1) and record only in a quiet room (§2.2). The drop from 99.3% to 32.9% WER rests on about 420 test words (inference), with recipes and iteration counts chosen on that test set.

## Against the field, component by component

### M02 Training-only supervision: paired channels to simulate throat data

**Usual approach:** transcribed target-mode utterances only, 3 of 5 prior studies (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2); the other 2 learn a mapping from paired channels and need both microphones at test [[3]](#ref-3), [[4]](#ref-4). The paper fits one regression per phone on paired normal speech and maps Broadcast News features into the throat channel (§3.4), needing only the throat microphone at test.

**State of the art:** in 2019, [later] distillation with about 6 hours of paired throat and close-talk speech (11 male speakers) reaches 12.9% CER on 6 male test speakers, Japanese voiced speech, from 14.3% for a throat-only model [[7]](#ref-7).

No prior study simulates target-channel training data (0 of 5, Appendix). The authors state that all steps except MLLR and FSA use "the adaptation data of all test speakers" (§3); the only paired corpus described is those speakers' (§2.2), and voiced-phone transforms are applied to whisper. Verdict: standard, on one test set.

### M03 Training and adaptation: normal-speech model to throat whisper

**Usual approach:** retrain or adapt a normal-speech HMM with target-mode data, 2 of 3 prior studies with a known design, one speaker each (Appendix) [[6]](#ref-6), [[2]](#ref-2). The paper adds FSA, FSA-SAT and pooled steps (§3.5–3.6).

**State of the art:** in 2024, a [later] normal-speech self-supervised model fine-tuned on 17 hours of whispered and normal speech plus 3 hours of normal speech reaches 9.22% WER on whispered Irish-English through an air microphone, with the test texts' normal-speech versions in training [[8]](#ref-8).

The last step, iterative MLLR, is the cited prior's recipe (§3.7) [[2]](#ref-2) and alone moves 36.9% to 32.9% (Table 10). Since §3 pools all four test speakers' data from LMR on (60.0% to 32.9%, Table 10), the system is fitted to its test speakers. Per speaker, supervised MLLR leaves 41.9% to 82.9% (Table 3). Verdict: standard.

### M04 Use-time action: soft whisper through a throat microphone

**Usual approach:** large-vocabulary HMM dictation of whisper or murmur, 3 of 5 prior unvoiced-speech recognizers with a known design (Appendix) [[5]](#ref-5), [[6]](#ref-6). The paper moves whisper to a throat microphone.

**State of the art:** in 2024, a [later] untuned general recognizer scores 18.8% WER on whispered Irish-English read speech, air microphone, 33 utterances per speaker [[8]](#ref-8): a no-adaptation reference, no throat microphone.

After MLLR, soft whisper scores 29.0–30.5% through the close-talking and 58.8–60.0% through the throat microphone (Table 2): the sensor doubles the error (inference). "Soft" is not quantified (§1, footnote 1). Verdict: standard.

### M12 Evaluation: quiet room, closed speakers, selection on test

**Usual approach:** recognition tested with noise present at the conducted sensor, 5 of 5 prior studies (Appendix): music or TV news playing [[6]](#ref-6), [[2]](#ref-2), an interfering talker [[3]](#ref-3), tank noise [[4]](#ref-4), extreme noise [[9]](#ref-9). The paper tests a quiet room only (§2.2).

**State of the art:** in 2025, a [later] in-ear whisper interface keeps WER mostly below 10% with noise at 80 dB(A), one speaker, 15 Japanese phrases [[10]](#ref-10).

Verdict: behind; all three read priors test noise [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | BN corpus; 38 sentences per speaker | Read speech | – | standard |
| M02 Training-only supervision | Paired-channel phone-wise LMR | Target-mode transcripts only, of 5 prior (pattern match 3) | [[7]](#ref-7) (2019): 12.9% CER | standard |
| M03 Training and adaptation | MLLR, FSA, SAT, pooled speakers | Normal-speech HMM adapted, of 3 prior with known design (pattern match 2) | [[8]](#ref-8) (2024): 9.22% WER | standard |
| M04 Use-time action | Soft whisper, throat microphone | Whisper or murmur LVCSR, of 5 prior with known design (pattern match 3) | [[8]](#ref-8) (2024): 18.8% WER untuned, air microphone | standard |
| M05 Sensors | Piezoelectric throat microphone | Air or skin-contact microphone | – | standard |
| M06 Processing and decoding | JRTk HMM, MFCC, LDA | HMM recognizer | – | standard |
| M07 Lexicon and LM | 40k lexicon, trigram | Toolkit LM | – | standard |
| M08 Output | Words | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read prompts | Prompt text | – | standard |
| M12 Evaluation | Quiet room, closed speakers | Noise test, of 5 prior (pattern match 5) | [[10]](#ref-10) (2025): WER mostly <10% at 80 dB(A), 1 speaker | behind |
| M13 Device and cost | Laboratory, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- Every soft-whisper throat WER in Tables 2–10 is a whole number of errors out of 420 words, every Table 3 cell out of 105 (inference): FSA-SAT over FSA (Table 7) is one word, 40 to 50 MLLR iterations (Table 9) two (inference). No spread is reported; the follow-up calls its own smaller gains on this set not significant [[11]](#ref-11).
- Table 3's diagonal pools to 58.8% (inference): Table 2's supervised-plus-unsupervised MLLR, not its supervised 60.0%.
- Feature stage (Table 6), MLLR variant and iteration count (Table 9) are chosen by test WER with no development set (§3); the follow-up concedes this for its own model choice [[11]](#ref-11).
- The same system is 32.9% here (Table 10) and 33.8% as the follow-up's baseline [[11]](#ref-11), unexplained.

## What the field needs next

1. M12: held-out speakers, a development set, per-speaker WER with intervals.
2. M02: transforms fitted on other speakers and on whispered pairs, compared with test-time mapping [[12]](#ref-12) and distillation [[7]](#ref-7).
3. M12: throat and close-talking channels tested together in noise at stated levels.

## Questions for the authors

- Which of each speaker's normal-speech sentences fitted the phone transforms?
- Did all speakers read the same 12 test sentences, and how many words is the test set?
- Were the test texts in the language-model training data?
- How was WER aggregated over speakers?

## Appendix: literature search

Window: prior before 2004-04, [concurrent] 2004-04 to 2005-04, [later] after 2005-04. Versions of one study count once.

**M02 paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.** Inclusion rule: recognizers of whispered, murmured or body-conducted speech that train or adapt an acoustic model (the M03 population below), plus conducted-sensor recognizers fed through a mapping learned from paired channels; design compared is training-only supervision: target-mode transcripts only, or simultaneously recorded air and conducted channels used to learn a mapping or to simulate target-channel training data; a test-time mapping needing both microphones counts as paired data, not as simulated training data. Ledger counts: 31 slot-filled; 155 pattern match (unique studies), 29 more studies by full text, all after 2004-04. Prior: 5 studies; transcripts only 3 [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2); test-time paired mapping 2 [[3]](#ref-3), [[4]](#ref-4); simulated training data 0. Full-text mention counts (upper bounds): [concurrent] 7, paired 0, mapping 2 [[12]](#ref-12), [[11]](#ref-11); [later] 162, paired 22, mapping 21, both 7. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3) (prior), [[7]](#ref-7) (state of the art). Known-item recall 1.0 (3 of 3).

**M03 normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.** Inclusion rule: recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal-speech models by retraining, MAP, MLLR-family adaptation or speaker-adaptive training, or train on the target mode from scratch; conversion without a recognizer, enhancement-only front ends and reviews excluded. Ledger counts: 1,526 slot-filled; 155 pattern match (unique studies). Prior: 4 studies, 3 with a known design; normal-speech HMM retrained or adapted 2, whisper model from scratch 1 [[5]](#ref-5); Itoh et al. 2001 (doi:10.1109/ASRU.2001.1034676) does not report its transfer method. [concurrent]: 7. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5) (prior), [[11]](#ref-11) ([concurrent]), [[8]](#ref-8) (state of the art), [[13]](#ref-13) ([later]). Known-item recall 0.83.

**M04 unvoiced-speech-recognition.** Inclusion rule: recognizers that decode text from speech without vocal-fold vibration (whisper, murmur, mimed or silent articulation) from any signal; imagined speech, mode classifiers, conversion without a recognizer and reviews excluded. Ledger counts: 5,595 slot-filled; 506 pattern match (unique studies), 62 more studies by full text. Prior: 6 studies, 5 with a known design; large-vocabulary HMM dictation of whisper or murmur 3, mimed EMG vowels 1, Dutch lipreading with pooled whisper 1; Itoh et al. 2001 does not report its task scale. [concurrent]: 6. Read in full: [[5]](#ref-5), [[6]](#ref-6) (prior), [[8]](#ref-8) (state of the art). Known-item recall 1.0.

**M12 body-conducted-sensor-noise-test-protocol.** Inclusion rule: recognizers using a body-conducted sensor together with an air microphone; design compared is whether quantitative noise tests expose the conducted sensor to the noise or add noise digitally to the air channel only. Ledger counts: 6,960 slot-filled; 123 pattern match (unique studies). Prior: 5 studies, all tested with noise present: 2 in the ledger [[6]](#ref-6), [[2]](#ref-2) and 3 more [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9); 0 tested in quiet only. All years: physically present 44, added digitally 15 (pattern match, mention counts). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3) (prior), [[12]](#ref-12) ([concurrent]), [[10]](#ref-10) (state of the art), [[14]](#ref-14) ([later]). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Target. [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md) [wiki: isca-jou04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04-interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE ASRU 2003*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Prior; cited by the target. [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
3. <a id="ref-3"></a>Zheng, Y., Liu, Z., Zhang, Z., Sinclair, M., Droppo, J., Deng, L., et al. “Air- and Bone-Conductive Integrated Microphones for Robust Speech Detection and Enhancement.” *Proc. IEEE ASRU 2003*, 2003, 249-254. doi:[10.1109/ASRU.2003.1318449](https://doi.org/10.1109/ASRU.2003.1318449). Prior; cited by the target; air and bone headset.
4. <a id="ref-4"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; stereo-trained mapping, tank noise.
5. <a id="ref-5"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; whispered-speech dictation. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
6. <a id="ref-6"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; NAM microphone recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md)
7. <a id="ref-7"></a>Suzuki, T., Ogata, J., Tsunakawa, T., Nishida, M., Nishimura, M. “Knowledge Distillation for Throat Microphone Speech Recognition.” *Proc. Interspeech 2019*, 2019, 461-465. doi:[10.21437/Interspeech.2019-1597](https://doi.org/10.21437/Interspeech.2019-1597). Paired throat and close-talk data for training. [later] [wiki: isca-suzuki19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-suzuki19_interspeech/article.md)
8. <a id="ref-8"></a>Farhadipour, A., Asadi, H., Dellwo, V. “Leveraging Self-Supervised Models for Automatic Whispered Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.21211](https://doi.org/10.48550/arXiv.2407.21211). arXiv:[2407.21211](https://arxiv.org/abs/2407.21211). Whispered-speech recognition from normal-speech models. [later] [wiki: arxiv-2407.21211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21211/article.md)
9. <a id="ref-9"></a>Strand, O. M., Holter, T., Egeberg, A., Stensby, S. “On the Feasibility of ASR in Extreme Noise Using the PARAT Earplug Communication Terminal.” *Proc. IEEE ASRU 2003*, 2003, 315-320. doi:[10.1109/ASRU.2003.1318460](https://doi.org/10.1109/ASRU.2003.1318460). Prior; earplug terminal in extreme noise.
10. <a id="ref-10"></a>Fukumoto, M. “Whisphone: Whispering Input Earbuds.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.01636](https://doi.org/10.48550/arXiv.2501.01636). arXiv:[2501.01636](https://arxiv.org/abs/2501.01636). Whisper input with noise present at recording. [later] [wiki: arxiv-2501.01636](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.01636/article.md)
11. <a id="ref-11"></a>Jou, S., Schultz, T., Waibel, A. “Whispery Speech Recognition Using Adapted Articulatory Features.” *Proc. IEEE ICASSP 2005*, 2005, I-1009-I-1012. doi:[10.1109/ICASSP.2005.1415287](https://doi.org/10.1109/ICASSP.2005.1415287). Same authors and data. [concurrent] [wiki: isca-whispery05](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-whispery05/article.md)
12. <a id="ref-12"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Throat plus standard microphone with a stereo-trained feature mapping. [concurrent] [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md) [wiki: isca-graciarena04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04-interspeech/article.md)
13. <a id="ref-13"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same field; NAM dictation after MLLR. [later] [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
14. <a id="ref-14"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). NAM dictation with noise played during recording. [later] [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)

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
- [`components/M02/paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv`](../../components/M02/paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv): M02 topic "paired-channel-training-data-for-unvoiced-or-body-conducted-recognition", every candidate paper with its decision (31 slot-filled, 155 pattern match, usual design in 3, 5 read in full)
- [`components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](../../components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv): M03 topic "normal-speech-model-transfer-to-unvoiced-or-body-conducted-input", every candidate paper with its decision (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)
- [`components/M04/unvoiced-speech-recognition.csv`](../../components/M04/unvoiced-speech-recognition.csv): M04 topic "unvoiced-speech-recognition", every candidate paper with its decision (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- [`components/M12/body-conducted-sensor-noise-test-protocol.csv`](../../components/M12/body-conducted-sensor-noise-test-protocol.csv): M12 topic "body-conducted-sensor-noise-test-protocol", every candidate paper with its decision (6960 slot-filled, 123 pattern match, usual design in 44, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation (M03) is ahead for its time; the audible vs non-audible test (M04) is new but confounded with recording block.
- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs (M06) and a trigram LM (M07) are new to sEMG but standard; one speaker, one session (M12, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding (M06) and F1/F2 output (M08) are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding (M05, M06) departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification (M06) is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG (M04) is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
