# Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface

Hueber, Benaroya, Chollet, Denby, Dreyfus, Stone. Proc. Interspeech 2009, 640–643. [doi:10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 1 0 2 0   r e a d   s e n t e n c e s ,   o n e   s p e a k e r | As in [@hueber2008phone] |  | ● Standard (Same database as the group's 2008 study.) |
| M02 Teacher signal | A u d i o - a l i g n e d   p h o n e   l a b e l s | As in [@hueber2008phone] |  | ● Standard (Audio used only to initialise the visual HMMs.) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t ;   t w o   v a l i d a t i o n   l i s t s | Speaker-dependent training |  | ● Standard (Validation set for stream weights and tied-model Gaussians not identified.) |
| M04 Use-time act | U t t e r e d   ( v o c a l i z e d )   r e a d   s p e e c h | Vocalized speech |  | ● Standard (Silent articulation not tested.) |
| M05 Sensing | U l t r a s o u n d   p l u s   f r o n t a l   l i p s ,   2 9 . 9 7   H z ,   3 0 + 3 0   P C A | Ultrasound plus frontal lips, 20+15 PCA [@hueber2008phone] |  | ● Standard (Profile lip view recorded but unused.) |
| M06 Decoding | T r e e - t i e d   t r i p h o n e s ;   t w o - s t r e a m   H M M ,   w e i g h t s   0 . 7 / 0 . 3 | CI or word units of 14 prior non-acoustic; streams concatenated (2/2 ultrasound) | 10 of 14 | ● Standard (Tied triphones prior on articulatory data and EMG; multi-stream from AVSR; no single-stream or question-set ablation.) |
| M07 Runtime aids | 2 . 5 k - w o r d   d i c t i o n a r y ,   n o   L M | No LM [@hueber2008phone] |  | ● Standard (Constrained scenario is closed-vocabulary.) |
| M08 Output | P h o n e   s e q u e n c e | Phone sequence |  | ● Standard (Synthesis not evaluated.) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | P a r a l l e l   a u d i o   a l i g n m e n t | Parallel audio |  | ● Standard (Reference phones from acoustic HMMs.) |
| M12 Evaluation | P h o n e   a c c u r a c y ,   j a c k k n i f e ,   o n e   s p e a k e r ,   u t t e r e d   s p e e c h | One speaker, vocalized (2/2 prior) | 2 of 2 | ● Standard (No fold spread; Δ method not stated.) |
| M13 Hardware & limits | L a b o r a t o r y   h e a d   s u p p o r t | Laboratory acquisition |  | ● Standard (Prospective uses only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the visual phone decoder (M06), in two ways, both standard. Tree-tied triphones depart from the context-independent units of 10 of 14 prior non-acoustic recognizers, but tied triphones on articulatory data date from 2000 [[2]](#ref-2), and one speaker is tested. The state-synchronous multi-stream HMM is an AVSR design named by 21 of 53 prior AVSR studies (concatenation 23; Appendix). The 8-point gain starts from a 57.7% baseline (Table 1), 2.3 points below the 60% of the 2008 recognizer the paper cites as its baseline (§1) [[3]](#ref-3), [[4]](#ref-4), with other coefficients and test lists, so the final 65.6% is 5.6 points above the group's own prior figure<!--calc-->. Fusion beats concatenation through fewer substitutions (§4), but with no tongue-only or lip-only result neither the gain over the better single stream nor the claim that the tongue carries most of the information (§4) is tested. Evaluation (M12) is standard for 2009: one speaker, uttered speech, no fold spread.

## Against the field, component by component

### M06 Processing: context-dependent visual triphones

**Usual approach:** Context-independent phone or word units in 10 of 14 prior non-acoustic recognizers (Appendix), e.g. EMG [[5]](#ref-5), and in both prior ultrasound recognizers by the target's group [[6]](#ref-6), [[4]](#ref-4), the 2008 one "monophone only, due to our dataset size". Context-dependent units in 4: tree-tied triphones from articulatory data [[2]](#ref-2), [[7]](#ref-7) and EMG [[8]](#ref-8), [[9]](#ref-9).

**State of the art:** Ultrasound-only phone error rate 28.4% on test, multi-task DNN-HMM with monophone targets and a phone bigram, one Hungarian speaker, 2018 [[10]](#ref-10) [later]; with no language model and the context-dependent HMMs of its baseline, the group reached 68.4% unconstrained accuracy at 60 frames per second, another speaker and 10 sessions, 2012 [[11]](#ref-11) [later].

Context dependency adds 4.9 (open) and 3.2 points (Table 1), beyond the 1.0% intervals. The tree asks about tongue and lip gestures instead of place and manner (§3), but no standard question set is compared, so that choice has no measured effect. Both Gaussian counts were tuned (§2.3, §3), but not equalised: about 7,200 against 3,840<!--calc-->. Tree-bundled EMG features appeared at the same conference [[12]](#ref-12) [concurrent]. Verdict standard: prior on articulatory data and in EMG, one speaker, no spread reported.

### M06 Processing: tongue and lip stream fusion

**Usual approach:** Both prior ultrasound plus lip recognizers concatenate the streams [[4]](#ref-4). In AVSR, the lineage the paper names (§4), 21 of 53 prior studies name multi-stream HMMs or stream weights, 23 concatenation, 12 estimated weights (Appendix); trained model-dependent weights date from 2000 [[13]](#ref-13), weighted EMG streams from 2007 [[14]](#ref-14).

**State of the art:** Pixel-level tongue-lip fusion gives 23.34% WER against 26.33% for lips and 30.93% for tongue alone (TaL1, one speaker, 4-gram language model, 2025) [[15]](#ref-15) [later], 11% relative over the best single stream<!--calc-->.

Multi-stream modelling adds 3.7 points constrained and 1.8 unconstrained, reported as 2% (Table 1); the open gain comes from 1,180 fewer substitutions while 910 fewer insertions cost 1,488 more deletions<!--calc-->. One class-independent weight pair, 0.7 and 0.3, is picked on "a validation set" (§4). If tuned weights mainly normalise score ranges, as for audio and video [[16]](#ref-16)<!--calc-->, 0.7 does not show the tongue carries "the most important part" (§4); with another front end, lips alone beat tongue alone [[15]](#ref-15). Verdict standard: AVSR's design, one speaker.

### M12 Evaluation: test articulation and speakers

**Usual approach:** One speaker per model and vocalized test speech, as in both prior ultrasound recognizers (2 of 2, Appendix) [[6]](#ref-6), [[4]](#ref-4); the target keeps the 34-list jackknife (§2.3).

**State of the art:** Trained on modal speech, a TaL1 speaker-dependent TDNN-HMM with an in-domain bigram gives 29.59% WER on modal and 38.42% on silent test speech, 2021 [[17]](#ref-17) [later], 30% relative worse on silent speech<!--calc-->.

Only uttered speech is scored (§2.1), with no fold spread (Table 1). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 1020 read sentences, one speaker | As in [[4]](#ref-4) | – | standard |
| M02 Training-only supervision | Audio-aligned phone labels | As in [[4]](#ref-4) | – | standard |
| M03 Training and adaptation | Speaker-dependent; two validation lists | Speaker-dependent training | – | standard |
| M04 Use-time action | Uttered (vocalized) read speech | Vocalized speech | – | standard |
| M05 Sensors | Ultrasound plus frontal lips, 29.97 Hz, 30+30 PCA | Ultrasound plus frontal lips, 20+15 PCA [[4]](#ref-4) | – | standard |
| M06 Processing and decoding | Tree-tied triphones; two-stream HMM, weights 0.7/0.3 | CI or word units of 14 prior non-acoustic; streams concatenated (2/2 ultrasound) (10) | 28.4% PER, monophone targets, bigram [[10]](#ref-10); 23.34% WER fused [[15]](#ref-15) | standard |
| M07 Lexicon and LM | 2.5k-word dictionary, no LM | No LM [[4]](#ref-4) | – | standard |
| M08 Output | Phone sequence | Phone sequence | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Parallel audio alignment | Parallel audio | – | standard |
| M12 Evaluation | Phone accuracy, jackknife, one speaker, uttered speech | One speaker, vocalized (2/2 prior) (confirmed 2) | 38.42% silent vs 29.59% modal WER [[17]](#ref-17) | standard |
| M13 Device and cost | Laboratory head support | Laboratory acquisition | – | standard |

## Where the claims outrun the evidence

- Δ, a 95% confidence interval, is 1.0% in all eight cells with no stated method (Table 1); the unconstrained multi-stream gain of 1.8 points lies within overlapping intervals<!--calc-->.
- Two of the 34 lists leave the test, yet N rises from 33637 [[4]](#ref-4) to 34693 (Table 1), so labels or scoring changed<!--calc-->.
- Whether the insertion penalty was re-tuned per decoder is not stated (§2.3, §4), yet the open multi-stream system shifts insertions to deletions (Table 1).
- The constrained network allows "all possible word combinations" of a 2.5k dictionary built from the corpus sentences (§2.3): a closed-vocabulary figure<!--calc-->.
- The authors call the results "still not ideal" (§4).

## What the field needs next

- M06: gesture against standard tree questions at equal tied states and Gaussians.
- M06: tongue-only and lip-only decoders beside the fused one, with normalised [[16]](#ref-16) or class-dependent [[13]](#ref-13) weights.
- M12 and M04: silent test speech, a second speaker.

## Questions for the authors

- Were the stream weights and the 4 Gaussians of the tied models chosen on the two validation lists?
- Was the insertion penalty re-tuned per decoder?
- Is P pooled or averaged over folds, and how was Δ computed?

## Appendix: literature search

- M06, articulatory-recognizer-unit-and-context-modeling. Inclusion rule: recognizers of phones, words or sentences from non-acoustic speech-production signals (surface EMG, ultrasound, EMA/PMA, EPG, radar, neural), classified by unit design (context-independent units; context-dependent, decision-tree clustered units; phonetic-feature streams; bundled features); acoustic-input and lip-video-only recognizers, perception studies and reviews excluded; versions once. Counts: 7,345 slot-filled, 118 keyword matches (unique studies). Before 2009-03: 14 prior unique studies; context-dependent units 4, all confirmed (two articulatory-data phone recognizers with decision-tree tying, two EMG); context-independent phone or word units 10, of which Jou et al. 2006 and 2007 and Wand et al. 2007 confirmed; prior ultrasound recognizers 2, both by the target's group and context-independent. [Concurrent] (2009-03 to 2010-03): [[12]](#ref-12), [[18]](#ref-18). The tree method and gesture descriptors come from the target's refs. 14 and 15 (Young et al. 1994; Browman and Goldstein 1990). Read in full: [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5) (prior); [[12]](#ref-12) ([concurrent]); [[10]](#ref-10), [[11]](#ref-11) (state of the art). Known-item recall 0.75.
- M06, avsr-stream-fusion-and-weighting. Inclusion rule: audio-visual speech recognizers classified by the fusion design their text names (multi-stream or coupled HMMs with stream weights; automatic or trained weights; feature concatenation; deep multimodal fusion); a study counts under every design it names (upper bound); versions once. Counts: 7,345 slot-filled, 349 keyword matches (unique studies). Before 2008-08: 53 prior AVSR studies; multi-stream HMM or stream weights 21, automatic or estimated weights 12, reliability or SNR weighting 15, feature concatenation 23 (mention counts). Adding the 6 studies of 2008-08 to 2009-08 (3 multi-stream) gives 21 to 24 of 53 to 59 at the 2009-03 cutoff (inference). Non-acoustic population above: concatenation in 2 of 2 prior ultrasound plus lip recognizers; weighted parallel streams of one EMG signal in [[14]](#ref-14). The target's refs. 16 to 18 (Potamianos et al. 2004; Bourlard and Dupont 1996; Livescu and Glass 2004) are its AVSR, multi-band and asynchrony sources. Read in full: [[13]](#ref-13), [[16]](#ref-16), [[14]](#ref-14) (prior); [[15]](#ref-15) (state of the art). Known-item recall 1.0.
- M12, ultrasound-recognition-test-condition. Inclusion rule: ultrasound tongue recognizers, with or without lip video, that output phones, words or sentences and report a recognition score, classified by test articulation, speakers per model and image features; reviews, synthesis-only and clinical studies excluded; versions merged by title. Counts: 6,960 slot-filled, 38 keyword matches (unique studies). Before 2009-03: 2 prior unique studies, both one speaker with vocalized test speech; [concurrent] 1, two speakers, vocalized [[18]](#ref-18); silent articulation first tested [later], in 4 studies up to 2016. Read in full: [[4]](#ref-4) (prior); [[17]](#ref-17) (state of the art). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Target. [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_interspeech/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; decision-tree tied triphones on articulatory data (M06). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Prior; same group; the target's ref. [6], cited as its baseline decoder. [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface.” *Proc. Interspeech 2008*, 2008, 2032-2035. doi:[10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528). Prior; same group, same 1020-sentence database; deciding prior for M06 and M12. [wiki: isca-hueber08b_phonerec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_phonerec/article.md) [wiki: isca-hueber08b-usphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b-usphone/article.md) [wiki: isca-hueber08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_interspeech/article.md)
5. <a id="ref-5"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; context-independent EMG phone models (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658-661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). Prior; same group; context-independent phone HMMs. [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md)
7. <a id="ref-7"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; clustered triphones on articulatory data (M06). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
8. <a id="ref-8"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). Prior; context-dependent EMG units (M06). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
9. <a id="ref-9"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). Prior; decision-tree clustered context-dependent EMG models (M06). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
10. <a id="ref-10"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Proc. Interspeech 2018*, 2018, 3172-3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). Later; state of the art for M06 (ultrasound phone error rate). [later] [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md)
11. <a id="ref-11"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Later; same group, same unconstrained protocol with context-dependent HMMs. [later] [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md)
12. <a id="ref-12"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Concurrent; decision-tree clustering of bundled phonetic features in EMG. [concurrent] [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
13. <a id="ref-13"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition using MCE-based HMMs and Model-Dependent Stream Weights.” *Proc. ICSLP 2000*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; AVSR model-dependent stream weights (M06). [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
14. <a id="ref-14"></a>Jou, S. S., Schultz, T., Waibel, A. “Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture.” *Proc. IEEE ICASSP 2007*, 2007, IV-401-IV-404. doi:[10.1109/ICASSP.2007.366934](https://doi.org/10.1109/ICASSP.2007.366934). Prior; weighted parallel streams in EMG recognition (M06). [wiki: doi-10.1109-icassp.2007.366934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2007.366934/article.md)
15. <a id="ref-15"></a>Yu, C., Wang, X., Qian, Z. “Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model.” *EURASIP Journal on Audio, Speech, and Music Processing*, 2025, 2025, 16. doi:[10.1186/s13636-025-00403-8](https://doi.org/10.1186/s13636-025-00403-8). Later; state of the art for tongue-lip fusion (M06). [later] [wiki: doi-10.1186-s13636-025-00403-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-s13636-025-00403-8/article.md)
16. <a id="ref-16"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.pdf> Prior; stream weights as score normalisation (M06). [wiki: isca-dean07-mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07-mshmm/article.md)
17. <a id="ref-17"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus modal multi-speaker speech recognition from ultrasound and video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). Later; state of the art for M12 (silent against modal test speech). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md)
18. <a id="ref-18"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Concurrent; same group, context-independent recognizer, two speakers. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)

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
- [`components/M06/articulatory-recognizer-unit-and-context-modeling.csv`](../../components/M06/articulatory-recognizer-unit-and-context-modeling.csv): M06 topic "articulatory-recognizer-unit-and-context-modeling", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 6 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/ultrasound-recognition-test-condition.csv`](../../components/M12/ultrasound-recognition-test-condition.csv): M12 topic "ultrasound-recognition-test-condition", every candidate paper with its decision (6960 slot-filled, 38 pattern match, usual design in 7, 8 read in full)


## More reviews in Ultrasound & tongue imaging

- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.
- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.
- [Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface](../eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface/) (2007). Eigentongues standard: new to ultrasound but lip reading had image features; 6 vs 20 inputs; evaluation behind: one 971-frame split against rotated held-out tests in earlier mappings.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
