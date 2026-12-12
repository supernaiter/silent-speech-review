Evaluator: a language model separate from the writer

# Evaluation: arxiv-2308.08488 (Dai et al., ICME 2023, lip-subword correlation pre-training + CMFE)

Gates re-run: check_review.py 0 FAIL, 1 WARN (read budget only), body 6,797 characters. Numbers checked against the paper text: 24.58 / 25.07 / 27.17 (Table 3), 26.21 and 27.90 (Sec. III-B2), 29.84 / 29.22 / 28.66 / 28.90 (Table I), 28.98 / 28.00 / 27.90 (Table 2), 3,168 states, 25 fps to 100 fps up-sampling, ROVER over A0, AV7, AV12, AV15 (Sec. III-B3); all calc-marked arithmetic is correct (0.49, 2.0%, 1.14, 4.26, 4.08, 1.18, 0.56, 1.9%, 0.76, 2.7%, 1.08). Later figures checked: M2S-AVSR Table IV 21.95% (one model) and 18.82% (ROVER), and Dai et al. CVPR 2024 Table 4 / Sec. 7.4 21.53% (ROVER) and 22.13% (AV5, best single system) on MISP2021 with 1,000 h. No other result below 24.58% on the original MISP2021 evaluation set before July 2023 was found (CVPR 2024 Table 4 and M2S-AVSR Table IV list only SJTU 34.02, NIO 25.07, this paper); the "new best at publication" for combined systems stands.

## Findings

1. **Major – standing: NIO's 25.07% is a single model, so the review leaves open a fact that decides the standing.**
   Text at fault: "whether NIO's 25.07% is itself a combination is not stated, so the 0.49-point lead compares systems of unknown kind with no run spread" (claims section); "Is NIO's 25.07% a single model or a combination?" (Questions); verdict.json `standing.basis` "...the winner's figure, whose single-or-combined status the paper does not state"; `at_publication: "new best"`.
   Evidence: NIO's system description (Xu et al., MISP2021 Track 2 paper, mispchallenge.github.io/papers/task2/noi_tr_task2.pdf, Sec. 4 and Table 3) reports the submitted result as system M3, one CAE model initialised from the M2 encoder, "our final model by averaging the top-10 best models ... on the development set", rescoring n-best from CTC with its own attention decoder; "Our final result achieved a CCER of 25.07% for the evaluation data". No ROVER or system combination.
   Fix: state the matched comparison plainly. Single system against single system the paper trails the winner by 1.14 points (26.21 vs 25.07, though with 500 h against 3,300 h of training data). Only with a four-system ROVER, one system audio-only, does it lead by 0.49 points. Set `at_publication` to something like "new best only with system combination; behind the winner as a single system". Delete the question to the authors, and rewrite the first claims bullet around the known asymmetry: ROVER over four against one checkpoint-averaged model. Cite [2] (or the challenge system paper) for the single-model fact.

2. **Major – M02 "ahead by design" misses the group's own direct precedent, which the target itself cites as [33].**
   Text at fault: "The visual pre-training (M02) is ahead by design, as none of 139 earlier audio-visual recognisers initialises an end-to-end front end from audio-aligned frame-level states" (Verdict), "New is the end-to-end initialisation, used by none of the 139 (Appendix): ahead by design" (M02), slots M02 verdict "ahead".
   Evidence: H. Chen, J. Du, Y. Hu, L.-R. Dai, B.-C. Yin, C.-H. Lee, "Correlating subword articulation with lip shapes for embedding aware audio-visual speech enhancement", Neural Networks 143:171-182, 2021, arXiv:2009.09561 (v1 21 Sep 2020). The target cites it as [33] for the conv3d+ResNet-18 block (Sec. II-B). It pre-trains that same conv3d+ResNet-18 visual extractor to classify frame-level context-independent phones and places of articulation ("the same data is used during training visual embedding extractor and enhancement network with different labels", Sec. 2.3; "the visual embedding extractor is pre-trained separately with classification backend", Fig. 3 caption). The extractor then serves as the visual front end of a downstream end-to-end network. The target's title phrase "lip-subword correlation" comes from that paper. Further precedents for a visual front end trained on frame-level, audio-derived targets: the group's hybrid MISP2021 VSR/AVSR streams on GMM-HMM states ([4], Sec. 3.2), the 300 h video-stream pre-training of a tied-state CNN-HMM recogniser ([17], Sec. 4), and frame-level distillation from audio recognisers into lip-reading front ends (Zhao et al., "Hearing Lips", AAAI 2020; Afouras et al., "ASR is all you need", ICASSP 2020). The review names only [4] and [17]. What remains new is fine-tuning such a front end inside an end-to-end AVSR model with GMM-HMM state labels and 4x up-sampling. That is one more step on the group's own recipe, it is shown once, and its gain is 0.56 points over label-matched lip-reading pre-training in one run. Under the brief ("count the same group's earlier papers as priors"; "a novel component shown once is standard"; precedents from any signal count) this is standard.
   Fix: add [33] to the references, labelled prior and same group, and name it in M02 and the Appendix (target's reference list). Mention the frame-level distillation priors as precedents outside the AVSR population. Change M02 to standard: "the group's phone-level lip pre-training [33] and hybrid state targets [4] moved into end-to-end initialisation". If the writer keeps "ahead", the body must say explicitly why [33] (enhancement, frozen extractor, corpus phone labels) does not count, and the Verdict must call the advance narrow.

3. **Major – M06 usual-approach count and "specific to CMFE" claim are contradicted by priors the target cites.**
   Text at fault: "the 5 that use it all let audio query video" (M06 Usual approach); Appendix "audio as the query in all 5"; "specific to CMFE is the pooled visual memory from video-query early layers".
   Evidence: Lee, Jang, Kim, Park, Park, "Audio-Visual Speech Recognition Based on Dual Cross-Modality Attentions with the Transformer Model", Applied Sciences 10(20):7263, 2020 (doi:10.3390/app10207263), cited by the target as [34]. Its DCM attention builds an audio context vector from a video query as well as a video context vector from an audio query. Wei, Zhang, Hou, Dai, "Attentive Fusion Enhanced Audio-Visual Encoding for Transformer Based Robust Speech Recognition", arXiv:2008.02686 (Aug 2020), embeds a fusion block in the encoder with "one-way or two-way interactions". Paraskevopoulos et al., ACL 2020 (arXiv:2004.14840), adds a cross-modal attention layer to the encoder. The MISP2021 winner's own CAE ([2]) also uses cross-attention, with channel queries over audio-visual fusion outputs. None of these is in the 139-study population, so the 134/5 split undercounts cross-attention fusion. Video-as-query, and two-way in-encoder fusion, existed before 2023.
   Fix: add at least Lee 2020 (target ref [34]) and Wei 2020 to the M06 population and recount. Drop "all let audio query video". Narrow the CMFE-specific element to the pooled multi-layer visual memory fed to the late audio layers (Eq. 3), if that survives the recount. The standard verdict holds.

4. **Minor – Query Vision described too broadly.**
   Text: "1, Query Vision, inside every speech-encoder layer [5]" and Verdict "audio-led cross-attention inside every speech-encoder layer predates it".
   Evidence: [5] Sec. 3.1, Eq. 5: Query Vision "only modifies the inner structure of each layer of Enc_SD", the 4-layer speaker-differentiating encoder. The 8-layer recognition encoder and the 2-layer mixture encoder have no cross-attention. The task is two-talker overlapped LRS2.
   Fix: "inside each layer of the speaker-differentiating encoder (4 of 14 encoder layers), for two-talker overlapped speech".

5. **Minor – M06 state-of-the-art cell is not the best value today.**
   Text: M06 "State of the art: In 2024 the same group's best single MISP2021 system reaches 22.13% CER"; table M06 cell "[22] 22.13% CER, one system (2024)".
   Evidence: M2S-AVSR (2026) reaches 21.95% with one model on the same set, using a modality-aware fusion module ([3] Table IV), and M02 cites it as the state of the art.
   Fix: cite 21.95% [3] (Whisper-initialised, 600 h, LRS3+VoxCeleb2 visual pre-training) as the M06 state of the art. Keep 22.13% [22] as the best result without extra data.

6. **Minor – wrong location for 26.21%.**
   Text: "the best single audio-visual model scores 26.21%, 1.14 points behind the winner's figure (Sec. III-B3)".
   Evidence: 26.21% is in Sec. III-B2 ("more difficult than MISPoriginal with an CER of 26.21%").
   Fix: "(Sec. III-B2)".

7. **Minor – the alignment-quality argument is an inference but reads as a finding.**
   Text: "the labels come from far-field audio, where the group's hybrid recogniser scored 55.47% to 84.21% CER with a BeamformIt front end (Table 3 of [4])".
   Evidence: those figures are DNN-HMM recognition CERs on the updated set by configuration, with WPE+BeamformIt ([4] Sec. 3.1, Table 3). The target's GMM-HMM is trained "on far-field audio" (Sec. II-B) and the WPE+GSS front end is stated only for the end-to-end models. Recognition CER is not alignment accuracy.
   Fix: "...which suggests the far-field state alignments are noisy" (worded as an inference). Name the front-end difference.

8. **Minor – process note in published JSON.**
   Text: extra.json verification_status "...and the NIO paper is not in the collection".
   Evidence: the brief bans process notes in JSON values. Finding 1 also makes the sentence wrong.
   Fix: replace it with the single-model fact and its source.

9. **Minor – the `short` line repeats the problem of finding 1.**
   Text: "Set a new best on the original MISP2021 audio-visual test (24.58% vs 25.07% CER), now 18.82%; ... the best single model trails the winner at 26.21%."
   Fix: "...a four-system combination beat the single-model winner (24.58% vs 25.07% CER), while the best single model trailed at 26.21%; the best result now is 18.82% (21.95% single model)".

Citations checked: [2] doi:10.1109/ICASSP43922.2022.9747535 (matches the title per OpenAlex), [16] Interspeech.2023-487, [17] Interspeech.2021-592, [23] ICASSP48485.2024.10446769 and [4] Interspeech.2022-10483 match their titles and years on Crossref; arXiv:2606.05763 is M2S-AVSR. Labels are correct: [16] arXiv Nov 2022 is prior; MLCA-AVSR (Jan 2024) is concurrent within 6 months of arXiv v1 of 16 Aug 2023; [3] and [22] are later.

Count: 9 findings (3 major, 6 minor).
