Evaluator: a language model separate from the writer

# Evaluation: learning-the-relative-dynamic-features-for-word-level-lipreading

Target: Li et al., Sensors 22(10), 3732, received 8 Apr 2022, published 13 May 2022 (PMC9147953; wiki pids doi-10.3390-s22103732, pmc-9147953-reldyn-lipread, pmc-9147953-reldyn). The wiki source text is the article itself (JATS, tables 1-9 present). Not an arXiv paper; the work dir has no linkedin.txt (checked).

Checks that passed: every target number used (88.52 / 58.17; Tables 3-8 values; 80.66; 1.46-point sampling range; 2.4-point LRW-1000 claim; "is not ideal", "focus is completely different", "about 8%", 26 references, no LRW-1000 ablation, unnamed Fig. 7/8 baseline) matches the text. Feng et al. 85.0 / 48.0 without and 88.4 / 55.7 with word boundaries confirmed. SyncVSR 93.2 ± 0.1 / 95.0 ± 0.0 on LRW (with boundaries the second), 58.2 on CAS-VSR-W1K with audio, Interspeech 2024 pp. 867-871 confirmed. SwinLip 59.41% on LRW-1000 with word boundaries, no audio (Table 10), confirmed as the best LRW-1000 figure in the collection. SpotFast (spot pathway over the word window plus fast pathway over all frames, 84.4%) and Ma et al. 2021 (two visual encoders kept separate for "two different sampling rates", concatenated and fine-tuned on LRW) both confirmed as two-rate precedents. All DOIs match their titles, venues and pages (Crossref: CE-TSM LNCS 474-482; Haq IEEE Access 10, 53481-53489; SyncVSR; SwinLip Neurocomputing 639, 130289; SpotFast CCIS 554-561; Stafylakis CVIU 176-177, 22-32; Xiao FG 2020 364-370; target). Rendered body about 6,860 characters; no banned or pipeline words before the Appendix; `short` has no slot codes.

## Findings

1. **major — a concurrent, matched and much stronger result is missing from the standing.**
   Text at fault: Verdict sentence 1 "were level with the best"; `short` "Level with the best word-level lip readers of 2022"; M06 "Verdict: standard; the result is level with single-stream systems of its year, not ahead of them."; Appendix "[concurrent]: 9".
   Evidence: Ma, Wang, Petridis, Shen, Pantic, "Training Strategies for Improved Lip-reading", ICASSP 2022, pp. 8472-8476 (in the wiki as arxiv-2209.01383; the ICASSP paper appeared in May 2022, the same month as the target; the arXiv copy in Sept 2022, still inside the ±6-month window either way). Its Table 3 reports a single ResNet-18 + DC-TCN trained from scratch on LRW, video only, at 90.4% without and 92.1% with word-boundary indicators (92.8% single model with self-distillation, 93.4% ensemble). SyncVSR Table 1 lists the same 90.4 / 92.1. That is the same task, data, split, metric and boundary input as the target's 88.52%, 3.6 points higher<!--calc-->. Koumparoulis et al. (ICASSP 2022, 89.5% without boundaries) and NetVLAD (ICMI 2022, 89.4%) are further concurrent single-stream results above the target, listed in SyncVSR Table 1. The study is absent from the 100-study dated population, so the concurrent count (9) is also incomplete.
   Fix: keep "level with the best" for priors only and add a concurrent clause, e.g. "...level with the best earlier result; a [concurrent] single-stream model with the same boundary input reached 92.1% on LRW [n]". Change `short` to "Level with the best earlier word-level lip readers (88.52% LRW, 58.17% LRW-1000) but 3.6 points behind a concurrent single-stream model..." and the M06 closing sentence to "level with earlier single-stream systems and behind a concurrent one". Add Ma et al. 2022 to the references as [concurrent] and to the dated population (concurrent 10, one visual stream), and use it in "What the field needs next" item 1 as the single-stream arm.

2. **minor — one of the two-rate precedents already scored above the target, and the review leaves this out.**
   Text at fault: "a contrastive pre-training model kept two visual encoders at 'two different sampling rates' before LRW fine-tuning [8]".
   Evidence: arxiv-2104.05418 Table 1: ResNet18 pretrained on Kinetics-AV-240K, fine-tuned on LRW, 89.2% top-1 (83.7% with K-AV-15K). It was public in April 2021, so it is prior. Its conditions differ (self-supervised pretraining on extra video, no word-boundary input stated), so it is not a matched standing anchor. It does show that a two-rate visual front end had passed 88.52% on LRW before the target.
   Fix: add "and reached 89.2% on LRW after self-supervised pretraining on 240k unlabelled clips, without boundary input [8]" to that sentence, and add one clause to the standing basis.

3. **minor — the CE-TSM figure is second-hand with unknown conditions, yet the standing uses it as if it were matched.**
   Text at fault: verdict.json `standing.prior_best` "...the same authors' CE-TSM listed at 88.6% / 57.8%" under the task "word-boundary input at test"; Claims bullet "Against the 57.8% listed for CE-TSM [4] the margin is 0.37 points".
   Evidence: Haq et al. Sec. V.B.2 gives "76.1%, 88.6% and 57.8% accuracy in DMCLR, LRW, and LRW-1000". DMCLR is Haq's own new dataset, so at least the 76.1% comes from Haq's own run of CE-TSM. It is therefore unclear whether the LRW and LRW-1000 figures were quoted from the CCBR paper or re-run by Haq, and Haq does not say whether word boundaries were used. Citing a second-hand figure is acceptable, and "is listed at ... by [concurrent] work" is the right attribution. It cannot, however, sit in a matched `prior_best` or carry a 0.37-point margin without its conditions. The point the review misses is stronger than the numbers: the CCBR abstract (Springer page) says CE-TSM inserts a "TSM-SE module" into the residual blocks of the front end. That is the TSM + SE residual block the target uses (Sec. 2.1, Fig. 3) without citing it.
   Fix: move CE-TSM out of `prior_best` into the basis as "listed at 88.6 / 57.8 by Haq et al., boundary use not stated". Reword the claims bullet to "...listed at 57.8% by [4], with its boundary use not stated". Add to the M06 section or the Questions that the target's SE-TSM residual block is the module of the uncited CE-TSM paper.

4. **minor — the M06 count misclassifies one study.**
   Text at fault: "6 of 41 earlier LRW / LRW-1000 decoders ran two visual streams"; "The six earlier two-stream decoders paired frames with optical flow [9], [10]"; table "35 of 41"; Appendix "two visual streams 6 of 41 [9] ...".
   Evidence: Stafylakis et al. 2018 Sec. 6.3 stacks the two optical-flow channels with the grayscale frame as one 3 × 112 × 112 input to a single ResNet-18 ("together with the (grayscale) frame (i.e. 3 × 112 × 112 input tensor size)"). That is one network with extra input channels, not a parallel stream, and the final model drops optical flow altogether. Under the review's own rule ("number of parallel visual streams its own decoder runs") it counts as one stream. The other five are right: Weng and Kitani, I3D frame + flow; Wang, 2D + 3D branches; Xiao, deformation-flow stream; SpotFast and Ma 2021, two rates.
   Fix: 5 of 41 two-stream, 36 of 41 one stream. Describe [9] as "stacked flow with frames in one network", or drop it from the two-stream list. Update slots.json (`matched` 36), extra.json and the audit `design_counts_<slug>`. The verdict (standard) does not change.

5. **minor — wrong year for SwinLip.**
   Text at fault: M06 "on LRW-1000 with boundary input and video only, 59.41% (2024) [6]".
   Evidence: SwinLip was first public online in April 2025 (Crossref created 2025-04-26; arXiv 2505.04394 in May 2025; Neurocomputing 639, July 2025). Only the manuscript submission date is November 2024. The reference itself says 2025.
   Fix: "(2025)".

6. **minor — wrong location, and an internal inconsistency missed, for the stream design.**
   Text at fault: "The paper adds a low-capacity stream on dense frames to a high-capacity stream on sparse frames (Table 1)."
   Evidence: Table 1 lists only the convolution type per component (3D / 2D) and says nothing about capacity or frame rate. Sec. 2.1 and Sec. 2.4.1 support the review's description (fast channel shallow, sampled every frame). The Conclusions say the opposite: "We used a larger sampling interval and a CNN stream with a lower channel capacity to capture the dynamic temporal information ... we used a smaller sampling interval and a CNN stream with a larger channel capacity". The paper therefore contradicts itself on which stream sees which frame rate.
   Fix: cite "(Sec. 2.1; Sec. 2.4.1)", and add one bullet under "Where the claims outrun the evidence" saying that Sec. 4 swaps the capacity and sampling assignment of the two streams.

7. **minor — the single-stream range is selective.**
   Text at fault: Verdict "its single-stream rows reach only 83.14% to 84.14% (Tables 3-4)"; Claims "the single-stream rows sit 4.26 to 5.26 points below".
   Evidence: Tables 3-4 also contain single-stream rows at 80.34%, 80.92% and 75.06%. The stated range covers only the 3D-ResNet rows and the best 2D row.
   Fix: "its best single-stream row reaches 84.14% (Table 4)". In the Claims bullet: "the best single-stream row sits 4.26 points below the 88.4% of that recipe".

8. **minor — an inference is stated as fact.**
   Text at fault: "The 'about 8%' gain is measured from the unadapted 3D SlowFast port (80.66%, Table 5)".
   Evidence: the paper never names the base of the "about 8%". From the full-3D LSF, 80.66 → 88.52 is 7.86 points; from the plain full-2D ResNet-18, 80.34 (Table 3) → 88.42 (Table 5) is 8.08 points<!--calc-->. Both fit.
   Fix: "The 'about 8%' gain matches the step from the unadapted 3D SlowFast port (80.66%, Table 5) or from a plain 2D ResNet-18 (80.34%, Table 3); either base is weaker than the authors' own 3D ResNet-18 (83.14%)."

9. **minor — the count is rendered twice in the table.**
   Text at fault: M06 row "One visual stream over the lip frames (35 of 41 earlier LRW / LRW-1000 decoders) (35)".
   Evidence: slots.json `field` already contains the count, and the renderer appends `(matched)` again.
   Fix: set `field` to "One visual stream over the lip frames" and let the renderer add the count. With finding 4 applied, the count becomes 36, with the denominator 41 given in the Appendix.

Count: 9 findings (1 major, 8 minor).
