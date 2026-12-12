# Predicting F0 and voicing from NAM-captured whispered speech

Viet-Anh Tran, Gérard Bailly, Hélène Loevenbruck, Tomoki Toda. Speech Prosody 2008, Campinas, pp. 107-110, 2008. [doi:10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25)

## Verdict

At publication this was the lowest frame voicing error reported for turning unvoiced speech into voiced speech: 6.8% against 9.2% for the one earlier F0-predicting method (Appendix) re-run on the same French speaker (Table 1) [[1]](#ref-1), and 11.1% in that method's own Japanese report [[2]](#ref-2); no later study reports this measure on a matched condition, the nearest being above 91% voicing accuracy for unseen speakers on central phoneme frames [[3]](#ref-3) [later]. The one changed component, a separate voicing classifier with an F0 model trained on voiced frames only (M06), is ahead by design: of 6 earlier converters of unvoiced or silent speech, 0 predict voicing apart from F0 (Appendix). Table 1 does not say whether voicing was scored on the training utterances, which also trained the network, or on the 70 test utterances, and the authors themselves call the gain slight (Sec. 4.1). The F0 gain is mostly a training-set gain: at 64 mixtures the correlation with natural F0 rises from 0.682 to 0.834 on training data but from 0.444 to 0.499 on test data (Table 2). Both listening tests are preferences between two systems that change voicing and F0 together, so neither says which half helped.

## Against the field, component by component

### M06 Processing: voicing and F0 from whispered input

**Usual approach:** Of 6 earlier converters of unvoiced or silent speech, 4 predict no F0 or take it as input [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), 1 is unclassified, and 1 predicts F0 with one GMM over a ±8-frame PCA segment, log F0 set to 0 at unvoiced frames and voicing set by a threshold [[2]](#ref-2) (Appendix). The paper keeps that segment but lets a feed-forward network decide voicing and trains the F0 GMM on voiced frames only.

**State of the art:** No later study reports frame voicing error on a matched condition; the closest (2022) exceeds 91% voicing accuracy from whisper for unseen speakers among 10 French speakers, counting only the central 50% of each phoneme [[3]](#ref-3) [later]. Within months the authors' [concurrent] system cut this design's F0 error, 10.90%, by 16% with LDA and a window of up to about 350 ms while keeping the voicing network [[7]](#ref-7).

The split targets the defect Toda and Shikano reported themselves: an F0 estimate from murmur they called "awful", with 11.1% voicing error from 50 Japanese training pairs [[2]](#ref-2). Both sides of Table 1 use the same 200 French training pairs and the same voicing labels from the aligned modal speech, so the 9.2% re-run is matched in data and labels. The network lowers both error types, 2.4% against 3.3% on voiced and 4.4% against 5.9% on unvoiced frames (Table 1), a 26% relative cut<!--calc-->. The [concurrent] ultrasound and lip vocoder smooths F0 over the sentence instead of predicting it [[8]](#ref-8). Verdict ahead by design: 0 of 6 prior converters use a separate voicing classifier, and the main-text check of every paper up to 2008 found none (Appendix). Separately, the lead rests on one speaker and one split, with no run spread for a 2.4-point difference<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired whisper and modal read sentences, French | Paired unvoiced and modal read speech | – | standard |
| M02 Training-only supervision | Aligned modal speech; voicing labels from it | Aligned modal speech | – | standard |
| M03 Training and adaptation | Speaker-dependent GMMs and voicing network | Speaker-dependent training | – | standard |
| M04 Use-time action | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted | – | standard |
| M05 Sensors | NAM microphone; headset microphone for targets | One body-conducted microphone | – | standard |
| M06 Processing and decoding | Voicing network; F0 GMM on voiced frames; 90 ms PCA segment | No F0 predicted from the input, of 6 prior (4) | – | ahead |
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
- The F0 error behind Fig. 3 is computed only on voiced segments detected by both systems (Sec. 4.2), which removes exactly the frames where the two voicing decisions differ.
- The intelligibility test asks which converted version is closer to the modal original (Sec. 4.3.1), a preference rather than a transcription score. The authors credit better voicing detection, but no condition pairs the network's voicing with the original F0 model (Sec. 4.3.1).
- The naturalness test time-warps both outputs to the natural utterances (Sec. 4.3.2), i.e. oracle timing; both F tests (23.41 and 74.89) come from 16 listeners and 20 utterances with no degrees of freedom.
- The authors expect French to degrade performance (Sec. 1), but 6.8% against 11.1% also differs fourfold in training pairs, 200 against 50 [[2]](#ref-2)<!--calc-->, so it says nothing about language.

## What the field needs next

- M06: joint or separate voicing crossed with all-frame or voiced-only F0 training, scored on held-out utterances.
- M12: voicing error on test utterances of several speakers, whisper and murmur, with the spread across speakers.
- M11: F0 error on all reference voiced frames, plus transcription-based intelligibility.
- M06: the sequence model the authors propose for flat pitch (Sec. 5), on an unseen-speaker protocol like [[3]](#ref-3).

## Questions for the authors

- Is Table 1 scored on the 200 training utterances or on the 70 test utterances?
- How was the voicing threshold of the original system chosen, and on which data?
- How were the network size and training length chosen?
- What fraction of voiced frames was dropped from the F0 error?
- What are the degrees of freedom of the two F tests?
- What are the numerical test-set F0 errors plotted in Fig. 3?

## Appendix: literature search

**M06, whisper-conversion-f0-and-voicing.** Inclusion rule: systems that generate audible speech from unvoiced or silent speech signals (murmur, whisper or other unvoiced body-conducted speech, or articulatory measurements), by frame mapping or by recognition followed by synthesis; excluded are recognizers, input with an artificial voiced source (electrolarynx, small sound-source devices), enhancement of voiced speech, analyses, corpora and reviews; versions merged by title. Dated against 2008-05: prior before 2007-11, [concurrent] 2007-11 to 2008-11, [later] after. Design compared: separate voicing classifier plus voiced-only F0 model; one joint model thresholded for voicing; no F0 prediction or F0 given as input. Counts: 7,345 unique studies slot-filled for M06; 79 unique candidates by keyword matches in the topic table (upper bound), plus the works the target cites; 43 included, of which 6 prior, 3 [concurrent] (the authors' Interspeech 2008 and journal versions [[7]](#ref-7); the segmental vocoder [[8]](#ref-8); an EMA-to-spectrum mapping first public 2008-03 with no source text) and 34 [later]. Designs among the 6 prior (confirmed, unique studies): no F0 prediction or F0 given as input 4; joint F0 and voicing GMM 1 [[2]](#ref-2); separate voicing classifier 0; not classified 1 (ultrasound-to-speech synthesis, 2004, no source text). Target reference list: references 1 and 4 included; 5, 6 and 12 excluded as recognizers; 2, 3, 10 and 11 as voiced-speech conversion; the rest as analysis, perception studies or tools. Main-text step over all papers dated up to 2008 (converter, voicing and F0 terms together): 4 matches, the target, two prior converters ([[2]](#ref-2), [[4]](#ref-4)) and one lip-shape analysis; no separate voicing classifier. Known-item recall, this review's run: 1.0 (2 of 2 cited converters; keyword retrieval 0 of 2, main-text step 2 of 2); recall of the topic table's earlier retrieval 0.8. Papers read: [[2]](#ref-2) (prior, Sec. 4 and Table 2), [[4]](#ref-4) (prior, read at the matching passage), [[3]](#ref-3) (later, state of the art); the two [concurrent] papers were read for the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [predicting-f0-and-voicing-from-nam-captured-whispered-speech.bib](predicting-f0-and-voicing-from-nam-captured-whispered-speech.bib).

1. <a id="ref-1"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008*, 2008, 107-110. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Target. [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
2. <a id="ref-2"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). Prior; one GMM for F0 and voicing from NAM, voicing by threshold (M06). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
3. <a id="ref-3"></a>Ardaillon, L., Henrich Bernardoni, N., Perrotin, O. “Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion.” *Proc. Interspeech 2022*, 2022, 2253-2257. doi:[10.21437/Interspeech.2022-10675](https://doi.org/10.21437/Interspeech.2022-10675). Later; voicing decision from whisper, unseen speakers (M06). [later] [wiki: isca-ardaillon22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22_interspeech/article.md) [wiki: isca-ardaillon22-whisperdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22-whisperdec/article.md)
4. <a id="ref-4"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Proc. Interspeech 2006*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). Prior; NAM converted to whisper, no F0 estimated (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007, 2193-2196. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; ultrasound and lip video drive synthesis, prosody left open (M06). [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
6. <a id="ref-6"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; articulation plus measured pitch mapped to spectra (M06). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
7. <a id="ref-7"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Improvement to a NAM-captured whisper-to-speech system.” *Speech Communication*, 2010, 52(4), 314-326. doi:[10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005). Concurrent, same authors; first public as the Interspeech 2008 paper of the same title; LDA and a longer window lower F0 error of this system (M06). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improvement-to-a-nam-captured-whisper-to-speech-system) [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
8. <a id="ref-8"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Concurrent; F0 smoothed over the sentence, not predicted (M06). [concurrent] [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
