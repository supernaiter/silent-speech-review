# Improvement to a NAM-captured whisper-to-speech system

Viet-Anh Tran, Gérard Bailly, Hélène Lœvenbruck, Tomoki Toda. Speech Communication 52(4):314-326, 2010 (first public as the Interspeech 2008 paper of the same title). [doi:10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Paired whisper and modal read sentences | Paired unvoiced and modal read speech |  | ● Standard (One speaker per corpus.) |
| M02 Teacher signal | Aligned modal speech; phone and F0-class labels | Aligned modal speech |  | ● Standard (Phonetic alignment.) |
| M03 Train / calibrate | Speaker-dependent GMMs and voicing network | Speaker-dependent training |  | ● Standard (No cross-speaker test.) |
| M04 Use-time act | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted |  | ● Standard (Authors explain the choice (Sec. 1).) |
| M05 Sensing | French: NAM microphone; Japanese: microphone not stated, 142 face beads | One sensing channel, of 7 prior | 5 of 7 | ▲ Ahead (Bead capture impractical, as the authors say.) |
| M06 Decoding | GMM; voicing network; F0 from 350-450 ms LDA segment | No F0 predicted from the input, of 7 prior | 4 of 7 | ▲ Ahead (The one F0-predicting prior used 90 ms.) |
| M07 Runtime aids | None | None in frame mapping |  | – Not applicable (HMM comparison uses phone bigrams.) |
| M08 Output | STRAIGHT-vocoded speech; synthetic face video | Vocoded speech audio |  | ● Standard (Face tested only on VCV.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Modal speech of the same speaker and sentence | Modal speech of the same utterance |  | ● Standard (F0 scored on frames voiced in both.) |
| M12 Evaluation | F0, voicing and cepstral errors; ABX and VCV tests | Listener tests plus spectral distance |  | ● Standard (p < 0.303 called significant.) |
| M13 Hardware & limits | Offline; glued beads; one speaker per corpus | Offline laboratory setup |  | ● Standard (No real-time test.) |

</details>

## Verdict

At publication no earlier paper reported this measure numerically: 9.15% mean normalized F0 difference improves on 10.90% for the authors' own [concurrent] system re-run on the same French speaker (Table 2) [[1]](#ref-1), [[2]](#ref-2),; the only later report is a log-scale plot on other speakers [[3]](#ref-3) [later], so it has no like-for-like comparator then or now. Both changed components are ahead of the seven earlier converters of unvoiced or silent speech (Appendix): a longer F0 input window (M06), about 350 ms in the 2008 version and 450 ms in the journal, where the one earlier F0-predicting converter used 90 ms [[4]](#ref-4), and face motion added to whisper (M05), which none used [[5]](#ref-5), [[6]](#ref-6). Most of the F0 gain comes from the window: LDA lowers the error by at most 0.36 points at 90 ms and by nothing consistent at the largest window (Table 2)<!--calc-->, and the authors themselves find 9.17% against 9.15% not significant (Sec. 4.5.1). The visual gain is robust only for the spectrum, 5.99 dB to 5.77 dB cepstral distortion, while the voicing and F0 gains depend on a weight that, with no development set described, was chosen among results reported on the 40 test sentences (Tables 4 and 5). The listening test does not show what the text says: consonant identification of 36.21% against 23.84% is called significant with F = 1.23, p < 0.303 (Sec. 5.3.4).

## Against the field, component by component

### M06 Processing: F0 and voicing from unvoiced input

**Usual approach:** Of 7 earlier converters of unvoiced or silent speech, 4 predict no F0 or take it as input, 2 cannot be classified, and 1 predicts F0 from the input, with one joint F0 and voicing GMM over a 90 ms PCA segment [[4]](#ref-4) (Appendix). The authors' own split into a voicing network and a voiced-only F0 model, also over 90 ms, is [concurrent] [[2]](#ref-2).

**State of the art:** The only later report of voiced-frame percentage F0 change from whisper (2018) gives it as a log-scale plot for six other speakers and another microphone [[3]](#ref-3) [later]; later voicing accuracy from whisper exceeds 91% on central phoneme frames [[7]](#ref-7) [later].

PCA at the largest window already reaches 9.17%, and the largest-window rows beat the 90 ms rows at all four mixture counts for both reductions (Table 2), while the mixture count moves the error within a row by at most 0.48 points<!--calc-->. Cepstral distortion instead rises with the window, 6.83 dB to 7.34 dB (Table 3). Verdict ahead by design: the one earlier F0-predicting converter used 90 ms (Appendix); the 10.90% baseline it beats is the authors' own system. As the authors note (Sec. 4), the voicing network and its listening test come from their May 2008 paper, which already gave 6.8% against 9.2% voicing error and F = 23.41 and 74.89 [[2]](#ref-2) [concurrent].

### M05 Sensors: face motion added to whispered input

**Usual approach:** 5 of 7 earlier converters use one sensing channel, the unvoiced acoustic signal [[4]](#ref-4) or one articulatory sensor; the other 2 combine articulatory sensors with no acoustic input, ultrasound and lips [[5]](#ref-5) or face and tongue motion plus measured pitch [[6]](#ref-6). None of the 7 adds face motion to an unvoiced acoustic input (Appendix). The paper adds 142 glued face beads.

**State of the art:** The only later converter with this input is the same group's 2009 system on the same corpus: 5.99 to 5.77 dB with a GMM and 6.58 to 6.4 dB with HMMs [[8]](#ref-8) [later].

The nearest earlier design, a lip-audio GMM, enhanced noisy voiced speech [[9]](#ref-9); the [concurrent] segmental vocoder has no acoustic input [[10]](#ref-10). Verdict ahead as a first demonstration that face motion lowers the conversion error of whispered speech; the 2008 version (120/25 sentences) showed the same direction (5.69 dB to 5.56 dB, Table 3a). The gain is small and uneven: voicing error is 8.45% at weight 0.75, above the 8.05% audio-only figure (Table 4), and weight 0.25 raises cepstral distortion to 7.01 dB (Table 5). The authors call their bead capture "accurate but unpractical" (2008 version, Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired whisper and modal read sentences | Paired unvoiced and modal read speech | – | standard |
| M02 Training-only supervision | Aligned modal speech; phone and F0-class labels | Aligned modal speech | – | standard |
| M03 Training and adaptation | Speaker-dependent GMMs and voicing network | Speaker-dependent training | – | standard |
| M04 Use-time action | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted | – | standard |
| M05 Sensors | French: NAM microphone; Japanese: microphone not stated, 142 face beads | One sensing channel, of 7 prior (5) | 5.77 dB, same corpus, 2009 [[8]](#ref-8) | ahead |
| M06 Processing and decoding | GMM; voicing network; F0 from 350-450 ms LDA segment | No F0 predicted from the input, of 7 prior (4) | – | ahead |
| M07 Lexicon and LM | None | None in frame mapping | – | not applicable |
| M08 Output | STRAIGHT-vocoded speech; synthetic face video | Vocoded speech audio | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Modal speech of the same speaker and sentence | Modal speech of the same utterance | – | standard |
| M12 Evaluation | F0, voicing and cepstral errors; ABX and VCV tests | Listener tests plus spectral distance | – | standard |
| M13 Device and cost | Offline; glued beads; one speaker per corpus | Offline laboratory setup | – | standard |

## Where the claims outrun the evidence

- Sec. 5.3.4 calls all visual conditions "significantly higher" than audio alone with F = 1.23, p < 0.303, and says visual information "significantly helps" bilabials (11.67% to 39.83%) with F = 2.62, p < 0.079; Sec. 7 then calls the visual gains "very significant".
- Sec. 4.2 calls the 6.8% against 9.2% voicing error a "significant improvement" with no test; the same authors called it a "slight improvement" [[2]](#ref-2) [concurrent].
- Sec. 7 credits LDA with improving "all parametric streams", but Sec. 4.5 tests only F0 and spectrum, and Sec. 4.5.1 finds no significant F0 gain at equal window.
- Video-only F0 error is 12.95% in Table 5 but 36.31% in the 2008 version (Table 3c), unexplained.

## What the field needs next

- M06: F0 difference on several speakers with run-to-run spread, window and LDA varied separately.
- M05: face input from a wearable camera on murmur, with the visual weight set on held-out data.
- M12: a listening test on words or sentences reporting its design.

## Questions for the authors

- Which microphone recorded the Japanese whisper of the audiovisual corpus (Sec. 5.1)?
- Were the visual weight and dimension chosen on the 40 test sentences?
- Which factors and degrees of freedom produce F = 1.23 and F = 2.62?

## Appendix: literature search

**M05, whisper-conversion-visual-input.** Inclusion rule: systems that generate audible speech from unvoiced or silent speech signals (non-audible murmur, whispered or other unvoiced body-conducted speech, or articulatory measurements such as ultrasound, lip or face video or motion capture, EMA, EMG, neural recordings), by frame mapping or by recognition followed by synthesis; recognizers without speech output, input with an artificial voiced source, noisy voiced-speech enhancement, talking heads, inversion, analyses and corpora excluded; versions merged by title; prior = first public before 2008-03, [concurrent] 2008-03 to 2009-03 (including the authors' Speech Prosody paper of 2008-05). Counts: 79 unique candidates (keyword matches over titles and study descriptions plus the earlier whisper-conversion topic table, the target's reference list and one ICASSP 2004 converter, Denby and Stone, with no source text), merged by title, each with an include or exclude decision; 43 included (7 prior, 2 [concurrent], 34 [later]). Usual design: one sensing channel, 5 of 7 prior (confirmed): unvoiced acoustic only 2 (Toda 2005, Nakagiri 2006), one articulatory sensor only 3 (Kaburagi 1998, Denby and Stone 2004, Toda, Black and Tokuda 2008, the last two with no source text); two articulatory sensors without acoustic input 2 (Ouisper 2007; Engwall 2005, with measured pitch). Unvoiced acoustic plus face motion: 0 of 7. Main-text keyword search (murmur or whisper or silent speech, with lip or visual or video, with conversion or synthesis) over papers dated up to 2009: 279 matches; all 11 unique matches dated before 2008-03 checked, none converts an unvoiced acoustic signal with visual input. Known-item recall: 0.8 (4 of 5 converters cited by the target; Toda 2005 added from its reference list). Papers read: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10) (prior or [concurrent]); [[8]](#ref-8) (state of the art, [later]).

**M06, whisper-conversion-f0-and-voicing.** Inclusion rule: same population as M05; design compared: how F0 and voicing of the output are obtained (joint model, separate voicing classifier and F0 regressor, not predicted, or given as input) and the input span used for F0; whisper output counts as no prediction. Counts: 7,345 unique studies slot-filled for M06 in the earlier topic table; 79 unique candidates, 7 prior included. No F0 prediction or F0 given as input: 4 of 7 (confirmed); F0 predicted from the input: 1 of 7 (joint GMM over a 90 ms PCA segment); not classified: 2. Input span above 90 ms for F0: 0 of 1. [Concurrent]: the authors' separate voicing network over a 90 ms segment. Known-item recall: 0.8 (as for M05). Papers read: [[4]](#ref-4), [[2]](#ref-2), [[10]](#ref-10) (prior or [concurrent]); [[3]](#ref-3), [[7]](#ref-7) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Improvement to a NAM-captured whisper-to-speech system.” *Speech Communication*, 2010, 52(4), 314-326. doi:[10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005). Target. First public as the Interspeech 2008 paper of the same title (doi:10.21437/Interspeech.2008-422, 22 September 2008; authors Tran, Bailly, Loevenbruck, Jutten); journal version online November 2009. [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
2. <a id="ref-2"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008*, 2008, 107-110. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Concurrent, same authors; separate voicing network and voiced-only F0 GMM on the same French corpus (M06). [concurrent] [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
3. <a id="ref-3"></a>Meenakshi, G. N., Ghosh, P. K. “Whispered speech to neutral speech conversion using bidirectional LSTMs.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-1487](https://doi.org/10.21437/Interspeech.2018-1487). Later; percentage F0 change from whispered input, plot only (M06). [later] [wiki: isca-meenakshi18-whisper2neutral](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi18-whisper2neutral/article.md) [wiki: isca-meenakshi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meenakshi18_interspeech/article.md)
4. <a id="ref-4"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). Prior; joint F0 and voicing GMM from NAM (M06). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007, 2193-2196. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; ultrasound and lip video drive synthesis with no acoustic input (M05). [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
6. <a id="ref-6"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; face and tongue motion plus measured pitch mapped to spectra (M05). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
7. <a id="ref-7"></a>Ardaillon, L., Henrich Bernardoni, N., Perrotin, O. “Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion.” *Proc. Interspeech 2022*, 2022, 2253-2257. doi:[10.21437/Interspeech.2022-10675](https://doi.org/10.21437/Interspeech.2022-10675). Later; voicing decision from whisper, unseen speakers (M06). [later] [wiki: isca-ardaillon22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22_interspeech/article.md) [wiki: isca-ardaillon22-whisperdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22-whisperdec/article.md)
8. <a id="ref-8"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Multimodal HMM-based NAM-to-speech conversion.” *Proc. Interspeech 2009*, 2009, 656-659. doi:[10.21437/Interspeech.2009-230](https://doi.org/10.21437/Interspeech.2009-230). Later, same group; face-motion input with GMM and HMM conversion on the same corpus (M05). [later] [wiki: doi-10.21437-interspeech.2009-230](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2009-230/article.md)
9. <a id="ref-9"></a>Milner, B., Almajai, I. “Noisy audio speech enhancement using Wiener filters derived from visual speech.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/milner07_avsp.html> Prior, outside the setting; joint GMM of lip and audio features for noisy voiced speech (M05). [wiki: isca-milner07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07_avsp/article.md) [wiki: isca-milner07-viswien](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-viswien/article.md) [wiki: isca-milner07-vwiener](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-vwiener/article.md)
10. <a id="ref-10"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Concurrent; lips and tongue without acoustics, F0 smoothed (M05, M06). [concurrent] [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)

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
- [`components/M05/whisper-conversion-visual-input.csv`](../../components/M05/whisper-conversion-visual-input.csv): M05 topic "whisper-conversion-visual-input", every candidate paper with its decision (7345 slot-filled, 79 pattern match, usual design in 5, 5 read in full)
- [`components/M06/whisper-conversion-f0-and-voicing.csv`](../../components/M06/whisper-conversion-f0-and-voicing.csv): M06 topic "whisper-conversion-f0-and-voicing", every candidate paper with its decision (7345 slot-filled, 79 pattern match, usual design in 4, 5 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data](../acoustic-model-training-for-non-audible-murmur-recognition-using-transformed-normal-speech-data/) (2011). About 71.2% word accuracy on 41-speaker murmur dictation (70.6% in the paper, 1.8 points over plain adaptive training); no shared earlier measure. Mapping normal speech for training dates to 2004.
- [Predicting F0 and voicing from NAM-captured whispered speech](../predicting-f0-and-voicing-from-nam-captured-whispered-speech/) (2008). No comparable prior figure: 6.8% vs 9.2% voicing error against the authors' re-run baseline, one speaker, split unstated; a trained voicing classifier, but the F0 gain is mostly on training data.
- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
