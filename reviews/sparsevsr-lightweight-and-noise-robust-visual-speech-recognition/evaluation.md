Evaluator: a language model separate from the writer

# Evaluation: SparseVSR (arxiv-2307.04552)

Sources checked: target text (wiki arxiv-2307.04552, v1 of 10 Jul 2023), Auto-AVSR (arxiv-2303.14307), RAVEn (arxiv-2212.06246), SynthVSR (arxiv-2303.17200, arXiv v1 30 Mar 2023, CVPR 2023), USR 2.0 (arxiv-2602.19316, Table 7), MSRS (arxiv-2406.17614, Table 1), the M06 audit, Crossref for all 12 DOIs, and the arXiv API for first-public dates.

What holds up:
- Prior standing. RAVEn's 24.4% (self-training, no LM, 1,759 h) is the best *prior* public-data no-LM LRS3 VSR result. Other prior results are higher: AV-HuBERT 26.9%, VTP 30.7% (with LM), Ma et al. 2022 31.5% (with LM). I found no prior public no-LM result below 19.5%.
- Today. USR 2.0 gets 17.6% (Huge model, 656 h labelled plus 2,649 h unlabelled public video, no LM; arXiv 2602.19316, Table 7). It is ICLR 2026 per the arXiv comment.
- Auto-AVSR's 20.5%. The figure is not in the Auto-AVSR paper. That paper decodes its visual-only models with a language model (Sec. 3) and reports only 19.1% at 3,448 h (Tables 2 and 4). The review's statement is correct. The same group's MSRS paper repeats 20.5% for Auto-AVSR (Table 1), which suggests a no-LM decode the group never published.
- M06 ahead. The counts add up: 0 of 369 prior studies prune a sentence-level lip reader, and the 369 split into 366 none, 1 pruning, 1 distillation and 1 quantisation. I ran my own whole-collection search for pruning terms in lip-reading texts and found no counterexample. The only hits were Zhou et al. 2022 (wake-word, already cited), its MISP2021 follow-up that cites it, a survey, Zhang & Lu 2023 (GhostNet, mention only) and PixelRNN (concurrent, no pruning).
- Numbers and quotes. These all match the paper: 19.5, 20.3, 19.6/127.3 M, 38.26 vs 39.30, 14.7 at GN level 5, 0.1–0.7 margins, 1,321 utterances, 96x96 grey crop, 3,068 h, "probably", "huge computational cost", "set the first sparse model benchmark in VSR", and "computationally and memory efficient".
- Citations. All DOIs match their titles. Venues, years and pages are right.

## Findings

1. **Major. The standing at publication is wrong once concurrent work is included.**
   - Text at fault (Verdict sentence 1): "At publication, 19.5% WER on LRS3 visual-only without a language model was the best result trained on public data". The same claim is in verdict.json `short`: "Best public-data lip-reading result without a language model in 2023 (19.5% vs 24.4% WER)".
   - Evidence: the [concurrent] SynthVSR (Liu, …, Ma, Petridis, Pantic, Fuegen; arXiv 2303.17200 v1, 30 Mar 2023, CVPR 2023) appeared 3.3 months earlier. It reports LRS3 VSR on public data only (Table 2):
     - 18.2% without an LM (Conformer-LARGE, 3,068 h labelled plus 3,652 h synthetic);
     - 19.4% without an LM even for its BASE model;
     - 16.9% with an LM.
   - SynthVSR uses the same 3,068 h recipe and shares three authors with the target. The review never cites it. 19.5% was the best against *prior* work only; it was not the best result "at publication" or "in 2023".
   - Fix:
     - Reword sentence 1: "At publication, 19.5% beat the best prior public-data result without a language model, RAVEn's 24.4% [2], but the [concurrent] SynthVSR from overlapping authors already reported 18.2% without a language model (16.9% with one) on the same 3,068 h plus 3,652 h of synthetic video [new ref]; today [later] USR 2.0 reaches 17.6% [4]."
     - Add SynthVSR to the references with the [concurrent] label and to `standing.basis`.
     - Rewrite `short`, for example: "Beat the best prior public-data lip-reading result without a language model (19.5% vs 24.4% WER) and first pruned a sentence-level lip reader; gains also reflect extra training."
     - Keep `at_publication` as "new best" only if the field is defined against prior work. Otherwise say it was matched or beaten by concurrent work.

2. **Major. The training-epochs confound is right in direction, but the review asks what the paper already states and leaves out the paper's closest dense control.**
   - Text at fault:
     - Question 1: "How many pruning rounds, and how many training epochs in total, does each sparsity level in Table 2 receive?"
     - Claims section: "no dense model is retrained on the same schedule".
     - Verdict: "extra 50-epoch training rounds that no dense control received".
   - Evidence:
     - Sec. 2.2.3 states "we perform r = 10 rounds with a weight drop of 10% every time", and Sec. 3.3 states 50 epochs per round. So the 10% model gets 50 extra epochs and the 50% model 250 extra epochs on top of the dense 75 (own arithmetic).
     - Sec. 4.3 trains the dense BASE-L "for additional 75 epochs" of 8-bit quantisation-aware training, and it stays at 20.3% (Table 2). This is extra dense training with no gain. It is not a reset-schedule retrain, so the confound stays open, but the review must name it.
     - Table 1 supports the confound and the review should use it. At 10% sparsity, one-shot LTH (rewound to θ0, so no training beyond a dense-length run) gives 39.11% against dense 39.30%. LRR (continue from θT with the learning rate reset) gives 37.40%. The gain appears only where training continues.
   - Fix:
     - Replace Question 1 with: "Did a dense model retrained for 50 or 250 extra epochs with the same learning-rate reset improve as the 10% and 50% sparse models did?"
     - In the claims bullet, quantify the extra training <!--calc--> and cite the Table 1 LTH vs LRR contrast.
     - Add: "the only extra-trained dense model, 75 epochs of quantisation-aware training, did not improve (20.3%), but it used no learning-rate reset and was not tested under noise."

3. **Minor. M06 ahead is given the wrong rule.**
   - Text at fault: "Verdict: ahead, as a first demonstration."
   - Evidence: pruning a sentence-level lip reader is a design difference, which is rule (a): 0 of 369 prior studies with the deciding prior [6] read. It is not a capability that no system had shown at any accuracy, which is what rule (c) covers.
   - Fix: "Verdict: ahead by design: none of the 369 earlier lip-video recognisers prunes a sentence-level model (Appendix)."

4. **Minor. The repetition claim is overstated.**
   - Text at fault (Verdict): "pruning beats its own label-matched dense model at two model sizes and two data scales".
   - Evidence: there are two configurations, not a 2x2 design. BASE-S was tested only on LRS3 (438 h; Table 1 and the top of Table 2), and BASE-L only on 3,068 h.
   - Fix: "in two configurations (small model on LRS3, large model on 3,068 h)".

5. **Minor. The M06 state-of-the-art line is internally inconsistent and leaves out a deciding condition.**
   - Text at fault: "the paper's own 50% sparse model (19.6% at 127.3 M nonzero parameters) is still the lowest sparse result on LRS3; the [later] same-group MSRS (2024) reaches 23.2% at 39.7% sparsity and 151 M parameters [8], so the lead is 3.6 points today".
   - Evidence: the target's own 10% sparse model (19.5%) is lower than 19.6%. MSRS trains from random initialisation (Table 1, θ0 = Random) on the same 3,068 h, while the target prunes a trained dense model whose front-end was pretrained. The two results differ by initialisation.
   - Fix: "the paper's sparse models (19.5% at 10%, 19.6% at 50% sparsity) remain the lowest sparse LRS3 results; the [later] MSRS reaches 23.2% at 39.7% sparsity when trained from scratch on the same 3,068 h [8]". Make the same change in the table cell and in slots.json `sota`.

6. **Minor. Burchi & Timofte [11] has the wrong chronology label.**
   - Text at fault: "[concurrent] … ([[11]](#ref-11)…)" in the M06 section, and "[concurrent]" in reference 11.
   - Evidence: arXiv 2301.01456 v1 is dated 4 Jan 2023 (it also appeared at WACV 2023 in January). That is more than six months before 10 Jul 2023, so the work is prior. The audit window "prior before 2023-01" uses month granularity and lets this through.
   - Fix: label [11] as prior, and state the Appendix window as "prior before 10 Jan 2023". The design counts do not change, because [11] is a from-scratch design.

Count: 6 findings (2 major, 4 minor).
