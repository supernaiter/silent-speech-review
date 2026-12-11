Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arxiv-2510-22961-sfmavsr (arXiv:2510.22961; v1 27 Oct 2025, v2 27 Feb 2026). Sources checked: the target text in both collection folders (both are v2; the writer recorded a v1 comparison of Tables 1-2 with the v1 SHA-256 in extra.json), and the comparators' source text for USR 2.0 (arxiv-2602.19316), MMS-LLaMA (arxiv-2503.11315), Whisper-Flamingo (arxiv-2406.10082), Llama-AVSR (arxiv-2409.12319), Makino et al. (arxiv-1911.04890), DoubleHelix (arxiv-2607.29112) and Zero-AVSR (arxiv-2503.06273, checked as a counterexample). DOIs were checked against Crossref. check_review.py was rerun read-only and gave 0 FAIL, 1 WARN (11 papers read against a budget of 8), body 6,841 characters.

Consistency check: origin/main of silent-speech-review (f0cb7e9, after a fetch) does not yet contain the Omni-AVSR or USR 2.0 ("Pay Attention to CTC") reviews. I compared against their finished work directories instead (omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models/, pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition/).

## Findings

1. **Major. The M03 verdict contradicts the Omni-AVSR review, and "by result on matched hours" is not a matched condition.**
   Text: "Verdict: ahead, by design and by result on matched hours for ASR and AVSR." and Verdict "The component that earns this ... (M03), is ahead: none of the five earlier one-model designs decodes with an LLM".
   Evidence: the Omni-AVSR review judges the same design, one LoRA-adapted LLM for audio, video and audio-visual input, as **standard**. It uses the same five priors (Makino, u-HuBERT, AV-CPL, Burchi, USR) and reasons that "each half has an earlier design in its own component ... so neither is ahead by design". The two targets are concurrent (Oct and Nov 2025), so neither can count as the other's prior, and their prior sets are identical. Two published reviews would then give opposite verdicts on one design. On "by result": the review itself says the lead "is not matched on pre-trained models". UASR-LLM adds WavLM-large and Qwen 2.5-7B, and its DistillAV visual encoder is distilled from speech foundation models, while USR has none of these. Rule (b) needs a matched task and condition, so equal audio-visual hours are not enough.
   Fix: choose one boundary and apply it to both reviews. If the component is "one model for three inputs decoded by an LLM" (0 of 560 prior, Appendix), M03 is ahead by design here, and the Omni-AVSR review should also move to ahead by design, because a concurrent work cannot take the verdict away. Otherwise both stay standard. In either case, drop "by result on matched hours". Write "ahead by design; at equal audio-visual hours, but with an extra pre-trained speech model and LLM, it leads USR Large on all three tasks".

2. **Major. "and it still is" / "still leads" overstates the standing today.**
   Text: Verdict sentence 1 "and it still is: the [concurrent] USR 2.0 reaches 21.5/1.3/1.0% at those hours". verdict.json `standing.today` "unchanged". `short` "and still today". linkedin.txt "so the result still leads".
   Evidence: on VSR the gap to USR 2.0 is 21.4 against 21.5, 0.1 point<!--calc-->. USR 2.0 reports a seed SD of 0.5 to 0.7 VSR points for Base (USR 2.0 Table 13), and UASR-LLM reports no repeated runs. The review's own M12 logic for USR 2.0 calls a 0.1-point lead a tie. At 30 labelled hours, the concurrent USR 2.0 Large gives 23.7/2.3/2.2 (USR 2.0 Table 2) against UASR-LLM-L's 25.3/2.5/1.9 (target Table I). USR 2.0 is therefore ahead on VSR and ASR there. The M03 section omits this when it writes "The lead repeats ... for VSR at 30 h (25.3 against 26.9%)". Separately, the one-model USR 2.0 Huge reaches 17.6/0.9/0.8, but with 656 labelled hours, which is a different condition.
   Fix: "... and today it is level with the [concurrent] USR 2.0 on VSR (21.5%) and ahead on ASR and AVSR (1.3/1.0%) at 433 labelled hours. At 30 labelled hours USR 2.0 leads on VSR (23.7 against 25.3%) and ASR (2.3 against 2.5%)." Apply the same change to `standing.today`, `short` and linkedin.txt.

3. **Major. The Makino et al. inconsistency is wrong.**
   Text: "Table II marks Makino et al. as not shared, but that RNN-T was trained 'by randomly dropping out a modality at the sentence level' [6]." The third question also asks "why is Makino et al. marked as not shared?"
   Evidence: the Table II row (33.6/4.8/4.5) comes from separate systems. Makino et al. report "a 33.6% word error rate training for video-only training and testing, and 4.5% for a combined A/V system". With modality dropout, the shared AV model reaches only 50.3% on video ("almost as well as the visual-only system"). The ✗ is therefore correct for the numbers the target lists. Makino still counts as a one-model design in M03, because the dropout experiment exists.
   Fix: delete the bullet and that part of the question. Optionally write that Table II lists Makino's modality-specific systems, while its dropout-trained shared model reached 50.3% VSR.

4. **Minor. The "w/o LLM" comparison does not use equal hours.**
   Text: "without the LLM the encoder trails USR Base at equal hours (28.0 against 26.5% VSR, Tables II and V)". Also "a 6-layer decoder in its place gives 28.0/2.6/1.7% at 433 h (Table V), behind USR Base's 26.5/1.6/1.3%".
   Evidence: the Table V ablations use the B* configuration, with the visual encoder pre-trained on 1,759 h and visual injection pretraining on 433 h. The Table V full-model row 23.9/0.86/0.78 equals the UASR-LLM-B* row of Table II and the 433 h VIPT row of Table IV. USR Base used 1,759 h throughout.
   Fix: "at 433 labelled hours, with visual-injection pre-training on 433 h only".

5. **Minor. The shared-vs-separate bullet is selective and does not credit the authors' own statement.**
   Text: "Shared and separate models are called 'comparable' (Sec. IV-E2), yet at 433 h separate models give 0.76 against 0.86% ASR and 32.8 against 37.0% noisy ASR".
   Evidence: in the same paragraph the authors state that "training separate models leads to better ASR performance but worse VSR performance". At 433 h, sharing also wins AVSR (0.78 against 0.91%) and noisy AVSR (2.6 against 2.9%) (Table V).
   Fix: credit the authors' ASR concession first. Then say what the review adds: "comparable" hides a 4.2-point noisy-ASR loss, while sharing gains 0.13 points on clean AVSR.

6. **Minor. The ASR comparators are not like-for-like with the claim they test.**
   Text: "its 0.84% ASR trails Llama-AVSR's 0.81% (Table II) and fine-tuned Whisper-Large's 0.68% [4]". The Verdict repeats "0.84% against Llama-AVSR's 0.81%".
   Evidence: the authors' claim is scoped to "comparable amounts of audio-visual data". Whisper-Large was pre-trained on 680,000 h (Whisper-Flamingo table), so it is outside that scope. Llama-AVSR's own paper reports 0.79% ASR at 1,756 h ("ASR (0.79%) and AVSR (0.77%)"), not the 0.81% the target lists.
   Fix: "trails Llama-AVSR's 0.79% (0.81% as listed in Table II)". Either drop Whisper-Large or label it "with 680,000 h of weakly labelled audio".

7. **Minor. The authors' own hedge at 1,759 h is not credited.**
   Text: "Claimed superiority fails on ASR with 1,759 labelled hours".
   Evidence: in Sec. IV-B the authors write "rivaling or surpassing state-of-the-art methods" for the 1,759 h results and concede that VSR "still lag[s] behind LP-Conformer". The overreach is only in the Sec. I/abstract "consistently outperforms" sentence.
   Fix: "Sec. IV-B hedges ('rivaling or surpassing'), but the introduction's 'consistently outperforms ... comparable amounts' fails on ASR at 1,759 h".

8. **Minor. The MMS-LLaMA margin carries no condition in the Verdict.**
   Text: "the omitted MMS-LLaMA (0.72% AVSR [5]) leaves a 0.03-point margin". The preceding numbers are 433 h results (0.80%), so a reader cannot work out which UASR value gives 0.03.
   Fix: "MMS-LLaMA's 0.72% at 1,759 labelled hours [5] is 0.03 points behind UASR-LLM-L's 0.69%". Apply the same wording in linkedin.txt.

9. **Minor. Wrong location.**
   Text: "efficiency being left to future work (Sec. III-A3)".
   Evidence: Sec. III-A3 holds the "does not employ frame reduction" statement. The future-work sentence ("dynamic pooling of adjacent audio-visual representations to reduce input tokens") is in Sec. V.
   Fix: "(Sec. III-A3; future work, Sec. V)".

10. **Minor. "Lip" wording contradicts the paper's input.**
    Text: slots M06 choice "Gated cross-attention to lip features before every frozen speech-model block". linkedin.txt "with lip-video injection".
    Evidence: "We used the facial images provided in the original datasets without cropping to the lip region-of-interest". The M05 cell itself says "No lip crop".
    Fix: "face-video features" and "face-video injection".

## Checks that passed
- Standing at publication: USR Large 22.3/1.2/1.1 at 1,759 h unlabelled and 433 h labelled is the best prior one-model result under that condition (u-HuBERT 29.1/1.5/1.3 is weaker). The best prior separate-model result at the same hours (Llama-AVSR 25.3/1.1/0.95) is also weaker. The v1 values equal v2 for Tables 1-2, per the writer's v1 comparison.
- Arithmetic is correct: 27% relative (0.33/1.2 and 0.30/1.1), 4% VSR (0.9/22.3), 0.10 and 0.03 AVSR margins, 4.2 noisy-ASR points.
- Chronology is correct: USR 2.0 (arXiv 2026-02) and Omni-AVSR (2025-11) are concurrent, and DoubleHelix (2026-07) is later. DoubleHelix's 0.68% is confirmed at its source.
- Counterexample hunt for M03: Zero-AVSR (prior, LLM) evaluates audio-only and audio-visual input but not video-only. SynesLM is not lip reading. I found no prior one-model, three-input, LLM-decoded design.
- All nine DOIs resolve to the stated titles, venues and years. The Omni-AVSR ICASSP 2026 DOI is registered (pp. 17772-17776).
- English only. No pipeline words appear before the Appendix ("prep" occurs only inside the reference title "preprint"). `short` has no slot codes. No M12 section.
- USR 2.0 numbers (21.5/1.3/1.0) and Omni-AVSR numbers (26.8/1.2/1.0) agree with the sibling reviews. The prior-population difference (560 here, 564 in Omni-AVSR) follows from the one-month later cutoff.
- linkedin.txt otherwise matches the review. It inherits findings 2, 8 and 10.

Count: 10 findings (3 major, 7 minor).
