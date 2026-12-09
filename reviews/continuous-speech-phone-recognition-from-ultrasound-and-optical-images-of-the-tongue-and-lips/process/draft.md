# Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips

Hueber, Chollet, Denby, Dreyfus, Stone. Proc. Interspeech 2007, 658–661. [doi:10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283)

## Verdict

At publication this was the first recognizer to decode phones from ultrasound images of the tongue: 54.5% phone accuracy for one speaker on read sentences, with a closed dictionary and no language model [[1]](#ref-1), level with the 55% that tongue coils, an artificial palate and a laryngograph had given one speaker in 2000 with a phone bigram [[2]](#ref-2); today the like-for-like best is the group's own 78.3% with the same kind of dictionary network at 60 frames per second [[3]](#ref-3) [later]. The changed component, the processing chain (M06), is ahead as a first demonstration: none of the 8 earlier recognizers of non-acoustic speech signals used ultrasound (Appendix), and earlier ultrasound work only mapped images to vocoder parameters [[4]](#ref-4) [later]; its HMM decoder is the default of 6 of those 8. The main overreach is the word "phone recognition": decoding runs through a word network built from all 720 sentences, test lists included (Sec. 5), so 54.5% is a closed-vocabulary figure. The 16.5-point gap to audio (71.0% against 54.5%, Table 1)<!--calc--> is reported fairly, as the authors call their acoustic system a target, not a strong baseline (Sec. 5).

## Against the field, component by component

### M06 Processing: ultrasound and lip image features decoded by phone HMMs

**Usual approach:** An HMM with Gaussian-mixture emissions on frame features, in 6 of the 8 earlier recognizers of non-acoustic signals (Appendix), on surface EMG [[5]](#ref-5) or on tongue coils, palatography and laryngography [[2]](#ref-2); none used ultrasound. The paper keeps that decoder (45 monophone HMMs, Sec. 5) and feeds it projections of whole ultrasound and lip images.

**State of the art:** In 2012, with ultrasound and lip video at 60 frames per second, tied-state context-dependent HMMs and a word network over a 3k-word dictionary with no language model, one speaker reaches 78.3% phone accuracy, 68.4% with a free phone loop [[3]](#ref-3) [later]; in 2016 a phone loop reaches 77.6% for one French speaker with voicing-only consonant confusions not scored [[6]](#ref-6) [later]. The target sits 23.8 points below 78.3%<!--calc-->, at half the frame rate and without context modelling.

Earlier ultrasound work mapped tongue contours and lip profiles onto codec parameters or line spectral frequencies with multilayer perceptrons [[4]](#ref-4) [later], as did the group's Eigentongue study four months earlier [[7]](#ref-7) [concurrent]. A main-text search of every paper dated up to 2008 and every undated paper found no earlier ultrasound recognizer (Appendix). The group's ICPhS paper of the same month reports this recognizer at "over 50% correct recognition" [[8]](#ref-8) [concurrent]; the ultrasonic sensor at the same conference adds Doppler features to audio [[9]](#ref-9) [concurrent].

Phone recognition without the speech signal was not new: Wrench and Richmond reached 55% for one speaker in 2000, with tied triphones and a phone bigram trained on all 460 sentences, test sentences included [[2]](#ref-2). The target matches that level with no sensor in the mouth and no voicing signal (Sec. 2). Verdict: ahead, rule (c), first phone recognition from ultrasound tongue images, against [[2]](#ref-2) and the image-to-vocoder mappings; repetition comes from 72 held-out lists pooling 18,874 test phones (Table 1), and the group reproduced the capability on another speaker and corpus [[3]](#ref-3) [later]. The per-phone-class Eigentongue basis is credited with "equivalent coding quality" from fewer features (Sec. 4) but is not compared in recognition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 720 read sentences, one speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Audio forced-alignment labels | Parallel audio labels | – | standard |
| M03 Training and adaptation | Speaker-dependent; per-phone-class basis frames | Speaker-dependent | – | not reported |
| M04 Use-time action | Vocalized read speech | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound plus lip profile, 30 Hz | Same rig as [[7]](#ref-7) | – | standard |
| M06 Processing and decoding | Eigentongue/Eigenlip projections, 45 monophone HMMs | HMM in 6 of 8 prior; ultrasound in 0 (6) | 78.3%, 3k-word network, no LM [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | 2,390-item corpus dictionary, no LM | Closed vocabulary or in-domain LM | 68.4% free phone loop [[3]](#ref-3) | standard |
| M08 Output | Phone sequence | Phone or word sequence | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced alignment, CMU and BEEP | Parallel audio alignment | – | standard |
| M12 Evaluation | Phone accuracy, 72-list jackknife, acoustic reference | Held-out sentence groups, one speaker | – | standard |
| M13 Device and cost | Laboratory head support | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- The title speaks of phone recognition, but every hypothesis is a string of dictionary words whose 2,390 pronunciations cover all 72 lists, held-out ones included (Secs. 2, 5); in the group's later data such a network was worth 9.9 points over a free phone loop [[3]](#ref-3)<!--calc-->.
- Visual decoding deletes 2,994 of 18,874 phones against 874 for audio (Table 1). The authors offer the 30 Hz video as a possible cause (Sec. 6); Table 2 fits it at the extremes (/dh/ at 0.05 s, 37.3%; /ey/ at 0.16 s, 1.6%), but /t/ at 0.09 s is deleted more often (19.3%) than /ax/ at 0.05 s (17.7%), and no frame rate is varied.
- The per-phone counts of Table 3 sum to 21,725, 2,851 more than the 18,874 of Table 1<!--calc-->.
- The frame selection uses phone labels (Sec. 4); whether bases, selection and normalisation used training lists only is not stated (Secs. 4-5).
- The authors state that one predicted phone sequence is not adequate for synthesis (Sec. 6) and that a larger dictionary with a language model, or none, must be tested (Sec. 7).

## What the field needs next

- M06 and M07: report free phone-loop accuracy beside the dictionary network, as the group later did [[3]](#ref-3).
- M05: vary only the frame rate, same speaker and models, and report deletions by phone duration.
- M03 and M12: fit bases, frame selection and normalisation inside each fold; report the spread over held-out lists.

## Questions for the authors

- Were the Eigentongue and Eigenlip bases, the phone-class frame selection and the normalisation statistics computed on all 720 sentences or within each training fold?
- Why do the Table 3 counts sum to more phones than Table 1 reports?
- Which insertion penalty and pruning settings were used, and on which lists were they chosen?
- Over how many sessions were the 720 sentences recorded?

## Appendix: literature search

- M06, articulatory-signal-continuous-phone-recognition. Inclusion rule: recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound with or without lip video, surface EMG, EMA or EPG, a laryngograph only with such a signal, EEG) and report a recognition score; systems taking the speech signal at test (AVSR with audio, tissue-conducted microphones, ultrasonic Doppler added to audio, acoustic-to-articulatory inversion), image-to-vocoder mappings without a recognizer, acquisition and phonetics studies, lip-only recognizers and reviews excluded; versions merged by title; dated against 2007-08 (prior before 2007-02, [concurrent] 2007-02 to 2008-02). Counts: 7,345 slot-filled, 159 candidate studies (pattern match, unique studies, every one with a decision). Prior: 8 unique recognizers; HMM 6 (EMG 4, EMA and EPG 2); continuous sentences scored in 3; ultrasound 0. [Concurrent]: 3 included (two EMG recognizers and the group's ICPhS report [[8]](#ref-8)); excluded the Eigentongue mapping [[7]](#ref-7), ultrasonic Doppler with audio [[9]](#ref-9) and an acquisition study. Decoders the target cites: its ref. 1 (EMG, 2005) included; its ref. 2 (tissue-conducted microphone) excluded; its ref. 3 (Denby et al. 2006) and Denby and Stone 2004 excluded as image-to-vocoder mappings [[4]](#ref-4). Main-text search over 782 papers dated up to 2008 and 883 undated papers: no ultrasound recognizer before the target; all undated matches are 2009 or later. Read in full: [[2]](#ref-2), [[5]](#ref-5) (prior); [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9) ([concurrent]); [[4]](#ref-4) ([later]); [[3]](#ref-3), [[6]](#ref-6) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips.bib](continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips.bib).

1. <a id="ref-1"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658-661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Target. [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; continuous phone recognition from EMA, EPG and laryngograph; deciding prior for M06. [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Later; same group; state of the art for M06 (phone accuracy, word network, no language model). [later] [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
4. <a id="ref-4"></a>Denby, B., Schultz, T., Honda, K., Hueber, T., Gilbert, J. M., Brumberg, J. S. “Silent speech interfaces.” *Speech Communication*, 2010, 52(4), 270-287. doi:[10.1016/j.specom.2009.08.002](https://doi.org/10.1016/j.specom.2009.08.002). Later review; describes the 2004 and 2006 ultrasound mappings that precede the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-interfaces) [wiki: doi-10.1016-j.specom.2009.08.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.08.002/article.md)
5. <a id="ref-5"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; phone-based continuous EMG recognition with HMMs; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Later; same group; phone-loop accuracy without and with a phonetic bigram. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
7. <a id="ref-7"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245-I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Concurrent; same group; the target's ref. [4]; image features mapped to LSFs, no recognizer. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
8. <a id="ref-8"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Concurrent; same group; reports the same video-only recognizer. [concurrent] [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
9. <a id="ref-9"></a>Zhu, B., Hazen, T. J., Glass, J. R. “Multimodal Speech Recognition with Ultrasonic Sensors.” *Proc. Interspeech 2007*, 2007, 662-665. doi:[10.21437/Interspeech.2007-284](https://doi.org/10.21437/Interspeech.2007-284). Concurrent; ultrasonic Doppler features added to audio. [concurrent] [wiki: isca-zhu07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhu07_interspeech/article.md)
