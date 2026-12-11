Evaluator: a language model separate from the writer

# Evaluation: Router-Gated Cross-Modal Feature Fusion (arXiv:2508.18734)

Sources checked: target text (wiki arxiv-2508.18734, v1 26 Aug 2025, Tables I-III, Sec. III-IV); UADF (arxiv-2402.05457, Table 6, App. A.4); Whisper-Flamingo (arxiv-2406.10082 v3, Table 3, Table A2, Sec. 3.3, 8.2); Shi et al. 2022 (arxiv-2201.01763, Tables 2, 5, 6, Sec. 3.1-3.2); CMA (arxiv-2407.03563, Table 1); MoHAVE (arxiv-2502.10447, Tables 2, 3, 5, Sec. 5.1); AVUR-LLM (arxiv-2603.03811, Tables 2-3, Sec. 3.1); the M06 audit decisions; arXiv abstract pages for 2502.10447 and 2407.03563; Crossref for all six DOIs. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,839 characters.

The standing label "below the best" is correct. The numbers behind it are not the best prior ones, and the Base-size comparison is missing.

## Findings

1. **Major: the best prior result at 0 dB MUSAN babble is misidentified.**
   Text: "compares with 4.6% for UADF [2] and 5.8% for Whisper-Flamingo Large [3]" (Verdict, M06 State of the art, verdict.json `prior_best`, `short`, linkedin.txt).
   Evidence: the review read Whisper-Flamingo Table A2 but missed two things in it. (a) The same table lists CMA at 4.0% for Babble (MUSAN) at 0 dB on LRS3 433 h. CMA's own Table 1 (arXiv:2407.03563, v1 July 2024, so prior) gives 4.0% with noise-augmented pre-training. The same CMA table gives UniVPM (ACL 2023) 4.0% at 0 dB babble. (b) Whisper-Flamingo Large reaches 5.0% with beam 15. The 5.8% figure is beam 1. MoHAVE-LARGE gives 4.1% at 0 dB MUSAN babble, and its hard-routing variant 3.8% (MoHAVE Table 5; see finding 3 for why this counts as prior). UADF's own Table 6 also shows MSRL at 4.5%, which is below UADF's 4.6%. UADF's 4.6% is late fusion with a separate lip-reading model, and its β is set per test SNR (App. A.4), so the test condition is known at inference.
   Fix: give the best prior as CMA 4.0% [Kim et al., Interspeech 2024 / arXiv:2407.03563] (Large, noise-pretrained, 433 h). Optionally add MoHAVE-LARGE 4.1% / 3.8%. The ratio then becomes 12.30/4.0 ≈ 3.1 times <!--calc-->, not 2.7. Either drop UADF as the anchor or state its SNR-dependent β. Write "5.0% (beam 15)" for Whisper-Flamingo Large or drop it. Update `standing.prior_best`, `basis`, the M06 SOTA line and `short`.

2. **Major: a Base-size comparator at 433 h exists, and its absence leaves "part of the gap is model size" unsupported.**
   Text: "The paper's best cell is about 2.7 times the best earlier value; part of the gap is model size." Also the 30-hour Shi comparator used for the 433-hour average.
   Evidence: MoHAVE Table 5 (LRS3 433 h, MUSAN babble/music/natural, AV-HuBERT-BASE encoder) reports AV-HuBERT-BASE at 6.1% for 0 dB babble and MoHAVE-BASE at 5.3%. The target's Base baseline is 14.11% and the router model 12.68% (Table I). Over the target's ten conditions, AV-HuBERT-BASE in MoHAVE averages (2.1 + 2.7 + 3.8 + 6.1 + 2.5 + 2.8 + 3.8 + 2.3 + 2.8 + 4.0)/10 = 3.29% <!--calc-->, using C-WER 2.1 from MoHAVE Table 2. The target averages 7.18%. MoHAVE's encoder was pre-trained with noise (Sec. 5.1) and the target's with clean audio. Shi et al. measured a noisy-pretraining gain of about 16% on N-WER (Table 3), far too small to explain a factor of two. So at matched size the gap is still more than twice.
   Fix: in the Verdict and M06, add "with the same Base encoder at 433 h, AV-HuBERT-BASE reached 6.1% at 0 dB MUSAN babble and 3.29% over the ten conditions [MoHAVE] (noise-augmented pre-training)". Delete "part of the gap is model size" or bound it with these numbers. Add MoHAVE Table 5 to notes.json.

3. **Major: MoHAVE is prior, not [concurrent], and the month-level dating misplaces February 2025.**
   Text: "the [concurrent] MoHAVE also routes tokens between modalities [8]"; Appendix "prior before 2025-02, [concurrent] 2025-02 to 2026-02"; "1 of 34 [concurrent] ([8])"; reference 8 "[Concurrent]".
   Evidence: arXiv lists 2502.10447 v1 as submitted 11 Feb 2025. The target's v1 is dated 26 Aug 2025, 6.5 months later, so MoHAVE falls outside the ±6-month window. The bins treat all of 2025-02 as concurrent. Other February 2025 entries (2502.01547, 2502.01709 = the target's ref [6], 2502.05766) need exact-date checks too.
   Fix: date by day. Move MoHAVE to prior, which makes the M06 count 19 of 192 (10 neural), and relabel ref 8. Note that a token-level inter-modal router on noisy LRS3 already existed before the target. This strengthens the `standard` verdict. Re-bin the other Feb-2025 items.

4. **Major: the claim that no ablation isolates the router from gated cross-attention is too strong.**
   Text: "No ablation isolates the router from gated cross-attention (Table III)" (Verdict, `position`, linkedin.txt); M06 slot note "no gated cross-attention control without the router".
   Evidence: in Table II the Whisper-Flamingo baseline already has gated cross-attention with a scalar tanh gate (Sec. I, Sec. IV-A: the score gate is inserted "after the tanh gating module"). The "Ours" row adds only the router's local gate, and the average falls from 4.49% to 3.85%. That comparison is router-on-GCA vs GCA alone. What is missing is such a row for AV-HuBERT. For Whisper-Flamingo, the open questions are whether the baseline received the same 20K-step fine-tuning (the review already asks this) and the extra router pre-training.
   Fix: "On AV-HuBERT no row keeps gated cross-attention with a constant local gate (Table III); on Whisper-Flamingo the router adds 0.64 points over the existing gate (Table II), but whether the baseline got the same 20K-step fine-tuning is unstated." Update the Verdict, slot note, `position` and LinkedIn.

5. **Minor: the M12 "undoes" argument uses a cross-protocol comparator and misses the paper's own stronger evidence.**
   Text: "This undoes 'outperforming AV-HuBERT on LRS3' (Sec. V): the router model (7.18%) beats a reproduction 31% worse than the published Base."
   Evidence: 8.60/6.57 = 1.31 is arithmetically right. But Shi mixes noise with probability 0.25 at 0 dB (Sec. 3.1), the target uses a fixed set fully corrupted at 0 dB, and the test noise files differ. Internal evidence that is independent of noise files is missing. The target's own 30-hour models (Table III: baseline 7.77%, router 6.67%) beat its 433-hour models (Table I: 8.60%, 7.18%), so 14 times more labels gave higher WER. The noise-fine-tuned 433-hour baseline's clean WER, 5.47%, is also above Shi's 30-hour Base 4.2% (Table 6), and the clean cell involves no noise files.
   Fix: lead with the 30 h vs 433 h inversion and the clean cell. Add the MoHAVE 433 h Base average (finding 2). Keep the Shi 30-hour figure as support and say that noise files and mixing differ.

6. **Minor: the pre-training of the Large reference is not stated.**
   Text: "Large at 433 hours averages 2.32% (Table 5)".
   Evidence: 2.32% is the noise-pretrained Large. The clean-pretrained Large, which matches the target's clean-pretrained encoder, averages 2.59% <!--calc--> (Shi Table 5, PT: Clean column).
   Fix: "2.59% with clean pre-training (2.32% with noisy pre-training)".

7. **Minor: the router's temporal resolution is overstated.**
   Text: "the router sees 16 visual frames per 3.2 s clip (p. 4), one per 0.2 s before interpolation".
   Evidence: visual frames are cut into 2×16×16 patches (Sec. IV-A), so the visual latent has 8 temporal positions per clip, one per 0.4 s <!--calc-->.
   Fix: "one score per 0.4 s (2-frame tubelets) before interpolation". This strengthens the point.

8. **Minor: the clean-vs-average inference in Table III mixes models.**
   Text: "the clean gain (6.02% to 4.28%, 29%) exceeds the average gain (7.77% to 6.67%, 14%), which points to added visual capacity rather than noise awareness".
   Evidence: per the Table III caption, the clean column comes from models fine-tuned and tested on clean data, and the noise columns from noise-fine-tuned models. The "avg" mixes the two.
   Fix: say that the clean column is a different, clean-fine-tuned model, and word the conclusion as an inference ("suggests").

9. **Minor: the conditions behind the "today" value need a caveat.**
   Text: "1.70% WER at 433 hours from an LLM-based system with visual-unit refinement (2026) [5]".
   Evidence: AVUR-LLM uses Whisper Medium and LLaMA2-7B (Sec. 3.1). It says it uses MUSAN babble "as in [12]", but its Table 2 comparators are the LRS3-babble values (AV-HuBERT 5.8, Whisper-Flamingo 6.3, CMA 4.4), so its noise file is not the one used in the MUSAN-babble rows above.
   Fix: add "(Whisper Medium + 7B LLM; babble construction as Whisper-Flamingo)".

10. **Minor: the M06 count wording blurs reliability signals and learned weights.**
    Text: "173 of 191 earlier AVSR decoders fuse without a reliability signal that varies within the utterance".
    Evidence: the 18 include learned per-step attention or gates without an explicit reliability estimate (arxiv-1811.05250 modality attention; arxiv-2001.01656 per-frame gates). The 173 also count every decoder with no keyword match as lacking the design. The Appendix says this, the body does not.
    Fix: "weights that vary within the utterance (learned or reliability-driven)". In the body add "by keyword-bounded classification", or keep that qualifier in the Appendix and use "at least 18".

11. **Minor: linkedin.txt carries findings 1, 3 and 4 and adds one mischaracterisation.**
    Text: "cross-modal prediction agreement from a frozen model built for deepfake detection".
    Evidence: the authors retrain the AVFF architecture on LRS3 from MARLIN and AudioMAE checkpoints (Sec. IV-A "Pretraining"). The model they use was not built for deepfake detection. The review says it correctly ("an architecture from deepfake detection").
    Fix: "from a frozen router that reuses a deepfake-detection architecture, retrained on LRS3". Update the prior-best numbers (finding 1) and the ablation sentence (finding 4).

Checks passed: every target number in the body matches Tables I-III. The 6.57% average, 31%, 36%, 14× and 0.50-point arithmetic is correct and marked. UADF is correctly described as per-token and as mis-characterised by the authors as frame- or clip-level. The authors' own caveat about clean, synchronized video is credited to p. 4. All six DOIs match title, venue, year and pages (Crossref). The arXiv ids match their titles. AVUR is correctly [later] (March 2026). The text is English only, has no pipeline vocabulary before the Appendix, and `short` has no slot codes. The M12 section is justified because it addresses the named "outperforming AV-HuBERT" conclusion. State-of-the-art cells other than M06 are "–".

Count: 11 findings (4 major, 7 minor).
