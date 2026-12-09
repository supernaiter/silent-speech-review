# Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips

Hueber, Chollet, Denby, Dreyfus, Stone. Proc. Interspeech 2007, 658–661. [doi:10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 7 2 0   r e a d   s e n t e n c e s ,   o n e   s p e a k e r | Read sentences, one speaker |  | ● Standard (Corpus size limited by speaker comfort (Sec. 2).) |
| M02 Teacher signal | A u d i o   f o r c e d - a l i g n m e n t   l a b e l s | Parallel audio labels |  | ● Standard (Alignment HMMs initialised on TIMIT (Sec. 3).) |
| M03 Train / calibrate | F o l d - w i s e   b a s i s   f i t t i n g   n o t   s t a t e d | Speaker-dependent |  | ✕ Not reported (Whether bases, frame selection and normalisation use training lists only is not stated (Secs. 4-5).) |
| M04 Use-time act | V o c a l i z e d   r e a d   s p e e c h | Vocalized speech |  | ● Standard (Silent articulation not tested.) |
| M05 Sensing | U l t r a s o u n d   p l u s   l i p   p r o f i l e ,   3 0   H z | Surface EMG (4 of 8) or EMA/EPG (2 of 8) prior recognizers |  | ● Standard (First ultrasound recognizer; credited under M06, whose whole-image front end makes the sensor usable.) |
| M06 Decoding | E i g e n t o n g u e / E i g e n l i p   p r o j e c t i o n s ,   4 5   m o n o p h o n e   H M M s | HMM in 6 of 8 prior; ultrasound in 0 | 6 of 8 | ▲ Ahead (First phone recognition from ultrasound tongue images; HMM decoder standard.) |
| M07 Runtime aids | 2 , 3 9 0 - i t e m   c o r p u s   d i c t i o n a r y ,   n o   L M | Closed vocabulary or in-domain LM |  | ● Standard (Test words always in the lexicon; result is not a free phone-loop figure.) |
| M08 Output | P h o n e   s e q u e n c e | Phone or word sequence |  | ● Standard (Synthesis not evaluated (Sec. 6).) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline recognition study.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline recognition study.) |
| M11 Eval reference | F o r c e d   a l i g n m e n t ,   C M U   a n d   B E E P | Parallel audio alignment |  | ● Standard (Sessions not reported.) |
| M12 Evaluation | P h o n e   a c c u r a c y ,   7 2 - l i s t   j a c k k n i f e ,   a c o u s t i c   r e f e r e n c e | Held-out sentence groups, one speaker |  | ● Standard (Table 3 counts sum to more phones than Table 1.) |
| M13 Hardware & limits | L a b o r a t o r y   h e a d   s u p p o r t | Laboratory acquisition |  | ● Standard (Wearable use only proposed (Sec. 1).) |

</details>

## Verdict

At publication this was the first phone recognizer driven by ultrasound images of the tongue, at 54.5% phone accuracy for one speaker with a word network and no language model [[1]](#ref-1), below the best earlier articulatory recognizer: tongue coils, an artificial palate and an electroglottograph had given one speaker 66.8% with monophones and a phone bigram, and 84.6% with triphones under a word loop [[2]](#ref-2)<!--calc-->; today ultrasound plus lip video reaches 80.4% with no dictionary or language model [[3]](#ref-3) [later]. The changed component, the processing chain (M06), is ahead as a first demonstration for this sensor: none of the 8 earlier recognizers of non-acoustic speech signals used ultrasound (Appendix), and earlier ultrasound systems synthesized speech rather than recognizing it (Sec. 1) [[4]](#ref-4) [later]; its HMM decoder is the default of 6 of those 8. The main overreach is the word "phone recognition": the network is a dictionary of every corpus word (Secs. 2, 5), so the test words are always in it and 54.5% is a closed-vocabulary figure<!--calc-->. The 16.5-point gap to audio (71.0% against 54.5%, Table 1)<!--calc--> is measured against acoustic models with half the Gaussians of the visual ones, which the authors call a target rather than a strong baseline (Sec. 5).

## Against the field, component by component

### M06 Processing: ultrasound and lip image features decoded by phone HMMs

**Usual approach:** An HMM with Gaussian-mixture emissions on frame features, in 6 of the 8 earlier recognizers of non-acoustic signals (Appendix), on surface EMG [[5]](#ref-5) or on tongue coils, palatography and glottography [[6]](#ref-6), [[2]](#ref-2); none used ultrasound. The paper keeps that decoder (45 monophone HMMs, Sec. 5) and feeds it projections of whole ultrasound and lip images (Sec. 4), the step that makes the new sensor usable, so the novelty is credited here rather than to sensors (Appendix).

**State of the art:** In 2017, CNN features from ultrasound and lip video at 60 frames per second with an HMM-GMM decoder reach 80.4% phone accuracy for one French speaker, with no prior linguistic information, against 84% from audio [[3]](#ref-3) [later]. The target is 25.9 points lower<!--calc-->, at half the frame rate and with a stronger lexical constraint; with a 3k-word network and no language model the group reached 78.3% in 2012 [[7]](#ref-7) [later].

Earlier ultrasound work mapped images onto codec parameters or line spectral frequencies [[4]](#ref-4) [later], as did the group's Eigentongue study four months earlier [[8]](#ref-8) [concurrent]; the group's ICPhS paper of the same month reports this recognizer at "over 50% correct recognition" [[9]](#ref-9) [concurrent].

Phone recognition without the speech signal was older and better. Uraga and Hain's purely articulatory system (EMA, EPG and electroglottograph) scored 33.2% phone error with monophones and a phone bigram, and 15.4% with triphones in a 1,817-word loop [[2]](#ref-2); Wrench and Richmond's 55% for the same speaker used a bigram trained on all 460 sentences and a laryngograph for voicing [[6]](#ref-6). Those sensors sit in the mouth or need voicing; the transducer here sits under the chin (Sec. 2). Verdict: ahead as a first demonstration of phone recognition from ultrasound tongue images. It rests on one speaker in a pooled jackknife; the group replicated it on a new database and speaker at 60% [[10]](#ref-10) [later].

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 720 read sentences, one speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Audio forced-alignment labels | Parallel audio labels | – | standard |
| M03 Training and adaptation | Fold-wise basis fitting not stated | Speaker-dependent | – | not reported |
| M04 Use-time action | Vocalized read speech | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound plus lip profile, 30 Hz | Surface EMG (4 of 8) or EMA/EPG (2 of 8) prior recognizers | – | standard |
| M06 Processing and decoding | Eigentongue/Eigenlip projections, 45 monophone HMMs | HMM in 6 of 8 prior; ultrasound in 0 (6) | 80.4%, no dictionary or LM [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | 2,390-item corpus dictionary, no LM | Closed vocabulary or in-domain LM | 80.4% without lexical constraint [[3]](#ref-3) | standard |
| M08 Output | Phone sequence | Phone or word sequence | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced alignment, CMU and BEEP | Parallel audio alignment | – | standard |
| M12 Evaluation | Phone accuracy, 72-list jackknife, acoustic reference | Held-out sentence groups, one speaker | – | standard |
| M13 Device and cost | Laboratory head support | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- The title speaks of phone recognition, but every hypothesis is a string of dictionary words covering all 72 lists, held-out ones included (Secs. 2, 5); in the group's later data such a network was worth 9.9 points over a free phone loop [[7]](#ref-7)<!--calc-->.
- Visual decoding deletes 2,994 of 18,874 phones against 874 for audio (Table 1). The authors offer the 30 Hz video as a possible cause (Sec. 6); Table 2 fits it only roughly (/t/ at 0.09 s is deleted more often, 19.3%, than /ax/ at 0.05 s, 17.7%), and no frame rate is varied.
- Table 3 lists 42 phones for 45 models (Sec. 5), and its counts sum to 21,725, 2,851 more than the 18,874 of Table 1<!--calc-->.
- The frame selection uses phone labels (Sec. 4); whether bases, selection and normalisation used training lists only is not stated (Secs. 4-5).
- The authors state that one predicted phone sequence is not adequate for synthesis (Sec. 6) and that a larger dictionary with a language model, or none, must be tested (Sec. 7).

## What the field needs next

- M06 and M07: report free phone-loop accuracy beside the dictionary network, as the group later did [[7]](#ref-7).
- M05: vary only the frame rate, same speaker and models, and report deletions by phone duration.
- M03 and M12: fit bases and frame selection inside each fold; report the spread over held-out lists.

## Questions for the authors

- Were the Eigentongue and Eigenlip bases, the phone-class frame selection and the normalisation statistics computed on all 720 sentences or within each training fold?
- Why does Table 3 list 42 phones whose counts exceed the Table 1 total?
- Over how many sessions were the 720 sentences recorded?

## Appendix: literature search

- M06, articulatory-signal-continuous-phone-recognition. Inclusion rule: recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound with or without lip video, surface EMG, EMA or EPG, a laryngograph only with such a signal, EEG) and report a recognition score; systems taking the speech signal at test (AVSR with audio, tissue-conducted microphones, ultrasonic Doppler added to audio, acoustic-to-articulatory inversion), image-to-vocoder mappings without a recognizer, acquisition and phonetics studies, lip-only recognizers and reviews excluded; versions merged by title; dated against 2007-08 (prior before 2007-02, [concurrent] 2007-02 to 2008-02). Counts: 7,345 slot-filled, 159 candidate studies (pattern match, unique studies, every one with a decision). Prior: 8 unique recognizers; HMM 6 (EMG 4, EMA and EPG 2); continuous sentences scored in 3; ultrasound 0. [Concurrent]: 3 included (two EMG recognizers and the group's ICPhS report [[9]](#ref-9)); excluded the Eigentongue mapping [[8]](#ref-8), ultrasonic Doppler with audio [[11]](#ref-11) and an acquisition study. Earlier ultrasonic lip-motion sensing added to audio (Jennings and Ruck 1995, cited by [[11]](#ref-11)) is outside the boundary. Decoders the target cites: its ref. 1 (EMG, 2005) included; its ref. 2 (tissue-conducted microphone) excluded; its ref. 3 (Denby et al. 2006), listed by the target among systems that synthesize speech (Sec. 1), and Denby and Stone 2004 excluded as image-to-vocoder mappings [[4]](#ref-4). Among 782 papers dated up to 2008 and 883 undated papers with ultrasound terms near recognition terms, no ultrasound recognizer precedes the target; all undated matches are 2009 or later. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5) (prior); [[9]](#ref-9), [[8]](#ref-8), [[11]](#ref-11) ([concurrent]); [[4]](#ref-4), [[10]](#ref-10) ([later]); [[3]](#ref-3), [[7]](#ref-7) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658-661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Target. [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
2. <a id="ref-2"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; best earlier phone recognition from articulatory signals (EMA, EPG, EGG); deciding prior for the standing and M06. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
3. <a id="ref-3"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *Proc. IEEE ICASSP 2017*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Later; state of the art for ultrasound plus lip phone accuracy without linguistic priors. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
4. <a id="ref-4"></a>Denby, B., Schultz, T., Honda, K., Hueber, T., Gilbert, J. M., Brumberg, J. S. “Silent speech interfaces.” *Speech Communication*, 2010, 52(4), 270-287. doi:[10.1016/j.specom.2009.08.002](https://doi.org/10.1016/j.specom.2009.08.002). Later review; describes the 2004 and 2006 ultrasound mappings that precede the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-interfaces) [wiki: doi-10.1016-j.specom.2009.08.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.08.002/article.md)
5. <a id="ref-5"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; phone-based continuous EMG recognition with HMMs; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
6. <a id="ref-6"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; continuous phone recognition from EMA, EPG and laryngograph; deciding prior for M06. [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
7. <a id="ref-7"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Later; same group; state of the art for M06 (phone accuracy, word network, no language model). [later] [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
8. <a id="ref-8"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245-I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Concurrent; same group; the target's ref. [4]; image features mapped to LSFs, no recognizer. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
9. <a id="ref-9"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Concurrent; same group; reports the same video-only recognizer. [concurrent] [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
10. <a id="ref-10"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface.” *Proc. Interspeech 2008*, 2008, 2032-2035. doi:[10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528). Later; same group; replication on a new database and speaker. [later] [wiki: isca-hueber08b_phonerec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_phonerec/article.md) [wiki: isca-hueber08b-usphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b-usphone/article.md) [wiki: isca-hueber08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_interspeech/article.md)
11. <a id="ref-11"></a>Zhu, B., Hazen, T. J., Glass, J. R. “Multimodal Speech Recognition with Ultrasonic Sensors.” *Proc. Interspeech 2007*, 2007, 662-665. doi:[10.21437/Interspeech.2007-284](https://doi.org/10.21437/Interspeech.2007-284). Concurrent; ultrasonic Doppler features added to audio. [concurrent] [wiki: isca-zhu07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhu07_interspeech/article.md)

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
- [`components/M06/articulatory-signal-continuous-phone-recognition.csv`](../../components/M06/articulatory-signal-continuous-phone-recognition.csv): M06 topic "articulatory-signal-continuous-phone-recognition", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Ultrasound & tongue imaging

- [Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface](../eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface/) (2007). Eigentongues standard: new to ultrasound but lip reading had image features; 6 vs 20 inputs; evaluation behind: one 971-frame split against rotated held-out tests in earlier mappings.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
