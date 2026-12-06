# Uncovering the Visual Contribution in Audio-Visual Speech Recognition

Lin, Z., Harte, N. · ICASSP 2025 · 2025 · [doi:10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423) · [arXiv:2412.17129](https://arxiv.org/abs/2412.17129)

## Verdict

The paper [[1]](#ref-1) changes evaluation (M12) only: effective SNR gain at a 0 dB audio-only reference, lip masks over a third of each word, and word errors against MaFI norms, for three released AVSR systems. M12 is standard: the gain is the 2001 measure the paper cites [[2]](#ref-2), reused in 2003 and 2007 [[3]](#ref-3), [[4]](#ref-4), and the masks and MaFI analysis, with 0 precedents among 161 prior AVSR decoders (pattern match, Appendix), run on LRS2 only with no spread reported. "Low WER does not guarantee high SNR gains" (Abstract) holds for AVEC alone, since AV-RelScore and Auto-AVSR swap order between LRS2 and LRS3 (§IV.A). The main confound is the starting point: each gain is read against the system's own audio-only model (Fig. 1), and AVEC starts at 15.6% audio-visual WER at 0 dB against 3.5% for Auto-AVSR (Table I) with 818 against 3,448 training hours (§II.B). The human comparison is the weakest part: no listener heard the test material, unlike the 14 listeners of the cited 2001 study [[2]](#ref-2).

## Against the field, component by component

### M12 Evaluation: measuring the visual contribution

**Usual approach:** of 161 prior AVSR decoders, 125 compare audio-visual with audio-only error and 79 name stated SNRs; 56 name degraded or occluded video, 13 run variability, 2 effective SNR gain, and 0 a mask inside each word or word-level visual informativeness (pattern match, Appendix).

**State of the art:** in 2026 the same group scored human lipreaders and VSR models on the same 2,189 MaFI words and found training word frequency predicts model WER better than MaFI (mean |ρ| 0.35 against 0.22), against a human split-half ceiling of 0.74 [[5]](#ref-5) [later]; no other [later] AVSR study reports effective SNR gain (Appendix).

*Gain.* Potamianos et al. found about 6 dB for machines and listeners at a 10 dB reference and warned that "such gains signiﬁcantly diverge at other SNRs" [[2]](#ref-2); multi-stream HMMs reached 7.5 dB [[3]](#ref-3). Moving the reference to 0 dB because systems "perform well at 10 dB" (§IV) is sound, but the paper gives one crossing point per system and corpus, for pink noise only (Fig. 1), so the ranking's stability is untested.

*Masks.* Earlier tests occluded lip regions in random chunks [[6]](#ref-6), for AV-RelScore among others; fixing the mask inside each word is new (Appendix). The 58% to 73% relative increases (§V.B) start from different baselines: Auto-AVSR rises 2.6 and 2.4 points from 3.5%, AVEC 9.0 and 11.4 from 15.6% (Table I) (inference). The same group had timed the visual context an end-to-end model uses, 20 ms audio lead to 80 ms video lead, and shown that AV Align and WLAS initially gained nothing from video on LRS2 [[7]](#ref-7); the paper cites neither.

*MaFI.* Only 593 of 1,697 LRS2 test words have scores, and the count after the more-than-six-occurrences filter is not given (§VI.A). The largest audio-visual correlation, −0.151 (Table II), explains about 2% of IWER variance (inference). MaFI is itself predicted by word frequency [[8]](#ref-8), the stronger predictor of VSR errors [[5]](#ref-5) [later]; without a frequency covariate the correlations do not separate visual use from familiarity.

Verdict: standard. The measure is old, the new analyses rest on one corpus without spread, and 13 of 161 prior decoders report the run variability this paper omits (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Released checkpoints | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Objectives as released, incl. AVEC intermediate CTC | Text labels | – | standard |
| M03 Training and adaptation | Released checkpoints, no adaptation | Supervised training | – | standard |
| M04 Use-time action | Voiced LRS2 and LRS3 speech | Produced speech | – | standard |
| M05 Sensors | Microphone and mouth video, 96 x 96 | Camera and microphone | – | standard |
| M06 Processing and decoding | Three released decoders | Released decoders | – | standard |
| M07 Lexicon and LM | Not stated per system | Decoder LM | – | not reported |
| M08 Output | Word transcripts; IWER without insertions | Word transcript | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | Official LRS2/LRS3 test sets; 593 MaFI words | Corpus test sets | – | standard |
| M12 Evaluation | Effective SNR gain at 0 dB, word-position masks, MaFI-IWER correlation; no spread | Audio-visual against audio-only error, among 161 prior (pattern match 125) | [[5]](#ref-5) [later]: same-item human comparison; training frequency predicts VSR WER better than MaFI, rho 0.35 against 0.22 (2026) | standard |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- "AVEC exploits visual information better" (§VII): AVEC also differs in data (§II.B) and decoder, with 6-gram beam search and Transformer rescoring [[9]](#ref-9); intermediate CTC is offered as a possible cause, never ablated (§VII).
- The AV-RelScore and Auto-AVSR gains differ by 0.3 dB on LRS2 and by the reverse 0.2 dB on LRS3 (§IV.A) (inference), with one noise type and no spread.
- "A mismatch with human speech perception" (§VII) rests on other material (§II.A.2); masks follow forced-aligned acoustic word boundaries (§V.A), so the visual lead before voicing, 400 ms in the paper's own example (§II.A.2), stays visible.
- Table II gives 14 correlations without intervals or multiple-comparison correction (inference); LRS3 masks are omitted "due to space constraints" (§V.B).

## What the field needs next

- M12: gain curves over reference SNRs from 0 to 10 dB, several noise types, bootstrap intervals, and audio-only models matched in data and decoder.
- M12: listeners on the same LRS2 and LRS3 items, as in [[2]](#ref-2), with masks that also cover the pre-voicing visual lead.
- M12: MaFI-error analysis with frequency and word-length covariates and the retained word count, as in [[5]](#ref-5) [later].
- M02: AVEC with and without intermediate CTC at fixed data and decoder.

## Questions for the authors

- How many words and tokens remain after the frequency filter?
- Which checkpoint, beam and language model did each system use, and were audio-only models decoded identically?
- How was the pink noise scaled and seeded, and was the crossing SNR interpolated?
- What are the LRS3 masking WERs?
- Do LRS2 or LRS3 test speakers appear in the systems' training data?

## Appendix: literature search

- M12, topic avsr-noise-and-run-variability-protocol. Inclusion rule: AVSR decoders of the shared lip-reading population, classified by how the full text measures the visual contribution (audio-only comparison, stated SNRs, effective SNR gain, degraded or occluded video, a mask placed inside each word, word-level visual informativeness, human perception, run variability); mention counts (upper bound) until read; training-only masking does not count; human results quoted from the literature are mentions. Ledger counts: slot-filled 6,960 unique studies; pattern match 349 unique AVSR studies under the table's rule; this population 257 unique AVSR studies, dated against 2024-12: prior (before 2024-06) 161, [concurrent] 31, [later] 57, date unresolved 8. Usual design: audio-visual against audio-only error, 125 of 161 prior (pattern match).
- Design counts, prior / [concurrent] / [later]: stated SNR 79 / 15 / 34; degraded or occluded video 56 / 11 / 35; human perception (mentions) 55 / 7 / 15; run variability 13 / 4 / 12; effective SNR gain 2 / 0 / 1 (the [later] hit is the first author's doctoral summary of this paper; [[3]](#ref-3) lies outside the AVSR subset); mask inside each word 0 / 0 / 0; word-level visual informativeness 0 / 0 / 2 (viseme error analyses, no MaFI). Across all ledger studies: mask inside each word 30 hits, 0 recognisers; MaFI 6 studies, one of them a recogniser study, [later] [[5]](#ref-5).
- Same-group prior AVSR decoders: 3, among them [[7]](#ref-7). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8), [[5]](#ref-5). Known-item recall 1.0 (7 of 7 AVSR works cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [uncovering-the-visual-contribution-in-audio-visual-speech-recognition.bib](uncovering-the-visual-contribution-in-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Target. [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior, cited by the target; effective SNR gain against audio-only WER at 10 dB for machines and for 14 listeners on the same database (M12). [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Prior; effective SNR gain per fusion strategy, audio-only reference at 10 dB (M12). [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
4. <a id="ref-4"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior; effective SNR gain on isolated-word classification, reference at 10 dB (M12). [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
5. <a id="ref-5"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?.” *Interspeech 2026*, 2026, 3217-3226. doi:[10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498). arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). Same group; human lipreaders and VSR models on the same MaFI words, training frequency controlled (M12). [later] [wiki: arxiv-2606.07435](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [wiki: arxiv-2606-07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [wiki: arxiv-2606.07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [wiki: isca-jain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; AV-RelScore, one of the three systems; tests AVSR with occluded lip regions in random chunks (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md)
7. <a id="ref-7"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior, same group, not cited by the target; diagnoses unused video in end-to-end AVSR on LRS2 and times the learnt visual context (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
8. <a id="ref-8"></a>Krason, A., Zhang, Y., Man, H., Vigliocco, G. “Mouth and Facial Informativeness Norms for 2276 English Words.” *Behavior Research Methods*, 2024, 56(5), 4786-4801. doi:[10.3758/s13428-023-02216-z](https://doi.org/10.3758/s13428-023-02216-z). Prior, cited by the target; the MaFI norms (M12). [wiki: doi-10.3758-s13428-023-02216-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3758-s13428-023-02216-z/article.md) [wiki: pmc-11289175-mafi-norms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mafi-norms/article.md) [wiki: pmc-11289175-mouthnorms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mouthnorms/article.md) [wiki: pmc-11289175-maf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-maf/article.md)
9. <a id="ref-9"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; AVEC, one of the three systems; 6-gram beam search with Transformer LM rescoring (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
