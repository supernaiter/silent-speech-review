# Predicting F0 and voicing from NAM-captured whispered speech

Viet-Anh Tran, Gérard Bailly, Hélène Loevenbruck, Tomoki Toda. Speech Prosody 2008, Campinas, pp. 107-110, 2008. [doi:10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Paired whisper and modal read sentences, French | Paired unvoiced and modal read speech |  | ● Standard (One speaker; 200 training pairs.) |
| M02 Teacher signal | Aligned modal speech; voicing labels from it | Aligned modal speech |  | ● Standard (Phonetic alignment, not blind DTW.) |
| M03 Train / calibrate | Speaker-dependent GMMs and voicing network | Speaker-dependent training |  | ● Standard (No second speaker.) |
| M04 Use-time act | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted |  | ● Standard (Authors explain the choice (Sec. 1).) |
| M05 Sensing | NAM microphone; headset microphone for targets | One body-conducted microphone |  | ● Standard (Sensor unchanged.) |
| M06 Decoding | Voicing network; F0 GMM on voiced frames; ±8-frame PCA segment | No F0 predicted from the input, of 8 prior | 4 of 8 | ● Standard (Trained voicing classifier; one speaker, one split.) |
| M07 Runtime aids | None | None in frame mapping |  | – Not applicable (Frame mapping.) |
| M08 Output | STRAIGHT mixed-excitation vocoded speech | Vocoded speech audio |  | ● Standard (Pitch still flat (Sec. 5).) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Modal speech of the same speaker and sentence | Modal speech of the same utterance |  | ● Standard (F0 scored on frames voiced in both.) |
| M12 Evaluation | Voicing error, F0 correlation; two ABX preference tests | Listener tests plus spectral distance |  | ● Standard (Voicing split not stated.) |
| M13 Hardware & limits | Offline; one speaker | Offline laboratory setup |  | ● Standard (No real-time test.) |

</details>

## Verdict

At publication the headline had no shared measure: 6.8% against 9.2% in Table 1 compares the network with the authors' own re-run of Toda and Shikano's thresholded GMM on one French speaker, with the scoring set unstated [[1]](#ref-1), while Toda and Shikano's 11.1% is on Japanese murmur [[2]](#ref-2); no later study reports the measure on a matched condition, the nearest being above 91% voicing accuracy for unseen speakers on central phoneme frames [[3]](#ref-3) [later]. The changed component, a trained voicing classifier with an F0 model fitted on voiced frames only (M06), is standard: an earlier whisper converter already set voicing apart from pitch, by an energy ratio [[4]](#ref-4) (Appendix), and the trained classifier is shown on one speaker and one split. Table 1 does not say whether voicing was scored on the training utterances, which also trained the network, or on the 70 test utterances, and the authors themselves call the gain slight (Sec. 4.1). The F0 gain is mostly a training-set gain: at 64 mixtures the correlation with natural F0 rises from 0.682 to 0.834 on training data but from 0.444 to 0.499 on test data (Table 2). Both listening tests compare systems that change voicing and F0 together, so neither says which half helped.

## Against the field, component by component

### M06 Processing: voicing and F0 from whispered input

**Usual approach:** Of 8 earlier converters of unvoiced or silent speech, 4 predict no F0 or take it as input [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), 2 are unclassified, and 2 predict F0 (Appendix): one GMM over a ±8-frame PCA segment with log F0 set to 0 at unvoiced frames and voicing set by a threshold [[2]](#ref-2), and a jump Markov linear system estimating pitch and voicing from whisper, with voicing from an energy ratio [[4]](#ref-4), as later work describes it [[8]](#ref-8), [[9]](#ref-9). The paper keeps Toda and Shikano's segment, lets a trained network decide voicing and fits the F0 GMM on voiced frames only.

**State of the art:** No later study reports frame voicing error on a matched condition; the closest (2022) exceeds 91% voicing accuracy from whisper for unseen speakers among 10 French speakers, counting only the central 50% of each phoneme [[3]](#ref-3) [later]. Within months the group's [concurrent] system cut this design's F0 error, 10.90%, by 16% with LDA and a window of up to about 350 ms while keeping the voicing network [[10]](#ref-10).

Toda and Shikano called their own F0 estimate from murmur "awful", with 11.1% voicing error from 50 Japanese training pairs [[2]](#ref-2). Both sides of Table 1 use the same 200 French training pairs and the same voicing labels from the aligned modal speech, so the 9.2% re-run is matched in data and labels. The network lowers both error types, 2.4% against 3.3% on voiced and 4.4% against 5.9% on unvoiced frames (Table 1), a 26% relative cut<!--calc-->. The [concurrent] ultrasound and lip vocoder smooths F0 instead of predicting it [[11]](#ref-11). Verdict standard: deciding voicing apart from the F0 value was already done for whisper [[4]](#ref-4), and what remains new in the 8 earlier converters (Appendix), a trained frame classifier, rests on one speaker and one split, with no run spread for a 2.4-point difference<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired whisper and modal read sentences, French | Paired unvoiced and modal read speech | – | standard |
| M02 Training-only supervision | Aligned modal speech; voicing labels from it | Aligned modal speech | – | standard |
| M03 Training and adaptation | Speaker-dependent GMMs and voicing network | Speaker-dependent training | – | standard |
| M04 Use-time action | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted | – | standard |
| M05 Sensors | NAM microphone; headset microphone for targets | One body-conducted microphone | – | standard |
| M06 Processing and decoding | Voicing network; F0 GMM on voiced frames; ±8-frame PCA segment | No F0 predicted from the input, of 8 prior (4) | – | standard |
| M07 Lexicon and LM | None | None in frame mapping | – | not applicable |
| M08 Output | STRAIGHT mixed-excitation vocoded speech | Vocoded speech audio | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Modal speech of the same speaker and sentence | Modal speech of the same utterance | – | standard |
| M12 Evaluation | Voicing error, F0 correlation; two ABX preference tests | Listener tests plus spectral distance | – | standard |
| M13 Device and cost | Offline; one speaker | Offline laboratory setup | – | standard |

## Where the claims outrun the evidence

- The abstract gives 6.8% against 9.2% without a data condition; Sec. 4.1 trains the network on every GMM training utterance and the test corpus appears only in Sec. 4.2, so Table 1 may score frames the classifier saw.
- The claimed F0 benefit (Abstract) holds mainly on training data: test correlation gains are 0.037 to 0.055 across the four mixture counts, 8% to 12% relative, against 0.071 to 0.154 on training data (Table 2)<!--calc-->. The authors note that test errors are little sensitive to the number of mixtures (Sec. 4.2).
- The F0 error behind Fig. 3 uses only voiced segments detected by both systems (Sec. 4.2), dropping the frames where the voicing decisions differ.
- The intelligibility test asks which converted version is closer to the modal original (Sec. 4.3.1), a preference rather than a transcription score. The authors suggest the gain "might be caused by a better detection" of voicing (Sec. 4.3.1), but no condition pairs the network's voicing with the original F0 model.
- The naturalness test time-warps both outputs to the natural utterances (Sec. 4.3.2); both F tests (23.41 and 74.89) come from 16 listeners and 20 utterances, with no degrees of freedom.
- The authors expect French to degrade performance (Sec. 1), but 6.8% against 11.1% also differs fourfold in training pairs, 200 against 50 [[2]](#ref-2)<!--calc-->, so it says nothing about language.

## What the field needs next

- M06: joint or separate voicing crossed with all-frame or voiced-only F0 training, scored on held-out utterances.
- M12: voicing error on test utterances of several speakers, whisper and murmur, with the spread across speakers.
- M11: F0 error on all reference voiced frames, plus transcription-based intelligibility.
- M06: the sequence model the authors propose for flat pitch (Sec. 5), on an unseen-speaker protocol like [[3]](#ref-3).

## Questions for the authors

- Is Table 1 scored on the 200 training utterances or on the 70 test utterances?
- On which data was the original system's voicing threshold set?
- How were the network size and training length chosen?
- What fraction of voiced frames was dropped from the F0 error?
- What are the degrees of freedom of the two F tests?

## Appendix: literature search

**M06, whisper-conversion-f0-and-voicing.** Inclusion rule: systems that generate audible speech from unvoiced or silent speech signals (murmur, whisper or other unvoiced body-conducted speech, or articulatory measurements), by frame mapping or by recognition followed by synthesis; excluded are recognizers, input with an artificial voiced source (electrolarynx, small sound-source devices), enhancement of voiced speech, analyses, corpora and reviews; versions merged by title. Dated against 2008-05: prior before 2007-11, [concurrent] 2007-11 to 2008-11, [later] after 2008-11. Design compared: trained voicing classifier plus voiced-only F0 model; one joint model thresholded for voicing; voicing from a fixed acoustic measure; no F0 prediction or F0 given as input. Counts: 7,345 unique studies slot-filled for M06; 79 unique candidates by keyword matches in the topic table (upper bound), plus the works the target cites and 3 whisper converters outside the collection found through later descriptions ([[8]](#ref-8), [[9]](#ref-9)); 46 included, of which 8 prior, 4 [concurrent] (the group's Interspeech 2008 paper [[10]](#ref-10) and its 2010 journal extension; the segmental vocoder [[11]](#ref-11); an EMA-to-spectrum mapping first public 2008-03; Ahmadi et al., APCCAS 2008-11, voicing by formant count) and 34 [later]. Designs among the 8 prior (confirmed, unique studies): no F0 prediction or F0 given as input 4; F0 predicted from the input 2, a joint GMM [[2]](#ref-2) and a jump Markov linear system with energy-ratio voicing [[4]](#ref-4); trained voicing classifier 0; not classified 2 (ultrasound-to-speech synthesis, 2004; whisper spectral estimation by Morris and Clements, ICASSP 2002; no source text). Target reference list: references 1 and 4 included; 5, 6 and 12 excluded as recognizers; 2, 3, 10 and 11 as voiced-speech conversion; the rest as analysis, perception studies or tools. Main-text step over all papers in the collection dated up to 2008 (converter, voicing and F0 terms together): 4 matches, the target, two prior converters ([[2]](#ref-2), [[5]](#ref-5)) and one lip-shape analysis; no trained voicing classifier. Known-item recall, this review's run: 1.0 (2 of 2 cited converters; keyword retrieval 0 of 2, main-text step 2 of 2); recall of the topic table's earlier retrieval 0.8. Papers read: [[2]](#ref-2) (prior, Sec. 4 and Table 2), [[5]](#ref-5) (prior, read at the matching passage), [[8]](#ref-8) and [[9]](#ref-9) (Sec. 1, for the Morris and Clements design), [[3]](#ref-3) (later, state of the art); the two [concurrent] papers of the topic table were read for it.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008*, 2008, 107-110. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Target. [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
2. <a id="ref-2"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). Prior; one GMM for F0 and voicing from NAM, voicing by threshold (M06). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
3. <a id="ref-3"></a>Ardaillon, L., Henrich Bernardoni, N., Perrotin, O. “Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion.” *Proc. Interspeech 2022*, 2022, 2253-2257. doi:[10.21437/Interspeech.2022-10675](https://doi.org/10.21437/Interspeech.2022-10675). Later; voicing decision from whisper, unseen speakers (M06). [later] [wiki: isca-ardaillon22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22_interspeech/article.md) [wiki: isca-ardaillon22-whisperdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22-whisperdec/article.md)
4. <a id="ref-4"></a>Morris, R. W., Clements, M. A. “Reconstruction of speech from whispers.” *Medical Engineering & Physics*, 2002, 24(7), 515-520. doi:[10.1016/S1350-4533(02)00060-7](https://doi.org/10.1016/S1350-4533(02)00060-7). Prior; whisper-to-speech converter estimating pitch and voicing, as described by later work (M06).
5. <a id="ref-5"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Proc. Interspeech 2006*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). Prior; NAM converted to whisper, no F0 estimated (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007, 2193-2196. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; ultrasound and lip video drive synthesis, prosody left open (M06). [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
7. <a id="ref-7"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; articulation plus measured pitch mapped to spectra (M06). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
8. <a id="ref-8"></a>McLoughlin, I. V., Li, J., Song, Y. “Reconstruction of continuous voiced speech from whispers.” *Proc. Interspeech 2013*, 2013, 1022-1026. doi:[10.21437/Interspeech.2013-111](https://doi.org/10.21437/Interspeech.2013-111). Later; describes the Morris and Clements converter (M06). [later] [wiki: isca-mcloughlin13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-mcloughlin13_interspeech/article.md)
9. <a id="ref-9"></a>Meenakshi, G. N., Ghosh, P. K. “A robust Voiced/Unvoiced phoneme classification from whispered speech using the 'color' of whispered phonemes and Deep Neural Network.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-1388](https://doi.org/10.21437/Interspeech.2017-1388). Later; describes the voicing measures of Morris and Clements and Ahmadi et al. (M06). [later] [wiki: isca-meenakshi17-whisperedvu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi17-whisperedvu/article.md) [wiki: isca-meenakshi17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi17_interspeech/article.md)
10. <a id="ref-10"></a>Tran, V., Bailly, G., Loevenbruck, H., Jutten, C. “Improvement to a NAM captured whisper-to-speech system.” *Proc. Interspeech 2008*, 2008, 1465-1468. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). Concurrent, same group; LDA and a longer window lower the F0 error of the target's system (M06). Extended as Speech Communication 52(4), 2010, doi:10.1016/j.specom.2009.11.005 [later]. [concurrent] [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
11. <a id="ref-11"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Concurrent; F0 smoothed over the sentence, not predicted (M06). [concurrent] [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)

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
- [`components/M06/whisper-conversion-f0-and-voicing.csv`](../../components/M06/whisper-conversion-f0-and-voicing.csv): M06 topic "whisper-conversion-f0-and-voicing", every candidate paper with its decision (7345 slot-filled, 79 pattern match, usual design in 4, 5 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [Improvement to a NAM-captured whisper-to-speech system](../improvement-to-a-nam-captured-whisper-to-speech-system/) (2010). First whisper-to-speech converter with face input and a longer F0 window (F0 error 10.90% to 9.15% on one speaker); the face gain is small and its listening test is not significant.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data](../acoustic-model-training-for-non-audible-murmur-recognition-using-transformed-normal-speech-data/) (2011). About 71.2% word accuracy on 41-speaker murmur dictation (70.6% in the paper, 1.8 points over plain adaptive training); no shared earlier measure. Mapping normal speech for training dates to 2004.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
