# Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface

Hueber T, Benaroya E-L, Denby B, Chollet G. Proc. Interspeech 2011, 593–596, 2011. [doi:10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences, one speaker | Read sentences |  | ● Standard (–) |
| M02 Teacher signal | Paired audio; aligned phones | Paired audio |  | ● Standard (–) |
| M03 Train / calibrate | Speaker-dependent | Per-speaker |  | ● Standard (–) |
| M04 Use-time act | Vocalized test only | Vocalized test (4 of 4 prior) |  | ● Standard (–) |
| M05 Sensing | Ultrasound and lip video | Ultrasound with lip video |  | ● Standard (–) |
| M06 Decoding | GMM; phone-HMM then HMM generation | Phone-HMM then unit selection | 3 of 4 | ● Standard (–) |
| M07 Runtime aids | Phone loop or 3k words; no LM | Phone loop or word list |  | ● Standard (–) |
| M08 Output | ANN voicing; constant pitch | Stored segments (3 of 4 prior) |  | ● Standard (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (–) |
| M10 Correction | None (offline) | – |  | – Not applicable (–) |
| M11 Eval reference | Prompts; aligned phones | Prompts |  | ● Standard (–) |
| M12 Evaluation | MCD; unscored transcription | No single design; listener test 0 of 4 prior |  | ● Standard (–) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | ● Standard (–) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the mapping (M06), frame-wise GMM regression and phone-HMM decoding followed by HMM generation instead of unit selection, and the excitation (M08), voicing predicted from images with constant pitch. M06 is standard: 3 of 4 confirmed ultrasound priors decoded phones first and 0 used GMM or HMM generation (Appendix), but the GMM was in use on EMA (the paper's reference 16) and the HMM generates spectra from decoded states alone (Sec. 4.2). Its HMM-over-GMM ranking uses a GMM without output trajectories (future work, Sec. 6); with them, against a full-covariance HMM that also uses the articulatory frame, listeners preferred the GMM in 69% of XAB trials for one French speaker [[2]](#ref-2). M08 is standard: 0.82 voicing accuracy on one speaker, exceeded in 2018 (87.2%, one speaker, ultrasound only) [[3]](#ref-3). The listener test (M12) is the first on image-driven synthesis among the priors (0 of 4, Appendix) but has no score.

## Against the field, component by component

### M06 Processing: GMM regression and recognition-then-synthesis HMM

**Usual approach:** Of 4 confirmed prior ultrasound-to-speech studies (Appendix), 3 decoded phones and selected units (2 systems) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), and 1 regressed LSFs with MLPs [[7]](#ref-7); GMM or HMM generation appears in 0 of 4.

**State of the art:** Tongue2Speech (2026, [later]) reaches 15.93% Whisper-Medium WER, one speaker, vocalized, ultrasound only [[8]](#ref-8). On this corpus, the [later] 2012 paper, noting that "only the decoded state sequence was used", conditioned generation on the articulatory frame: MCD1 6.01 to 5.68 dB unconstrained; 80% XAB preference with original excitation [[9]](#ref-9).

The HMM edge, 5.8 (unconstrained) and 5.6 (constrained) against 6.0 dB MCD without c0 (Sec. 5), is 3% and 7% relative<!--calc-->; the visual-only decoder, as the authors note, beats the jointly trained one, 70.8% against 62% and 83.3% against 70% phone accuracy (Sec. 5). Verdict: standard; new on ultrasound (0 of 4, Appendix), in use on EMA, one speaker.

### M08 Output: voicing from images, constant pitch

**Usual approach:** Of the 4 confirmed priors (Appendix), 3 concatenated stored segments, the 2010 system with a prosody template [[6]](#ref-6), and 1 predicted LSFs only [[7]](#ref-7); 0 predicted voicing. The paper uses an ANN and constant pitch.

**State of the art:** Grósz et al. (2018, [later]) reach 87.2% frame voicing accuracy from ultrasound alone with a DNN over 5 frames, one Hungarian speaker, 310 training and 87 test sentences (Table 1) [[3]](#ref-3); four speakers with 180 training sentences each averaged 78.84% [[10]](#ref-10).

The paper's 0.82 (sensitivity 0.80, specificity 0.84; Sec. 5) used 900 training sentences and lip video, yet stays below the 2018 single-speaker figure; the authors warn of corpus effects (Sec. 5). Verdict: standard; one speaker.

### M12 Evaluation: MCD and an unscored transcription

**Usual approach:** Of the 4 confirmed priors, 2 report phone accuracy only, 1 an error on its model-selection set [[7]](#ref-7), 1 a transcription by 7 listeners of 20 sentences synthesized from correct phone labels [[6]](#ref-6) (Appendix). The paper adds MCD on 150 held-out sentences and a transcription of 15 by 3 listeners.

**State of the art:** Tongue2Speech (2026, [later]) scores by ASR, 15.93% WER for one vocalized speaker, ultrasound only [[8]](#ref-8); the group's [later] test gave 60.4% and 54% word accuracy for GMM and HMM on a French speaker, not significant on 210 words [[2]](#ref-2).

The transcription yields only "more acceptable" for HMM (Sec. 5); the MCD intervals give no sampling unit. Verdict: standard; unscored, one speaker.

### M04 Use-time action: vocalized test only

**Usual approach:** All 4 confirmed priors tested vocalized speech, the 2008 paper leaving silent tests to future work [[5]](#ref-5); across signals, 5 studies before 2011-02 had measured the loss of overt-trained decoders on silent data (EMG 4, ultrasound 1; Appendix).

**State of the art:** Zheng et al. (2023, [later]) reach 43.114% ASR WER from silent articulation against 59.960% for TaLNet, with silent data in training and speakers seen in training [[11]](#ref-11) (Table 1).

Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, one speaker | Read sentences | – | standard |
| M02 Training-only supervision | Paired audio; aligned phones | Paired audio | – | standard |
| M03 Training and adaptation | Speaker-dependent | Per-speaker | – | standard |
| M04 Use-time action | Vocalized test only | Vocalized test (4 of 4 prior) | 43.114% ASR WER, silent, silent data in training [[11]](#ref-11) | standard |
| M05 Sensors | Ultrasound and lip video | Ultrasound with lip video | – | standard |
| M06 Processing and decoding | GMM; phone-HMM then HMM generation | Phone-HMM then unit selection (confirmed 3) | 15.93% Whisper-Medium WER, one speaker, ultrasound only [[8]](#ref-8) | standard |
| M07 Lexicon and LM | Phone loop or 3k words; no LM | Phone loop or word list | – | standard |
| M08 Output | ANN voicing; constant pitch | Stored segments (3 of 4 prior) | 87.2% voicing accuracy, one speaker [[3]](#ref-3) | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Prompts; aligned phones | Prompts | – | standard |
| M12 Evaluation | MCD; unscored transcription | No single design; listener test 0 of 4 prior | 15.93% Whisper-Medium WER, one speaker [[8]](#ref-8) | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- "The best mapping was obtained with the HMM-based method" (Sec. 6) rests on small MCD gaps and a transcription in which, as the authors concede, neither mapping was consistently intelligible (Sec. 5); only the HMM side generates trajectories under a continuity constraint, and only the constrained HMM has lexical constraints.
- The constrained decoder admits only words of the CMU Arctic sentences (Sec. 4.2), test set included, so its 70% and 5.6 dB use test vocabulary<!--calc-->.
- Under the 2012 37-list cross-validation of the same corpus, the same HMM mapping scored 6.01 dB MCD1 at 68.4% phone accuracy [[9]](#ref-9) (Table 1), against 5.8 dB at 62% here; the protocol alone moves it by as much as its edge over the GMM<!--calc-->.
- The silent decline (Sec. 6) has no number; the uncited co-authored study measured 75.3% vocalized against 45.7% silent for DTW matching of 50 words by 4 French speakers [[12]](#ref-12) (Table 2).

## What the field needs next

- M06: GMM with output trajectories against HMM generation without lexical constraints, scored by listeners.
- M08: voicing or F0 from images across speakers, reported as balanced accuracy.
- M04: a silent test set from this speaker.

## Questions for the authors

1. What word accuracy did the 3 listeners reach per system?
2. How large was the silent decline in Sec. 6, and on how many sentences?

## Appendix: literature search

**Population (M06, M08, M12).** Systems that generate speech, or spectral or vocoder features for synthesis, from ultrasound tongue images with or without lip video, by direct mapping or recognition followed by synthesis; recognition-only, inversion, contour tracking, perception studies and reviews excluded; versions merged by title. Include decisions reused from the published ultrasound-to-speech tables: 35 unique studies; 4 confirmed prior studies before 2011-02, none in the [concurrent] window 2011-02 to 2012-02; all 4 have Hueber or Denby among the authors and the target cites 3 (the 2007 Eigentongue, 2008 and 2010 papers). The 2008 and 2010 unit-selection reports share one system. Same-group reports not counted: Denby and Stone 2004 and Denby et al. 2006, which the 2007 Eigentongue paper describes as using the tongue surface to predict speech characteristics [[7]](#ref-7) (Sec. 3.1.1); their design is unclassified for M06, M08 and M12. Cross-signal precedent: GMM mapping on EMA (Toda et al. 2008, reference 16 of the target).

**M06, ultrasound-to-speech-network-architecture** (published table, reused). Inclusion rule: population studies classified by mapping model. Ledger counts: 7345 slot-filled unique studies; 51 pattern-match unique studies. Among the 4 prior studies (confirmed): phone-HMM decoding then unit selection 3 (2 systems), MLP regression to LSFs 1, GMM joint-density mapping 0, HMM parameter generation 0. Known-item recall of the reused table: 1.0.

**M08 (on the same population).** Among the 4 confirmed priors: concatenation of stored segments 3, LSF prediction only 1, voicing predicted from images 0.

**M12, ultrasound-to-speech-output-evaluation** (published table, reused). Inclusion rule: population studies classified by output evaluation. Ledger counts: 6960 slot-filled; 51 pattern-match unique studies. Among the 4 confirmed priors: phone accuracy only 2, transcription from correct phone labels 1, error on the model-selection set 1, listener test of image-driven synthesis 0, spectral distance on a held-out set 0. Known-item recall of the reused table: 0.57.

**M04, overt-to-silent-transfer** (published table, reused). Inclusion rule: decoders trained only on overt speech applied to silent, mouthed, inner or imagined speech without retraining, any signal; versions once. Ledger counts: 5595 slot-filled; 33 pattern-match unique studies. Prior to 2011-02 (confirmed): 5 (surface EMG 4, ultrasound with lip video 1); speech or spectral output 1; ultrasound conversion to speech 0. Vocalized test in 4 of 4 ultrasound-to-speech priors. Known-item recall of the reused table: 1.0.

Read in full: [[7]](#ref-7), [[4]](#ref-4), [[6]](#ref-6), [[12]](#ref-12) (prior); [[8]](#ref-8), [[3]](#ref-3), [[11]](#ref-11) (state of the art); [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10) ([later] comparisons).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Target. [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
2. <a id="ref-2"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
3. <a id="ref-3"></a>Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. “F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces.” *Proc. IEEE ICASSP 2018*, 2018, 291–295. doi:[10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732). [later] [wiki: doi-10-1109-icassp-2018-8461732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1109-icassp-2018-8461732/article.md)
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028–2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
8. <a id="ref-8"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
9. <a id="ref-9"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723–726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [later] [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
10. <a id="ref-10"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019, 894–898. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md) [wiki: doi-10.21437-interspeech.2019-2046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2019-2046/article.md) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md)
11. <a id="ref-11"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training.” *Proc. IEEE ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096920](https://doi.org/10.1109/ICASSP49357.2023.10096920). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
12. <a id="ref-12"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)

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
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M06/ultrasound-to-speech-network-architecture.csv`](../../components/M06/ultrasound-to-speech-network-architecture.csv): M06 topic "ultrasound-to-speech-network-architecture", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 37, 4 read in full)
- [`components/M12/ultrasound-to-speech-output-evaluation.csv`](../../components/M12/ultrasound-to-speech-output-evaluation.csv): M12 topic "ultrasound-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)


## More reviews in Ultrasound & tongue imaging

- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface](../continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int/) (2012). Level with the group's 2011 result on the same corpus (5.60 vs 5.6 dB); the new mapping beats a re-run of the older method by about 0.3 dB, but no more after decoding errors than with correct phones.
- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/) (2010). Use-time action standard: the crossed silent/vocalized test repeats a 2005 EMG design on ultrasound; the loss is confounded with recording block. Sensing standard: helmet parity not shown.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
