# A Spectral Mapping Method for EMG-based Recognition of Silent Speech

Matthias Janke, Michael Wand, Tanja Schultz. Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), pp. 22-31, 2010. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031)

## Verdict

On session-dependent recognition of silently mouthed EMG sentences with a 108-word test vocabulary, the paper's best silent word error rate, 50.31% (whispered base, no mapping; 50.7% with audible-base mapping) [[1]](#ref-1), had no earlier result on a shared measure, and today trails the same group's 47.13% (24 sessions, joint audible and silent training) [[2]](#ref-2) and 48.29% (32 sessions) [[3]](#ref-3) on the same test sentences and vocabulary. The changed component, a session-wide spectral mapping of silent EMG toward audible or whispered EMG, is ahead by design: neither of the 2 earlier EMG studies that recognized silent beside audible speech, nor the 2 [concurrent] ones, transforms the silent signal toward another mode (Appendix). At the paper's best operating point, a whispered base with silent-trained models, the mapping raises the error from 50.31% to 52.77% (Sec. 5). The headline 12.3% relative gain comes from the configuration with the highest error, a recognizer not trained on silent EMG (Sec. 3.2), and the mapping factor averages all utterances of a session, test sentences included (Sec. 5).

## Against the field, component by component

### M03 Training and adaptation: speaking-mode compensation for silent EMG

**Usual approach:** Before this paper, the 2 EMG recognizers that recorded silent beside audible speech either applied audible-EMG models and pooled training data across modes [[4]](#ref-4) or trained each mode separately [[5]](#ref-5); the 2 [concurrent] studies split the same way [[6]](#ref-6), [[7]](#ref-7) (Appendix). The target adds a per-channel, per-session spectral ratio that rescales the silent signal before training and testing.

**State of the art:** On the same test sentences and vocabulary, the lowest later silent error is 47.13% with joint audible and silent training on 80 sentences per session and lattice rescoring over 24 sessions (2011) [[2]](#ref-2); without rescoring and with mode-dependent training it is 48.29% over 32 sessions (2014) [[3]](#ref-3). The 2011 paper gives no error rate with the mapping, only that it cuts mode-dependent decision-tree nodes from 38.35% to 25.20% [[2]](#ref-2). The direct successor restricted the mapping to vowel frames and reported 61.67% to 54.52%, 11.59% relative, on 22 sessions [[8]](#ref-8).

The mapping helps where the recognizer has not seen silent EMG: 62.13% to 54.48% with an audible base and 55.88% to 51.07% with a whispered base (Sec. 5 table). Where the recognizer is retrained on silent EMG, the gain shrinks to 6.74% relative (54.36% to 50.7%) with an audible base and turns into a 4.9% relative loss with a whispered base <!--calc-->. The authors attribute the smaller gain to full silent training (Sec. 5). Both sides use the same 40 training sentences per session; no session-to-session spread is given.

The [concurrent] study named the idea, "to further investigate how to map from audible EMG signals to silent EMG signals", without building it [[6]](#ref-6). Later, feedback by mirror and replayed utterances moved silent-EMG spectra toward audible EMG [[9]](#ref-9), supporting the premise.

Verdict: ahead by design, since neither of the 2 earlier studies [[4]](#ref-4), [[5]](#ref-5) nor the 2 [concurrent] ones maps the silent signal toward another mode (Appendix); its benefit is weaker than the abstract states.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 prompted sentences per session in three modes | Prompted reading | – | standard |
| M02 Training-only supervision | Alignment from an audible- or whisper-trained recognizer | Cross-modal labeling | – | standard |
| M03 Training and adaptation | Session-wide spectral mapping of silent EMG toward audible or whispered EMG | Audible-EMG models and pooled data, or mode-specific training (2) | 47.13% WER, per session, joint training, 24 sessions, 2011 [[2]](#ref-2) | ahead |
| M04 Use-time action | Silently mouthed sentences | Silent mouthing | – | standard |
| M05 Sensors | Five facial EMG channels, 600 Hz | Multi-channel facial EMG | – | standard |
| M06 Processing and decoding | TD15 features, LDA to 32 dimensions, phonetic-feature HMMs | Time-domain features, HMMs | – | standard |
| M07 Lexicon and LM | Trigram LM, 108-word test vocabulary | Closed vocabulary, n-gram LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | 40/10 sentences per session, one mean WER per system | Session-dependent split | – | not reported |
| M13 Device and cost | Wired laboratory recording | Lab recording | – | standard |

## Where the claims outrun the evidence

- "Up to 12.3% relative" (Abstract, Sec. 6) is the audible-base cross-modal testing system, whose 62.13% is the highest error. The paper's best result, 50.31%, is obtained without mapping, and mapping makes it worse (Sec. 5 table).
- Sec. 5 gives the mapped cross-modal testing error as 54.58% in the text and 54.48% in the table; the stated 12.3% matches the table value <!--calc-->.
- Test data enter the front end: the mapping factor is averaged over all utterances of one session and the transformed signal is used for training and testing (Sec. 5), so the 10 test sentences shape their own transform.
- "Up to 0.75" (Sec. 6) is the best of five channel correlations, which start at 0.44 (Sec. 4.1). The 16 sessions come from 8 speakers (Fig. 1), so they are not independent; no test statistic is given. Sec. 4.1 averages the ratio over frequency bins, while the Fig. 4 caption says it was maximized.
- The whispered base wins three of four experiments, which the authors read as whisper lying between audible and silent speech (Sec. 5); every session records audible, then whispered, then silent speech (Sec. 2), so mode is confounded with order.
- The authors themselves note that the vowel explanation needs further research (Sec. 4.2) and that the most practised speaker gains less (Sec. 5).

## What the field needs next

- M03: mapping factors from training utterances only, with per-session errors and a paired test against the unmapped system.
- M03: the mapping on top of joint audible and silent training, the later best configuration.
- M01: counterbalanced mode order, to separate the whispered-base advantage from recording order.

## Questions for the authors

- Were the 10 test sentences included when the mapping factor of each session was computed?
- Are the reported means per session or per speaker, and what are the per-session errors for the mapped systems?
- Which value, 54.48% or 54.58%, is the mapped cross-modal testing error?
- Was the correlation in Fig. 4 computed on the mean or the maximum ratio over frequency bins?

## Appendix: literature search

- M03 emg-speaking-mode-compensation. Inclusion rule: Include EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on the silent EMG; classify each by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG (cross-modal testing, cross-modal labeling, mixed training), (C) signal-level mapping of silent EMG toward the other mode. Boundary: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies are excluded; versions merged by title; every work the target cites is decided. Counts: slot-filled 1,526 unique studies; keyword matches 109 unique studies (all years, main text), plus 1 study found only by a whole-paper keyword scan. Usual design over all years, tier pattern match: models, alignments or mixed data from audible EMG, 8 of 109. Dated population (target first public 2010-01; prior before 2009-07; [concurrent] 2009-07 to 2010-07; [later] after 2010-07): 156 candidate records (the 152 topic candidates plus 4 cited works of the target outside the collection), of which 21 prior records, 6 [concurrent], 128 [later] and 1 target record. Prior: 5 records merge to 2 included studies, [[4]](#ref-4) (design B, audible-trained models and pooled training) and [[5]](#ref-5) (design A, mode-specific training); 16 records excluded (audible EMG only 7, silent only 3, acoustic signal 1, non-decoders 5). [Concurrent]: 3 records merge to 2 included studies, [[6]](#ref-6) (design B) and [[7]](#ref-7) (design A); 3 excluded (review 1, audible EMG only 1, synthesis without recognition 1). Signal-level mapping of silent EMG toward another speaking mode (design C): 0 of 2 prior, 0 of 2 [concurrent]. Whole-collection keyword matches (EMG papers, main text) for spectral mapping, mapping factors, PSD ratios or mapping silent or whispered EMG toward another mode: 19 records, all inspected: the target, 4 records of 2 later same-group designs ([[8]](#ref-8), [[2]](#ref-2)), 5 citations of the target, 5 reviews, 1 acoustic whisper conversion and 3 unrelated uses of the term; none earlier than the target. Read in full: [[4]](#ref-4), [[5]](#ref-5) (deciding priors), [[6]](#ref-6) ([concurrent]); [[2]](#ref-2), [[3]](#ref-3) (state of the art), [[8]](#ref-8) and [[9]](#ref-9), all [later]. Known-item recall 1.0 (2 of 2 cited works meeting the inclusion rule).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), Valencia*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Target. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
2. <a id="ref-2"></a>Wand, M., Janke, M., Schultz, T. “Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 601-604. doi:[10.21437/Interspeech.2011-241](https://doi.org/10.21437/Interspeech.2011-241). Later, same group. [later] [wiki: isca-wand11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand11_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
4. <a id="ref-4"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior, same group; target ref. [6]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
6. <a id="ref-6"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Concurrent, same group; target ref. [7]. [concurrent] [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
7. <a id="ref-7"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Concurrent. [concurrent] [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
8. <a id="ref-8"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Later, same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)
9. <a id="ref-9"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Later, same group. [later] [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)
