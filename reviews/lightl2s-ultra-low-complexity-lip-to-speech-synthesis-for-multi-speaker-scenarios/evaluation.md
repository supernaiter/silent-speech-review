Evaluator: a language model separate from the writer

# Evaluation: LightL2S (isca-liang25d-lightl2s)

Scope checked: the target text (ISCA Archive proceedings, wiki source sha256 fc7a2064..., Secs. 1-5, Tables 1-3, reference list), the review .md, verdict.json (identical to the slug copy), slots.json, both audits, claims.md, extra.json and linkedin.txt. Comparators checked at the cited passages: SVTS, FastLTS, VCA-GAN, Hegde et al. 2022, LipVoicer, SLD-L2S, DiVISe, V2SFlow, LipAdapter, WYS. arXiv first-public dates and DOIs checked against arXiv and Crossref.

What holds: every Table 1-3 number quoted from the target is right (0.80 / 14.62 / 29.55 / 32.34 / 34.23 GMacs; 64.8 / 56.8 / 89.6 / 27.7 / 30.4 / 35.8 WER; SECS 0.72 / 0.76 / 0.63; MOS values; LSE-C 8.01 vs 7.63; ablation 66.3 / 1.09). The calc lines are correct (14.62/0.80 = 18.3; 29.55/0.80 = 36.9; 89.6-64.8 = 24.8; 64.8-56.8 = 8.0, 14% relative; 1.09-0.80 = 0.29; 66.3-64.8 = 1.5). The target does not cite LipVoicer. The authors' concession on AV-HuBERT, text supervision and data is in §4.1. SLD-L2S arXiv v1 is dated 2026-02-12. Interspeech 2025 was held 17-21 Aug 2025, so the gap is just under 6 months and the [concurrent] tag is correct. The 20.62% is LipVoicer re-scored with Auto-AVSR, the same recognizer LightL2S uses: SLD-L2S's rows for IntelligibleL2S, DiffV2S and NaturalL2S (27.73 / 35.81 / 30.37) match the target's Table 1, so the comparison is like-for-like. I found no stronger matched result: LipAdapter ([later], Interspeech 2026) reports 21.2% against LipVoicer's 21.4% under LipVoicer's own scorer, and WYS ([later]) is behind LipVoicer on LRS3. The counterexample hunt for M13 found no earlier video-to-speech system in the collection that states FLOPs or MACs. The only video-to-speech hits are LightL2S itself and DiVISe ([concurrent], about 2 TFLOPs for 4 s, so not lower). The other hits are lip-reading (MobiVSR), AVSR (MoHAVE) or EMG and strain-sensor papers. All DOIs and arXiv ids match their titles.

## Findings

1. **Major: the M13 `ahead` rests on the wrong evidence for "first system under 1 GMac".**
   Text: "On LRS3, LightL2S [[1]] is the first lip-to-speech system under 1 GMac per second of video" (Verdict); "The cost result (M13) is ahead as a first demonstration: none of 40 earlier video-to-speech systems states an operation count (Appendix)"; "Verdict: ahead, as a first demonstration of in-the-wild lip-to-speech under 1 GMac".
   Evidence: "0 of 40 state an operation count" shows that no earlier paper reported a budget. It does not show that no earlier system ran under 1 GMac. Eight priors do give a cost figure (Appendix). Hegde et al. 2022 (18 M parameters, 0.5 s per second of speech, LRS3) and SVTS-S (27.3 M) are in-the-wild systems whose operation counts are unknown. A parameter count or a GPU run time is a cost figure, but it does not show sub-1-GMac operation, so these priors do not take the first demonstration away. The review has to say why. The case for `ahead` is: the four earlier in-the-wild systems that were actually measured (Table 1) are at 14.62-32.34 GMacs. The remaining in-the-wild priors use ResNet-18 or AV-HuBERT front ends, or 18-87.6 M parameter convolution and transformer stacks. The authors make the same claim themselves (§1: "To the best of our knowledge, this is the first attempt to achieve lip-to-speech synthesis in the wild with such low complexity"). The verdict survives, but the stated basis is a reporting fact, not a capability.
   Fix: rephrase as "the first lip-to-speech system shown to run under 1 GMac per second of video on LRS3: the four earlier systems measured on the same footing are at 14.62-32.34 GMacs (Table 1), and none of the 40 earlier systems states an operation count (Appendix)". Credit the "first attempt" wording to the authors (§1) in the M13 section. Also state that parameter and run-time figures (Hegde et al., SVTS, FastLTS, VCA-GAN) cannot place those systems below 1 GMac. In linkedin.txt, "the first system in this field to run at under 1 GMac" drops the in-the-wild / LRS3 scope, and "run at" suggests a measured run time. Write "the first in-the-wild lip-to-speech system shown under 1 GMac per second of video".

2. **Minor: the WER gap is computed against the other scorer's value.**
   Text: "LipVoicer (2023) ... has the lowest LRS3 WER, 20.62% under one recognizer ... and 21.4% in its own paper; LightL2S is 43.4 points behind, three times the error<!--calc-->" (M06 State of the art).
   Evidence: claims.md row 15 computes 43.4 = 64.8 - 21.4, which uses LipVoicer's own ASR. LightL2S is scored with Auto-AVSR. The matched-scorer gap is 64.8 - 20.62 = 44.2 points, 3.1 times.
   Fix: "LightL2S is 44.2 points behind under the same recognizer, about three times the error<!--calc-->".

3. **Minor: the 20.62% value is dated as if it were a new system.**
   Text: "the error-rate frontier is 20.62% WER ([concurrent], 2026) [[4]]" (M13 State of the art); also the M06 slots `sota` "[@liang2026sldl2s] (2026): LRS3 WER 20.62%".
   Evidence: 20.62% is LipVoicer (prior, 2023) re-scored in the [concurrent] SLD-L2S table (SLD-L2S Table 1). SLD-L2S's own system is at 30.22%.
   Fix: "20.62% WER, LipVoicer (2023) re-scored with Auto-AVSR in a [concurrent] 2026 table [[4]]".

4. **Minor: the LipVoicer precedent for M06 is accurate but incomplete.**
   Text: "a mobile video backbone already encodes the lip video in LipVoicer [[3]]" (Verdict); "LipVoicer encodes the lip video with a 3D convolution, ShuffleNet v2 and a temporal convolution network" (M06).
   Evidence: the quote is correct (LipVoicer Sec. 4). The same section also says "f ∈ R^Df is computed using ResNet-18" for the face embedding. At inference, LipVoicer also runs a ResNet-based lip reader (Ma et al. 2023) and ASR guidance over 400 diffusion steps. Its ShuffleNet branch comes from an efficient lip-reading front end (Ma et al. 2021), not from an efficiency design for lip-to-speech. The M06 audit labels LipVoicer "mobile backbone" only, but it also meets the ResNet label.
   Fix: write "LipVoicer's diffusion model already encodes the lip crop with a ShuffleNet v2 lip-reading front end, though its full pipeline also runs a ResNet-18 face encoder and a ResNet-based lip reader". Keep `standard` for the front end. Note in the Appendix that LipVoicer carries both labels.

5. **Minor: the Zipformer novelty is not reconciled with the slot verdict.**
   Text: "the Zipformer, new to the task (0 of 40, Appendix), buys 0.29 GMacs and 1.5 WER points in one ablation row (Table 3)" and "Verdict: standard."
   Evidence: rule (a) allows `ahead` by design when none of N earlier studies has the design. Zipformer is 0 of 40 and carries a 27% cost cut<!--calc-->. The review gives the precedent for the front end only, so the slot verdict reads as if it covered both changes.
   Fix: add one sentence saying why the Zipformer does not earn `ahead`. For example: it is an off-the-shelf ASR backbone used here unchanged, and its gain rests on one ablation row smaller than an unknown run spread. Alternatively, state that the slot verdict is driven by the front end.

6. **Minor: FastLTS's front end was not a speed change.**
   Text: "FastLTS had already replaced the 3D-CNN front end for speed [[5]]"; reference 5: "speed-oriented system, transformer front end".
   Evidence: FastLTS's speedup comes from non-autoregressive decoding ("To reduce inference latency, we adopt a fully parallelized architecture with a non-autoregressive decoder"). Its transformer front end is described as showing "equivalent performance to 3D-CNN-based counterparts". The paper gives no speed rationale for the front end, and it also cites the compute burden of ViT.
   Fix: "FastLTS had already replaced the 3D-CNN front end with a transformer, at equal performance [[5]]". Alternatively, drop FastLTS from the encoder-precedent sentence.

7. **Minor: the FastLTS speedup condition is wrong.**
   Text: "FastLTS reports a 19.76× speedup over Lip2Wav at 50.09 M parameters on three lecture speakers [[5]]".
   Evidence: the model is evaluated on three Lip2Wav speakers, but the speedup is measured on one speaker ("We use the Chemistry Lectures speaker in the Lip2Wav dataset to do the comparison", Sec. 5.5) for 3-s inputs.
   Fix: "a 19.76× waveform-generation speedup over Lip2Wav on 3-s inputs from one lecture speaker, at 50.09 M parameters".

8. **Minor: the speaker-similarity confound is accurate but understates the authors' own flag and overstates the MOS case.**
   Text: "Its SECS (0.72) and similarity MOS (3.72) are set against DiffV2S and NaturalL2S, which get no reference audio (SECS 0.63 each); among reference-conditioned systems it trails IntelligibleL2S, 0.72 against 0.76 [[9]]."
   Evidence: Table 1 confirms the asterisks (Multi-task 0.45*, IntelligibleL2S 0.76*, LightL2S 0.72*; DiffV2S and NaturalL2S 0.63 without). DiffV2S does condition on a speaker embedding, but one derived from video. The authors mark the asterisk themselves and attribute the similarity to "the speaker embedding" (§4.1). That caveat should be credited to them. Their unqualified claim is in §4.2 ("highest speaker similarity MOS, demonstrating its strong ability to preserve speaker identity"). On similarity MOS, LightL2S (3.72) also beats the reference-conditioned IntelligibleL2S (3.43), so the confound decides the SECS ranking but not the whole MOS ranking. Ground-truth SECS (0.71) is below LightL2S's (0.72). That fits a reference embedding taken from the test speaker's own audio, which strengthens the question about the reference's source.
   Fix: credit the asterisk and the §4.1 attribution to the authors. Aim the finding at the §4.2 MOS sentence. Write "DiffV2S (video-derived speaker embedding) and NaturalL2S (none)". Add the GT 0.71 < 0.72 point to the reference-audio question. Cite DiffV2S and NaturalL2S with reference numbers, and label NaturalL2S [concurrent] (arXiv 2025-02-17) and same-group.

9. **Minor: the audit timing labels contradict the review.**
   Text: the M06 audit `state_of_the_art.timing` is "later", and the M13 audit `prior_time_tally.later_reports` lists SLD-L2S. The population groups and the review say [concurrent].
   Evidence: SLD-L2S arXiv v1 is 2026-02-12, within six months of Interspeech 2025 (17 Aug 2025), so it is [concurrent].
   Fix: set both audit fields to concurrent. Move SLD-L2S's "number of function evaluations" note to `concurrent_reports`.

10. **Minor: the SLD-L2S venue is incomplete.**
    Text: reference 4: "*arXiv preprint*, 2026".
    Evidence: the SLD-L2S source text carries "Copyright © 2026, Association for the Advancement of Artificial Intelligence", so it is an AAAI 2026 paper.
    Fix: "AAAI 2026 (arXiv:2602.11477)". Keep the [concurrent] tag.

11. **Minor: a process note appears in the references.**
    Text: reference 1: "Target. Read as the ISCA Archive proceedings version." The same wording is in the .json references.
    Evidence: it describes what the review read, which counts as a process note under the rules.
    Fix: "Target; ISCA Archive proceedings version."

12. **Minor: the standing could name the later near-equal result.**
    Text: verdict.json `standing.today`: "lowest LRS3 WER under one recognizer 20.62% (LipVoicer re-scored)".
    Evidence: this is correct under Auto-AVSR. Under LipVoicer's own scorer, LipAdapter ([later], Interspeech 2026, 30 h of training data) reports 21.2% against LipVoicer's 21.4% (LipAdapter Table 1). The intelligibility frontier has not moved materially since 2023, which supports the review's point.
    Fix (optional): add "a [later] system matches it within 0.2 points on LipVoicer's scorer" in the M06 State of the art, with a citation.

Format: English only. The body before the Appendix has no pipeline vocabulary. `short` has no slot codes. M12 is not raised as a section. The state-of-the-art cell for M13 is "–", which is appropriate. The body is about 7,170 characters with link markup (the gate's measure with links collapsed is lower). Keep any additions to the fixes above net-neutral in length.

12 findings: 1 major (1: M13 `ahead` justified by absence of reported operation counts, not by evidence that earlier systems exceeded 1 GMac), 11 minor.
