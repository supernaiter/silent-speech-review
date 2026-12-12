# Reconstructing intelligible audio speech from visual speech features

Thomas Le Cornu, Ben Milner. Interspeech 2015, 2015, 3355-3359. [doi:10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | None; GRID read speech | Speech corpora |  | ● Standard (No user training action.) |
| M02 Teacher signal | Paired LPC or filterbank targets | Paired audio |  | ● Standard (Audio features of the same recordings are the regression targets.) |
| M03 Train / calibrate | Per speaker; stopping on test R2 | Per-corpus training |  | ✕ Not reported (GMM size, seeds and the data that chose coefficient counts are not stated (Sections 3.2, 4.1, 4.2).) |
| M04 Use-time act | Voiced speech, video at test | Voiced articulation |  | ● Standard (The speaker produced audible speech.) |
| M05 Sensing | Mouth 2D-DCT (36) or AAM (13) | EMA or ultrasound with lip video |  | ● Standard (Mouth video alone as input in 0 of 13 earlier synthesis studies (Appendix); one speaker, so standard.) |
| M06 Decoding | GMM or DNN regression to envelope | Continuous mapping | 10 of 13 | ● Standard (Joint-density GMM in 3 and DNN in 1 of 13 prior studies; the GMM estimator is the group's enhancement estimator.) |
| M07 Runtime aids | No language model | No language model |  | ● Standard (Closed GRID grammar, no decoding aid.) |
| M08 Output | White-noise excitation; oracle reference | Tied: F0 copied / not from test | 5 of 13 | ● Standard (Null pitch for consonant stimuli in 1 of 13 (Bocquelet 2014); Zahner 2014 carries F0 in units.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline listening study.) |
| M10 Correction | None | None |  | – Not applicable (Offline listening study.) |
| M11 Eval reference | GRID speaker 4; 800/200 split | Within-speaker splits |  | ● Standard (Speaker chosen for clear articulation (Section 5).) |
| M12 Evaluation | 20 listeners; audio, video, both; no spread | No formal listener test | 8 of 13 | ▼ Behind (Formal listener test in 5 of 13; spread or a test on listener scores in 4 of them; silent-video listener condition in none.) |
| M13 Hardware & limits | Offline; surveillance as motivation | Laboratory recording |  | – Not applicable (Feasibility study with no device claim.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the estimator (M06: GMM or DNN regression from mouth-video features to a spectral envelope) and the excitation (M08: white noise into STRAIGHT). Both are standard: continuous mapping is the design of 10 of 13 earlier synthesis studies, and noise excitation was already used for consonant stimuli (Appendix). The real departure is the input (M05): none of the 13 uses mouth video alone (Appendix), but on one speaker. M12 is behind: 4 of the 5 earlier formal listener tests report spread or a test (Appendix); Table 5 reports neither. The conclusion's "over 50 %" holds only with the video shown: audio-only reaches 48.6% with oracle excitation and 40.0% without (Table 5). Its "similar intelligibility" to lip reading compares 40.0% with 49.4% (Section 5.2).

## Against the field, component by component

### M06 Processing: visual features to spectral envelope

**Usual approach:** 10 of the 13 earlier studies map articulatory features to spectral parameters continuously (Appendix), with joint-density GMMs [[2]](#ref-2) or a DNN beside a GMM [[3]](#ref-3); 3 use an inventory, such as phone-driven unit selection [[4]](#ref-4). The GMM-MAP estimator from mouth features to filterbank vectors is the group's estimator for visually derived Wiener filters ([[5]](#ref-5); the paper cites the 2011 journal version).

**State of the art:** In one listening test, Le Cornu and Milner (2017) [[6]](#ref-6) [later] score this paper's regression approach at 33.0% (SD 11.7), codebook classification at 84.5% (SD 7.4) and the video alone at 52.3% (GRID speakers 3 and 4, speaker-dependent, 32 listeners, Table VIII); here GMM UNV scored 40.0%. With an ASR judge on four seen GRID speakers, the best row of Kefalas et al. (2024) [[7]](#ref-7) [later] is 4.07% WER (Table IV).

Filterbank targets give higher R2 than LPC (Tables 2-3), yet the LPC system is more intelligible (40.0% against 26.9%, Table 5). The authors note the systems "differ in their audio and visual features as well as the method of estimation" (Section 5.3). Verdict: standard.

### M08 Output: noise excitation

**Usual approach:** The 13 earlier studies split: 5 copy F0 from the test recording [[8]](#ref-8), 5 do not, using constant pitch [[2]](#ref-2), a prosody template [[4]](#ref-4) or rules (Appendix). Bocquelet et al. already used null pitch for consonant stimuli, constant pitch for vowels (Section 2.5.3) [[3]](#ref-3). Hueber et al. predicted voicing from tongue and lip images [[2]](#ref-2); the paper assumes "no voicing or fundamental frequency information can be inferred" (Section 1).

**State of the art:** Michelsanti et al. (2020) [[9]](#ref-9) [later] predict F0, aperiodicity and voicing from video: ESTOI 0.455 with an auxiliary recognition loss, 0.448 without, on four pooled GRID speakers including s4 (Table 3). This paper reports no ESTOI, so the gap is not numeric.

Oracle excitation adds 8.6 (GMM) and 10.6 (DNN) points audio-only (Table 5)<!--calc-->; the authors' 7.5 points (Section 5.3) equal the GMM audiovisual difference, 59.4 against 51.9<!--calc-->. The group's [concurrent] paper classifies frames as non-speech, unvoiced or voiced at 88% speaker-dependent and 63% speaker-independent [[10]](#ref-10). Verdict: standard; a choice shown on one speaker.

### M12 Evaluation: listeners against lip reading

**Usual approach:** 8 of the 13 earlier studies run no formal listener test; 5 do, none speaker-independent (Appendix). The paper adds a condition none of the 13 has (Appendix): the same listeners transcribe the silent video and the video with reconstructed audio.

**State of the art:** Le Cornu and Milner (2017) [[6]](#ref-6) [later] report 84.5% with SD 7.4 and lip reading at 52.3% (32 listeners, Table VIII).

Of the 5, Hueber et al. give confidence intervals on sentence transcription (Fig. 10) [[4]](#ref-4), Hueber et al. an SD on XAB choices [[11]](#ref-11), Bocquelet et al. a Quade test over 11 listeners [[3]](#ref-3), Toutios and Narayanan the SD of ratings [[8]](#ref-8). Table 5 has no spread, with 60 presentations per configuration<!--calc-->, yet Section 5.3 reads 51.9% against 49.4% video-only as a gain. Verdict: behind; the best comparable work, [[4]](#ref-4), gives intervals on open transcription, though with correct phone labels supplied (Section 5.3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; GRID read speech | Speech corpora | – | standard |
| M02 Training-only supervision | Paired LPC or filterbank targets | Paired audio | – | standard |
| M03 Training and adaptation | Per speaker; stopping on test R2 | Per-corpus training | – | not reported |
| M04 Use-time action | Voiced speech, video at test | Voiced articulation | – | standard |
| M05 Sensors | Mouth 2D-DCT (36) or AAM (13) | EMA or ultrasound with lip video | – | standard |
| M06 Processing and decoding | GMM or DNN regression to envelope | Continuous mapping (confirmed 10) | 84.5% against 33.0% for this paper's regression, same test [[6]](#ref-6) | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | White-noise excitation; oracle reference | Tied: F0 copied / not from test (confirmed 5) | Predicted F0, aperiodicity and voicing, ESTOI 0.455 [[9]](#ref-9) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | GRID speaker 4; 800/200 split | Within-speaker splits | – | standard |
| M12 Evaluation | 20 listeners; audio, video, both; no spread | No formal listener test (confirmed 8) | 84.5% (SD 7.4), lip reading 52.3% [[6]](#ref-6) | behind |
| M13 Device and cost | Offline; surveillance as motivation | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- "over 50 %" (Section 6): no audio-only system reaches 50%; 48.6% with oracle excitation, 40.0% without (Table 5).
- "similar intelligibility to using just the video" (Section 6): 40.0% against 49.4%, 9.4 points or 19% lower<!--calc-->.
- The DNN was "stopped once test data R2 values ceased to improve" (Section 4.2), so its Tables 2-3 values and listening system are tuned on test sentences; coefficient counts came from preliminary tests on unnamed data (Section 3.2).
- The authors call the listening tests "rather constrained" (Section 6).
- The paper cites none of the 13 earlier synthesis studies (Appendix), contrasting itself only with an articulatory model (Section 6).

## What the field needs next

- M06: each estimator crossed with each audio target, by listeners.
- M08: voicing predicted from video, as in [[10]](#ref-10), against noise and oracle excitation.
- M12: several GRID speakers including unseen ones, listener spread and a significance test.

## Questions for the authors

- Which sentences set the DNN stopping point: the 200 test sentences of Tables 2, 3 and 5?
- How many GMM components were used, and which data chose the coefficient counts and the noise excitation (Section 5.2)?
- Were listeners given the GRID vocabulary, and did all hear the same 27 sentences?

## Appendix: literature search

- Setting (all three topics and M05): audible speech synthesized from non-acoustic speech-production signals measured on the speaker, the boundary of the published review of the 2017 follow-up [[6]](#ref-6); text-driven synthesizers with articulatory or visual control are excluded as text input. Target first public 2015-09; prior before 2015-03, [concurrent] 2015-03 to 2016-03, [later] after 2016-03. Prior population: 13 unique studies (EMA 5, ultrasound with lip video 4, surface EMG 2, intracortical 1, PMA 1); [concurrent] 7; [later] 10; 91 unique studies excluded (talking-head or audiovisual TTS output 40, acoustic input 18, text input 11, recognition only 7, inversion or analysis 6, perception 6, reviews 2, spectral estimation without audio output 1). Versions merged by real title (Hueber 2007, 2008 and 2010; Guenther 2009 with Brumberg 2009; Bocquelet 2015 and 2016; proceedings copies of Hueber 2011, Hueber 2012 and Hofe 2011; the three records of this paper). Cited by the read priors but without accessible text, so not classified: Toda et al. 2008 (GMM, EMA), Kello and Plaut 2004 (network, EMA), Janke et al. 2012 (EMG), Nakamura et al. 2011 (F0 from EMG); the first two would add to continuous mapping. Target reference list: no system in the setting (references 9-11 are correlation studies, 26 an articulatory model). Same-group estimator precedents outside the setting (noisy audio at test): 3 (Milner and Almajai 2007 [[5]](#ref-5), Almajai and Milner 2009, Khan and Milner 2013), each a joint GMM with a MAP estimate of filterbank vectors from mouth features.
- M06 video-to-speech-synthesis (published topic table, appended). Inclusion rule: prior studies in the setting, one design class each: continuous mapping (GMM, DNN or MLP, HMM trajectory, model fitting) or discrete inventory (codebook, unit selection, lookup), and the input signal. Slot-filled 7,345 unique studies; pattern match 165 unique studies (field-wide). Prior (classified design counts, n = 13): continuous mapping 10, inventory 3, joint-density GMM 3, DNN 1, mouth video alone 0; [concurrent]: continuous 6, inventory 1, mouth video alone 0. Usual design: continuous mapping, 10 of 13. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6) [later], [[12]](#ref-12) [later], [[7]](#ref-7) [later], target. Known-item recall 1.0.
- M08 non-acoustic-signal-to-speech-output-route (published topic table, appended). Inclusion rule: the same 13 prior studies, one excitation class each: copied from the test recording, not from the test utterance, or carried by units or a TTS model; an oracle reference condition does not decide. Slot-filled 3,268 unique studies; pattern match 144 unique studies. Prior (classified design counts, n = 13): copied from the test recording 5, not from the test utterance 5, units 1 (Zahner 2014), unclassified 2; noise alone for consonant stimuli 1 (Bocquelet 2014); voicing predicted from the signal 2. Usual design: tied, 5 and 5 of 13. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9) [later], [[10]](#ref-10) [concurrent], target. Known-item recall of the reused 144-study table: 0.17.
- M12 video-to-speech-output-evaluation (published topic table, appended). Inclusion rule: the same 13 prior studies, by the evaluation each paper names; pattern counts with mentions included, then the listener test, its spread and any video condition confirmed in the passages. Slot-filled 6,960 unique studies; pattern match 165 unique studies (field-wide). Prior (n = 13): listener-test wording 9 (pattern match), formal listener test 5 (confirmed; Toth 2009, Zahner 2014 and Toutios 2012 listened informally or deferred it), spread or a test on listener scores 4 (confirmed), speaker-independent 0, silent-video listener condition 0. Usual design: no formal listener test, 8 of 13. Read in full: [[4]](#ref-4), [[11]](#ref-11), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6) [later], [[12]](#ref-12) [later], target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Le Cornu, T., Milner, B. “Reconstructing intelligible audio speech from visual speech features.” *Interspeech 2015*, 2015, 3355-3359. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). Target. [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md)
2. <a id="ref-2"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; deciding prior for M06 and M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
3. <a id="ref-3"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). Prior; deciding prior for M06, M08 and M12. [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
4. <a id="ref-4"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; best comparable listener test for M12; earlier versions at ICPhS 2007 and Interspeech 2008. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md) [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md) [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md)
5. <a id="ref-5"></a>Milner, B., Almajai, I. “Noisy audio speech enhancement using Wiener filters derived from visual speech.” *Proc. AVSP 2007*, 2007. <https://www.isca-archive.org/avsp_2007/milner07_avsp.html> Prior of the same group (enhancement, noisy audio at test); the target cites the 2011 journal version of this estimator. [wiki: isca-milner07-viswien](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-viswien/article.md) [wiki: isca-milner07-vwiener](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-vwiener/article.md) [wiki: isca-milner07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07_avsp/article.md)
6. <a id="ref-6"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Later work of the same group; listener reference for M06 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
7. <a id="ref-7"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Later work; arXiv 2306.15464 first public 2023-06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
8. <a id="ref-8"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013, 2738-2742. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). Prior; deciding prior for M08 and M12. [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
9. <a id="ref-9"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
10. <a id="ref-10"></a>Le Cornu, T., Milner, B. “Voicing classification of visual speech using convolutional neural networks.” *Proc. FAAVSP 2015*, 2015. <https://www.isca-archive.org/avsp_2015/cornu15_avsp.html> Concurrent work of the same group. [concurrent] [wiki: isca-cornu15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_avsp/article.md)
11. <a id="ref-11"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Prior; listener spread for M12. [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
12. <a id="ref-12"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5095-5099. doi:[10.1109/ICASSP.2017.7953127](https://doi.org/10.1109/ICASSP.2017.7953127). arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). Later work; re-tests GRID S4 against this paper. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)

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
- [`components/M06/video-to-speech-synthesis.csv`](../../components/M06/video-to-speech-synthesis.csv): M06 topic "video-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)
- [`components/M08/non-acoustic-signal-to-speech-output-route.csv`](../../components/M08/non-acoustic-signal-to-speech-output-route.csv): M08 topic "non-acoustic-signal-to-speech-output-route", every candidate paper with its decision (3268 slot-filled, 144 pattern match, usual design in 3, 7 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
