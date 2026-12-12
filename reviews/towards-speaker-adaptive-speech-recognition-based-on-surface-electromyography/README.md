# Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography

Wand, M., Schultz, T. · BIOSIGNALS 2009 (Porto) · 2009 · [doi:10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Broadcast News sentences, 40 per session for training | Read prompted sentences |  | ● Standard (Same protocol as the group's earlier single-speaker corpus.) |
| M02 Teacher signal | Time alignment from the simultaneously recorded audio | Labels from parallel audio |  | ● Standard (Forced alignment with a Broadcast News recognizer.) |
| M03 Train / calibrate | Training on other speakers, held-out test speaker, MLLR on one session | Per-speaker models; no held-out speaker | 9 of 8,995 | ▲ Ahead (First continuous-speech recognition on held-out speakers; adapted systems trail per-speaker training on average (read from Fig. 4).) |
| M04 Use-time act | Audible speech; mouthed half not evaluated | Audible or mouthed speech |  | ● Standard (Authors restrict to audible speech for comparability (Sec. 2).) |
| M05 Sensing | Five facial EMG channels, 600 Hz | Facial surface-EMG electrode pairs |  | ● Standard (Electrode positions vary across speakers (Sec. 4.3).) |
| M06 Decoding | Decision-tree clustered generalized triphones, 600 codebooks | Whole-word or isolated units (8 of 12); context-independent phones in continuous decoding (3 of 12) |  | ● Standard (Context-dependent EMG units predate it; 11.5% relative gain on a pooled model.) |
| M07 Runtime aids | Trigram Broadcast News LM, decoding list = 101 test words | Closed decoding list |  | ● Standard (Perplexity 24.24 on the test sentences.) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (–) |
| M12 Evaluation | WER per session, 26 sessions, 10 test sentences each | Per-session or per-speaker WER |  | ● Standard (No spread or test behind "significantly"; LM weight, delay and tree size set without a named development set.) |
| M13 Hardware & limits | Wired laboratory recording, offline | Wired laboratory set-up |  | ● Standard (–) |

</details>

## Verdict

At publication this paper [[1]](#ref-1) gave the first recognition of continuous speech from surface EMG on speakers left out of training (Appendix): about 83% WER unadapted and about 66% after MLLR adaptation on one session (read from Fig. 4), against 57.27% for speaker-dependent models (Sec. 4.1); the best earlier continuous EMG result, 29.9% WER [[2]](#ref-2), is speaker-dependent on one speaker with about 10 times the training data; no later result matches the condition; the nearest gives 99.9% WER on held-out speakers and unseen sentences, 31.9% only when the test sentences stay in pretraining [[3]](#ref-3). Cross-speaker training with adaptation (M03) is ahead as a first demonstration, but on the same 40 target sentences a speaker-dependent model beats the adapted one in most sessions, as the authors concede (Sec. 4.3). The context-dependent acoustic model (M06) is standard, and "the first report ever on context-dependent modeling for an EMG recognizer" (Sec. 4.5) is contradicted by a paper in its own reference list [[4]](#ref-4). Its 11.5% relative gain comes from a pooled model that includes the test speakers and still trails speaker-dependent models (60.97% against 57.27%).

## Against the field, component by component

### M03 Training and adaptation: held-out speakers and MLLR

**Usual approach:** Of 12 surface-EMG decoders first public before 2008-07, 9 train per speaker or on one speaker and 3 isolated-word classifiers are unresolved; none decodes continuous speech on a speaker left out of training (Appendix). The paper trains on all speakers but the test speaker and adapts with MLLR on one session (Secs. 3.4, 4.3).

**State of the art:** Later work kept the recipe [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); Le et al. [[3]](#ref-3) [later] (2026) pretrain on 26 participants and calibrate on the held-out one: 99.9% WER on unseen sentences, 31.9% on sentences seen in pretraining; neither matches this condition.

Among 16 earlier recognizers from speech-production signals, one tested across subjects, on averaged EEG trials of 7 isolated words (16 and 18 of 35 correct for internal speech) [[8]](#ref-8); the group itself had written that "speaker independence is not crucial" [[9]](#ref-9). The authors claim this first (Sec. 1), the search confirms it (Appendix), and the [concurrent] Meltzner et al. still recognize words "limited to the speaker-dependent case" [[10]](#ref-10): a first demonstration over 13 speakers and 26 sessions.

Against per-speaker training on the same 40 sentences of one session (Sec. 4.3), adaptation is about 9 points worse<!--calc-->. Adaptation wins mainly where speaker-dependent training fails (speakers 8 and 9, partly 2 and 4, Sec. 4.3) and, on the larger speaker 14 set, only at 10 training sentences (Sec. 4.4, Fig. 5). Verdict: ahead (first demonstration); a benefit of adaptation over per-speaker training is not shown.

### M06 Decoding: context-dependent phone units

**Usual approach:** Of the same 12 decoders, 8 classify whole words or isolated vowels and phonemes, 3 decode continuous speech with context-independent phones because "the training set is very small" [[11]](#ref-11), [[12]](#ref-12), and 1 trains context-dependent and clustered phone models [[4]](#ref-4) (Appendix). The paper uses 600 tree-clustered generalized triphones (Sec. 4.5).

**State of the art:** Neural EMG ensembles with LLM rescoring: 3.7% WER vocal and 12.2% silent, one speaker, open vocabulary [[13]](#ref-13) [later] (2024), another task.

Walliczek et al., cited here for the frame size (Sec. 3.2), clustered context-dependent phoneme models on mouthed EMG words, from 60.5% to 69.1% (feature set A) and 67.3% to 79.8% (B) word accuracy (Table 2 there); decision-tree tied triphones on articulatory data date from 2000 [[14]](#ref-14). New is the use in continuous surface-EMG decoding, a transfer with its gain shown only on a pooled model without spread, so not a first demonstration. The pooled model also trains on the test speaker (Sec. 4.5) and trails speaker-dependent models (57.27%, Sec. 4.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Broadcast News sentences, 40 per session for training | Read prompted sentences | – | standard |
| M02 Training-only supervision | Time alignment from the simultaneously recorded audio | Labels from parallel audio | – | standard |
| M03 Training and adaptation | Training on other speakers, held-out test speaker, MLLR on one session | Per-speaker models; no held-out speaker (9) | – | ahead |
| M04 Use-time action | Audible speech; mouthed half not evaluated | Audible or mouthed speech | – | standard |
| M05 Sensors | Five facial EMG channels, 600 Hz | Facial surface-EMG electrode pairs | – | standard |
| M06 Processing and decoding | Decision-tree clustered generalized triphones, 600 codebooks | Whole-word or isolated units (8 of 12); context-independent phones in continuous decoding (3 of 12) | – | standard |
| M07 Lexicon and LM | Trigram Broadcast News LM, decoding list = 101 test words | Closed decoding list | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | WER per session, 26 sessions, 10 test sentences each | Per-session or per-speaker WER | – | standard |
| M13 Device and cost | Wired laboratory recording, offline | Wired laboratory set-up | – | standard |

## Where the claims outrun the evidence

- The context-dependent system is called "Speaker-Independent Training" yet trains on the test speaker's data (Sec. 4.5), so 60.97% is no held-out-speaker result.
- "The MLLR adaptation method ... generally yields good results" (Sec. 5) against the authors' own statement that speaker-dependent training is better "for most of the speakers and sessions" (Sec. 4.3).
- "Significantly" (Abstract; Secs. 4.4, 4.5, 5) rests on no test or spread, with 10 test sentences per session (Sec. 3.5); Sec. 4.4 says "beyond 120 words" where Fig. 5 counts sentences.
- The language-model weight (Sec. 3.5), 50 ms delay (Sec. 3.1) and 600 leaves (Sec. 4.5) are set without a named development set, and the decoding list equals the 101 test words: comparisons stand, absolute WERs are optimistic.

## What the field needs next

- M03: adaptation against per-speaker training at matched target data (10 to 40 sentences), tested on sentences outside every training pool, unlike [[3]](#ref-3).
- M06: context-dependent against context-independent units on held-out speakers, tuned on a development set.

## Questions for the authors

- Does the cross-speaker pool include speaker 14, and other speakers' base sentences, which are the test sentences (Secs. 2, 3.4)?
- On which data were the language-model weight, delay and tree size chosen?

## Appendix: literature search

- M03, held-out-speaker training and adaptation (topic emg-cross-speaker-training-and-calibration). Inclusion rule: surface-EMG speech decoders that train on several speakers and test on a speaker held out of training, with or without calibration or adaptation; per-speaker models averaged over speakers and speaker-mixed random splits excluded; versions count once. Counts: 1,526 unique studies slot-filled (M03); 64 unique keyword-match candidates, 76 with keyword matches in the main text; all-years usual design a held-out-speaker test of a pooled model (40 of 76 keyword matches). Dated population, one setting for both topics: recognizers from speech-production signals measured on the speaker, first public before 2008-07 (target first public 2009-01); lip-video-only recognizers, acoustic and body-conducted microphones, perception studies and reviews excluded; 16 prior unique studies, 12 of them surface EMG (7 with source text, 5 from citations, including Lee 2008 as described by Meltzner et al.). Surface EMG: 9 per-speaker or one-speaker, 3 unresolved (all isolated-word classifiers), 0 held-out-speaker tests, 1 session adaptation within speakers; an EMG-plus-acoustic fusion recognizer (Chan et al. 2001) excluded. Whole setting: 1 held-out-subject test (EEG, isolated words, averaged trials), 0 continuous recognition on a held-out speaker. Main-text keyword matches on speaker-independent, cross-speaker, speaker adaptation or MLLR together with a production-signal term, papers up to 2009: 33, all with an include or exclude decision; excluded boundary cases are cross-speaker articulatory feature prediction with no recognizer (Toth and Black 2005) and cross-subject EEG sentence perception (Suppes et al. 1999). Known-item recall 1.0 (3 of 3 later surface-EMG decoders known to test held-out speakers after pretraining on others; target excluded). Read: [[9]](#ref-9), [[8]](#ref-8), [[14]](#ref-14) (priors), [[10]](#ref-10) (concurrent), [[3]](#ref-3) (state of the art).
- M06, recognizer unit and context modeling (topic articulatory-recognizer-unit-and-context-modeling). Inclusion rule: recognizers of phones, words or sentences from speech-production signals, classified by unit: whole words, isolated units, context-independent phones, context-dependent or decision-tree clustered phones; acoustic-input and lip-video-only recognizers excluded; versions count once. Counts: 7,345 unique studies slot-filled (M06); 118 unique keyword-match candidates. Dated population: the same 16 priors; surface EMG 6 whole-word, 2 isolated vowels or phonemes, 3 context-independent phones (continuous decoding), 1 context-dependent and clustered phones (isolated words); whole setting 3 with context-dependent units (one surface-EMG, two articulographic with decision-tree tied triphones). Known-item recall 0.33 in this run (2 of 6 decoders the target cites; the other 4 added from its reference list), 0.75 in the topic table's earlier run. Read: [[4]](#ref-4), [[11]](#ref-11), [[2]](#ref-2), [[12]](#ref-12), [[14]](#ref-14) (priors), [[13]](#ref-13) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
2. <a id="ref-2"></a>Jou, S. S., Schultz, T., Waibel, A. “Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture.” *Proc. IEEE ICASSP 2007*, 2007, 401-404. doi:[10.1109/ICASSP.2007.366934](https://doi.org/10.1109/ICASSP.2007.366934). [wiki: doi-10.1109-icassp.2007.366934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2007.366934/article.md)
3. <a id="ref-3"></a>Le, C., Fumagalli, B., Esmaeili, Y., Chen, X., He, T., Emami, N., et al. “Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding.” *arXiv preprint*, 2026. arXiv:[2609.21288](https://arxiv.org/abs/2609.21288). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding) [wiki: arxiv-2609.21288](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21288/article.md)
4. <a id="ref-4"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 1487-1490. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography) [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
5. <a id="ref-5"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network) [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md)
6. <a id="ref-6"></a>Scheck, K., Ren, Z., Dombeck, T., Sonnert, J., van Gogh, S., Hou, Q., et al. “Cross-Speaker Training and Adaptation for Electromyography-to-Speech Conversion.” *Proc. 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2024)*, 2024. doi:[10.1109/EMBC53108.2024.10781707](https://doi.org/10.1109/EMBC53108.2024.10781707). [later]
7. <a id="ref-7"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr) [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
8. <a id="ref-8"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
9. <a id="ref-9"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
10. <a id="ref-10"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md)
11. <a id="ref-11"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
12. <a id="ref-12"></a>Wand, M., Jou, S. S., Schultz, T. “Wavelet-based Front-End for Electromyographic Speech Recognition.” *Proc. Interspeech 2007*, 2007, 686-689. doi:[10.21437/Interspeech.2007-290](https://doi.org/10.21437/Interspeech.2007-290). [wiki: isca-wand07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand07_interspeech/article.md)
13. <a id="ref-13"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
14. <a id="ref-14"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)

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
- [`components/M03/emg-cross-speaker-training-and-calibration.csv`](../../components/M03/emg-cross-speaker-training-and-calibration.csv): M03 topic "emg-cross-speaker-training-and-calibration", every candidate paper with its decision (1526 slot-filled, 64 pattern match, usual design in 40, 3 read in full)
- [`components/M06/articulatory-recognizer-unit-and-context-modeling.csv`](../../components/M06/articulatory-recognizer-unit-and-context-modeling.csv): M06 topic "articulatory-recognizer-unit-and-context-modeling", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding and F1/F2 output are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [EEG classification of imagined syllable rhythm using Hilbert spectrum methods](../eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods/) (2010). First held-out decoding of imagined syllable rhythm from EEG (58% for three rhythms, chance 33%); its borrowed Hilbert-spectrum features beat simpler methods on only one hand-picked subject.
- [Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface](../phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface/) (2008). Best ultrasound phone recognizer of 2008, at 60% with a frontal lip camera; its robustness claim rests on a comparison with a 2007 system on other data and a word list.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
