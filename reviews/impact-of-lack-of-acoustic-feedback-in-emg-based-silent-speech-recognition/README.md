# Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition

Matthias Janke, Michael Wand, Tanja Schultz. Proc. Interspeech 2010, pp. 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 5 0   p r o m p t e d   s e n t e n c e s   p e r   s e s s i o n   i n   t h r e e   m o d e s | Prompted reading |  | ● Standard (10 BASE test sentences shared by all sessions (Sec. 2).) |
| M02 Teacher signal | A l i g n m e n t   f r o m   a n   a u d i b l e -   o r   w h i s p e r - t r a i n e d   r e c o g n i z e r | Cross-modal labeling |  | ● Standard (From Wand et al. 2009 (Sec. 3.3).) |
| M03 Train / calibrate | S p e c t r a l   m a p p i n g   o n   c o n s o n a n t   o r   v o w e l   f r a m e s   o n l y | Audible-EMG models, alignments or pooled data | 3 of 5 | ▲ Ahead (New among EMG recognizers (0 of 5); no session-wide control.) |
| M04 Use-time act | S i l e n t l y   m o u t h e d   s e n t e n c e s | Silent mouthing |  | ● Standard (Mode switching claimed, not tested (Sec. 1).) |
| M05 Sensing | S i x - c h a n n e l   f a c i a l   E M G ,   6 0 0   H z | Multi-channel facial EMG |  | ● Standard (Layout of Maier-Hein et al. 2005.) |
| M06 Decoding | T D 1 5 ,   L D A ,   p h o n e t i c - f e a t u r e   H M M s | Time-domain features, HMMs |  | ● Standard (Schultz and Wand 2010 recognizer.) |
| M07 Runtime aids | T r i g r a m   L M ,   1 0 8 - w o r d   t e s t   v o c a b u l a r y | Closed vocabulary, n-gram LM |  | ● Standard (Vocabulary taken from the test set (Sec. 3.2).) |
| M08 Output | W o r d   s e q u e n c e | Word sequence |  | ● Standard (WER.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | P r o m p t   t e x t | Prompt text |  | ● Standard (8 speakers, 22 sessions (Sec. 2).) |
| M12 Evaluation | 4 0 / 1 0   s e n t e n c e s   p e r   s e s s i o n ,   o n e   m e a n   W E R | Session-dependent split |  | ✕ Not reported (Base mode, averaging basis and test-time alignment unstated; they decide the ranking and the 11.59% gain.) |
| M13 Hardware & limits | W i r e d   l a b   r e c o r d i n g | Lab recording |  | ● Standard (No latency or wearability data.) |

</details>

## Verdict

On session-dependent silent EMG-UKA recognition with a 108-word test vocabulary, the paper's best word error rate, 54.52% [[1]](#ref-1), has no shared measure with the predecessor's 50.31% from eight months earlier on 16 sessions and five channels [[2]](#ref-2), or with the later per-session means of 47.13% [[3]](#ref-3) [later] and 48.29% [[4]](#ref-4) [later] (64.27% and 67.63% per speaker), since its averaging basis is unstated <!--calc-->. The changed component, a spectral mapping estimated and applied only on frames of one phonetic class (M03), is ahead by design among EMG recognizers: none of the 5 earlier studies recognizing silent beside audible or whispered EMG conditioned a mapping on phone class (Appendix). What the design buys is unshown: Table 1 omits the session-wide mapping on the same 22 sessions, and the frame classes come from transcript alignment (Secs. 3.3, 5). The strongest overreach is the claimed joint audible and silent models with seamless switching (Sec. 1): every recognizer in Sec. 3.3 is trained on silent EMG alone. The physiological result, stronger silent articulation of bilabials and, less clearly by the authors' account, rounded vowels (Sec. 4), is called proved (Sec. 6) without a test statistic.

## Against the field, component by component

### M03 Training and adaptation: speaking-mode compensation for silent EMG

**Usual approach:** Before this paper, 3 of the 5 EMG recognizers that recorded silent beside audible or whispered speech built the silent recognizer from audible-EMG models, alignments or pooled data [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), and 2 trained each mode separately [[7]](#ref-7), [[8]](#ref-8) (Appendix). One, the same group's workshop paper, rescaled the whole silent signal by a session-wide spectral ratio [[2]](#ref-2); the target restricts it to consonant or vowel frames. Class-dependent transforms of acoustic recognizers lie outside this EMG count.

**State of the art:** On the same corpus, test sentences and vocabulary, later work reports 47.13% WER with joint training on 80 sentences per session and lattice rescoring over 24 sessions (2011) [[3]](#ref-3), and 48.29% with 40 silent sentences, no rescoring, over 32 sessions (2014) [[4]](#ref-4). Both are per-session means, as the 2014 Table 4 caption states; per speaker they become 64.27% and 67.63% <!--calc-->, against 54.52% on an unstated basis.

The relative gain exceeds the predecessor's: 11.59% (61.67% to 54.52%) against 6.74% (54.36% to 50.7%) for the same silent-trained recognizer with an audible base [[2]](#ref-2). The absolute level does not: the unmapped baseline, 61.67%, is above both predecessor baselines, for reasons the paper leaves open (Sec. 5). The base mode matters: whispered-base mapping worsened the predecessor's silent-trained recognizer from 50.31% to 52.77% [[2]](#ref-2), and Table 1 does not name its base mode.

Verdict: ahead by design, since none of the 5 earlier EMG studies, including the deciding priors [[2]](#ref-2), [[5]](#ref-5) and [[6]](#ref-6), conditions the mapping on phone class (Appendix); the gain carries the caveats below.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 prompted sentences per session in three modes | Prompted reading | – | standard |
| M02 Training-only supervision | Alignment from an audible- or whisper-trained recognizer | Cross-modal labeling | – | standard |
| M03 Training and adaptation | Spectral mapping on consonant or vowel frames only | Audible-EMG models, alignments or pooled data (3) | 47.13% WER, per session, joint training, 24 sessions, 2011 [[3]](#ref-3) | ahead |
| M04 Use-time action | Silently mouthed sentences | Silent mouthing | – | standard |
| M05 Sensors | Six-channel facial EMG, 600 Hz | Multi-channel facial EMG | – | standard |
| M06 Processing and decoding | TD15, LDA, phonetic-feature HMMs | Time-domain features, HMMs | – | standard |
| M07 Lexicon and LM | Trigram LM, 108-word test vocabulary | Closed vocabulary, n-gram LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | 40/10 sentences per session, one mean WER | Session-dependent split | – | not reported |
| M13 Device and cost | Wired lab recording | Lab recording | – | standard |

## Where the claims outrun the evidence

- Phone-class conditioning is not isolated: Table 1 lists baseline, consonant (57.16%) and vowel mapping (54.52%), not the session-wide mapping of [[2]](#ref-2) on the same sessions.
- Test data enter the front end: Sec. 5 assigns frames "according to the time alignment", which Sec. 3.3 obtains by forced alignment to the transcript, and the predecessor's mapping factor averages all utterances of a session, test sentences included ([[2]](#ref-2); [[3]](#ref-3), Sec. 2.2). The 11.59% is thus measured with reference-informed frame classes.
- "Up to 11.59%" (Abstract) is the better of two mapping classes, both scored on the 10 BASE test sentences, with no validation data (Sec. 2).
- Joint models and seamless switching (Sec. 1) are not tested: Sec. 3.3 creates "specific acoustic models for silent EMG". The same group claimed joint audible and silent training as a first a year later [[3]](#ref-3), though pooled training across modes appears in [[5]](#ref-5).
- "We proved" (Sec. 6) and "a significant difference" between bilabial and velar consonants (Sec. 4) rest on mean spectra of channels 2 and 4 with no test. The authors note that the grouping depends on alignments the mode discrepancy degrades (Secs. 3.3, 4). Later, replayed audio lowered silent WER for all but one of nine novices by 2.2% to 17.2% relative, at 77.8% to 96% absolute [[9]](#ref-9) [later].

## What the field needs next

- M03: session-wide against class-conditioned mapping on the same sessions, both base modes, per-session WER and a paired test.
- M12: frame classes and mapping factors from training data and a decoding pass only, with means stated per speaker or per session.
- M04: one recognizer decoding interleaved audible and silent utterances, to test the switching claim.
- M05: the somatosensory account on all six channels with per-speaker statistics.

## Questions for the authors

- Which base mode produced Table 1?
- How were test utterances aligned to assign frames to the mapping class?
- Are Table 1 means per speaker or per session, and what are the per-speaker WERs?
- Were mapping factors computed on training utterances only or on the whole session?

## Appendix: literature search

- M03 emg-speaking-mode-compensation. Inclusion rule: EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on silent EMG, classified by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG, (C) signal-level mapping of silent EMG toward the other mode. Excluded: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies; versions merged by title; every work the target cites decided. Counts: slot-filled 1,526 unique studies; keyword matches 109 unique studies (all years, main text), plus 1 study found only by a whole-paper keyword scan. Usual design over all years, tier pattern match: models, alignments or mixed data from audible EMG, 8 of 109. Dated population (target first public 2010-09; prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03): 152 candidate records, of which 24 prior records, 6 [concurrent], 119 [later] and 3 target records. Prior: 9 records merge to 5 included studies, 15 records excluded (audible-only 6, silent-only 2, synthesis 1, acoustic signal 1, review 1, non-decoders 4). Prior designs: B 3 of 5 (confirmed; one of them also C), A 2 of 5, phone-class-conditioned mapping 0 of 5. Over all years, phone-class spectral mapping matches only the target's own records (2). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7) (deciding priors for the design verdict; [[8]](#ref-8) is design A and does not decide it); [[3]](#ref-3), [[4]](#ref-4) (state of the art) and [[9]](#ref-9), all [later]. Known-item recall 1.0 (3 of 3 cited decoders).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Target. [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), Valencia*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Prior, same group; target ref. [4]. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 601-604. doi:[10.21437/Interspeech.2011-241](https://doi.org/10.21437/Interspeech.2011-241). Later, same group. [later] [wiki: isca-wand11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand11_interspeech/article.md)
4. <a id="ref-4"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior, same group; target ref. [5]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Prior, same group; target ref. [7]. [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
7. <a id="ref-7"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
8. <a id="ref-8"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior. [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
9. <a id="ref-9"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Later, same group. [later] [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)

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

- [A Spectral Mapping Method for EMG-based Recognition of Silent Speech](../a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech/) (2010). No earlier result shares its test; later same-group systems reach 34.7% to 48.29% silent error on other sessions. Its new mapping of silent toward audible EMG helps three of four setups, not the best.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Impact of Different Speaking Modes on EMG-based Speech Recognition](../impact-of-different-speaking-modes-on-emg-based-speech-recognition/) (2009). First sentence-level recognizer of silently mouthed EMG: one practised speaker reached 30.10% error, most stayed above 80%; the practice claim is confounded with more training data.
- [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../synthesizing-speech-from-electromyography-using-voice-transformation-techniques/) (2009). First speech synthesized from muscle signals (EMG) for whole sentences, 15.7% ASR error on one speaker but with pitch copied from real audio; silent-speech output stayed near-unusable.
- [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/) (2008). Three-mode test, 11-site array and co-activation HMM are standard; the 86.7% mouthed rate mixes two sessions, and a held-out session gives 38.85% (MFCC SVM) on this corpus.
- [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../enhancing-multimodal-silent-speech-interfaces-with-feature-selection/) (2014). Four-sensor digit recognition at 34.3% error, below earlier mouthed-word EMG recognizers; feature selection helps only the video stream, and no reported fusion beats the best single stream.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
