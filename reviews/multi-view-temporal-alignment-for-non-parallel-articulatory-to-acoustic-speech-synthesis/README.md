# Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis

Jose A. Gonzalez-Lopez, Miriam Gonzalez-Atienza, Alejandro Gomez-Alanis, Jose L. Perez-Cordoba, Phil D. Green. Proc. IberSPEECH 2021, pp. 230-234; arXiv preprint 2020. doi:[10.21437/IberSPEECH.2021-49](https://doi.org/10.21437/IberSPEECH.2021-49), arXiv:[2012.15184](https://arxiv.org/abs/2012.15184)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | P r o m p t e d   r e a d i n g   o f   C M U   A r c t i c ,   9 9   t o   4 1 4   t r a i n i n g   s e n t e n c e s | Prompted reading |  | ● Standard (As in earlier PMA work.) |
| M02 Teacher signal | A u d i o   o f   a n o t h e r   s e s s i o n   o r   s p e a k e r   a l i g n e d   t o   P M A   v i a   a   l e a r n e d   l a t e n t   s p a c e   a n d   D T W | Simultaneous audio, 45 of 53 earlier | 45 of 53 | ▲ Ahead (Direct alignment 0 of 53 earlier; 1 moves targets and 3 calibrate the input by same-sensor alignment.) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t | Speaker-dependent |  | ● Standard (Cross-speaker only in alignment.) |
| M04 Use-time act | V o c a l i z e d   r e a d i n g ;   l a r y n g e c t o m y   c a s e   w i t h o u t   r e s u l t | Vocalized or silent, by study |  | ● Standard (Mouthing use case untested.) |
| M05 Sensing | P e r m a n e n t   m a g n e t   a r t i c u l o g r a p h y | Articulatory sensor |  | ● Standard (PCA over 11-frame windows.) |
| M06 Decoding | D N N   w i t h   M L P G   t o   W O R L D   p a r a m e t e r s | Frame-wise DNN regression |  | ● Standard (Unchanged from earlier PMA systems.) |
| M07 Runtime aids | N o n e | None |  | – Not applicable (No lexicon.) |
| M08 Output | V o c o d e d   w a v e f o r m | Vocoded speech |  | ● Standard (WORLD.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | O r i g i n a l   r e c o r d i n g s ;   o r a c l e   b y   D T W   o v e r   s p e e c h | Original recordings |  | ● Standard (Cross-speaker reference unstated.) |
| M12 Evaluation | M C D ,   F 0   a n d   a p e r i o d i c i t y   e r r o r ,   v o i c i n g   e r r o r ,   A B X | Spectral distortion, listening test |  | ● Standard (One pooled value per system.) |
| M13 Hardware & limits | L a b o r a t o r y   P M A   h e a d s e t | Laboratory recording |  | ● Standard (–) |

</details>

## Verdict

Trained on PMA and audio from another session or speaker, the contrastive variant reaches 7.65 dB mel-cepstral distortion against 7.81 dB for an oracle alignment and 8.55 dB for linear canonical time warping (Table 2) [[1]](#ref-1); it was first of its kind, since none of the 53 earlier synthesizers driven by a non-acoustic signal aligned the sensor signal directly with audio from another recording (Appendix), and the only later value is the same group's extension repeating Table 2 [[2]](#ref-2) [later]. The changed component, acoustic training targets built by learned cross-modal alignment, is ahead by design: the 4 earlier designs that used a separate recording aligned it only with another recording of the same sensor, three to calibrate the input [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) and one to move audio targets [[6]](#ref-6), and the [concurrent] silent-EMG work refined such an alignment with CCA and with audio predicted from silent EMG [[7]](#ref-7). Quality "comparable" to the parallel scenario (Abstract) holds for vocalized articulation only: all PMA was recorded while reading aloud, and the laryngectomy case announced in Sec. 4.1 has no result. The claim of "outperforming ... even, the oracle system" (Sec. 5.1) rests on a 0.16 dB gap in one pooled figure with no spread <!--calc-->. Intelligibility and the cross-speaker case on its own remain unshown.

## Against the field, component by component

### M02 Training-only supervision: acoustic targets from a non-simultaneous recording

**Usual approach:** 45 of the 53 earlier synthesizers trained on audio recorded simultaneously with the sensor signal (Appendix), as the authors' own PMA systems did [[8]](#ref-8). The 4 earlier designs that used a separate recording aligned it with another recording of the same sensor. Three calibrate the input while the synthesizer stays trained on simultaneous data: post-implant onto pre-implant PMA by DTW [[3]](#ref-3), a new session or speaker onto reference EMA after a global delay [[4]](#ref-4), [[5]](#ref-5). Only one moves audio targets, from audible to silent EMG by DTW between the two EMG takes, because a DTW distance between MFCC and EMG features "seems not reasonable" (Sec. 6.3.1, Silent Speech Data) [[6]](#ref-6). The paper drops the second sensor recording and aligns PMA directly with the mel-cepstra of another session or speaker through a learned shared latent space (Secs. 3, 4.1) [[1]](#ref-1).

**State of the art:** No result on the paper's task exists beyond its own 7.65 dB, repeated in the 2022 extension [[2]](#ref-2) [later]. Alignment-based target transfer meanwhile became the recipe for silent EMG [[7]](#ref-7), [[9]](#ref-9) [concurrent], [[10]](#ref-10) [later] and reached EEG [[11]](#ref-11) [later], on other signals and metrics.

In recognition, timing was moved from the paired audible take by linear length scaling, not by cross-modal alignment [[12]](#ref-12). The closest synthesis prior is cross-speaker and silent but needs the reference speaker's EMA and repetition in synchrony with the reference audio [[5]](#ref-5). The same group had proposed miming to pre-recorded audio plus time alignment without testing it (Sec. 3) [[8]](#ref-8); this paper is that test.

Of the three additions over deep canonical time warping (Sec. 2), only the contrastive loss carries the result, 18.36% relative MCD over the CCA loss; the authors report that the autoencoder loss and private variables do not help and that linear CTW beats its non-linear CCA version (Sec. 5.1). Verdict: ahead by design, since none of the 53 earlier synthesizers, the read priors above included, aligns the sensor signal directly with separately recorded audio (Appendix); the result covers four speakers in six pairings, pooled into one figure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading of CMU Arctic, 99 to 414 training sentences | Prompted reading | – | standard |
| M02 Training-only supervision | Audio of another session or speaker aligned to PMA via a learned latent space and DTW | Simultaneous audio, 45 of 53 earlier (45) | – | ahead |
| M03 Training and adaptation | Speaker-dependent | Speaker-dependent | – | standard |
| M04 Use-time action | Vocalized reading; laryngectomy case without result | Vocalized or silent, by study | – | standard |
| M05 Sensors | Permanent magnet articulography | Articulatory sensor | – | standard |
| M06 Processing and decoding | DNN with MLPG to WORLD parameters | Frame-wise DNN regression | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Vocoded waveform | Vocoded speech | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Original recordings; oracle by DTW over speech | Original recordings | – | standard |
| M12 Evaluation | MCD, F0 and aperiodicity error, voicing error, ABX | Spectral distortion, listening test | – | standard |
| M13 Device and cost | Laboratory PMA headset | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- The use case is a speaker mouthing along to recordings (Sec. 1), yet the pairs come from vocalized reading (Sec. 4.1); silent and audible articulation differ enough that EMG needed alignment between the two modes [[6]](#ref-6). The laryngectomy attempt (Sec. 4.1) is absent from Sec. 5 and Table 2, and the authors name clinical data as future work (Sec. 6), so "feasible ... in non-parallel scenarios" (Sec. 6) is shown for non-impaired vocalized PMA only.
- The oracle is a DTW alignment over speech of the same subjects (Sec. 5.1), not simultaneous data, though the corpus was recorded in parallel (Sec. 4.1); the simultaneous-pair upper bound is not reported. Against the oracle the gain is 2% relative <!--calc-->, one pooled value without repeated runs; the ABX "on par" (Sec. 5.2) is the defensible reading.
- Table 1 lists six pairings with 99 to 414 training sentences, cross-gender ones included, but Table 2 gives one row per system without saying how they are pooled, so cross-speaker alignment is not shown to match same-speaker alignment.
- Quality rests on spectral distortion and an ABX similarity test with 27 listeners (Sec. 5.2); intelligibility is not measured.

## What the field needs next

- M02: direct cross-modal alignment against same-sensor alignment [[5]](#ref-5) and in-model refinement with predicted audio [[7]](#ref-7) on the same PMA data.
- M04: PMA mouthed along to donor or pre-operation recordings, laryngectomy users included.
- M12: per-condition MCD with run spread, a simultaneous-pair baseline, and word-level intelligibility.

## Questions for the authors

- Is Table 2 the mean over the six conditions of Table 1, and with what weights?
- What are the same-speaker and cross-speaker values separately?
- What did the alignment give for the laryngectomy patient?
- What MCD does training on the simultaneous PMA and audio pairs give?
- How many training runs underlie each row of Table 2?

## Appendix: literature search

- M02 silent-target-transfer. Inclusion rule of the topic table: studies that train a decoder or synthesizer on silently articulated signals using acoustic or label targets transferred from a separate vocalized recording of the same utterance by time alignment; any signal; whisper or NAM acoustic conversion, imagined speech and train-on-vocalized/test-on-silent studies excluded; versions counted once. Counts: slot-filled 31 unique studies; keyword matches 52 unique studies (main text). For the target-time comparison the population is widened to every speech synthesizer driven by a non-acoustic signal (any signal type), classified by the source of the acoustic training target: (A) audio recorded simultaneously with the signal; (B) a separate recording aligned with another recording of the same sensor, either to move its audio targets (B1) or to calibrate the input onto a reference session that has simultaneous audio (B2); (C) audio of a separate recording aligned directly to the sensor signal; (D) no time-aligned acoustic target (cue-locked or articulatory-model synthesis). Excluded: acoustic inputs (whisper, NAM, body-conducted, electrolarynx, audio-visual enhancement), perception decoders, text recognizers, visual or text-driven synthesis, inversion, corpora without a decoder, neuroscience analyses and reviews; DTW used only to score outputs does not count as (B) or (C). Dated population (prior before 2020-06; [concurrent] 2020-06 to 2021-06; [later] after 2021-06): 374 candidate records (speech-reconstruction records up to 2021, the topic candidates and every work the target cites), 102 included, 271 excluded, 1 target. Prior included: 53 unique studies; (A) 45 of 53, (B) 4 of 53, B1 1 ([[6]](#ref-6)) and B2 3 ([[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5)), (C) 0 of 53, (D) 4 of 53; 3 prior studies have no source text and were assigned from their supervision records. [Concurrent]: 12 unique studies, (B1) 2 ([[7]](#ref-7), [[9]](#ref-9), refined with audio predicted from silent EMG), (C) 0. Keyword scan over the main text (dynamic time warp, DTW, time warp, non-parallel, unpaired, without parallel, canonical time warping, target transfer; 303 records, 298 with text): 51 matches, all inspected; none earlier than the target with design (C). Earlier recognizers outside the synthesis population: labels of the silent utterance itself [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15); linearly mapped timing [[12]](#ref-12); acoustic whisper alignment [[16]](#ref-16). Read in full: [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) (deciding priors); [[7]](#ref-7), [[9]](#ref-9) ([concurrent]); [[2]](#ref-2) (only later result on the task); [[10]](#ref-10), [[11]](#ref-11), [[17]](#ref-17) ([later], other signals and metrics). Known-item recall over the 7 synthesizers the target cites that are in the collection: 0.86 (6 of 7); the topic table's first candidate list: 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gonzalez-Lopez, J. A., Gonzalez-Atienza, M., Gomez-Alanis, A., Perez-Cordoba, J. L., Green, P. D. “Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis.” *Proc. IberSPEECH 2021*, 2021, 230-234. doi:[10.21437/IberSPEECH.2021-49](https://doi.org/10.21437/IberSPEECH.2021-49). arXiv:[2012.15184](https://arxiv.org/abs/2012.15184). Target; arXiv v1 30 December 2020. [wiki: arxiv-2012.15184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.15184/article.md)
2. <a id="ref-2"></a>Gonzalez-Lopez, J. A., Gomez-Alanis, A., Perez-Cordoba, J. L., Green, P. D. “Non-Parallel Articulatory-to-Acoustic Conversion Using Multiview-Based Time Warping.” *Applied Sciences*, 2022, 12(3), 1167. doi:[10.3390/app12031167](https://doi.org/10.3390/app12031167). Later, same group; journal extension of the target. [later] [wiki: doi-10.3390-app12031167](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app12031167/article.md)
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS 2016)*, 2016, 96-105. doi:[10.5220/0005754100960105](https://doi.org/10.5220/0005754100960105). Prior, same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography) [wiki: doi-10.5220-0005754100960105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005754100960105/article.md)
4. <a id="ref-4"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). Prior. [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
5. <a id="ref-5"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
6. <a id="ref-6"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *PhD thesis, Karlsruhe Institute of Technology*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> Prior; dissertation form of Janke and Diener, IEEE/ACM TASLP 25(12), 2017. [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
7. <a id="ref-7"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md)
8. <a id="ref-8"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). Prior, same group. [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
9. <a id="ref-9"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. 59th Annual Meeting of the Association for Computational Linguistics (ACL), Short Papers*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md)
10. <a id="ref-10"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026, 5414-5418. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition) [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
11. <a id="ref-11"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proc. AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md)
12. <a id="ref-12"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009, Brighton*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-different-speaking-modes-on-emg-based-speech-recognition) [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
13. <a id="ref-13"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
14. <a id="ref-14"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP, Pittsburgh*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography) [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
15. <a id="ref-15"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
16. <a id="ref-16"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008, Campinas*, 2008. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Prior. [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
17. <a id="ref-17"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)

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


## More reviews in Other sensors

- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.
- ["Notic My Speech" - Blending Speech Patterns With Multimedia](../notic-my-speech-blending-speech-patterns-with-multimedia/) (2020). No shared measure at publication: 13.70% viseme error on five-view OuluVS2; a later table puts the architecture at 87.0% phrase accuracy, below 96.8%. Its 4.99-point gain is over its own baseline.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/) (2020). Below the 97.3% on ten silent digits of 2005 at publication (90%, ten classes); first image-pretrained features for speech EMG, but never tested against training from scratch.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Deep Speech Synthesis from MRI-Based Articulatory Representations](../deep-speech-synthesis-from-mri-based-articulatory-representations/) (2023). No earlier ASR score to compare: the first learned MRI-to-speech model fed tracked contours, at 69.2% character error on one speaker; later systems do far better. Contours never tested against images.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
