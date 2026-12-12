# Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography

Walliczek, M., Kraft, F., Jou, S.-C., Schultz, T., Waibel, A. · Proc. Interspeech 2006 - ICSLP · 2006 · [doi:10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 32 mouthed expressions from 21 syllables | Small closed word lists |  | ● Standard (Vocabulary designed so every syllable recurs in two or more words.) |
| M02 Teacher signal | Prompted word labels, push-to-talk | Prompted word labels |  | ● Standard (Group practice; linear segmentation into states.) |
| M03 Train / calibrate | Speaker-dependent, two speakers | Speaker-dependent training |  | ● Standard (Split of the five sessions into halves not stated.) |
| M04 Use-time act | Silently mouthed speech | One speaking mode per study |  | ● Standard (Group practice since Maier-Hein et al. 2005.) |
| M05 Sensing | 7 Ag/Ag-Cl pairs, 600 Hz | Group electrode set |  | ● Standard (Electrode set of Maier-Hein et al. 2005; tongue barely sensed (authors).) |
| M06 Decoding | Syllable and phone HMMs for words; 27 ms windows with time-domain context | Whole-word classes or HMMs | 7 of 12 | ▲ Ahead (First recognition of mouthed words absent from training; the feature change is standard.) |
| M07 Runtime aids | Closed list, best Viterbi score per word | Closed lists, no language model |  | ● Standard (Unseen-word test chooses among the 16 test words.) |
| M08 Output | Word label | Word label |  | ● Standard (Group practice.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts | Read prompts |  | ● Standard (Group practice.) |
| M12 Evaluation | 2 speakers, 5 sessions each, round robin, min/max only | Two or more speakers |  | ● Standard (Unit of the min/max ranges not stated; features chosen on test results.) |
| M13 Hardware & limits | Wired, offline | Wired, offline |  | ● Standard (Group practice.) |

</details>

## Verdict

At publication this paper [[1]](#ref-1) was the first recognizer of silently mouthed words absent from training (Appendix), at 62.4% word accuracy on 16 unseen words for two speakers (Table 3), against no earlier unseen-word score; the closest priors classified isolated vowels from EMG [[2]](#ref-2) or recognized phones from audible articulation [[3]](#ref-3); today the task lives on in open-vocabulary sentence recognition, best 12.2% WER on silent EMG for one speaker with LLM rescoring [[4]](#ref-4), a different measure. The changed component is the recognition unit (M06): words built from syllable or phone HMMs are ahead as a first demonstration, while the feature change (27 ms windows, time-domain context) is standard. The main claim, sub-word EMG recognition that reaches unseen words, holds for this designed 32-word vocabulary. The ranking of phones over syllables with all training data does not hold: it rests on 0.5 points between systems whose min/max ranges span 30 to 35 points (Table 2)<!--calc-->. The unseen-word figure is a 16-way closed choice, and about a quarter of its errors land on one word<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: sub-word units for words

**Usual approach:** Of the 12 surface-EMG decoders first public before 2006-03, 7 classify whole words (word HMMs or word classes) [[5]](#ref-5), 4 classify isolated vowels or phonemes [[2]](#ref-2), [[6]](#ref-6), and 1 is unresolved; none composes words from sub-word models or tests words missing from training (Appendix). The paper builds each word from syllable or phone HMMs, context-independent, context-dependent or clustered (Sec. 4.3), and tests on a vocabulary half disjoint from the training words (Sec. 5.2).

**State of the art:** Later work moved to sentence recognition with unseen test words [[7]](#ref-7) [later], which cites this paper as "37.6% for unseen words on a 32 word task"; the best open-vocabulary silent-EMG value is 12.2% WER [[4]](#ref-4) [later] (2024), a sentence task with a language model, so the gap has no common measure.

Among the 14 earlier recognizers from speech-production signals measured on the speaker, lip video excluded, none scores words absent from training from silent articulation (Appendix); voiced speech had it from lip video and murmur microphones. The closest, Wrench and Richmond [[3]](#ref-3), train about 5500 triphones on audible read sentences and score phones, at best 55%. On seen words the cost of sub-word units is small: clustered phones reach 79.8% against 82.9% for word models (Table 2). The same group's [concurrent] paper [[8]](#ref-8) decodes 108 words, 73 absent from its 415-word training vocabulary, with phone HMMs on audible EMG at 32.0% WER<!--calc-->; being concurrent and audible, it leaves the silent-speech capability intact. Verdict: ahead (first demonstration).

### M06 Processing and decoding: time-domain context features

**Usual approach:** Hand-crafted per-window features, time-domain statistics in 2 of the 3 priors with stated features (of 12) [[9]](#ref-9), [[2]](#ref-2); the group's baseline is delta STFT coefficients plus the time-domain mean over 54 ms windows [[5]](#ref-5) (Appendix). The paper halves the window to 27 ms and adds the window mean minus the means 40 ms before and after (Secs. 4.2.2, 4.2.3).

**State of the art:** Learned encoders have replaced hand-crafted sets [[4]](#ref-4) [later] (2024).

The context term is a delta on the time-domain mean, the construction the baseline applies to spectra and the default of acoustic recognizers. Table 1 shows gains of 4.8 to 9.7 points<!--calc--> from it, against the 6.5 to 9.6 the authors state in Sec. 5.1.1. Word models rise from 64.8% to 82.9% with both changes (Table 1), against the group's own baseline and chosen on the round-robin results that Table 2 reports (Sec. 5.1.1); gains this large survive the selection. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 32 mouthed expressions from 21 syllables | Small closed word lists | – | standard |
| M02 Training-only supervision | Prompted word labels, push-to-talk | Prompted word labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, two speakers | Speaker-dependent training | – | standard |
| M04 Use-time action | Silently mouthed speech | One speaking mode per study | – | standard |
| M05 Sensors | 7 Ag/Ag-Cl pairs, 600 Hz | Group electrode set | – | standard |
| M06 Processing and decoding | Syllable and phone HMMs for words; 27 ms windows with time-domain context | Whole-word classes or HMMs (7) | – | ahead |
| M07 Lexicon and LM | Closed list, best Viterbi score per word | Closed lists, no language model | – | standard |
| M08 Output | Word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | 2 speakers, 5 sessions each, round robin, min/max only | Two or more speakers | – | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- "Both changes ... cause a significant improvement in all cases" (Sec. 5.1.1): no test is reported, and the 27 ms window lowers context-dependent phones from 64.0% to 62.9% (Table 1); the authors' next sentence says "nearly all cases".
- Phones "perform slightly better" than syllables (Secs. 5.1.2, 6) rests on 79.8% against 79.3%, with min/max ranges of 58.4% to 93.3% and 62.2% to 92.2% (Table 2): a tie on two speakers<!--calc-->. Sec. 5.1.2 says Table 2 is shown per speaker, yet the averages are not the midpoints of the ranges<!--calc-->, so the unit of the range is unclear. The authors concede the small syllable inventory comes from "the special word list" (Sec. 5.1.2).
- The unseen-word decoder chooses among the 16 test words (Secs. 4.5, 5.2), so chance is 6.25%<!--calc-->. "Always" takes 15.3% of all hypotheses, including 38.0% of "alright" and 39.0% of "watergate" tokens (Table 4).
- Sec. 5.2 says "envy is often falsely recognized as the word navy", but Table 4 shows the reverse: 35.5% of "navy" tokens go to "envy", 7.0% of "envy" tokens to "navy".

## What the field needs next

- M06: an unseen-word test on a vocabulary whose syllables were not chosen to recur (21 syllables here, Sec. 4.1), with an open lexicon.
- M12: unit comparisons on held-out sessions with spread; the group's digits system fell to 76.2% after electrode repositioning [[5]](#ref-5), far more than the 0.5-point phone-syllable gap.

## Questions for the authors

- In the seen-word test, are the round-robin halves drawn within each session or pooled over the five sessions?
- Were the vocabulary halves swapped in the unseen-word test, and does 62.4% average both directions? Table 4 lists 16 of the 32 words.
- Over which units (speakers, sessions or folds) are the minimum and maximum of Tables 2 and 3 taken, and what is the session-level spread?

## Appendix: literature search

- M06, recognition unit and unseen-word test (topic emg-word-recognition-beyond-training-vocabulary). Inclusion rule: recognizers of words or phones from non-acoustic speech-production signals, classified by recognition unit (whole-word models, isolated phoneme classes, words composed from sub-word models) and by whether any test word is absent from training; acoustic and lip-video-only recognizers, reviews and non-decoders excluded; versions merged. Counts: 7,345 unique studies slot-filled; 55 unique keyword matches on surface-EMG recognizers, plus 124 papers matching "unseen words", "words not seen", "out-of-vocabulary words" or "not seen in training" in the main text; every candidate has an include or exclude decision, 0 of them prior in the setting with an unseen-word test. Dated population: 12 prior surface-EMG decoders first public before 2006-03 (7 whole-word, 4 isolated vowels or phonemes, 1 unresolved; 0 compose words from sub-word models; 0 test words absent from training), confirmed unique studies, 3 with source text; an EMG-plus-acoustic fusion recognizer excluded; 14 prior recognizers across signals with one articulatory and one EEG recognizer, 0 with an unseen-word test. Boundary cases outside the rule: voiced lip-video recognition with phone models (Potamianos et al. 2001) and body-conducted murmur dictation (Heracleous et al. 2004). Known-item recall 1.0 (2 of 2). Read: [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2) (priors), [[4]](#ref-4) (state of the art); [[6]](#ref-6) as reported in the target's Sec. 2 and in Sec. 2 of [[5]](#ref-5).
- M06, input features (topic emg-feature-temporal-context). Inclusion rule: surface-EMG speech decoders classified by per-window input features and whether they add temporal context across windows; EMG beside audio only, gesture EMG and reviews excluded; versions merged. Counts: 7,345 unique studies slot-filled; 55 unique keyword matches. Dated population: the same 12 priors, 3 with stated features (time-domain 2, delta STFT plus mean 1), 9 unresolved, 0 with a context term on the time-domain mean. Read: [[9]](#ref-9), [[2]](#ref-2), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 1487-1490. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
2. <a id="ref-2"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-using-emg-mime-speech-recognition) [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
3. <a id="ref-3"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Jorgensen, C., Binsted, K. “Web Browser Control Using EMG Based Sub Vocal Speech Recognition.” *Proc. 38th Annual Hawaii International Conference on System Sciences (HICSS 2005)*, 2005, 294c. doi:[10.1109/HICSS.2005.683](https://doi.org/10.1109/HICSS.2005.683).
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md)
8. <a id="ref-8"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
9. <a id="ref-9"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)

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
- [`components/M06/emg-feature-temporal-context.csv`](../../components/M06/emg-feature-temporal-context.csv): M06 topic "emg-feature-temporal-context", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/emg-word-recognition-beyond-training-vocabulary.csv`](../../components/M06/emg-word-recognition-beyond-training-vocabulary.csv): M06 topic "emg-word-recognition-beyond-training-vocabulary", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs and a trigram LM are new to sEMG but standard; one speaker, one session (evaluation, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation is ahead for its time; the audible vs non-audible test is new but confounded with recording block.
- [Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface](../phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface/) (2008). Best ultrasound phone recognizer of 2008, at 60% with a frontal lip camera; its robustness claim rests on a comparison with a 2007 system on other data and a word list.
- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data and stacked adaptation are standard; the evaluation is behind: quiet room only, about 420 test words, recipe chosen on test.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding and F1/F2 output are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography](../towards-speaker-adaptive-speech-recognition-based-on-surface-electromyography/) (2009). First EMG recognizer of continuous speech on speakers left out of training: about 83% WER, 66% adapted, worse than per-speaker models (57%). Its first context-dependent EMG model claim fails.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
