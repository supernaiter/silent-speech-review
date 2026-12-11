# Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface

Hueber, Chollet, Denby, Dreyfus, Stone. Proc. Interspeech 2008, 2032–2035. [doi:10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 1 , 0 2 0   r e a d   A r c t i c   s e n t e n c e s ,   o n e   s p e a k e r ,   o n e   s e s s i o n | Read sentences, one speaker |  | ● Standard (Corpus chosen for diphone coverage; one session because the head support cannot be re-calibrated (Sec. 2.1).) |
| M02 Teacher signal | A u d i o   f o r c e d - a l i g n m e n t   l a b e l s | Parallel audio labels |  | ● Standard (Alignment HMMs initialised on TIMIT (Sec. 2.2).) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t ;   d a t a   f o r   t h e   i m a g e   b a s e s   n o t   s t a t e d | Speaker-dependent |  | ✕ Not reported (Whether EigenTongue and EigenLip bases use training lists only is not stated (Sec. 2.3).) |
| M04 Use-time act | V o c a l i z e d   r e a d   s p e e c h | Vocalized speech |  | ● Standard (Silent articulation not tested.) |
| M05 Sensing | U l t r a s o u n d   p l u s   a   f r o n t a l   o r   a   l a t e r a l   l i p   c a m e r a ,   3 0   H z | Ultrasound with a lip profile camera, in the camera-bearing prior recognizers | 2 of 2 | ▲ Ahead (First ultrasound recognizer with a frontal lip view; frontal 60% against lateral 56% on the same speaker and models (Table 1); one speaker, one session.) |
| M06 Decoding | E i g e n T o n g u e / E i g e n L i p   p r o j e c t i o n s ,   4 0   m o n o p h o n e   H M M s ,   f e a t u r e   f u s i o n | HMM decoder, as in the group's 2007 system |  | ● Standard (Unchanged from the 2007 recognizer [@hueber2007continuous].) |
| M07 Runtime aids | F r e e   p h o n e   l o o p ,   n o   l a n g u a g e   m o d e l | Phone bigram or a corpus word network |  | ● Standard (A free loop is a stricter test condition, not a new design; the 2008 and 2007 scores are not lexically matched.) |
| M08 Output | P h o n e   s e q u e n c e | Phone or word sequence |  | ● Standard (Meant to drive unit selection for synthesis (Sec. 1).) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | F o r c e d   a l i g n m e n t   w i t h   T I M I T - i n i t i a l i s e d   H M M s | Parallel audio alignment |  | ● Standard (40 phone classes (Sec. 2.2).) |
| M12 Evaluation | P h o n e   a c c u r a c y ,   3 4 - l i s t   j a c k k n i f e ,   9 5 %   i n t e r v a l s ,   a c o u s t i c   t a r g e t | Held-out sentence groups, one speaker |  | ✕ Not reported (Tuning data for the Gaussian count and any insertion penalty not named (Sec. 3.1); acoustic models refined on the whole corpus (Sec. 2.2).) |
| M13 Hardware & limits | L a b o r a t o r y   h e a d   s u p p o r t ,   o n e   s e s s i o n | Laboratory acquisition |  | ● Standard (Analog mixing limits video to 30 Hz (Sec. 2.1).) |

</details>

## Verdict

At publication, 60% phone accuracy from ultrasound and frontal lip video for one speaker, with monophones and a free phone loop [[1]](#ref-1), was the best ultrasound phone figure, above the group's 54.5% with a corpus word network on another database [[2]](#ref-2); no earlier result shares its sensors, data and decoding, and the recognizers on coils and palatography (55% [[3]](#ref-3) and 66.8% with monophones [[4]](#ref-4)<!--calc-->) used a phone bigram and a voicing channel that ultrasound lacks. Today the same database is decoded at 65.6% with no lexical constraint [[5]](#ref-5) [later]; on other data, one French speaker with 34 phone classes and triphones reaches 80.4% without linguistic priors at 60 frames per second [[6]](#ref-6) [later]. The one changed component, the lip camera (M05), is ahead by design: the only earlier camera-bearing recognizer filmed the lip profile (Appendix), and within the paper the frontal view beats the lateral one by 4 points on the same speaker, folds and models (Table 1)<!--calc-->. The robustness conclusion and the attribution of the gain over 2007 to the frontal view (Secs. 3.2, 4) do not follow from the cross-database comparison, where speaker, text, labels and decoding network all change.

## Against the field, component by component

### M05 Sensors: lip camera view beside ultrasound

**Usual approach:** Of the 12 earlier recognizers of non-acoustic speech-production signals (Appendix), only 2 carry a lip camera, both the group's 2007 reports of one ultrasound recognizer, and both film the lip profile [[2]](#ref-2) [[7]](#ref-7); the others use surface EMG (7), coils with palatography (2) [[3]](#ref-3) [[4]](#ref-4) or EEG (1). The paper adds a frontal camera, used one view at a time to mimic a wearable device (Sec. 3.1).

**State of the art:** On this database the group's 2009 context-dependent multi-stream decoder, frontal view only, reaches 65.6% with a free phone loop and 74.7% with a 2.5k-word dictionary [[5]](#ref-5), 5.6 points above the target<!--calc-->. On other recordings at 60 frames per second, ultrasound with lip video reaches 68.4% with a free phone loop and triphones on CMU Arctic sentences for another speaker [[8]](#ref-8) [later], and 80.4% without linguistic priors for one French speaker with 34 phone classes and triphones [[6]](#ref-6).

The frontal view gives 60% against 56% for the lateral view, each with a 95% interval of 0.9 points (Table 1), so the difference exceeds the interval on matched speaker, folds and models. The authors themselves tie it to human lipreading and a lip-only frontal-versus-profile digit study (their refs. 15 and 16, Sec. 3.2), outside the population counted here; within it, pairing ultrasound with a frontal lip view is new, and the group kept only that view afterwards [[5]](#ref-5). Verdict: ahead by design. The support is one speaker in one session (Sec. 2.1), with intervals over phones, not speakers.

The authors name the limit in this component: at 30 Hz a [t] of 60 ms spans fewer than two ultrasound frames (Sec. 3.2), and 13.2% of phones are deleted with frontal lips against 3.6% from audio (Table 1)<!--calc-->; later 60-frame systems also changed models and features [[8]](#ref-8) [[6]](#ref-6), so the frame-rate share is unmeasured.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 1,020 read Arctic sentences, one speaker, one session | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Audio forced-alignment labels | Parallel audio labels | – | standard |
| M03 Training and adaptation | Speaker-dependent; data for the image bases not stated | Speaker-dependent | – | not reported |
| M04 Use-time action | Vocalized read speech | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound plus a frontal or a lateral lip camera, 30 Hz | Ultrasound with a lip profile camera, in the camera-bearing prior recognizers (2) | 65.6% on this database, frontal view, free phone loop [[5]](#ref-5) | ahead |
| M06 Processing and decoding | EigenTongue/EigenLip projections, 40 monophone HMMs, feature fusion | HMM decoder, as in the group's 2007 system | – | standard |
| M07 Lexicon and LM | Free phone loop, no language model | Phone bigram or a corpus word network | – | standard |
| M08 Output | Phone sequence | Phone or word sequence | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced alignment with TIMIT-initialised HMMs | Parallel audio alignment | – | standard |
| M12 Evaluation | Phone accuracy, 34-list jackknife, 95% intervals, acoustic target | Held-out sentence groups, one speaker | – | not reported |
| M13 Device and cost | Laboratory head support, one session | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- Robustness and the source of the gain (Secs. 3.2, 4). The 2007 figure was decoded through a dictionary of every corpus word [[2]](#ref-2); the 2008 figures use a free phone loop (Sec. 3.1). On the 2008 database a comparable 2.5k-word dictionary lifts the group's later baseline from 57.7% to 67.4% [[5]](#ref-5), so the 2007 network plausibly added a gain of that order<!--calc-->. The authors concede that a strict comparison with 2007 "is not in order" (Sec. 3.2), yet read the 54% against 56% lateral-view pair as "almost identical" and as evidence of robustness. The 2007 database also looks harder, with audio at 71.0% even with the word network [[2]](#ref-2) against 83.9% free in 2008 (Table 1), and a male speaker [[2]](#ref-2) against the female one here (Sec. 4). The cross-database comparison is confounded in both directions and supports neither robustness nor a frontal-view attribution; only the within-2008 frontal-against-lateral contrast does.
- The 60%. The group's 2009 monophone baseline on the same sentences with frontal lips scores 57.7% (±1.0), tuned on two held-out lists [[5]](#ref-5). The 2.3-point difference<!--calc--> comes with different phone labels (33,637 phones on 34 lists in Table 1 against 34,693 on 32 lists [[5]](#ref-5)), alignment models and feature dimensions (20 tongue and 15 lip coefficients against 30 and 30), so it does not show tuning on test data; the 2008 paper should still name its tuning data (Sec. 3.1).
- The audio target. The 83.9% comes from alignment models refined on the whole corpus, test sentences included (Secs. 2.2, 3.1), so the 23.9-point gap to video<!--calc--> uses an optimistic reference, which the authors call a "target" (Sec. 3.1).

## What the field needs next

- M05: vary only the frame rate (30 against 60 Hz) and report deletions by phone duration; test both lip views together at equal feature dimension.
- M07 and M12: report each system with a free phone loop and with a word network, tuned on held-out lists only.

## Questions for the authors

- On which lists were the number of Gaussians per state and any insertion penalty chosen?
- Were the EigenTongue and EigenLip bases computed from training lists only within each of the 34 folds?
- Were the acoustic models used for the 83.9% score refined on the test lists?

## Appendix: literature search

- M05, ultrasound-recognizer-lip-camera-view. Inclusion rule: recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound tongue imaging with or without lip video, surface EMG, EMA or EPG, a laryngograph only together with such a signal, EEG) and report a recognition score; the design label is the sensor set and, for a lip camera, its view; systems that take the speech signal at test, image-to-acoustic mappings without a recognizer, acquisition, phonetics and training studies, lip-only recognizers and reviews excluded; versions merged by title; dated against 2008-09 (prior before 2008-03, [concurrent] 2008-03 to 2009-03). Counts: 7,329 slot-filled; 81 unique studies by keyword matches (ultrasound near lip, optical, camera or video terms), 3 further main-text keyword matches, and the recognizers of non-acoustic signals dated up to 2008 from the topic table articulatory-signal-continuous-phone-recognition; every candidate has a decision. Prior: 12 unique recognizers; surface EMG 7, EMA and EPG 2 [[3]](#ref-3) [[4]](#ref-4), EEG 1, ultrasound with a lip profile camera 2 [[2]](#ref-2) [[7]](#ref-7). Lip-view denominator: the 2 camera-bearing reports (one recognizer); frontal view 0 of 2. Lip-only recognizers are outside the boundary; the group's EigenTongue study (2007) also used a lip profile but has no recognizer. [Concurrent]: 2 EMG recognizers included; the group's segmental vocoder, an acquisition study, a pronunciation-training study and a tongue-shape study excluded. The 3 main-text-only matches are all later than 2009-03. State of the art: same database [[5]](#ref-5); other data [[8]](#ref-8) [[6]](#ref-6); a higher 89.82% candidate uses a 20k-word trigram language model and is not the same condition. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3) (prior); [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6) (state of the art). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface.” *Proc. Interspeech 2008*, 2008, 2032-2035. doi:[10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528). Target. [wiki: isca-hueber08b-usphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b-usphone/article.md) [wiki: isca-hueber08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_interspeech/article.md) [wiki: isca-hueber08b_phonerec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_phonerec/article.md)
2. <a id="ref-2"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658-661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Prior; same group; ultrasound plus lip-profile phone recognizer with a corpus word network; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips) [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
3. <a id="ref-3"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; continuous phone recognition from EMA, EPG and laryngograph with a phone bigram. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
4. <a id="ref-4"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; best earlier phone recognition from articulatory signals (EMA, EPG, EGG); deciding prior for the standing. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Later; same group and same database; state of the art on this database. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile) [wiki: isca-hueber09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_interspeech/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md) [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md)
6. <a id="ref-6"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *Proc. IEEE ICASSP 2017*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Later; state of the art for ultrasound plus lip phone accuracy without linguistic priors. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
7. <a id="ref-7"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; same group; reports the 2007 lip-profile recognizer. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
8. <a id="ref-8"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Later; same group; phone-loop accuracy on CMU Arctic at 60 frames per second. [later] [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M05/ultrasound-recognizer-lip-camera-view.csv`](../../components/M05/ultrasound-recognizer-lip-camera-view.csv): M05 topic "ultrasound-recognizer-lip-camera-view", every candidate paper with its decision (7329 slot-filled, 81 pattern match, usual design in 2, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding and F1/F2 output are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [EEG classification of imagined syllable rhythm using Hilbert spectrum methods](../eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods/) (2010). First held-out decoding of imagined syllable rhythm from EEG (58% for three rhythms, chance 33%); its borrowed Hilbert-spectrum features beat simpler methods on only one hand-picked subject.
- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs and a trigram LM are new to sEMG but standard; one speaker, one session (evaluation, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
