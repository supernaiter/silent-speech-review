# Impact of Different Speaking Modes on EMG-based Speech Recognition

Michael Wand, Szu-Chen Stan Jou, Arthur R. Toth, Tanja Schultz. Proc. Interspeech 2009, pp. 648-651, 2009. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | P r o m p t e d   r e a d i n g ,   5 0   s e n t e n c e s   p e r   m o d e   a n d   s e s s i o n | Prompted reading |  | ● Standard (Practised speaker has 190 training sentences per mode, others 40 (Sec. 3.1).) |
| M02 Teacher signal | S i l e n t   s u b - w o r d   l a b e l s   b o o t s t r a p p e d   f r o m   t h e   a u d i b l e   m o d e :   a u d i b l e - E M G   m o d e l   a l i g n m e n t   o r   l i n e a r l y   m a p p e d   a u d i b l e   t i m i n g | Labels of the silent utterance itself, 9 of 9 earlier | 9 of 9 | ▲ Ahead (Neither variant earlier (0 of 9); model alignment beat mapped timing; no flat-start control.) |
| M03 Train / calibrate | A u d i b l e - t r a i n e d   a g a i n s t   s i l e n t - s p e c i f i c   m o d e l s | Audible-EMG models or pooled data, 1 of 2 earlier (other: mode-specific) | 1 of 2 | ● Standard (Cross-mode testing as in Maier-Hein et al. 2005.) |
| M04 Use-time act | S i l e n t l y   m o u t h e d   s e n t e n c e s | Silent mouthing |  | ● Standard (Parallel audible utterances.) |
| M05 Sensing | F a c i a l   E M G ,   8 - c h a n n e l   s y s t e m ,   6 0 0   H z | Multi-channel facial EMG |  | ● Standard (Layout of Maier-Hein et al. 2005; channels used unstated.) |
| M06 Decoding | T D 1 5   f e a t u r e s ,   p h o n e t i c - f e a t u r e   H M M s | Time-domain features, HMMs |  | ● Standard (Recognizer of Jou et al. 2006 and Schultz and Wand.) |
| M07 Runtime aids | T r i g r a m   L M ,   1 0 8 - w o r d   t e s t   v o c a b u l a r y | Closed vocabulary, n-gram LM |  | ● Standard (Vocabulary taken from the test set (Sec. 3.4).) |
| M08 Output | W o r d   s e q u e n c e | Word sequence |  | ● Standard (WER.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | P r o m p t   t e x t | Prompt text |  | ● Standard (Parallel BASE and SPEC sets.) |
| M12 Evaluation | P e r - s e s s i o n   W E R   c h a r t ,   1 0   t e s t   s e n t e n c e s   p e r   s e s s i o n | Session-dependent split, mean WER per system |  | ✕ Not reported (No mean WER per method, no test (Fig. 2).) |
| M13 Hardware & limits | W i r e d   l a b o r a t o r y   r e c o r d i n g | Lab recording |  | ● Standard (Two-hour sessions (Sec. 4.2).) |

</details>

## Verdict

The authors present the first continuous-speech recognizers for silent EMG (Sec. 5), and the claim holds: all 9 earlier silent-EMG recognizers classify isolated words or vowels (Appendix). With 108 test words, the practised speaker 15 reaches 30.10% word error after 190 training sentences per mode, while most speakers stay above 80% with 40 (Secs. 3.1, 4.1) [[1]](#ref-1); on the same task design in 2011, an 11-session speaker reaches 16.79% and the per-session mean is 47.13% with 40 plus 40 sentences [[2]](#ref-2) [later], and the best open-vocabulary result today is 12.2% [[3]](#ref-3) [later]. Its changed component, bootstrapping silent sub-word labels from the audible mode, is ahead by design in both variants: none of the 9 earlier silent-EMG recognizers did either (Appendix). Timing transfer from a paired vocalized recording later became the standard recipe [[4]](#ref-4) [later]. The strongest overreach is reading speaker 15 as proof that practice helps, when that speaker also had 4.75 times the training data <!--calc-->; the ranking of the four methods rests on a per-session chart without means or a test (Fig. 2).

## Against the field, component by component

### M02 Training-only supervision: silent sub-word labels from the audible mode

**Usual approach:** The 9 earlier EMG recognizers trained on silent articulation took labels from the silent utterance itself (Appendix): whole-word labels for ten digits [[5]](#ref-5) or 65 words [[6]](#ref-6), or a flat-start segmentation for phone units on 32 isolated expressions [[7]](#ref-7). The paper bootstraps silent labels from the audible mode in two ways (Sec. 4.1): Cross-Modal Labeling force-aligns the silent utterance with audible-EMG models; Mapped Labels stretches the paired audible utterance's phone timing linearly onto it.

**State of the art:** Timing transferred from a paired vocalized recording, now by dynamic time warping, is how silent EMG is trained today [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9) [later], also for EEG [[10]](#ref-10) [later]; the best open-vocabulary silent-EMG result, 12.2% WER on one speaker, is trained this way (2024) [[3]](#ref-3) [later].

The closest earlier transfer is in another signal: NAM-captured whisper was aligned to the paired speech with transcriptions and took voicing labels from it [[11]](#ref-11). Whisper is acoustic and aligns to speech; silent EMG has no acoustic trace, hence cross-mode models or a linear map (Sec. 4.1). Mapped Labels relies on a silence detector tested on audible EMG only (14.69 ms error, Sec. 4.1). In Fig. 2 Cross-Modal Labeling "generally" beats Mapped Labels, and the [concurrent] follow-up kept it, at 54.36% silent WER over 16 sessions [[12]](#ref-12). No condition uses a flat start [[7]](#ref-7), so the value of either variant over silent-only labels is not measured.

Verdict: ahead by design, since none of the 9 earlier silent-trained EMG recognizers, including the read priors [[5]](#ref-5), [[7]](#ref-7) and [[6]](#ref-6), aligns silent EMG with audible-mode models or takes timing from a paired vocalized recording (Appendix); both variants run on 14 pilot speakers and one more.

### M03 Training and adaptation: audible-trained against silent-specific models

**Usual approach:** Of the 2 earlier EMG recognizers recording silent beside audible speech, one applied audible-trained models to non-audible digits and pooled data across modes [[5]](#ref-5), one trained each mode separately [[6]](#ref-6) (Appendix).

**State of the art:** The best same-design value is 47.13%, a per-session mean over 24 sessions with joint 40 plus 40 training and lattice rescoring (2011) [[2]](#ref-2) [later]; the 2014 corpus paper gives 48.29% [[13]](#ref-13) [later].

The authors call cross-modal testing "clearly suboptimal" when the modes differ (Sec. 4.1), as [[5]](#ref-5) found on digits. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading, 50 sentences per mode and session | Prompted reading | – | standard |
| M02 Training-only supervision | Silent sub-word labels bootstrapped from the audible mode: audible-EMG model alignment or linearly mapped audible timing | Labels of the silent utterance itself, 9 of 9 earlier (9) | – | ahead |
| M03 Training and adaptation | Audible-trained against silent-specific models | Audible-EMG models or pooled data, 1 of 2 earlier (other: mode-specific) (1) | 47.13% WER, per-session mean, same task design, 24 sessions, 2011 [[2]](#ref-2) | standard |
| M04 Use-time action | Silently mouthed sentences | Silent mouthing | – | standard |
| M05 Sensors | Facial EMG, 8-channel system, 600 Hz | Multi-channel facial EMG | – | standard |
| M06 Processing and decoding | TD15 features, phonetic-feature HMMs | Time-domain features, HMMs | – | standard |
| M07 Lexicon and LM | Trigram LM, 108-word test vocabulary | Closed vocabulary, n-gram LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | Per-session WER chart, 10 test sentences per session | Session-dependent split, mean WER per system | – | not reported |
| M13 Device and cost | Wired laboratory recording | Lab recording | – | standard |

## Where the claims outrun the evidence

- Speaker 15 is credited to practice (Sec. 4.1), an assertion the paper takes from [[5]](#ref-5), who drew it from three speakers. That session also has 60 rather than 10 test sentences with an unstated vocabulary and 3762 s against 467 s of recording (Sec. 3.1), so practice and data volume are confounded.
- "Cross-Modal Labeling generally gives the best results" (Sec. 4.1) has no mean WER, spread or test, with 10 test sentences per session (Sec. 3.4); only the audible baseline gets a mean, 30.19% (Sec. 3.2).
- The silent channel-1 magnitude is called significantly lower (Sec. 4.2) with a correlation of 0.36 and no test. The authors themselves see a very similar graph for session 2 against session 1, which they ascribe to fatigue (Sec. 4.2), so the drop is not shown to come from the speaking mode.

## What the field needs next

- M02: flat-start silent models against Cross-Modal Labeling and Mapped Labels on the same sessions, with mean WER and per-speaker spread.
- M01: practised and novice speakers with the same number of training sentences and the same test set.
- M12: a paired test on per-session errors for every ranking of initialization methods.

## Questions for the authors

- Which initialization method gives speaker 15's 30.10%, and what is that test vocabulary?
- What are the mean silent WERs of the four methods over the pilot sessions?
- How many of the eight channels enter the recognizer?
- Were audible and silent parts recorded in a fixed order within a session?
- How accurate is the silence detector on silent EMG?

## Appendix: literature search

- M02 silent-target-transfer. Inclusion rule of the topic table: studies that train a decoder or synthesizer on silently articulated signals using acoustic or label targets transferred from a separate vocalized recording of the same utterance by time alignment; any signal; whisper or NAM acoustic conversion, imagined speech and train-on-vocalized/test-on-silent studies excluded; versions counted once. For the target-time comparison the population is widened to every earlier EMG recognizer trained on silent articulation, classified by label source: labels of the silent utterance itself (whole-word or flat start) or transfer from a paired vocalized recording. Counts: slot-filled 31 unique studies; keyword matches 52 unique studies (main text). Dated population (prior before 2009-03; [concurrent] 2009-03 to 2010-03; [later] after 2010-03): 90 candidate records (61 topic candidates plus 29 earlier recognizers and works the target cites), 28 prior, 4 [concurrent], 56 [later] and 1 target record. Prior silent-trained EMG recognizers: 9 studies (Manabe et al. 2003, Jorgensen et al. 2003, Manabe and Zhang 2004, Kumar et al. 2004, [[5]](#ref-5), Jorgensen and Binsted 2005, [[7]](#ref-7), Betts and Jorgensen 2006, [[6]](#ref-6); the 5 without a citation are outside the collection); label source from the silent utterance itself 9 of 9, alignment with audible-mode models 0 of 9, timing from a paired vocalized recording 0 of 9; isolated words or vowels 9 of 9. [Concurrent]: [[12]](#ref-12) uses the target's Cross-Modal Labeling. Acoustic NAM whisper with labels from the paired speech [[11]](#ref-11) is outside the silent-articulation population. Whole-collection keyword scan (alignment, label or boundary terms near audible and silent terms; 1,122 records dated up to 2010, main text): 9 matches, all inspected: the target, 4 same-group records from 2010, 4 acoustic whisper or NAM studies ([[11]](#ref-11) among them); none earlier than the target on silent articulation. Read in full: [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6) (deciding priors), [[11]](#ref-11) (cross-signal prior); [[3]](#ref-3) (state of the art); [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10), all [later]. Known-item recall over the three known transfer studies [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9): 1.0 (3 of 3) for this population, 0.67 for the topic's first candidate list; the target cites no work that meets the rule.
- M03 emg-speaking-mode-compensation. Inclusion rule: EMG speech recognizers that record silent speech together with audible or whispered speech from the same speakers and report a recognition measure on silent EMG, classified (A) mode-specific training only, (B) models, alignments or pooled data from audible or whispered EMG, (C) signal-level mapping of silent EMG; silent-only corpora, audible-only recognizers, synthesis without a recognition measure, reviews and neuroscience studies excluded; versions merged by title; every work the target cites decided. Counts: slot-filled 1,526 unique studies; keyword matches 109 unique studies (main text). Usual design over all years, tier pattern match: models, alignments or mixed data from audible EMG, 8 of 109. Dated population (same window): 168 candidate records, 33 prior; prior included 2 studies, design B 1 of 2 ([[5]](#ref-5)), design A 1 of 2 ([[6]](#ref-6)), design C 0 of 2; [concurrent] included 2 studies, [[14]](#ref-14) (A) and [[12]](#ref-12) (C). Read in full: [[5]](#ref-5), [[6]](#ref-6) (deciding priors), [[12]](#ref-12) ([concurrent]), [[2]](#ref-2) (state of the art, [later]), [[13]](#ref-13) ([later]). Known-item recall 1.0 (1 of 1 cited work meeting the rule).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009, Brighton*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Target. [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
2. <a id="ref-2"></a>Wand, M., Janke, M., Schultz, T. “Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 601-604. doi:[10.21437/Interspeech.2011-241](https://doi.org/10.21437/Interspeech.2011-241). Later, same group. [later] [wiki: isca-wand11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand11_interspeech/article.md)
3. <a id="ref-3"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior, same group; target ref. [9]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
7. <a id="ref-7"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP, Pittsburgh*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). Prior, same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography) [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
8. <a id="ref-8"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2375-2385. doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). Later, same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
9. <a id="ref-9"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. 59th Annual Meeting of the Association for Computational Linguistics (ACL), Short Papers*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md)
10. <a id="ref-10"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proc. AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md)
11. <a id="ref-11"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008, Campinas*, 2008. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Prior; acoustic NAM whisper. [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
12. <a id="ref-12"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), Valencia*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Concurrent, same group; cites the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech) [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
13. <a id="ref-13"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
14. <a id="ref-14"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009, Brighton*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Concurrent. [concurrent] [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)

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
- [`components/M02/silent-target-transfer.csv`](../../components/M02/silent-target-transfer.csv): M02 topic "silent-target-transfer", every candidate paper with its decision (31 slot-filled, 52 pattern match, usual design in 15, 4 read in full)
- [`components/M03/emg-speaking-mode-compensation.csv`](../../components/M03/emg-speaking-mode-compensation.csv): M03 topic "emg-speaking-mode-compensation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../synthesizing-speech-from-electromyography-using-voice-transformation-techniques/) (2009). First speech synthesized from muscle signals (EMG) for whole sentences, 15.7% ASR error on one speaker but with pitch copied from real audio; silent-speech output stayed near-unusable.
- [A Spectral Mapping Method for EMG-based Recognition of Silent Speech](../a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech/) (2010). No earlier result shares its test; later same-group systems reach 34.7% to 48.29% silent error on other sessions. Its new mapping of silent toward audible EMG helps three of four setups, not the best.
- [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/) (2010). Phone-class spectral mapping is new among EMG recognizers, but its 54.52% silent error has no shared measure with prior or later results, and the gain lacks a session-wide control.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/) (2008). Three-mode test, 11-site array and co-activation HMM are standard; the 86.7% mouthed rate mixes two sessions, and a held-out session gives 38.85% (MFCC SVM) on this corpus.
- [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../enhancing-multimodal-silent-speech-interfaces-with-feature-selection/) (2014). Four-sensor digit recognition at 34.3% error, below earlier mouthed-word EMG recognizers; feature selection helps only the video stream, and no reported fusion beats the best single stream.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
