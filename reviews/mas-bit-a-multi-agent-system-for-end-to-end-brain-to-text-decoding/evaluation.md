# Evaluator: a language model separate from the writer

Review: "MAS-BIT: A Multi-Agent System for End-to-End BraIn-to-Text Decoding" (arXiv 2611.29457v1, first public 2026-11-22). Date: 2026-12-05.

Findings: 17 (High 2, Medium 6, Low 9).

Checked and correct (no change needed): every Table 16 difference (single agent 3.06 / 2.52 / 2.78; hard text 0.23 / 0.58 / 0.52; detached 0.42 / 0.06 / 0.42; two neural experts 0.12 / 0.30 / 0.05); the M07 gaps to the single-model BIT cascade (0.58 worse on T12, 0.454 better on T15 public); the cascade on MAS-BIT's own encoder (0.37 / 1.09 / 0.74); the host-RAM ratio (10.8 to 25.4); the 65% / 66% shares (5.68 of 8.74; 4.94 of 7.45); the gaps to LightBeam (1.92 / 1.53 / 1.53); LightBeam's 5.01 / 2.36 / 2.08 (mean of 10 seeds, noncausal Transformer, LightBeam plus LLM error correction over 10 seed candidates, Sec. 4.2 and Fig. 1); BIT's 5.10 / 1.76 and 10.22 / 7.76 (Tables 1 and 2); the LightBeam SEMs of 0.12 / 0.26 / 0.13 (Table 2, causal Transformer with WFST), which give a seed SD of about 0.38 to 0.82; dating (Feng 2024-06, LISA 2024-03, Lessons 2024-12, TMT 2025-07, BIT 2025-11, LightBeam, ALIGN and BrainWhisperer 2026-03, all prior; MoDAl 2026-05, [concurrent]); DOIs and arXiv ids of all 11 references; population arithmetic (19 + 8 − 2 = 25; 16 prior, 7 [concurrent], 2 date unresolved). A web search found no multi-agent, mixture-of-experts or arbiter brain-to-text decoder before the target. No CJK characters, model names or banned wording in the review, the JSON files, plan, audits or LinkedIn text.

---

## 1. High: the M06 "ahead" evidence leaves out the authors' own matched control

- **Location:** M06 section, paragraph 2 ("The effect repeats on two participants ... closes the gap (Table 16)"); Verdict sentence 2; verdict.json position.
- **Evidence:** The single-agent control runs one generation pass, while MAS-BIT runs three greedy generations and two message replays. The authors add a matched control, Sequential dual-view refinement, with the same three rank-8 adapters, losses, passes and latent messages but without view-specific experts (App. A.6). It is only 0.23 / 0.33 / 0.85 points worse (Sec. 5.4, Table 16: 7.159 / 3.939 / 4.739). By the review's own M12 yardstick (seed SD about 0.4 to 0.8), two of the three splits fall within seed noise. Against BIT's end-to-end model, this matched control already captures about 97% (T12) and 96% (T15 public) of MAS-BIT's gain (inference). The review cites the 2.52 to 3.06 point single-agent gap as the repeated effect but never mentions this control, even though the notes record it.
- **Fix:** Add one clause: "with matched adapters and decoding passes, the gain from view-specific experts falls to 0.23 / 0.33 / 0.85 points (Sec. 5.4, Table 16), one seed". Say that the 2.5 to 3.1 point effect belongs to multi-pass agents with a signal-reading arbiter, not to neural and phonetic specialization. Offsetting cut: drop the rank-24 / 4B clause, which the matched control supersedes.

## 2. High: the "ahead" claim names a novel element whose own effect the review calls unresolved

- **Location:** M06 paragraph 2 ("Joint training through differentiable messages, with an arbiter that also reads the neural input, appears in 0 of 25"); Verdict; M12 section.
- **Evidence:** Against the closest prior designs (separately trained decoders merged as text by an LLM [5], [6]), MAS-BIT differs in three ways: differentiable messages trained jointly, a signal-reading arbiter, and view-specific experts. The repeated effects in Table 16 split as follows:
  - Signal-reading arbiter: the message-only arbiter control costs 1.52 / 1.33 / 1.60 (Sec. 5.4). This is larger than seed noise, but the review does not cite it.
  - Joint message training: the hard-text control costs 0.23 / 0.58 / 0.52 and the detached-message control 0.42 / 0.06 / 0.42. The review's M12 section calls these "not separated from seed noise".
  - View-specific experts: 0.23 / 0.33 / 0.85 (finding 1).

  So the feature the absence claim rests on, joint training through messages, is the one the review itself judges unresolved. The rule requires the effect to be shown with repetition, and here repetition is two participants evaluated from one jointly trained model with one seed (App. A.4). That counts for the signal-reading arbiter gap, not for the message-training gap.
- **Fix:** Restate the ahead claim around what is repeated: "a trained arbiter that reads the neural input together with expert drafts, absent from the 25 benchmark studies (Appendix), is worth 1.33 to 1.60 points on both participants (message-only control, Sec. 5.4)". Then say that the joint message training is new but its 0.06 to 0.58 point effect is unresolved (see M12). If the writer keeps joint message training as the basis, the verdict should be standard. Keep the length net-neutral by shortening the Cued-Agent / AVSR sentence.

## 3. Medium: the authors' own design lineage is not credited, and the any-signal boundary is not justified

- **Location:** M06 paragraph 1; Appendix M06.
- **Evidence:** The authors place MAS-BIT in a lineage (Sec. 2): posterior-weighted token embeddings into an LLM (LegoSLM, Ma et al. 2025), deliberation decoders that "refine first-pass hypotheses while retaining access to the original signal" (Hu et al. 2020; Dekel et al. 2026), and probability-weighted token-embedding messages between agents (Pham et al. 2024; also Foerster 2016, Zou 2026). They write that "MAS-BIT combines these ideas". In the wiki, the full-text pattern also matched UADF (arXiv 2402.05457, first public 2024-02), an LLM that corrects N-best ASR hypotheses while fusing acoustic evidence: a text-level precursor of "an arbiter that also reads the signal". The review names only Cued-Agent and the AVSR adapter system. Published reviews count novelty precedents from any signal, and the review narrows the boundary to benchmark studies without saying why.
- **Fix:** Add one sentence: "The parts have speech-recognition precedents the authors cite (deliberation with signal access, posterior-weighted embeddings, embedding messages between LLM agents; Sec. 2), as does LLM N-best correction with acoustic fusion [UADF]; the combination, trained on neural input, is new among brain-to-text decoders (Appendix)". Label the target-cited works as described through the target's citation.

## 4. Medium: the population misses target-cited benchmark decoders, and the known-item recall is optimistic

- **Location:** Appendix M06 ("25 included, 16 prior", "Known-item recall ... 0.88 (7 of 8 seeds)"); M07 and M12 denominators; slots.json n = 16.
- **Evidence:**
  - Missing prior in the wiki: Fiedler et al. 2025, "Teaching Wav2Vec2 the language of the brain" (arXiv 2501.09459, first public 2025-01). It is a T12 Brain-to-Text text decoder (character CTC, no external LM; 30.97% WER on a custom test) and is cited by the target (Sec. 2; App. D, Table 13). It is absent from the 25.
  - Missing target-cited benchmark decoders absent from the ledger: Olak et al. 2026 (BART word decoder, Findings of EMNLP 2026; [concurrent] or date unresolved) and Z. Feng et al. 2026, BEST (arXiv 2610.23175, [concurrent]). BEST is a no-external-LM end-to-end decoder at 12.61% on T12 in the target's Table 1.
  - Recall: 8 of the 25 included studies entered only as added known items, 7 of them labelled as missed by the ledger pattern. Pattern recall over the included population is therefore about 17 / 25 = 0.68, not 0.88 (inference).
- **Fix:** Add Fiedler 2025 to the M06/M07/M12 population: 17 prior; it is end-to-end and single-run, so the usual-design counts shift by at most one. Name Olak 2026 and BEST [concurrent] as target-cited works absent from the ledger. Report both recall figures (0.88 on the cited seeds; about 0.68 over the included set). Append-only audit edits are enough.

## 5. Medium: the M12 seed-spread count includes BIT, which reports single-seed entries

- **Location:** M12 "Usual approach" ("9 of the 16 prior ... (pattern match)"); Appendix M12; slots.json M12 matched = 9.
- **Evidence:** BIT is one of the 9 pattern hits and was read. Its App. H states: "All of our other leaderboard entries are based on a single model with a single seed." Its seeds serve only the LLM-merged ensembles, which the M12 inclusion rule excludes. The 9 is therefore at most 8.
- **Fix:** Use "at most 8 of 16 (pattern match); 4 read and confirmed; BIT, read, reports single-seed entries (App. H)". The behind rule still holds: 4 confirmed priors, the best of them read [4].

## 6. Medium: the state of the art on T15 public is BIT's 1.76%, and the two references are not like-for-like

- **Location:** M06 and M07 "State of the art"; Verdict sentence 3 (cites [4] only); slots.json sota.
- **Evidence:**
  - On T15 public, BIT Cascaded + Ensemble (1.76%, Table 2 of [3]) is lower than LightBeam's 2.08%.
  - LightBeam's own state-of-the-art claim is made against BIT at "2.21% on B2T '25 public" (LightBeam Sec. 4.2), an earlier BIT figure.
  - The protocols differ. LightBeam gives a mean over 10 encoder seeds, each run using an LLM merger over 10 seed candidates (Llama 3.1 8B). BIT gives one leaderboard submission merging 29 models with fine-tuned GPT-4 for T15 and 10 models with GPT-3.5 for T12 (App. H of [3]).
  - The best value per split is therefore 5.01 (T12, [4]), 2.36 (T15 private, [4]) and 1.76 (T15 public, [3]). The "1.5 to 1.9 point" range survives (1.92 / 1.53 / 1.85).
- **Fix:** In the M06 state-of-the-art line, give the best per split with both citations and add "10-seed mean [4] against one 29-model submission [3]". Cite [3] next to [4] in the Verdict.

## 7. Medium: the "state of the art holds for end-to-end only" bullet presents the authors' own scoping as an overreach

- **Location:** "Where the claims outrun the evidence", bullet 1.
- **Evidence:**
  - The paper already restricts its claim: "state-of-the-art end-to-end decoding" (Abstract; Sec. 5.1). It defines end-to-end as excluding ensembles and external LMs (Sec. 4.2) and lists ensembles separately in Table 1.
  - App. D explains that LightBeam "uses lexicon constraints and external language-model fusion" and reports a reproduced BIT + LightBeam (8.066 / 6.151 / 7.438, Table 15).
  - The real gap is narrower. The abstract's "surpass the published BIT cascade" refers to the single-model cascade, and neither Table 14 nor Table 15 gives an LLM-merged cascade value.
  - "Both lower on every split" is wrong for BIT, which reports no T15 private value.
- **Fix:** Rewrite as: "The paper scopes 'state of the art' to end-to-end decoders (Abstract; Sec. 4.2), but its cascade references stop at single models: Table 14 omits BIT's merged cascade (5.10%, 1.76%) [3], and LightBeam appears only without its LLM correction (Table 15) though it reports 5.01% / 2.36% / 2.08% with it [4]".

## 8. Medium: the holdout-pretraining point leaves out BIT's own exclusion test

- **Location:** M12 paragraph ("MAS-BIT starts from BIT encoders whose label-free pretraining can include holdout recordings [3]"); Question 2.
- **Evidence:** BIT App. A.4 says that all neural data "can be incorporated ... including the evaluation (validation) and holdout datasets". BIT also tested exclusion (App. I, Table 8). Excluding the fine-tuning participants' data from pretraining raises cascaded WER from 6.35 to 7.24 (T12) and from 4.06 to 4.36 (T15), but leaves end-to-end WER unchanged or lower (15.67 to 15.34; 11.06 to 11.00). The concern is weakest for an end-to-end decoder like MAS-BIT, and the review gives no size for it. BIT shares three authors with the target (Y. Zhang, L. He, N. Mesgarani).
- **Fix:** Add "though BIT's own exclusion test leaves its end-to-end WER unchanged (App. I, Table 8 of [3])". Keep the question to the authors.

## 9. Low: LISA is described as feeding phonemes to its merger

- **Location:** M06 paragraph 1 ("the winner also feeding it phonemes [5], as LISA does [6]").
- **Evidence:** LISA prompts the LLM with "a list of the top predictions", which are text candidates from beams or an ensemble (Sec. 4.5). Only DConD-LIFT "inputs both the text transcriptions and the decoded phonemes" [5].
- **Fix:** Change to "... merged separately trained decoders with a fine-tuned LLM [5], [6], the winner also feeding it phonemes [5]".

## 10. Low: MoDAl is unlabelled as concurrent, and its ± is a confidence interval

- **Location:** M12 paragraph ("MoDAl reports 18.8 ± 0.5 over five seeds (Table 1)").
- **Evidence:** MoDAl (arXiv 2605.00025) is first public 2026-05, which makes it [concurrent]. The target's Table 1 caption gives "mean ± 95% CI over five seeds".
- **Fix:** Change to "[concurrent] MoDAl reports 18.8 ± 0.5 (95% CI, five seeds; Table 1)".

## 11. Low: "fall in that range" is inexact

- **Location:** M12 paragraph, sentence 2.
- **Evidence:** Five of the nine gaps (0.06, 0.05, 0.12, 0.23, 0.30) lie below the 0.4 to 0.8 range. The difference between two single-seed runs has an SD about √2 larger still (inference).
- **Fix:** Change to "are at or below one seed SD".

## 12. Low: a garbled sentence in the M06 state-of-the-art line

- **Location:** M06 "State of the art", last sentence ("... is 1.9, 1.5 and 1.5 points higher (inference), yet the best end-to-end decoder (BIT's end-to-end ensemble: 10.22% / 7.76%, Table 1)").
- **Fix:** Change to "... higher (inference), yet below every end-to-end decoder, including BIT's end-to-end ensemble (10.22% / 7.76%, Table 1)". This is shorter.

## 13. Low: the same-group prior is not identified

- **Location:** Appendix (all topics); refs.
- **Evidence:** The rules ask that the authors' own earlier designs be counted as same-group priors. BIT [3] shares Y. Zhang, L. He and N. Mesgarani with the target. It is read and counted, but not labelled as same-group. No other Mesgarani or He brain-to-text decoder is in the wiki; Neuro2Semantic (2025) is out of the population.
- **Fix:** Add to the Appendix: "Same-group prior: [3] (read)."

## 14. Low: process-style phrasing in the Appendix and audit inclusion rules

- **Location:** Appendix M06 ("Full-text pattern ... over all wiki texts, any signal: 25 folders outside the population"). Audit inclusion rules in all three topics ("full-text-only matches outside this population"; "the full-text pattern ... was run over every wiki text").
- **Evidence:** These read as the process notes this review series avoids ("full-text search over every wiki text"; folders outside a group). They will be published with the topic tables.
- **Fix:** In the Appendix, write "Full-text pattern for multi-agent, arbiter or latent-message decoding, any signal: 25 further studies, none in the population; two are multi-agent speech recognizers [7], [8]". In the audit rules, write "studies matched only by full text and outside the benchmark recordings are excluded" and "Novelty check: full-text pattern for multi-agent, arbiter or latent-message decoding, any signal".

## 15. Low: the TMT venue is out of date

- **Location:** Reference 9.
- **Evidence:** The target cites "Advances in Neural Information Processing Systems, volume 38, 2025", but the reference lists it as an arXiv preprint.
- **Fix:** Set the container to NeurIPS 2025 and keep the arXiv id.

## 16. Low: an open item in verification_status can be closed

- **Location:** verification_status open_items[0], in the extra JSON and the row JSON.
- **Evidence:** LightBeam labels its '25 columns "Pub." and "Priv." (Tables 1 and 2; Sec. 4.2). BIT gives 1.76% explicitly as the "'25 public leaderboard" (Sec. 5.1). Both use the same Kaggle subsets as the target's T15 public and private columns.
- **Fix:** Close the item, or replace it with finding 6's protocol difference (10-seed mean against a single submission).

## 17. Low: the LinkedIn text inherits findings 1 and 2

- **Location:** LinkedIn text, sentence 3 ("the decoder design is ahead of the field: no earlier benchmark decoder trains specialists and an arbiter jointly, and a single agent ... 2.5 to 3.1 points worse").
- **Evidence:** The numbers are accurate and the tone is not promotional. However, it pairs the joint-training novelty with the unmatched single-agent gap (see findings 1 and 2).
- **Fix:** After the review is revised, mirror the new M06 wording, for example: "a trained arbiter that reads the neural signal alongside expert drafts is new among benchmark decoders and worth 1.3 to 1.6 points on both participants; the gain from jointly trained latent messages is within seed noise".

---

**Length budget.** The body is at 6,972 of 7,000 characters. Fixes 1 to 3 and 6 to 8 add about 600 characters. Suggested cuts of about the same size:
- the rank-24 / 4B clause (finding 1);
- the Cued-Agent / AVSR clause, which moves to the Appendix;
- the "Arbiter recoveries are counted on the checkpoint-selection validation sets" bullet, which the authors disclose in App. B;
- the M07 sentence "The leading cascades also merge seed ensembles ...", which repeats next-step 2;
- the shorter rewrite in finding 12.
