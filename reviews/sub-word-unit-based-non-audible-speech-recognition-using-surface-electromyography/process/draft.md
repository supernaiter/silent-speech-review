# Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography

Walliczek, M., Kraft, F., Jou, S.-C., Schultz, T., Waibel, A. · Proc. Interspeech 2006 - ICSLP · 2006 · [doi:10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425)

## Verdict

At publication this paper [[1]](#ref-1) was the first recognizer of silently mouthed words absent from training (Appendix), at 62.4% word accuracy on 16 unseen words for two speakers (Table 3), where the closest priors reached 50% on isolated subvocal phonemes [[2]](#ref-2) and 55% phone accuracy from audible articulatory data [[3]](#ref-3); today the task lives on in open-vocabulary sentence recognition, best 12.2% WER on silent EMG for one speaker with LLM rescoring [[4]](#ref-4), a different measure. The changed component is the recognition unit (M06): words built from syllable or phone HMMs are ahead as a first demonstration, while the accompanying feature change, 27 ms windows with a time-domain context term, is standard. The main claim, that EMG recognition can run on sub-word units and reach unseen words, holds for this designed 32-word vocabulary. The ranking of phones over syllables with all training data does not hold: it rests on 0.5 points between systems whose per-speaker results span 30 to 35 points (Table 2)<!--calc-->. The unseen-word figure is a 16-way closed choice, and about a quarter of its errors land on one word<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: sub-word units for words

**Usual approach:** Of the 7 surface-EMG decoders first public before 2006-03, 5 train one model per word, for example word HMMs on ten digits at 97.3% within a session [[5]](#ref-5), and 2 classify isolated phonemes [[6]](#ref-6), [[2]](#ref-2); none composes words from sub-word models or tests words missing from training (Appendix). The paper builds each word from syllable or phone HMMs, context-independent, context-dependent or clustered (Sec. 4.3), and tests on a vocabulary half disjoint from the training words (Sec. 5.2).

**State of the art:** Later work moved to sentence recognition with unseen words inside the test sets [[7]](#ref-7) [later], which cites this paper as "37.6% for unseen words on a 32 word task"; the best open-vocabulary silent-EMG value is 12.2% WER [[4]](#ref-4) [later] (2024), a sentence task with a language model, so the gap has no common measure.

Across every non-acoustic signal, none of the 9 earlier recognizers tests words absent from training (Appendix). The closest, Wrench and Richmond [[3]](#ref-3), train about 5500 triphones on audible read sentences and score phones, at best 55%; there is neither silent articulation nor a word score. The result here is repeated on two speakers with five sessions each (Sec. 4.1). On seen words the cost of sub-word units is small: clustered phones reach 79.8% against 82.9% for word models (Table 2). The same group's [concurrent] paper [[8]](#ref-8) uses phones on audible EMG with seen test words, so it does not take the capability away. Verdict: ahead (first demonstration).

### M06 Processing and decoding: time-domain context features

**Usual approach:** Hand-crafted per-window features, time-domain statistics in 2 of 3 resolved priors [[9]](#ref-9), [[6]](#ref-6); the group's baseline is delta STFT coefficients plus the time-domain mean over 54 ms windows [[5]](#ref-5) (Appendix). The paper halves the window to 27 ms and adds the window mean minus the means 40 ms before and after (Secs. 4.2.2, 4.2.3).

**State of the art:** Learned encoders have replaced hand-crafted sets; best silent-EMG value 12.2% WER [[4]](#ref-4) [later] (2024), another task.

The context term is a delta on the time-domain mean, the construction the baseline applies to spectra and the default of acoustic recognizers. It adds 6.5 to 9.6 points (Sec. 5.1.1), and word models rise from 64.8% to 82.9% with both changes (Table 1), all against the group's own baseline and chosen from the same round-robin results that Table 2 reports (Sec. 5.1.1); with gains this large the selection does not reverse the conclusion. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 32 mouthed expressions from 21 syllables | Small closed word lists | – | standard |
| M02 Training-only supervision | Prompted word labels, push-to-talk | Prompted word labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, two speakers | Speaker-dependent training | – | standard |
| M04 Use-time action | Silently mouthed speech | One speaking mode per study | – | standard |
| M05 Sensors | 7 Ag/Ag-Cl pairs, 600 Hz | Group electrode set | – | standard |
| M06 Processing and decoding | Syllable and phone HMMs for words; 27 ms windows with time-domain context | Whole-word models (5) | – | ahead |
| M07 Lexicon and LM | Closed list, best Viterbi score per word | Closed lists, no language model | – | standard |
| M08 Output | Word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | 2 speakers, 5 sessions each, round robin, min/max only | Two or more speakers | – | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- "Both changes ... cause a significant improvement in all cases" (Sec. 5.1.1): no test is reported, and the 27 ms window lowers context-dependent phones from 64.0% to 62.9% (Table 1). The authors' next sentence says "nearly all cases".
- Phones "perform slightly better" than syllables (Secs. 5.1.2, 6) rests on 79.8% against 79.3%, with per-speaker ranges of 58.4% to 93.3% and 62.2% to 92.2% (Table 2) and no session-level spread: a tie on two speakers<!--calc-->. The authors concede the small syllable inventory comes from "the special word list" (Sec. 5.1.2).
- The unseen-word decoder chooses among the 16 test words (Secs. 4.5, 5.2), so chance is 6.25%<!--calc-->. "Always" takes 15.3% of all hypotheses, including 38.0% of "alright" and 39.0% of "watergate" tokens (Table 4).
- Sec. 5.2 says "envy is often falsely recognized as the word navy", but Table 4 shows the reverse: 35.5% of "navy" tokens go to "envy", 7.0% of "envy" tokens to "navy".

## What the field needs next

- M06: an unseen-word test on a vocabulary whose syllables were not chosen to recur (21 syllables here, Sec. 4.1), with an open lexicon.
- M12: unit comparisons on held-out sessions with spread; the group's digits system fell to 76.2% after electrode repositioning [[5]](#ref-5), far more than the 0.5-point phone-syllable gap.

## Questions for the authors

- In the seen-word test, are the round-robin halves drawn within each session or pooled over the five sessions?
- Were the vocabulary halves swapped in the unseen-word test, and does 62.4% average both directions? Table 4 lists 16 of the 32 words.
- What is the session-level spread of the systems in Table 2?
- Was the feature set chosen on data separate from the Table 2 test material?

## Appendix: literature search

- M06, recognition unit and unseen-word test (topic emg-word-recognition-beyond-training-vocabulary). Inclusion rule: recognizers of words or phones from non-acoustic speech-production signals, classified by recognition unit (whole-word models, isolated phoneme classes, words composed from sub-word models) and by whether any test word is absent from training; acoustic and lip-video-only recognizers, reviews and non-decoders excluded; versions merged. Counts: 7,345 unique studies slot-filled; 55 unique keyword matches on surface-EMG recognizers, plus 124 papers matching "unseen words", "words not seen", "out-of-vocabulary words" or "not seen in training" in the main text; every candidate has an include or exclude decision, 0 of them prior in the setting with an unseen-word test. Dated population: 7 prior surface-EMG decoders first public before 2006-03 (5 whole-word, 2 isolated phonemes; 0 compose words from sub-word models; 0 test words absent from training), confirmed unique studies; 9 prior recognizers across signals with one articulatory and one EEG recognizer, 0 with an unseen-word test. Known-item recall 1.0 (2 of 2). Read: [[3]](#ref-3), [[5]](#ref-5) (priors), [[4]](#ref-4) (state of the art); [[2]](#ref-2) as reported in the target's Sec. 2 and in Sec. 2 of [[5]](#ref-5).
- M06, input features (topic emg-feature-temporal-context). Inclusion rule: surface-EMG speech decoders classified by per-window input features and whether they add temporal context across windows; EMG beside audio only, gesture EMG and reviews excluded; versions merged. Counts: 7,345 unique studies slot-filled; 55 unique keyword matches. Dated population: the same 7 priors, 3 with resolved features (time-domain 2, delta STFT plus mean 1), 0 with a context term on the time-domain mean. Read: [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography.bib](sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography.bib).

1. <a id="ref-1"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 1487-1490. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
2. <a id="ref-2"></a>Jorgensen, C., Binsted, K. “Web Browser Control Using EMG Based Sub Vocal Speech Recognition.” *Proc. 38th Annual Hawaii International Conference on System Sciences (HICSS 2005)*, 2005, 294c. doi:[10.1109/HICSS.2005.683](https://doi.org/10.1109/HICSS.2005.683).
3. <a id="ref-3"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-using-emg-mime-speech-recognition) [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md)
8. <a id="ref-8"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
9. <a id="ref-9"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
