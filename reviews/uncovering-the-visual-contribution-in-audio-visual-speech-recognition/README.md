# Uncovering the Visual Contribution in Audio-Visual Speech Recognition

Lin, Z., Harte, N. · ICASSP 2025 · 2025 · [doi:10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423) · [arXiv:2412.17129](https://arxiv.org/abs/2412.17129)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Released checkpoints | Voiced speech corpora |  | – Not applicable (Nothing trained in this study.) |
| M02 Teacher signal | Objectives as released, incl. AVEC intermediate CTC | Text labels |  | ● Standard (Intermediate CTC offered as a cause but not ablated (Sec. VII).) |
| M03 Train / calibrate | Released checkpoints, no adaptation | Supervised training |  | ● Standard (Checkpoint selection not stated.) |
| M04 Use-time act | Voiced LRS2 and LRS3 speech | Produced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and mouth video, 96 x 96 | Camera and microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Three released decoders | Released decoders |  | ● Standard (Hybrid CTC/attention and CTC-only systems compared as found.) |
| M07 Runtime aids | Not stated per system | Decoder LM |  | ✕ Not reported (AVEC rescores with a Transformer LM in its own paper [@burchi2023avec].) |
| M08 Output | Word transcripts; IWER without insertions | Word transcript |  | ● Standard (Insertions excluded from IWER (Sec. VI.A).) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Official LRS2/LRS3 test sets; 593 MaFI words | Corpus test sets |  | ● Standard (Retained word count after the frequency filter not given.) |
| M12 Evaluation | Effective SNR gain at 0 dB, word-position masks, MaFI-IWER correlation; no spread | Audio-visual against audio-only error, among 161 prior | 125 of 161 | ● Standard (Gain measure applied to AVSR in 2001 [@potamianos2001large]; masks and MaFI on LRS2 only.) |
| M13 Hardware & limits | Offline analysis | Offline study |  | – Not applicable (No device or runtime measures.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes evaluation (M12) only: effective SNR gain at a 0 dB audio-only reference, lip masks over a third of each word, and word errors against MaFI norms, for three released AVSR systems. M12 is standard: the dB-shift measure of human audio-visual benefit (§II.A.1) was applied to AVSR in 2001 [[2]](#ref-2) and again in 2003 and 2007 [[3]](#ref-3), [[4]](#ref-4), and the masks and MaFI analysis, with 0 precedents among 161 prior AVSR decoders (pattern match, Appendix), run on LRS2 only with no spread reported. "[L]ow WER does not guarantee high SNR gains" (Abstract) holds for AVEC alone, since AV-RelScore and Auto-AVSR swap order between LRS2 and LRS3 (§IV.A). The main confound is unequal systems: AVEC differs in training hours (818 against 3,448, §II.B), objective and overall WER (15.6% against 3.5% audio-visual at 0 dB, Table I), so a larger dB shift need not mean better visual use (inference). The human comparison is the weakest part: no listener heard the test material, unlike the 14 listeners of the 2001 study [[2]](#ref-2).

## Against the field, component by component

### M12 Evaluation: measuring the visual contribution

**Usual approach:** of 161 prior AVSR decoders, 125 compare audio-visual with audio-only error and 79 name stated SNRs; 56 name degraded or occluded video, 13 run variability, 2 effective SNR gain, and 0 a mask inside each word or word-level visual informativeness (pattern match, Appendix).

**State of the art:** in 2026 the same group set four video-only models against the MaFI participants' responses on 2,189 isolated words (out of domain, Spearman): LRS3 training frequency predicts model WER better than MaFI (mean |ρ| 0.35 against 0.22), human split-half ceiling 0.74 [[5]](#ref-5) [later]. A same-database human-machine lipreading comparison already existed [[6]](#ref-6), with the gap attributed to "the use of context" rather than mouth appearance.

*Gain.* Human gains of 16 dB were known before 2001; for machines and listeners Potamianos et al. found about 6 dB at a 10 dB reference and warned that "such gains significantly diverge at other SNRs" [[2]](#ref-2); HMM systems later reached 7.5, 9 and about 10 dB [[3]](#ref-3). The 0 dB reference is sound (§IV), and the authors report that no system reaches 6 dB at 10 dB (§IV.A), but each system gets one crossing point per corpus, for pink noise only (Fig. 1).

*Masks.* Earlier tests occluded lip regions in random chunks [[7]](#ref-7), and AV-RelScore alone was trained on occluded lips (§II.B.3), so its flat 65% response is not comparable with the other two. The 58% to 73% relative increases (§V.B) start from different baselines: Auto-AVSR rises 2.6 and 2.4 points from 3.5%, AVEC 9.0 and 11.4 from 15.6% (Table I) (inference). The paper cites the group's AV Align [[8]](#ref-8) as an audio-visual gain (§I), but not the 2020 finding that AV Align and a WLAS-style model gained nothing from video on LRS2, nor its timing of the visual context, 20 ms audio lead to 80 ms video lead [[9]](#ref-9).

*MaFI.* The authors flag that only 593 of 1,697 LRS2 test words have scores (§VI.A); the count left after their more-than-six-occurrences filter is not given. The largest audio-visual correlation, −0.151 (Table II), explains about 2% of IWER variance (inference). MaFI is predicted by lexical frequency, though not only by it [[10]](#ref-10), and LRS3 training frequency predicts VSR errors better than MaFI [[5]](#ref-5) [later]; the filter removes rare words but does not control frequency.

Verdict: standard. The measure is old and the new analyses rest on one corpus; 13 of 161 prior decoders report run variability, too few to make the omission behind the field, though bootstrap intervals over test items were open to the authors.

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
| M12 Evaluation | Effective SNR gain at 0 dB, word-position masks, MaFI-IWER correlation; no spread | Audio-visual against audio-only error, among 161 prior (pattern match 125) | [[5]](#ref-5) [later]: four video-only models against MaFI participants on 2,189 isolated words; LRS3 training frequency rho 0.35 against MaFI 0.22 (2026) | standard |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- "AVEC exploits visual information better" (§VII): AVEC is CTC-only (§II.B.2), its own paper decodes with a 6-gram LM and Transformer rescoring [[11]](#ref-11), and the paper states no decoder or LM for any system (M07); intermediate CTC is offered as a possible cause, never ablated (§VII).
- §IV.A calls Auto-AVSR's 2.5 dB on LRS3 "the lowest" and then AV-RelScore's 2.3 dB "the lowest", yet §VII says "the best WER had the lowest effective SNR gain", which the LRS3 values contradict.
- "[A] mismatch with human speech perception" (§VII) rests on other material; masks start at the forced-aligned acoustic word onset (§V.A), so the visual lead before voicing, 400 ms in the example taken from Karas et al. (§II.A.2), stays visible.
- Table II gives 14 correlations without intervals or multiple-comparison correction (inference); LRS3 masks are omitted "due to space constraints" (§V.B).

## What the field needs next

- M12: gain curves over reference SNRs from 0 to 10 dB, several noise types, bootstrap intervals, and audio-only models matched in data and decoder.
- M12: listeners on the same LRS2 and LRS3 items, as in [[2]](#ref-2), with masks that also cover the pre-voicing visual lead.
- M12: MaFI-error analysis with training frequency and word length as covariates and the retained word count, as in [[5]](#ref-5) [later].
- M02: AVEC with and without intermediate CTC at fixed data and decoder.

## Questions for the authors

- How many words and tokens remain after the frequency filter?
- Which checkpoint, beam and language model did each system use, and were audio-only models decoded identically?
- What are the audio-only WERs at 0 dB, how was the pink noise scaled and seeded, and was the crossing SNR interpolated?
- What are the LRS3 masking WERs?

## Appendix: literature search

- M12, topic avsr-noise-and-run-variability-protocol. Inclusion rule: AVSR decoders of the shared lip-reading population, classified by how the full text measures the visual contribution (audio-only comparison, stated SNRs, effective SNR gain, degraded or occluded video, a mask placed inside each word, word-level visual informativeness, human perception, run variability); mention counts (upper bound) until read; training-only masking does not count; human results quoted from the literature are mentions. Counts stay within AVSR because the target measures the visual contribution on top of audio; visual-only same-item human comparisons are named on reading [[6]](#ref-6), [[5]](#ref-5). Ledger counts: slot-filled 6,960 unique studies; pattern match 349 unique AVSR studies under the table's rule; this population 257 unique AVSR studies, dated against 2024-12: prior (before 2024-06) 161, [concurrent] 31, [later] 57, date unresolved 8. Usual design: audio-visual against audio-only error, 125 of 161 prior (pattern match).
- Design counts, prior / [concurrent] / [later]: stated SNR 79 / 15 / 34; degraded or occluded video 56 / 11 / 35; human perception (mentions) 55 / 7 / 15; run variability 13 / 4 / 12; effective SNR gain 2 / 0 / 1 (the [later] hit is the first author's doctoral summary of this paper; [[3]](#ref-3) lies outside the AVSR subset); mask inside each word 0 / 0 / 0; word-level visual informativeness 0 / 0 / 2 (viseme error analyses, no MaFI). Across all ledger studies: mask inside each word 30 hits, none a test-time mask inside each word (training-time masks, segmentation masks, neuroimaging and perception methods); MaFI or visual informativeness 4 unique studies besides the target: the norms, two perception studies and [[5]](#ref-5) [later].
- Same-group prior AVSR decoders: 4, among them [[8]](#ref-8) (cited by the target as its ref. 6) and [[9]](#ref-9). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[11]](#ref-11), [[10]](#ref-10), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 0.875 (7 of 8 AVSR works cited by the target; missing: [[8]](#ref-8)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Target. [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior, cited by the target; effective SNR gain against audio-only WER at 10 dB for machines and for 14 listeners on the same database (M12). [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Prior; effective SNR gain per fusion strategy (7.5, 9 and about 10 dB), audio-only reference at 10 dB (M12). [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
4. <a id="ref-4"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior; effective SNR gain on isolated-word classification, reference at 10 dB (M12). [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
5. <a id="ref-5"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?” *Interspeech 2026*, 2026, 3217-3226. doi:[10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498). arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). Same group; four video-only models against the MaFI participants on the same isolated words, LRS3 training frequency controlled (M12). [later] [wiki: arxiv-2606.07435](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [wiki: arxiv-2606-07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [wiki: arxiv-2606.07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [wiki: isca-jain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)
6. <a id="ref-6"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *12th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2017)*, 2017, 208-215. doi:[10.1109/FG.2017.34](https://doi.org/10.1109/FG.2017.34). arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). Prior; 24 human lipreaders against a visual-only system on the same database (M12). [wiki: arxiv-1704.08028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
7. <a id="ref-7"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; AV-RelScore, one of the three systems, trained with lip occlusions; tests AVSR with occluded lip regions in random chunks (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md)
8. <a id="ref-8"></a>Sterpu, G., Saam, C., Harte, N. “Attention-based Audio-Visual Fusion for Robust Automatic Speech Recognition.” *20th ACM International Conference on Multimodal Interaction (ICMI)*, 2018, 111-115. doi:[10.1145/3242969.3243014](https://doi.org/10.1145/3242969.3243014). Prior, same group, cited by the target as its ref. 6; introduces AV Align (M12).
9. <a id="ref-9"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior, same group, not cited by the target; diagnoses unused video in end-to-end AVSR on LRS2 and times the learnt visual context (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
10. <a id="ref-10"></a>Krason, A., Zhang, Y., Man, H., Vigliocco, G. “Mouth and Facial Informativeness Norms for 2276 English Words.” *Behavior Research Methods*, 2024, 56(5), 4786-4801. doi:[10.3758/s13428-023-02216-z](https://doi.org/10.3758/s13428-023-02216-z). Prior, cited by the target; the MaFI norms (M12). [wiki: doi-10.3758-s13428-023-02216-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3758-s13428-023-02216-z/article.md) [wiki: pmc-11289175-mafi-norms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mafi-norms/article.md) [wiki: pmc-11289175-mouthnorms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mouthnorms/article.md) [wiki: pmc-11289175-maf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-maf/article.md)
11. <a id="ref-11"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; AVEC, one of the three systems; its own paper decodes with a 6-gram LM and Transformer rescoring (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)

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
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates (M06) is standard: a 2020 VSR model already served several frame rates; LoRA layouts (M03) have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (M02, new) and a NAM-video corpus (M05) are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/) (2025). Lip-landmark graph plus pixel fusion is a standard design (2020 precedent); the 0.90-point low-data gain comes from one unseeded run, and LRW 91.69% stays below 95.0%.
- [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../large-language-models-are-strong-audio-visual-speech-recognition-learners/) (2025). Llama-AVSR is a strong engineering result but not a new design: VSP-LLM already had a frozen-encoder LoRA LLM decoder; SOTA margins have no spread and under 0.1 WER points.
- [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/) (2025). Diffusion decoder with per-frame MP-FiLM (M06) and audio-only pretraining (M02) are standard; quality and speaker-similarity leads rest on enhanced targets and a clean-reference enrollment.
- [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/) (2025). Mandarin lip-to-speech whose gain over Intelligible matches its English-initialization ablation; the tone components move CER little with no repeats reported, and pitch removal leaves TER at 40.9%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
