Evaluator: a language model separate from the writer

Evaluation of the review of Wang et al., "Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition" (AAAI-24, wiki pid aaai-29882-lips-occlusion-avsr). Work dir /home/user/lw/restoring-speaking-lips-from-occlusion-for-audio-visual-speech-recognition/ (storage fallback).

Sources checked: target text (papers/aaai-29882-lips-occlusion-avsr/source/sc_text.txt, Tables 1-4, Fig. 5, Implementation Details, Related Work); Hong et al. 2023 (arxiv-2303.08536 text, Secs. 3.1, 3.2.1, 4, 5.1, Table 1); AD-AVSR (arxiv-2508.07608 v1 text, Sec. 4.1-4.2, Tables 1-2); DPC-Net (arxiv-2605.01673 v1 text, Sec. IV, Tables VI-VII); Afouras et al. 2019 (isca-afouras19-concealed text); CAV2vec (arxiv-2504.18539 text); Yu et al. 2021 (arXiv 2011.07755, PDF, Sec. VI and Conclusion); ImagineNet (arXiv 2211.00109 v2 PDF, Secs. 1-2); Visual Hallucination (aaai-29926-vishallu, Tables 3-4); Hegde et al. 2021 (arXiv 2012.10852 abstract page). All six DOIs checked against Crossref: titles, venues, pages and authors match; CAV2vec arXiv id, authors and ICLR 2025 venue match.

Verified correct (no finding): every number in Tables 1-3 quoted by the review (13.87 / 11.87 / 10.62; 61.5-75%; 29.87 vs 32.39 / 35.26; 99.74%; LRS3 11.7 / 15.2 / 13.3 and 1.8 / 1.8 / 1.9); the calc lines (3.25 points = 31% relative; 2.00 points = 14% relative; 1.25 points residual); AV-RelScore 11.32% with babble noise, beam 40 and an external LM, retrained with corruption modelling; the Afouras emoji test occluders "not been seen during training"; CAV2vec's hands and pixelation as unseen corruptions; "good generalization across datasets" quote; ImagineNet fills zeroed occluded-frame embeddings with the help of the intermediate estimated speech ("the estimated intermediate speech contributes to the visual embedding inpainting"), so the review's description of it is right; chronology labels (Hong 2023-03, Yu 2020-11, ImagineNet 2022-10 prior; AD-AVSR 2025-08 and CAV2vec 2025-01 later). Body before the Appendix is about 6,830 characters; no banned words before the Appendix.

## Findings

1. **Major. A stronger later result on the same protocol is missed; "best today" is wrong.**
   Text at fault: Verdict "on that protocol the best value today is 9.5% for AD-AVSR (2025) [3]"; M06 "**State of the art:** ... the best result is AD-AVSR (2025) [later] at 9.5% WER on LRS2 at -5 dB"; slots.json M06 `sota`; verdict.json `standing.today`; extra.json `state_of_the_art`.
   Evidence: DPC-Net (Xu et al., "Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning", arXiv 2605.01673 v1, 2026-05; wiki arxiv-2605.01673 / arxiv-2605-01673-dpcnet), Table VI "AVSR robustness evaluation under joint audio-visual corruption on LRS2", Occlusion block: DPC-Net 9.1% at -5 dB, against AV-RelScore 11.3% (copied) and 10.8% (their rerun, †); it follows the patch-occlusion corruption of the earlier works ("we consider random patch occlusion and noise+blur corruption [30], [39]", Sec. IV-A). Table VII also gives five-run spreads (DPC-Net 9.05±0.12 vs AD-AVSR 9.44±0.13 at LRS2 -5 dB), so the 0.4-point lead is beyond run spread.
   Fix: replace 9.5% AD-AVSR with 9.1% DPC-Net [later] (2026) in the Verdict, the M06 state-of-the-art line, the M06 table cell, `standing.today` and extra.json; keep AD-AVSR 9.5% as an intermediate later value if wanted; add the reference (arXiv:2605.01673).

2. **Major. The deciding prior for the `ahead` verdict was not read, and its text holds the exact comparison the review says is missing.**
   Text at fault: "Yu et al. inpainted from the video alone, which, as the paper notes, cannot recover a fully covered mouth [4]"; "restoration is never compared with the route it argues against, reliability scoring or retraining on occluded video (Tables 1-2)"; extra.json verification_status "Yu et al. 2021 ... characterised from the target's description".
   Evidence: Yu et al. (arXiv 2011.07755, TASLP 2021), Sec. VI (in-painting experiments, Fig. 9, Table V): "The multi-style occluded data fine-tuning method outperforms the in-painting method (line in red vs. line in green, Figure 9). One possible explanation is that the in-painting network only use the visual information from the current occluded image frame"; in-painting helps "when the occlusion rate is 60% or above"; occlusion of the lip region up to 80% is tested. So (a) the `ahead` by design survives (Yu's restorer uses no audio, confirmed in its own text), but (b) the field already had one head-to-head test of frame restoration against retraining on occluded video, and retraining won. The review's central reservation is therefore stronger than stated: the only prior comparison favours the route the target dismisses, and the target cites Yu without reporting that result.
   Fix: cite Yu's own Sec. VI/Fig. 9 for the "visual information from the current occluded image frame" point instead of the target's description; add one sentence in "Where the claims outrun the evidence": "The one earlier test of restoration against retraining, by Yu et al., found multi-style fine-tuning on occluded video better than visual-only inpainting (Sec. VI, Fig. 9) [4]; the paper does not test whether audio conditioning reverses that." Move Yu to the read list in the Appendix and drop the verification_status line.

3. **Minor. The "no shared measure" standing is right, but its stated basis omits the decisive differences and leans on a weak one.**
   Text at fault: M06 "(unnamed noise, no language model, about 30% of frames occluded instead of Hong et al.'s chunks [2])"; verdict.json `standing.basis` "changes the occlusion schedule".
   Evidence: Hong et al. occlude up to N=3 chunks, each 30-50% of its segment, with probability 0.8 (Sec. 3.2.1), an expected occluded share of roughly 24-40% of frames, close to the target's "about 30%"; the schedule is not the main difference. The decisive ones: Hong's Table 1 audio noise is babble injected into random chunks of the audio (Sec. 3.1, and Sec. 5.1 "instead of corrupting random chunks"), whereas the target's noise source and extent are unnamed; Hong decodes with beam 40 and an external LM, the target with none; and the two papers' own Conformer rows show the conditions are far apart: Conformer with occlusion at -5 dB is 17.30% in Hong's Table 1 against 48.7% in the target's Table 1 (and 33.4% even on clean video). That 2.8-fold gap is the cleanest evidence that the numbers cannot be compared.
   Fix: rewrite the parenthesis and `basis` to name chunk-wise babble noise vs unnamed noise, external LM vs none, retrained vs frozen recogniser, and cite the Conformer 17.30% vs 48.7% gap <!--calc--> as the evidence; drop "about 30% of frames instead of chunks" or present it as a minor difference.

4. **Minor. AD-AVSR's protocol is described as identical to Hong's; only the visual corruption is.**
   Text at fault: Verdict "on that protocol"; Appendix ref note "LRS2 occlusion results under the Hong et al. protocol".
   Evidence: AD-AVSR Sec. 4.2: "we also followed the settings in [13] to introduce occlusion and noise to the visual frames"; training audio uses "random noise with SNR ∈ −5, 0, 5, 10, 15" (Sec. 4.1) with no noise type named; no language model is mentioned; its AV-RelScore row (11.3) matches Hong's published 11.32, i.e. it is copied, not rerun. The same applies to DPC-Net, which however also reruns AV-RelScore (10.8%).
   Fix: "on the Hong et al. visual occlusion protocol (audio noise type and decoder not stated)".

5. **Minor. M06 table cell gives a state of the art for a condition the review itself calls not comparable.**
   Text at fault: M06 row "AD-AVSR, 9.5% WER on LRS2 with lip occlusion at -5 dB (2025)" next to the prose "the paper's 11.87% is not comparable".
   Evidence: rule "State of the art cell is a result on the same task and condition, otherwise '–'". The cell's condition (retrained recogniser, Hong noise schedule) differs from the target's.
   Fix: either "–", or keep the value with its condition named ("DPC-Net, 9.1% on the Hong et al. occlusion protocol, retrained recogniser (2026)") so the reader sees it is a different condition.

6. **Minor. Wav2Lip/TalkLip numbers in reversed order.**
   Text at fault: "the talking-face design of Wav2Lip and TalkLip; the added matching stage beats both on lip-reading WER, 29.87% against 32.39% and 35.26% (Table 3)".
   Evidence: Table 3: Wav2Lip 35.26, TalkLip 32.39.
   Fix: "29.87% against 35.26% (Wav2Lip) and 32.39% (TalkLip)".

7. **Minor. "The gain holds across four recognisers and two corpora" overstates.**
   Text at fault: Verdict sentence 3; also "On LRS3 the restorer ... recovers 1.9 of 3.5 points at -5 dB and is slightly worse than no restoration at 10 dB".
   Evidence: Table 2 (LRS3) has three recognisers (no TM-CTC); for AV-HuBERT on LRS3 restoration is 1.9% vs 1.8% occluded at 10 dB and 2.4 vs 2.5 at 5 dB, i.e. no gain where occlusion did no harm. The LRS3 sentence does not say these are AV-HuBERT values.
   Fix: "across four recognisers on LRS2 and three on LRS3"; name AV-HuBERT in the LRS3 sentence.

8. **Minor. "The test occluders come from the training distribution" is an inference stated as fact.**
   Text at fault: Verdict, last clause; "Training and test occluders share one object set and placement rule (Implementation Details)".
   Evidence: Implementation Details describes one simulation ("We simulate lip occlusion following (Hong et al. 2023) ... we add an object to about 30% frames") without separating training and test; Hong et al. also give no object split. The conclusion (no held-out occluder test) is sound, but the paper does not say test objects are the same.
   Fix: "the paper describes one occluder set and placement rule and reports no test with occluders held out from training (Implementation Details)".

9. **Minor. M03 usual approach contradicts the M06 count.**
   Text at fault: M03 row "Usual approach: Recogniser trained or fine-tuned on corrupted video".
   Evidence: the review's own M06 count: 3 of 160 earlier recognisers train on or weight against corrupted video; 156 name no occlusion handling. The usual training is on clean video.
   Fix: "Recogniser trained on clean video; a few (3 of 160) train on corrupted video".

10. **Minor. Nearer audio-to-visual priors are not named; the novelty boundary is unstated.**
    Text at fault: M06 "Ahead by design ... the closest, Yu et al., inpainted occluded frames without audio".
    Evidence: Hegde et al., "Visual Speech Enhancement Without A Real Visual Stream" (WACV 2021, arXiv 2012.10852, 2020-12) generate lip movements from noisy speech to feed an audio-visual system, and Visual Hallucination (AAAI-24, [concurrent]) lists it as an A+PV recogniser (Table 3); Kim et al., "Deep video inpainting guided by audio-visual self-supervision" (ICASSP 2022) inpaints video guided by audio (cited by ImagineNet as [28]); the review itself notes Wav2Lip/TalkLip lower-face synthesis. None restores occluded frames in front of an AV recogniser, so `ahead` stands, but the new element is the combination (detect, mask, audio-conditioned fill, then a frozen recogniser), not audio-conditioned lip synthesis. Visual Hallucination (A+VH, [concurrent]) also generates visual features from audio when video is missing and is the nearest concurrent design.
    Fix: one sentence naming Hegde et al. as prior audio-to-lip generation for an audio-visual system and A+VH as [concurrent], stating that neither restores occluded frames of a real video.

11. **Minor. Process notes in the Appendix and JSON.**
    Text at fault: Appendix "(no restoration on reading)", "ImagineNet [8] ... is not in the collection", "four cited recognisers with no source text in the collection"; extra.json verification_status "characterised from the target's description and from the ImagineNet abstract respectively; neither text is in the collection" and "AD-AVSR's own 9.5% was not reproduced elsewhere".
    Evidence: writer lessons ban process notes in JSON and Appendix parentheticals.
    Fix: "(no restoration)"; drop the "not in the collection" clause (ImagineNet is labelled same-group prior in References); rewrite verification_status as open items without reading narration, or remove them once findings 1-2 are applied (DPC-Net does reproduce AD-AVSR at 9.44±0.13).

Count: 11 findings (2 major, 9 minor).
