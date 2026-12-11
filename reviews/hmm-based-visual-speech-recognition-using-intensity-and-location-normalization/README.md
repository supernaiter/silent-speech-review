# HMM-based visual speech recognition using intensity and location normalization

Oscar Vanegas, Akiji Tanaka, Keiichi Tokuda, Tadashi Kitamura. ICSLP 1998. [doi:10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Tulips1 recordings of voiced digits | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels | Word or unit labels |  | ● Standard (–) |
| M03 Train / calibrate | Lip-region shift re-estimated by word-model likelihood | Mouth placed by a separate tracker or finder | 6 of 12 | ▲ Ahead (Design: 0 of 12 earlier recognizers choose the region by likelihood (Appendix).) |
| M04 Use-time act | Voiced speech, visual stream only | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Grey-level mouth video, 100x75 pixels, 30 frames/s | Mouth-region video |  | ● Standard (–) |
| M06 Decoding | Mean-intensity subtraction; pixels or 2D-DCT; word HMMs | No explicit grey-level step | 8 of 12 | ● Standard (No gain for 2D-DCT (Sec. 4.1).) |
| M07 Runtime aids | Closed set of 4 words | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Isolated word | Word label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Tulips1, 12 speakers x 4 digits x 2 | Small isolated-word corpora |  | ● Standard (–) |
| M12 Evaluation | Word accuracy, leave one speaker out, 96 test utterances | Same protocol on Tulips1 |  | ● Standard (Settings chosen on test-speaker scores, as in the comparators; lead of 3-4 utterances (Sec. 4.2).) |
| M13 Hardware & limits | Search cost per word model not given | Not reported in this era |  | ✕ Not reported (Test-time search repeated for every word model (Sec. 3).) |

</details>

## Verdict

On Tulips1 speaker-independent four-word lip-reading (leave one speaker out, 96 test utterances), the paper's 94.8% [[1]](#ref-1) was the highest score when it appeared, against 90.6% for the best earlier system, Luettin et al.'s shape-and-intensity HMM [[2]](#ref-2), and 91.7% for the [concurrent] local-filter HMM of Gray and Sejnowski [[3]](#ref-3), but its 4- and 3-utterance margins<!--calc--> sit inside the 2.8- to 3.2-point standard errors reported on this test [[3]](#ref-3), so it stood level with the best; no later leave-one-speaker-out Tulips1 result exceeds it (best by others 92.7% [[4]](#ref-4); Appendix). The component that carries the gain is training (M03), and it is ahead by design: the mouth-region shift of every training utterance is re-estimated by the word models' own likelihood between Baum-Welch passes, which none of the 12 classified earlier recognizers in the Appendix does; 6 of them place the mouth with a separate tracker, finder or image normalization [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6). The second change, per-utterance mean-intensity subtraction (M06), is standard: grey-level normalization against lighting was already in 4 of the 12 [[7]](#ref-7), [[5]](#ref-5), and it gives no significant gain on DCT features (Sec. 4.1). Like its comparators, the headline is the best of several settings scored on the test speakers, so the paper's claim that the comparison with other methods confirms its technique (Sec. 4.2) overstates.

## Against the field, component by component

### M03 Training: lip location re-estimated with the word models

**Usual approach:** Half of the 12 classified earlier recognizers normalize mouth position with a separate front end (shape-model tracking, mouth-corner finding, template fitting, geometric normalization) and half state none; 0 of 12 choose the region by the recognizer's likelihood (Appendix). Luettin et al. track lip contours [[2]](#ref-2), Meier et al. crop from tracked mouth corners [[5]](#ref-5), and Gray et al. normalize Tulips1 images for translation, scale and rotation [[6]](#ref-6), as the [concurrent] Gray and Sejnowski do from tracked contours [[3]](#ref-3).

**State of the art:** On Tulips1 under the same protocol, the paper's 94.8% is still the highest leave-one-speaker-out score (Appendix), re-reported, not replicated, by the group in 2000 [[8]](#ref-8); the best by others is 92.7% (2007) [[4]](#ref-4).

The same group's journal version separates the two parts on 5×5 blocks: test-time search alone moves 86.5% to 87.5%, one utterance; training iterations bring 92.7% and then 94.8% [[8]](#ref-8). The gain is therefore in training, and the M2VTS ten-digit result there (74.5%, 35.7% error reduction) repeats it on a second corpus [[8]](#ref-8). Verdict: ahead by design. Tulips1 speakers centred their own lips on a display [[6]](#ref-6), so the search corrects residual misplacement only. Other limits are the authors': translation only, rotation and scale left for later (Sec. 5), one shift per utterance (Sec. 3), and no benefit for 2D-DCT features (Sec. 4.2).

### M06 Processing: per-utterance mean-intensity subtraction

**Usual approach:** 4 of the 12 earlier recognizers normalize grey levels or colour against lighting before feature extraction: histogram fitting and adaptive histogram normalization [[7]](#ref-7), grey-value distribution matching [[5]](#ref-5), and two others (Appendix). The paper's version is a CMN analogue: subtract the utterance's mean intensity from every pixel (Sec. 2).

**State of the art:** The best earlier Tulips1 system (1996, 90.6%) and the [concurrent] best (1998, 91.7%) state no grey-level normalization step: one uses shape-model features with delta parameters [[2]](#ref-2), the other tracked geometric normalization and local filters [[3]](#ref-3); the paper's own DCT features reach 89.6% without the step (Sec. 4.1).

The step lifts subsampled pixels from 78.1% to 86.5% at 5×5 and to 88.5% at 20×5 (Fig. 1; Sec. 4.1); the authors note it ignores lighting direction (Sec. 2) and leaves DCT coefficients other than (0,0) unchanged (Sec. 4.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tulips1 recordings of voiced digits | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels | Word or unit labels | – | standard |
| M03 Training and adaptation | Lip-region shift re-estimated by word-model likelihood | Mouth placed by a separate tracker or finder (6) | 94.8%, Tulips1, same experiment re-reported [[8]](#ref-8); other groups 92.7% [[4]](#ref-4) | ahead |
| M04 Use-time action | Voiced speech, visual stream only | Voiced speech | – | standard |
| M05 Sensors | Grey-level mouth video, 100x75 pixels, 30 frames/s | Mouth-region video | – | standard |
| M06 Processing and decoding | Mean-intensity subtraction; pixels or 2D-DCT; word HMMs | No explicit grey-level step (8) | – | standard |
| M07 Lexicon and LM | Closed set of 4 words | Closed vocabulary | – | standard |
| M08 Output | Isolated word | Word label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Tulips1, 12 speakers x 4 digits x 2 | Small isolated-word corpora | – | standard |
| M12 Evaluation | Word accuracy, leave one speaker out, 96 test utterances | Same protocol on Tulips1 | – | standard |
| M13 Device and cost | Search cost per word model not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "The effectiveness of the proposed normalization technique can be confirmed" from other methods being "about 90%" (Sec. 4.2) rests on 91 against 88 and 87 correct of 96<!--calc-->. The 95% Wilson interval of 91/96 is 88.4% to 97.8%<!--calc-->, which contains both 91.7% and 90.6%. Block size, feature type and the stopping iteration were picked on the leave-one-speaker-out scores (Figs. 1-4), as the comparators picked theirs (best feature subset [[2]](#ref-2); best of 9 HMM architectures [[3]](#ref-3)); this places the paper level with them, not ahead.
- The 76% error reduction (Sec. 4.2) is against 5×5 pixel blocks without normalization, the weakest starting point in Fig. 1 (78.1%); against the paper's own unnormalized DCT system at 89.6% (Sec. 4.1) the reduction is 50%<!--calc-->.

## What the field needs next

- M03: the likelihood-driven shift search against a tracker-normalized region on the same features, with block size and iteration count fixed on held-out speakers.
- M06: mean subtraction against histogram equalization under varied lighting direction.

## Questions for the authors

- How were block size, feature type and the number of training iterations chosen, and how does 5×5 at a fixed iteration count perform when the count is set on training speakers only?
- What fraction of selected shifts reach into the wrapped area of Eq. 2, and how large are the selected shifts?
- How does the ICSP 1998 report of the same normalizations [[9]](#ref-9) differ in data or results?

## Appendix: literature search

- M03, likelihood-driven-lip-roi-location-normalization. Inclusion rule: visual or audio-visual speech recognizers that take mouth video and output words or speech units; perception, therapy, synthesis, speaker-identification and localization-only studies removed; versions merged by title; recognizers the target cites added; target excluded. Dated against 1998-11: prior before 1998-05, [concurrent] 1998-05 to 1999-05. Each prior labelled for (a) translation normalization of the mouth region by a separate front end and (b) a region chosen by the recognizer's likelihood. Counts: keyword population 1,114 unique studies of all years (pattern match), 1,526 with the training slot filled (slot-filled). Prior population 13: 11 in the collection plus Gray et al. 1996 [[6]](#ref-6) and Movellan and Chadderdon 1996 [[10]](#ref-10), the latter unclassified. Of the 12 classified: (b) 0; (a) 6 (Chandramohan 1996, Luettin 1996, Meier 1997, Potamianos 1997, Vogt 1997, Gray 1996); no position normalization 6. Keyword check over all years and all main texts ("location normalization", "normalized training", lip or mouth position with likelihood): 27 matches, 1 prior (Duchnowski 1994, a lip locator announced, not a likelihood search) [[7]](#ref-7), 0 prior designs; later designs are the same group's. [Concurrent] included 5, among them the same group's ICSP report [[9]](#ref-9) and Gray and Sejnowski 1998 [[3]](#ref-3), (a) yes, (b) no. Read at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0 (3 of 3).
- Tulips1 results under leave-one-speaker-out, for the standing: prior 90.6% [[2]](#ref-2), about 90% for Movellan and Chadderdon as cited by the target; [concurrent] 91.7% [[3]](#ref-3); later 91.7% [[11]](#ref-11), 92.71% from hand-marked mouth corners [[12]](#ref-12), 92.7% [[4]](#ref-4), 94.8% by the same group [[8]](#ref-8). One later study uses an 80:10:10 random split and is not compared.
- M06, lip-image-intensity-normalization. Inclusion rule: same population, each prior labelled for an explicit grey-level or illumination normalization of the mouth image before feature extraction; delta features and illumination-robust feature choices without such a step do not count. Counts: keyword population 1,114 unique studies (pattern match), 7,345 with the processing slot filled (slot-filled). Of the 12 classified priors: 4 (Duchnowski 1994, Chandramohan 1996, Meier 1997, Vogt 1997). Read: [[7]](#ref-7), [[5]](#ref-5), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Target. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
2. <a id="ref-2"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 96)*, 1996, 58–61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; 90.6% on Tulips1, leave-one-speaker-out. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
3. <a id="ref-3"></a>Gray, M. S., Sejnowski, T. J. “Local Filter Selection Boosts Performance of Automatic Speechreading.” *Proceedings of the 5th Joint Symposium on Neural Computation, UCSD*, 1998, 52–. <https://papers.cnl.salk.edu/PDFs/Local%20Filter%20Selection%20Boosts%20Performance%20of%20Automatic%20Speechreading%201998-3581.pdf> Concurrent; 91.7% on Tulips1, leave-one-speaker-out. [concurrent]
4. <a id="ref-4"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; 92.7% on Tulips1, leave-one-speaker-out. [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
5. <a id="ref-5"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 97)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; mouth-corner cropping and grey-value distribution matching. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
6. <a id="ref-6"></a>Gray, M. S., Movellan, J. R., Sejnowski, T. J. “Dynamic Features for Visual Speechreading: A Systematic Comparison.” *Advances in Neural Information Processing Systems 9*, 1997, 751–757. <https://papers.nips.cc/paper_files/paper/1996/hash/84438b7aae55a0638073ef798e50b4ef-Abstract.html> Prior; translation, scale and rotation normalization of Tulips1 images.
7. <a id="ref-7"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Third International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; histogram normalization of lip images. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
8. <a id="ref-8"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969–1977. <https://nitech.repo.nii.ac.jp/record/4893/files/E83-D_1969.pdf> Later, same group; Tulips1 and M2VTS. [later] [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
9. <a id="ref-9"></a>Tanaka, A., Vanegas, O., Tokuda, K., Kitamura, T. “Intensity/location normalization for automatic lipreading.” *ICSP '98, Fourth International Conference on Signal Processing*, 1998, 920–923. doi:[10.1109/ICOSP.1998.770762](https://doi.org/10.1109/ICOSP.1998.770762). Concurrent, same group. [concurrent]
10. <a id="ref-10"></a>Movellan, J. R., Chadderdon, G. “Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach.” *Speechreading by Humans and Machines (Stork, Hennecke, eds.), Springer*, 1996, 473–487. doi:[10.1007/978-3-662-13015-5_36](https://doi.org/10.1007/978-3-662-13015-5_36). Prior; cited by the target as reference [3].
11. <a id="ref-11"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 99)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Later; 91.7% on Tulips1, same protocol. [later] [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md) [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md)
12. <a id="ref-12"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading using Fuzzy Set Theory.” *Auditory-Visual Speech Processing (AVSP 99)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Later; 92.71% on Tulips1 from hand-marked mouth corners. [later] [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)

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
- [`components/M03/likelihood-driven-lip-roi-location-normalization.csv`](../../components/M03/likelihood-driven-lip-roi-location-normalization.csv): M03 topic "likelihood-driven-lip-roi-location-normalization", every candidate paper with its decision (1526 slot-filled, 1114 pattern match, usual design in 12, 7 read in full)
- [`components/M06/lip-image-intensity-normalization.csv`](../../components/M06/lip-image-intensity-normalization.csv): M06 topic "lip-image-intensity-normalization", every candidate paper with its decision (7345 slot-filled, 1114 pattern match, usual design in 12, 3 read in full)


## More reviews in Lip & face video

- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [The challenge of multispeaker lip-reading](../the-challenge-of-multispeaker-lip-reading/) (2008). Evaluation and MLLR adaptation are standard: both were measured before; two conflicting speaker-independent AAM figures (0.21 vs a Table 2 mean of 0.083).
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
