Evaluator: a language model separate from the writer

# Evaluation: visual-aware-speech-recognition-for-noisy-scenarios (arxiv-2504.07229)

Checked: review .md, verdict.json, slots.json, extra.json, notes.json, plan.json, the M05 audit; the wiki source (arXiv v1, sha256 bb3bd00d...); the proceedings PDF text in work-aux (sha256 e5c86b5f..., matches extra.json; header "pages 16698-16706", ACL Anthology bib agrees); arXiv API for missed priors; DOIs of refs 1, 3-7 resolved (ref 1 pages: Crossref lists 16709-16717 but the PDF and ACL Anthology give 16698-16706, so the review is right).

Confirmed as correct:
- Version: the proceedings version is the right text to review; URL, retrieval time and sha256 are recorded in extra.json. Table 1 values are identical in v1 and the proceedings; Table 2 (SNR sweep with Whisper/Gemini) and Table 3 (ablation) exist only in the proceedings.
- Standing numbers: proceedings Table 2 at 10 dB gives AV-UNI-SNR 20.71, Whisper Large V3 16.64, Whisper Medium 19.31, Gemini 1.5 Flash 20.95, Gemini 2.0 Flash 21.26. Whisper Large V3 is best from 20 to 0 dB; Gemini 1.5 Flash best at -5, -10, -20 dB; AV-SNR best at -15 dB (78.53 vs 78.76). Same 2K VANS test clips, same SNR, WER after stripping the noise token (Sec. 5). Whisper Large V3 (Nov 2023) and Gemini 1.5 Flash (May 2024) are prior to 2025-04. "below the best" holds.
- Arithmetic: 2.40 (23.11-20.71), 0.19/0.44 (LibriSpeech), 0.82 (23.11-22.29), 2.27% chance (1/44), 26.99 -> 23.11 -> 20.71: all correct.
- Quotes ("proves our hypothesis", "a more nuanced understanding of complex acoustic environments", "may not fully capture the complexity", "second-best performance at 20 dB, 15 dB, and 5 dB", "more effective than scaling model size alone") match the proceedings text.
- M05 standard and M06 standard are right (whole-frame CLIP AVSR priors AVATAR/AVFormer/SynesLM/EVA read; AVFormer adapter + frozen ASR + CLIP template). The missed priors in finding 2 strengthen M05 standard.
- Citations 3-7 match titles, venues, years and pages. Body 6,958 characters; English only; no banned words before the Appendix.

## Findings

1. **major** - Usual-approach denominator is keyword-selected, not a design count.
   Text: "of 25 earlier recognisers labelled for this review, 18 use the lips, face or mouth; six use whole frames ..." (M05), "none of the 25 labelled earlier recognisers takes it from the clip shown" (M01), slots M05 n=25 matched=18, Appendix "Usual design: lip, face or mouth region, 18 of 25".
   Evidence: the population is 371 audio-visual recognisers, but only the 50 whose main text names whole frames, scenes, noise sources or CLIP were labelled. The audit's candidate list excludes ordinary lip AVSR papers with the reason "main text names no whole-frame, scene or CLIP visual input" (e.g. arxiv-1611.02879, arxiv-1501.05396, acl-2023-848-univpm, aaai-29882-lips-occlusion-avsr). The filter selects for the non-lip designs, so "18 of 25" (72%) and "six of 25" (24%) misstate how the field works; the lip share among prior AVSR in the 371 is far higher.
   Fix: either label all prior audio-visual recognisers among the 371 by visual input and report e.g. "lip/face/mouth N of M, whole frame 6 (+ missed priors) of M", or state the subset in the text ("among the 25 earlier recognisers whose main text names whole frames, scenes or CLIP") and put the whole-population figure beside it. Set the Appendix tier label to match the real count type, not "(pattern match)".

2. **major** - Earlier scene/visual-context speech recognisers missed; "six whole-frame, one scene" is too low.
   Text: "six use whole frames to anticipate what is said ...; one, Luo et al., uses the scene of the speaking environment" and the Verdict "had six earlier recognisers and an earlier scene-of-the-environment system".
   Evidence: the population pattern requires "audio-visual speech recognition/AVSR/AV-ASR" and misses the "multimodal speech recognition" / "visual context" line, all prior to 2024-10 (arXiv API): Palaskar et al., "End-to-End Multimodal Speech Recognition", ICASSP 2018, arXiv:1804.09713 (object and scene features of How2 video); Caglayan et al., "Multimodal Grounding for Sequence-to-Sequence Speech Recognition", ICASSP 2019, arXiv:1811.03865; Srinivasan et al., "Analyzing Utility of Visual Context in Multimodal Speech Recognition Under Noisy Conditions", How2 Workshop ICML 2019, arXiv:1907.00477 (finds the models "do not incorporate visual information when the audio signal has been corrupted"); Srinivasan et al., "Looking Enhances Listening: Recovering Missing Speech Using Images", ICASSP 2020, arXiv:2002.05639; Srinivasan et al., "Multimodal Speech Recognition with Unstructured Audio Masking", arXiv:2010.08642 (2020); Ghorbani et al., "Listen, Look and Deliberate: Visual context-aware speech recognition ...", arXiv:2011.04084 (2020); Chang et al., "Multimodal Speech Recognition for Language-Guided Embodied Agents", Interspeech 2023, arXiv:2302.14030 (visual observations of the agent's environment, simulated acoustic noise). Earlier still: Miao and Metze 2016, Sun et al. 2016, Gupta et al. 2017 (How2/visual-context adaptation). The Srinivasan noisy-condition studies are the closest earlier tests of "scene context helps under noise" and directly bear on the review's point that the gain may come from labelling rather than listening.
   Fix: add "multimodal speech recognition" and "visual context" to the population rule, include these as cited additions (prior, whole-frame or scene context), recount, and cite Srinivasan et al. 2019/2020 in M05 (verdict stays standard, now with a larger precedent set).

3. **major** - The "Row labels" criticism is about v1 and is wrong for the version reviewed.
   Text: "**Row labels.** The visual gain is read from "R2 and R4" (Sec. 5.1), but in v1 two rows are numbered 3 and row 4 is the unpretrained model at 23.59%, worse than audio-only 23.30% (Table 1)."
   Evidence: proceedings Table 1 is renumbered 1-7: R2 = A-SNR 23.30, R4 = AV-SNR 21.83, R5 = AV-SNR without pretraining 23.59, and the text's "R2 and R4" and "R4 and R5" comparisons are then correct; the proceedings also says "R7 vs R3". The review declares the proceedings as its version, so this bullet faults the paper for an error the paper has fixed.
   Fix: delete the bullet; use the space for finding 4.

4. **minor** - Stronger internal contradictions in the proceedings were missed.
   Evidence (proceedings Sec. 5.1 vs Table 2): "outperforming the individual models in lower SNR conditions (below -5 dB)" - AV-SNR beats AV-UNI-SNR at -10 dB (65.70 vs 68.52) and -15 dB (78.53 vs 80.48); "models trained at fixed SNRs perform better at higher SNR values" - AV-UNI-SNR beats AV-SNR at 20, 15 and 10 dB (18.50 vs 21.76; 19.08 vs 20.85; 20.71 vs 21.83); "competitive or superior performance, especially in low SNR regimes (below 0 dB)" - AV-UNI-SNR is fourth at -5 dB (50.06 against Gemini 1.5 46.46, Whisper Large V3 47.31, AV-SNR 50.01), third at -10 and -15 dB, second only at -20 dB. Sec. 5.2 also cites the ablation rows off by one ("Row 3 (VL)" is row 2; "Row 4" alternative start-token is row 3 of Table 3). These sentences carry over the v1 Figure 2 reading and contradict the new table.
   Fix: replace the row-label bullet with these, marked <!--calc--> where ranks are derived.

5. **minor** - "misreads its table" overstates at 5 dB.
   Text: "at 20 and 15 dB the model ranks third behind both Whisper models and at 5 dB ties Whisper Medium at 24.96%".
   Evidence: at 5 dB 24.96 ties Whisper Medium for second behind Whisper Large V3 19.68, so the authors' "second-best" there is correct.
   Fix: "at 20 and 15 dB the model ranks third behind both Whisper models (at 5 dB it ties Whisper Medium for second)".

6. **major** - M01 `standard` rests on a paper that was not read.
   Text: "Verdict: standard; the paper itself presents Luo et al.'s manually collected data as the earlier scene-matched set (Sec. 1)"; extra.json open item says Luo et al. 2024 "is characterised from the target's Sec. 1 and from Chinese-LiPS's description ... its own data collection and noise conditions are not quoted".
   Evidence: the review's own count is 0 of 25 earlier recognisers taking the noise from the clip shown, which under SKILL step 4 rule (a) is an `ahead`-by-design case unless a read prior has the same design. Whether Luo's AVNS pairs the shown scene with its own recorded noise (same design, natural rather than mixed) is exactly what decides M01, and the target's sentence ("limited alignment between visual context and audio") does not establish it. Chang et al. 2023 (finding 2) and Srinivasan et al. use masking, not scene-matched noise, so they do not decide it either.
   Fix: read Luo et al. 2024 (ICASSP, doi:10.1109/ICASSP48485.2024.10446142) at its data section and quote how scene video and noise are paired. If they come from the same recording, keep `standard` with that quote; if not, M01 becomes `ahead` by design (scene-matched noise by automatic mixing, 0 of N) with the confound kept as a separate finding.

7. **minor** - Standing basis should say the comparison was added after first public and that scoring is unstated.
   Text: verdict.json standing.basis and Verdict sentence 1.
   Evidence: v1 (first public, 9 April 2025) has no external baseline; its Fig. 2 compares only the authors' models and Conformer-CTC. The Whisper/Gemini rows appear in the November 2025 proceedings. Both Whisper and Gemini output punctuated, cased text; the paper states only that the noise token is stripped (Sec. 5) and names no text normaliser, so the 3.93-point gap may include formatting differences (likely in the target's favour, since unnormalised Whisper output would be penalised).
   Fix: add to basis "the off-the-shelf rows were added in the proceedings version; v1 reported no external baseline"; add a question "Was the same text normaliser applied to Whisper, Gemini and your models?". Standing label unchanged.

8. **minor** - Verdict and M01 wording contradict themselves and the paper.
   Text: "No changed component is new in kind ... The data pipeline (M01) is the one departure"; M01 "**State of the art:** The target's 75 training hours over 44 classes (Sec. 3) are the only public instance".
   Evidence: the first two sentences say opposite things; and VANS is not public - Sec. 1 says "The dataset and code will be made publicly available", and the review itself asks "When will the VANS split be released?".
   Fix: "No changed component is new in kind except the pairing in M01 ..."; replace "the only public instance" with "the only automatically built instance; not yet released (Sec. 1)".

9. **minor** - Appendix inconsistency on cited additions.
   Text: "Known-item recall 0.5 (... the two lip-based ones, AV-HuBERT and AVEC, were added by citation)" vs "including 2 cited additions (Luo et al. 2024; Huang and Kingsbury 2013)".
   Evidence: audit cited_additions holds only Luo and Huang/Kingsbury; known_item_recall note says AV-HuBERT and AVEC were "labelled as cited works".
   Fix: "the two missed lip-based ones, AV-HuBERT and AVEC, were labelled as cited works and are in the 18".

Count: 9 findings (4 major: 1, 2, 3, 6; 5 minor).
