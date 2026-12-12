Evaluator: a language model separate from the writer

# Evaluation: AV-CPL (arxiv-2309.17395)

Source checked: wiki text of arXiv v1 (manifest: 2309.17395v1, the first public version). Comparators checked in their own text: AV-HuBERT (arxiv-2201.02184), RAVEn (arxiv-2212.06246), u-HuBERT (arxiv-2207.07036), USR (arxiv-2411.02256), USR 2.0 (arxiv-2602.19316), Kim et al. UDP (arxiv-2208.04498), Ren et al. 2021 (cvf-ren21-master-kd), MixSpeech (arxiv-2303.05309). check_review.py: 0 FAIL, 0 WARN, body 6,676 characters.

Verified correct: 45.3/51.0 (Table 3, H1 Large 0.1); 47.4/2.3/2.2 (Table 3); 63.1 without LM and 57.5/56.7 with the 30 h/433 h LM (H2 Large "+PL LRS3"); 66.4 (Table 4 Base PL LRS3); AV-HuBERT self-training only 51.7/53.0 (AV-HuBERT Table C.3); RAVEn 23.1 (RAVEn Table at 433 h, self-training + LM); u-HuBERT 29.1/1.5/1.3 without external LM (u-HuBERT Sec. 4.3); USR 37.8 (USR Table 17) and Appendix J attribution; USR 2.0 21.5/1.3/1.0 (USR 2.0 Table 2); the Table 3 vs H1 swap (Table 3 gives Large 0.1 ASR 3.0 / AVSR 3.4, H1 test w/ LM gives ASR 3.4 / AVSR 3.0; the Base rows agree, so only the Large row is swapped); 45.4 in Sec. 5.4 vs 45.3 in Table 3; 1,044/1,200 and 165/1,321 (Appendix E); all four DOIs resolve to the right titles and venues; linkedin.txt matches the review and links to https://nao-ki-mura.com/r/linkedin/reviews/av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition. The standing "below the best" holds: RAVEn 23.1% and u-HuBERT 29.1% both use 433 h labelled LRS3 plus LRS3+VoxCeleb2 (1,759 h) unlabelled, the same video AV-CPL uses (433 h labelled + 1,326 h VoxCeleb2 unlabelled); no stronger matched prior or concurrent result was found (VATLM 26.2 and u-HuBERT* 27.2 use extra data; Auto-AVSR uses extra labelled data; BRAVEn and USR are later).

## Findings

1. **major** — The AV-HuBERT self-training comparison is not matched, yet it carries the "not ahead on result" conclusion and the rebuttal of Sec. 1.
   - Text at fault: Verdict "It is not ahead on result: without a language model it ties AV-HuBERT's single offline round without pre-training at 433 hours (51.0% against 51.7%) and trails it at 30 hours (63.1% against 53.0%) [5], although that labeller used no labelled data beyond the same hours."; M02 "Sec. 1's objection that external recognisers need "a large amount of labeled data" misses this prior." and "Verdict: ahead, by design (Appendix), with no matched accuracy gain."; verdict.json `basis` "at matched hours without LM AV-CPL ties one offline self-training round"; linkedin.txt "Without a language model it ties one offline labelling round by a recogniser trained on the same labelled hours".
   - Evidence: AV-HuBERT App. B.4: the labeller is "the fine-tuned LARGE HuBERT model (A/MFCC→AV, Table 4)", i.e. an audio HuBERT self-supervised on the 1,759 h unlabelled audio with clusters taken from AV-HuBERT features (AV-HuBERT Table 4: 1.5–3.2% ASR WER for that family), then fine-tuned on 30/433 h. Only the student is "w/o pre-training". The AV-CPL labeller is its own seed with no self-supervised stage (seed AVSR 9.7% at 30 h, Sec. 5.4). The students also differ: AV-HuBERT's is S2S with subword units (an internal language model in the decoder), AV-CPL's is greedy CTC on characters; at 433 h AV-HuBERT's unlabelled set is 1,759 h (incl. LRS3), AV-CPL's 1,326 h VoxCeleb2. So the 30 h gap (63.1 vs 53.0) mostly prices labeller quality from self-supervised pre-training, not offline-versus-continuous. The Sec. 1 objection lists three restrictions; (i) is the two-stage self-supervised pipeline, which this labeller depends on, so the prior does not answer the authors' argument.
   - Fix: keep the numbers but state that the offline labeller was a self-supervised audio HuBERT (pre-trained on the 1,759 h, AV-HuBERT clusters) and that the student decoders differ; word the result as "no evidence of a gain over one offline round; the only offline comparison uses a self-supervised labeller, so the in-training design is not isolated". Drop "although that labeller used no labelled data beyond the same hours" or append "but it was pre-trained on the unlabelled audio". Replace "misses this prior" with: "the prior meets the labelled-data objection only by using the self-supervised stage the authors set out to avoid (Sec. 1, item i)". Apply the same change to verdict.json `basis` and linkedin.txt.

2. **minor** — The `ahead` claim is worded wider than the design boundary, and the nearest prior design that the target itself cites is missing from the candidate list.
   - Text at fault: Verdict "none of the 530 earlier lip-reading and audio-visual recognition studies relabels during training"; slots.json M02 note "No prior lip-reading study relabels during training"; linkedin.txt "relabelling during training is new for lip reading".
   - Evidence: Prior AVSR work already regenerates training targets during training with a teacher that tracks the student: RAVEn's momentum teacher (Dec 2022), AV2Vec [9] (excluded in the audit as feature regression) and AV-data2vec (arXiv Feb 2023, prior, absent from the candidates). Ren et al. 2021 ("Learning from the Master", CVPR 2021; wiki cvf-ren21-master-kd), cited by the target in Sec. 2, trains an audio-visual "master" whose outputs "adjust teaching contents adaptively with the evolution of the student", on labelled data only. Li et al. 2019 (also cited in Sec. 2) distils frame posteriors from a fixed audio teacher. None of these produces text pseudo-labels for unlabelled video, so the `ahead` survives on the review's own inclusion rule (text labels, unlabelled video). The headline sentence, though, does not carry that boundary. The design also comes from audio-only SlimIPL/EMA-PL (credited in the review), so this is a first demonstration in VSR/AVSR, not a new mechanism.
   - Fix: Verdict: "none of the 530 … trains on text pseudo-labels regenerated during training for unlabelled video; momentum teachers in prior work (RAVEn, AV2Vec, AV-data2vec) regenerate feature targets during pre-training, and Ren et al. 2021 [new ref] regenerates an audio-visual teacher's outputs on labelled data only". Add Ren 2021 and Li 2019 to the M02 candidates as excluded (labelled-data distillation / fixed teacher) and name Ren 2021 in the Appendix as the closest excluded design. Make the same narrowing in slots.json and linkedin.txt.

3. **minor** — The standing basis calls the language models matched when they are not.
   - Text at fault: verdict.json `basis` "the paper's 45.3% uses a language model and the 23.1% does too".
   - Evidence: RAVEn App. A.4: a 16-block Transformer LM trained on 166M characters (LibriSpeech, LRS2/3, TED-LIUM 3, VoxForge, Common Voice), with a 671M-parameter model. AV-CPL uses a 4-gram trained on LRS3 433 h text (Sec. 4). RAVEn's no-LM result is 24.4%.
   - Fix: "both use a language model, but RAVEn's Transformer LM is trained on external text (166M characters); without one, RAVEn reaches 24.4% against AV-CPL's 51.0%". The standing is unchanged.

4. **minor** — The criticism of "close to the SSL state-of-the-art" partly misreads the authors' comparison set.
   - Text at fault: "its VSR reference, 27.2%, skips RAVEn's 23.1% in Table 3."
   - Evidence: The authors compare with "the SSL state-of-the-art". In their Table 3, 27.2/1.4/1.2 is the best self-supervised-only row (u-HuBERT*), and RAVEn's 23.1% sits in the separate "Self-Supervised + Self-Training" group, so it is not skipped. What the sentence does leave unsaid is that u-HuBERT* "uses extra 452h audio (unlabeled) data" (Table 3, footnote 2), and that the closer comparison for a semi-supervised method is the self-training group, where the best is 23.1%.
   - Fix: "its references, 27.2/1.4/1.2%, are u-HuBERT* with 452 h of extra unlabelled audio (Table 3, note 2) and without a language model; it sets aside the self-training rows, the group closest to its own design, where RAVEn reaches 23.1%".

5. **minor** — The Table 2d mechanism is misstated.
   - Text at fault: "Less audio-visual input during pseudo-labelling helps VSR but hurts ASR and AVSR (Table 2d)".
   - Evidence: Sec. 5.4: as p′m decreases, "the model is trained on more video-only data". The dropout acts on the student's inputs for unlabelled video, not on the labelling.
   - Fix: "More video-only student input on unlabelled video (lower p′m) helps VSR but hurts ASR and AVSR (Table 2d)".

6. **minor** — Ambiguous wording in the 30-hour language-model point. The finding itself is confirmed: Table 4's 56.7% is the 433 h-LM column of H2, and the 30 h LM gives 57.5%.
   - Text at fault: "with the 30-hour model the headline is 57.5%, not 56.7% (Table H2)".
   - Evidence: The 30 h/433 h distinction is the language model, not the acoustic model.
   - Fix: "with the language model trained on the 30 labelled hours the headline is 57.5%, not 56.7% (Table H2)". You could add that the self-supervised rows in Table 4 use no external language model.

7. **minor** — Section reference ambiguity.
   - Text at fault: "sets language-model decoding against u-HuBERT figures without one (Sec. 4.3) [3]".
   - Evidence: The target has no Sec. 4.3; the passage is u-HuBERT's Sec. 4.3 ("without fusing external language models").
   - Fix: "(u-HuBERT, Sec. 4.3) [3]".

8. **minor** — The Appendix dating is off at the window edge.
   - Text at fault: Appendix "prior (before 2023-03) 530, [concurrent] 70"; the audit labels Auto-AVSR (arXiv 2303.14307) concurrent.
   - Evidence: The target's v1 is 2023-09-29, so the ±6-month window opens on 2023-03-29. Auto-AVSR's v1 (2023-03-25) is prior. The month-level cutoff moves the whole of March 2023 into concurrent.
   - Fix: date March 2023 items by day, and move Auto-AVSR to prior (offline labels: prior offline 6 → 7, concurrent 5 → 4). "During training 0" is unchanged.

Count: 8 findings (1 major, 7 minor).
