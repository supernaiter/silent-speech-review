# A Spectral Mapping Method for EMG-based Recognition of Silent Speech

Matthias Janke, Michael Wand, Tanja Schultz. Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), pp. 22-31, 2010. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 5 0   p r o m p t e d   s e n t e n c e s   p e r   s e s s i o n   i n   t h r e e   m o d e s | Prompted reading |  | ● Standard (Fixed order: audible, whispered, silent (Sec. 2).) |
| M02 Teacher signal | A l i g n m e n t   f r o m   a n   a u d i b l e -   o r   w h i s p e r - t r a i n e d   r e c o g n i z e r | Cross-modal labeling |  | ● Standard (Scheme of Wand et al. 2009 (Sec. 3.2).) |
| M03 Train / calibrate | S e s s i o n - w i d e   s p e c t r a l   m a p p i n g   o f   s i l e n t   E M G   t o w a r d   a u d i b l e   o r   w h i s p e r e d   E M G | Audible-EMG models and pooled data, or mode-specific training | 2 of 2 | ▲ Ahead (0 of 2 earlier and 0 of 2 concurrent studies map the signal; loses with a whispered base.) |
| M04 Use-time act | S i l e n t l y   m o u t h e d   s e n t e n c e s | Silent mouthing |  | ● Standard (Recorded last in each session.) |
| M05 Sensing | F i v e   f a c i a l   E M G   c h a n n e l s ,   6 0 0   H z | Multi-channel facial EMG |  | ● Standard (Electrode layout of Maier-Hein et al. 2005.) |
| M06 Decoding | T D 1 5   f e a t u r e s ,   L D A   t o   3 2   d i m e n s i o n s ,   p h o n e t i c - f e a t u r e   H M M s | Time-domain features, HMMs |  | ● Standard (Recognizer of Schultz and Wand.) |
| M07 Runtime aids | T r i g r a m   L M ,   1 0 8 - w o r d   t e s t   v o c a b u l a r y | Closed vocabulary, n-gram LM |  | ● Standard (Vocabulary taken from the test set (Sec. 3.2).) |
| M08 Output | W o r d   s e q u e n c e | Word sequence |  | ● Standard (Word error rate.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | P r o m p t   t e x t | Prompt text |  | ● Standard (8 speakers, 16 sessions (Sec. 2).) |
| M12 Evaluation | 4 0 / 1 0   s e n t e n c e s   p e r   s e s s i o n ,   o n e   m e a n   W E R   p e r   s y s t e m | Session-dependent split |  | ✕ Not reported (No per-session errors or test; test sentences inside the mapping factor.) |
| M13 Hardware & limits | W i r e d   l a b o r a t o r y   r e c o r d i n g | Lab recording |  | ● Standard (No wearability data.) |

</details>

## Verdict

On session-dependent recognition of silently mouthed EMG sentences with a 108-word test vocabulary, the paper's best silent word error rate, 50.31% (whispered base, no mapping; 50.7% with audible-base mapping) [[1]](#ref-1), had no earlier result on a shared measure; the one [concurrent] result on a 10-sentence, 108-word test, from the same group, exceeds 80% for most speakers [[2]](#ref-2). Today the same group reports 34.7% with this mapping plus multi-style training [[3]](#ref-3), and 47.13% [[4]](#ref-4) and 48.29% [[5]](#ref-5) on the same test sentences without it, all over larger session sets, so none of these gaps is matched. The changed component, session-wide spectral mapping of silent EMG toward another mode, is ahead by design: none of the 2 earlier or 2 [concurrent] EMG studies recognizing silent beside audible speech transforms the silent signal (Appendix). At the paper's best operating point, a whispered base with silent-trained models, the mapping raises the error from 50.31% to 52.77% (Sec. 5). The headline 12.3% relative gain comes from the configuration with the highest error, a recognizer not trained on silent EMG (Sec. 3.2), and the mapping factor is averaged over all utterances of a session (Sec. 5), which on the paper's wording includes the 10 test sentences.

## Against the field, component by component

### M03 Training and adaptation: speaking-mode compensation for silent EMG

**Usual approach:** Before this paper, the 2 EMG recognizers that recorded silent beside audible speech either applied audible-EMG models and pooled training data across modes [[6]](#ref-6) or trained each mode separately [[7]](#ref-7); the 2 [concurrent] studies split the same way [[2]](#ref-2), [[8]](#ref-8) (Appendix). The target adds a per-channel, per-session spectral ratio that rescales the silent signal before training and testing.

**State of the art:** The same group's journal extension of this mapping reports up to 14.3% relative gain and a best average silent error of 34.7% (2014) [[3]](#ref-3), with test set and session count not given in its abstract. On the same test sentences and vocabulary, later errors without the mapping are 47.13% with joint training and lattice rescoring over 24 sessions (2011) [[4]](#ref-4) and 48.29% over 32 sessions (2014) [[5]](#ref-5). The direct successor restricted the mapping to vowel frames: 61.67% to 54.52% on 22 sessions [[9]](#ref-9).

The mapping helps where the recognizer has not seen silent EMG: 62.13% to 54.48% with an audible base and 55.88% to 51.07% with a whispered base (Sec. 5 table). After retraining on silent EMG, the gain shrinks to 6.74% relative (54.36% to 50.7%) with an audible base and turns into a 4.9% relative loss with a whispered base <!--calc-->. Both sides use the same 40 training sentences per session; no session-to-session spread is given.

The [concurrent] study named the idea, "to further investigate how to map from audible EMG signals to silent EMG signals", without building it [[2]](#ref-2).

Verdict: ahead by design, since neither of the 2 earlier studies [[6]](#ref-6), [[7]](#ref-7) nor the 2 [concurrent] ones maps the silent signal toward another mode (Appendix); its benefit is weaker than the abstract states. The closest earlier operation is the session-wide feature normalization of [[6]](#ref-6), applied across sessions of one mode, not toward another mode.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 prompted sentences per session in three modes | Prompted reading | – | standard |
| M02 Training-only supervision | Alignment from an audible- or whisper-trained recognizer | Cross-modal labeling | – | standard |
| M03 Training and adaptation | Session-wide spectral mapping of silent EMG toward audible or whispered EMG | Audible-EMG models and pooled data, or mode-specific training (2) | 47.13% WER, same test sentences, 24 sessions, 2011 [[4]](#ref-4) | ahead |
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
- Test data enter the front end: the mapping factor averages all utterances of a session and the mapped signal is used for training and testing (Sec. 5), so the 10 test sentences shape their own transform. Only unlabelled spectra leak, but [[6]](#ref-6) had already moved such statistics to enrollment data, calling test-set statistics impractical.
- "Up to 0.75" (Sec. 6) is the best of five channel correlations (Sec. 4.1); the 16 sessions come from 8 speakers (Fig. 1), so they are not independent; no test statistic is given. Sec. 4.1 averages the ratio over frequency bins, while the Fig. 4 caption says it was maximized.
- The whispered base wins three of four experiments, which the authors read as whisper lying between audible and silent speech (Sec. 5); every session records audible, then whispered, then silent speech (Sec. 2), so mode is confounded with order; the same group saw a comparable energy drop from fatigue alone [[2]](#ref-2).
- The authors themselves note that the vowel explanation needs more research (Sec. 4.2) and that the most practised speaker gains less (Sec. 5).

## What the field needs next

- M03: mapping factors from training utterances only, with per-session errors and a paired test against the unmapped system.
- M01: counterbalanced mode order, to separate the whispered-base advantage from recording order.

## Questions for the authors

- Were the 10 test sentences included when the mapping factor of each session was computed?
- Are the reported means per session or per speaker, and what are the per-session errors for the mapped systems?
- Which value, 54.48% or 54.58%, is the mapped cross-modal testing error?
- Was the correlation in Fig. 4 computed on the mean or the maximum ratio over frequency bins?

## Appendix: literature search

- M03 emg-speaking-mode-compensation. Inclusion rule: Include EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on the silent EMG; classify each by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG (cross-modal testing, cross-modal labeling, mixed training), (C) signal-level mapping of silent EMG toward the other mode. Boundary: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies are excluded; versions merged by title; every work the target cites is decided. Counts: slot-filled 1,526 unique studies; keyword matches 109 unique studies (all years, main text), plus 1 study found only by a whole-paper keyword scan. Usual design over all years, tier pattern match: models, alignments or mixed data from audible EMG, 8 of 109. Dated population (target first public 2010-01; prior before 2009-07; [concurrent] 2009-07 to 2010-07; [later] after 2010-07): 156 candidate records (the 152 topic candidates plus 4 cited works of the target outside the collection), of which 21 prior records, 6 [concurrent], 128 [later] and 1 target record. Prior: 5 records merge to 2 included studies, [[6]](#ref-6) (design B, audible-trained models and pooled training) and [[7]](#ref-7) (design A, mode-specific training); 16 records excluded (audible EMG only 7, silent only 3, acoustic signal 1, non-decoders 5). [Concurrent]: 3 records merge to 2 included studies, [[2]](#ref-2) (design B) and [[8]](#ref-8) (design A); 3 excluded (review 1, audible EMG only 1, synthesis without recognition 1). Signal-level mapping of silent EMG toward another speaking mode (design C): 0 of 2 prior, 0 of 2 [concurrent]. Whole-collection keyword matches (EMG papers, main text) for spectral mapping, mapping factors, PSD ratios or mapping silent or whispered EMG toward another mode: 19 records, all inspected: the target, 4 records of 2 later same-group designs ([[9]](#ref-9), [[4]](#ref-4)), 5 citations of the target, 5 reviews, 1 acoustic whisper conversion and 3 unrelated uses of the term; none earlier than the target. A later same-group journal extension of the mapping [[3]](#ref-3) lies outside the collection; its abstract gives no test set or session count. Read in full: [[6]](#ref-6), [[7]](#ref-7) (deciding priors), [[2]](#ref-2) ([concurrent]); [[4]](#ref-4), [[5]](#ref-5) (state of the art), [[9]](#ref-9), all [later]. Known-item recall 1.0 (2 of 2 cited works meeting the inclusion rule).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), Valencia*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Target. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
2. <a id="ref-2"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Concurrent, same group; target ref. [7]. [concurrent] [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “Tackling Speaking Mode Varieties in EMG-Based Speech Recognition.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(10), 2515-2526. doi:[10.1109/TBME.2014.2319000](https://doi.org/10.1109/TBME.2014.2319000). Later, same group. [later]
4. <a id="ref-4"></a>Wand, M., Janke, M., Schultz, T. “Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 601-604. doi:[10.21437/Interspeech.2011-241](https://doi.org/10.21437/Interspeech.2011-241). Later, same group. [later] [wiki: isca-wand11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand11_interspeech/article.md)
5. <a id="ref-5"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
6. <a id="ref-6"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior, same group; target ref. [6]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
7. <a id="ref-7"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
8. <a id="ref-8"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Concurrent. [concurrent] [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
9. <a id="ref-9"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Later, same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)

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
- [`components/M03/emg-speaking-mode-compensation.csv`](../../components/M03/emg-speaking-mode-compensation.csv): M03 topic "emg-speaking-mode-compensation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/) (2010). Phone-class spectral mapping is new among EMG recognizers, but its 54.52% silent error has no shared measure with prior or later results, and the gain lacks a session-wide control.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Impact of Different Speaking Modes on EMG-based Speech Recognition](../impact-of-different-speaking-modes-on-emg-based-speech-recognition/) (2009). First sentence-level recognizer of silently mouthed EMG: one practised speaker reached 30.10% error, most stayed above 80%; the practice claim is confounded with more training data.
- [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../synthesizing-speech-from-electromyography-using-voice-transformation-techniques/) (2009). First speech synthesized from muscle signals (EMG) for whole sentences, 15.7% ASR error on one speaker but with pitch copied from real audio; silent-speech output stayed near-unusable.
- [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/) (2008). Three-mode test, 11-site array and co-activation HMM are standard; the 86.7% mouthed rate mixes two sessions, and a held-out session gives 38.85% (MFCC SVM) on this corpus.
- [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../enhancing-multimodal-silent-speech-interfaces-with-feature-selection/) (2014). Four-sensor digit recognition at 34.3% error, below earlier mouthed-word EMG recognizers; feature selection helps only the video stream, and no reported fusion beats the best single stream.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
