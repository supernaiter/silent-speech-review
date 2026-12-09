# Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM

Hueber T, Bailly G. Computer Speech and Language 36, 274–293, 2016 (online 2015). [doi:10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Modal and silent reading, two speakers | Read sentences |  | ● Standard (–) |
| M02 Teacher signal | Modal audio; aligned phone labels | Paired audio |  | ● Standard (–) |
| M03 Train / calibrate | Speaker-dependent; 8-fold CV | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Silent input, modal-trained models | Overt-trained decoder tested on silent data (6 prior studies) |  | ● Standard (–) |
| M05 Sensing | Ultrasound and lip video | Ultrasound with lip video |  | ● Standard (–) |
| M06 Decoding | Phone-HMM decoding, full-covariance HMM generation | Phone-HMM decoding first, of 6 prior | 5 of 6 | ● Standard (–) |
| M07 Runtime aids | Phonetic bigram; carrier grammar | Phone loop or word list |  | ● Standard (–) |
| M08 Output | MLSA, white-noise excitation | No test-utterance excitation |  | ● Standard (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (–) |
| M10 Correction | None (offline) | – |  | – Not applicable (–) |
| M11 Eval reference | Prompts; aligned phone labels | Paired audio and prompts |  | ● Standard (–) |
| M12 Evaluation | MCD; listener tests on speaker A | No single usual design; listener test in 2 of 6 prior |  | ● Standard (–) |
| M13 Hardware & limits | Laboratory, offline | Laboratory setup |  | ● Standard (–) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the mapping (M06), full-covariance HMM generation after phone decoding (HMM+dyn) against GMM mapping with dynamic features (GMM+dyn), and the use-time condition (M04), silent articulation converted by modal-trained models. M06 is standard: 5 of 6 earlier ultrasound-to-speech studies decoded phones first, and the same design appeared in 2012 from the same group [[2]](#ref-2), uncited (Appendix). M04 is standard: 6 earlier studies tested overt-trained decoders on silent or covert data, including an uncited ultrasound study co-authored by Hueber [[3]](#ref-3) (Appendix). HMM+dyn wins on spectral distortion and silent consonants only; modal listeners preferred GMM+dyn in 69% of XAB trials, as the authors report (Abstract). The consonant gain is confounded with the phonetic decoder only HMM+dyn has, and listener tests use speaker A, chosen by the authors as the best case (Sec. 4.1.3). The listener evaluation (M12) adds segment identification and silent input, in 0 of 6 prior studies (Appendix), but on one speaker, so standard.

## Against the field, component by component

### M06 Processing: phone-HMM decoding and joint full-covariance mapping

**Usual approach:** Of the 6 ultrasound-to-speech studies before 2014-10, 5 decode phones with HMMs before synthesis (confirmed, Appendix): 3 then select units [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), 1 generates from a diagonal HMM [[7]](#ref-7), and 1 from joint full-covariance HMMs conditioned on the articulatory frame [[2]](#ref-2), the design called HMM+dyn here. Frame-wise mapping meant an MLP [[8]](#ref-8) or a GMM without dynamic features [[7]](#ref-7).

**State of the art:** Tongue2Speech (2026, [later]) reaches 15.93% Whisper WER for one English speaker, vocalized, ultrasound only [[9]](#ref-9); the paper reports listener word accuracy on French, so neither ranks the other.

The 2012 paper used the same recipe [[2]](#ref-2); Sec. 2.3, on related HMM-based mapping, omits it. New on ultrasound is the GMM+dyn baseline, taken from voice conversion as the authors state (Sec. 2.1). MCD drops from 5.56 to 5.21 dB (speaker A) and 6.57 to 5.74 dB (speaker B; p<0.005 for both, Table 2), but listeners preferred GMM+dyn in 69% of XAB trials and the WAcc gap, 60.4% against 54%, was not significant (Sec. 4.1.3); the authors trace the fluctuation to decoding errors. Verdict: standard, the 2012 design; its 80% XAB preference was over a diagonal HMM with original excitation [[2]](#ref-2), whereas here it loses to GMM+dyn.

### M04 Use-time action: silent articulation with modal-trained models

**Usual approach:** 6 earlier studies tested overt-trained decoders on silent or covert data (confirmed; EMG 4, ultrasound with lip video 1, ECoG 1; Appendix), each reporting a degradation. The ultrasound one (50 isolated words, DTW, portable system) recognized 75.3% of words vocalized, 45.7% silent with vocalized training and 64.5% with silent training [[3]](#ref-3) (Table 2). None of the 6 converted silent ultrasound to audio (Appendix).

**State of the art:** Zheng et al. (2023, [later]) add silent pseudo targets and domain adversarial training, lowering ASR WER on speech from silent tongue and lip articulation from 59.960% (TaLNet) to 43.114% [[10]](#ref-10) (Table 1), with test speakers seen in training; not comparable with listener WAcc.

Phone accuracy falls from 59.3% to 44.3% (Table 3); WAcc falls from 54% to 31% for HMM+dyn and from 60.4% to 29.5% for GMM+dyn (Sec. 4.2.2.1), about 43% and 51% relative<!--calc-->. Verdict: standard.

### M12 Evaluation: listener tests on synthesized speech

**Usual approach:** Of the 6 earlier studies, 2 ran listener tests on image-driven synthesis, a transcription of 15 sentences by 3 listeners [[7]](#ref-7) and an XAB test [[2]](#ref-2); 1 transcribed speech from correct phone labels [[6]](#ref-6); segment identification and silent input appear in 0 (Appendix).

**State of the art:** Later work scores intelligibility by ASR, 15.93% WER for one speaker and 31.64% with 81 speakers pooled (2026), vocalized [[9]](#ref-9), not comparable with listener WAcc.

The claim of "the very first perceptual evaluation of the entire conversion process" without vocabulary limit (Sec. 4.1.3) overlooks the unscored 2011 transcription test of open-vocabulary GMM mapping [[7]](#ref-7). Verdict: standard; no repetition across speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Modal and silent reading, two speakers | Read sentences | – | standard |
| M02 Training-only supervision | Modal audio; aligned phone labels | Paired audio | – | standard |
| M03 Training and adaptation | Speaker-dependent; 8-fold CV | Per-speaker training | – | standard |
| M04 Use-time action | Silent input, modal-trained models | Overt-trained decoder tested on silent data (6 prior studies) | 43.114% ASR WER, silent, speakers seen in training [[10]](#ref-10) | standard |
| M05 Sensors | Ultrasound and lip video | Ultrasound with lip video | – | standard |
| M06 Processing and decoding | Phone-HMM decoding, full-covariance HMM generation | Phone-HMM decoding first, of 6 prior (confirmed 5) | 15.93% Whisper WER, one speaker, vocalized [[9]](#ref-9) | standard |
| M07 Lexicon and LM | Phonetic bigram; carrier grammar | Phone loop or word list | – | standard |
| M08 Output | MLSA, white-noise excitation | No test-utterance excitation | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Prompts; aligned phone labels | Paired audio and prompts | – | standard |
| M12 Evaluation | MCD; listener tests on speaker A | No single usual design; listener test in 2 of 6 prior | Whisper WER 15.93% (one speaker, vocalized) [[9]](#ref-9) | standard |
| M13 Device and cost | Laboratory, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- The silent consonant gain, 61.5% against 44.5%, is credited to timing modeling (Sec. 4.2.2.2; Sec. 5). Only HMM+dyn passes through a phone decoder, constrained to the carrier template in Sec. 4.2.1 and unstated for these stimuli, so timing and phonetic prior are confounded<!--calc-->.
- Sec. 4.2.1 cites "688 sentences in the previous experiment"; Sec. 4.1.1 describes 488 modal sentences, 427 per training fold.
- "8% higher than in our previous work on English" (Sec. 4.1.2), credited by the authors to the acquisition system, also excludes voicing confusions that the English score counted [[6]](#ref-6).

## What the field needs next

- M06: HMM+dyn against GMM+dyn with an open phone loop, on both speakers, to isolate timing from the phonetic prior.
- M04: adaptation with silent articulatory data, proposed by the authors (Sec. 5), scored by listeners.
- M12: listener tests on several speakers, with correction for post-hoc contrasts.

## Questions for the authors

1. Which decoding graph did HMM+dyn use for the silent identification stimuli?
2. Which speaker or speakers does Table 3 report?
3. Which training set does the figure of 688 sentences refer to?

## Appendix: literature search

**Population (M06, M12).** Systems that generate speech, or spectral or vocoder features for synthesis, from ultrasound tongue images with or without lip video, by direct mapping or recognition followed by synthesis; recognition-only, inversion, contour tracking, perception studies and reviews excluded; versions merged by title. Include decisions reused from the published ultrasound-to-speech tables: 35 unique studies; 6 first public before 2014-10, none in the [concurrent] window 2014-10 to 2015-10. All 6 prior studies have Hueber or Denby among the authors; the target cites 3 of them. Also cited by the target, not counted: Denby et al. 2006, "our approach" in the target (Sec. 1), and Denby and Stone 2004, both frame-wise neural mapping; with them the phone-first share is 5 of 8. The 2008 and 2010 unit-selection reports share one system and corpus (2010 adds a speaker); merged, the share is 4 of 5. Cross-signal mapping named by the target's citations (Hiroya and Honda 2004; Toda et al. 2007, 2008; Zen et al. 2011) is not counted.

**M06, ultrasound-to-speech-network-architecture** (published table, reused). Inclusion rule: population studies classified by mapping model. Ledger counts: 7345 slot-filled unique studies; 51 pattern-match unique studies. Among the 6 prior studies (confirmed): phone-HMM decoding then unit selection 3, then diagonal-HMM generation 1, then joint full-covariance generation 1; GMM without dynamic features 1; GMM+dyn 0; MLP per spectral parameter 1. Known-item recall 1.0.

**M04, overt-to-silent-transfer** (published table, reused). Inclusion rule: decoders trained only on overt speech applied to silent, mouthed, inner or imagined speech without retraining, any signal; versions once. Ledger counts: 5595 slot-filled; 33 pattern-match unique studies; 23 confirmed over all years. Prior to 2014-10 (confirmed): 6 (surface EMG 4, ultrasound with lip video 1, ECoG 1); speech or spectral output 2; ultrasound conversion to speech 0. Known-item recall 1.0.

**M12, ultrasound-to-speech-output-evaluation** (published table, reused). Inclusion rule: population studies classified by output evaluation. Ledger counts: 6960 slot-filled; 51 pattern-match unique studies. Among the 6 prior studies (confirmed): listener test on image-driven synthesis 2 (transcription 1, XAB 1), transcription from correct phone labels 1, segment identification 0, silent input 0, phone accuracy only 2. Known-item recall 0.57.

Read in full: [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3) (prior); [[10]](#ref-10), [[9]](#ref-9) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Target. [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
2. <a id="ref-2"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723–726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md)
3. <a id="ref-3"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028–2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
8. <a id="ref-8"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245–I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
9. <a id="ref-9"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856–6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
10. <a id="ref-10"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training.” *arXiv preprint*, 2023. arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)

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

- [Contour-based 3D tongue motion visualization using ultrasound image sequences](../contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/) (2016). Shape-database coupling of ultrasound contours to a 3D tongue is standard; evaluation and runtime are behind: no error, speakers or frames, and 1.2 s per frame.
- [DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface](../dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface/) (2017). Deep regression departs from GMM/HMM mapping, but MLP, deep vowel mapping and EMA DNNs came first; lips are unused, F0 is taken from the recording, and there is no held-out test.
- [F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces](../f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces/) (2018). Tongue-ultrasound F0 (r 0.74, 87% voicing, one speaker) matched the best earlier EMG and magnet results; F0 prediction existed on other signals, and predicted spectra compress the listening test.
- [Updating the Silent Speech Challenge benchmark with deep learning](../updating-the-silent-speech-challenge-benchmark-with-deep-learning/) (2018). Kaldi DNN-HMM cuts SSC WER from 17.4% to 6.45% (decoding, evaluation: standard), but with the same bigram its own GMM gives 12.71%, so the DNN halves WER; one speaker, no spread.
- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
