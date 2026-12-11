Evaluator: a language model separate from the writer

# Evaluation: SyncLipMAE (arxiv-2510.10069)

Sources checked: v2 text (wiki `papers/arxiv-2510.10069/source/arxiv-2510.10069v2_text.txt`), v1 HTML text (`papers/arxiv-2510.10069-synclipmae/source/text.txt`), the v1 PDF from arXiv (header check only), the source texts of the 8 cited works plus 2202.07428, 2203.07996, 2205.14295 and Lip2Vec, Crossref for the four IEEE DOIs, and a search for MAE terms near lip-reading terms across all wiki source texts (58 papers matched; none pre-trains a lip-reading encoder by pixel reconstruction). Gates rerun: check_review 0 FAIL / 0 WARN (body 6,908 characters); verify_quotes 17 found, 0 missing, 18 unchecked.

## Quotes verify_quotes could not check (18)

verify_quotes looks only for `source/text.txt`. The v2 text is in `arxiv-2510.10069v2_text.txt`, so every quote tagged `arxiv-2510.10069` was skipped. I checked them myself after joining hyphenated line breaks:
- t2, t4, t5, t6, t7, t14, t15, t16, t20, t26: found verbatim in v2.
- t17 ("we additionally constructed a zero-shot test set by selecting 50 clips…"): found in v2 Appendix C. A table breaks the sentence and the text has "zero-\nshot", which is why the exact-match check failed.
- t24 ("Published as a conference paper at ICLR 2026"): absent from the v1 HTML text. It is the running header of the v1 PDF (14 occurrences). Confirmed.
- p3 (Perfect Match): found after joining "word-\nlevel". Confirmed.
- t8, t9, t10 (unstated): confirmed. v2 has no LRS2, LRS3 or LRW result; LRS3 appears only in the AV-HuBERT checkpoint description and LRS2 only as "VocaLiST-LRS2" baseline names. There are no seeds or spread for VSR. Table 8 is "Ablations on Hallo3 (audio–visual stream synchronization)".
- Values only in Table 14 are not used in the review.

No quote is wrong. The OpenReview "rejected" status (t24, body bullet 4) is the only fact I could not confirm, because OpenReview returned a challenge page. See finding 10.

## Findings

1. **Major. The M03 `ahead` rests on a population boundary that leaves out the design's own ancestors, which the target names.**
   - Text at fault: "The changed component, M03, is ahead by design: none of 19 earlier self-supervised lip-reading encoders learns by reconstructing face pixels"; "Verdict: ahead by design; the closest contrastive designs [7], [8] were read and neither reconstructs pixels."
   - The narrow absence claim holds. Neither the wiki search nor a web search found an earlier lip-reading encoder pre-trained by pixel masked reconstruction. The audit's recall sample agrees.
   - The objective itself is not new. The target says so in Sec. 1: "These two paradigms are now standard building blocks for multimodal pretraining". In Sec. 2 it cites MARLIN (Cai et al., CVPR 2023, arXiv 2211.06627) as masked autoencoding of facial videos, and it uses MARLIN as a baseline in Table 4.
   - Pixel MAE combined with audio-visual contrast was published as CAV-MAE (Gong et al., ICLR 2023, arXiv 2210.07839).
   - The closest in-population design is 2202.07428 (prior, 2022-02). It uses temporal masking with frame-level audio-visual contrastive recovery, which is SyncLipMAE's second loss. The review did not read it; it read only the clip-level or synchronisation contrastive works [7] and [8].
   - The review itself says no experiment ties the objective to recognition (Table 8 is synchronisation only), and the gains are 0.13–0.76 points with no spread. That fits the lesson "a novel component shown once is standard".
   - Fix, option (a): downgrade M03 to `standard`, described as a known face-video MAE plus contrastive objective transferred to lip reading, with no evidence that it carries the gain.
   - Fix, option (b): keep `ahead` only as a first demonstration in lip reading. Reword it as "first lip-reading encoder pre-trained by face-pixel reconstruction; the objective joins face-video masked autoencoding (MARLIN) and audio-visual contrast (CAV-MAE)". Read and cite MARLIN and 2202.07428 as deciding priors, outside the population with that reason stated. Make the same change in linkedin.txt ("What it adds").

2. **Minor. Population membership is inconsistent with the inclusion rule.**
   - Text at fault: "19 prior studies … contrastive 4".
   - Pan et al. 2022 (arxiv-2203.07996 / ACL) is labelled contrastive. Its visual front-end is a released MoCo v2 ImageNet checkpoint fine-tuned through LRW ("substitute the first convolutional layer in MoCo v2 … and finetune it through LRW"). That is not self-supervised pretraining on unlabelled video, and it falls under the stated exclusion "reuse of released checkpoints".
   - Zhang et al. 2022, "Is Lip Region-of-Interest Sufficient for Lipreading?" (arxiv-2205.14295, in the wiki), re-pretrains AV-HuBERT on full faces and tests on LRS3. It belongs in the population as masked unit prediction, but it is missing.
   - Lip2Vec (cvf23-djilali_lip2vec) learns a mapping from video latents to audio latents without labels. It needs an include or exclude decision.
   - Fix: recount, for example 19 studies with 8 unit prediction, 8 regression and 3 contrastive. Update the Verdict, the M03 and M11 text, slots.json and the Appendix. Zhang 2022 is also the earlier full-face lip-reading design to name for M05.

3. **Minor. The standing compares conditions that differ (external LM).**
   - Text at fault: "16.9% on public data [4] at publication and is 17.6% on public data without an external language model today [5]" (Verdict, verdict.json `standing`, M11 SOTA line).
   - SynthVSR decodes with an external LM. Its Sec. 4 says: "a pre-trained transformer-based language model is used in the VSR decoding stage". USR 2.0 uses no external LM.
   - As written, the field appears to have got worse.
   - Fix: "16.9% with an external language model [4] at publication; 17.6% without one today [5]". Apply the same wording in linkedin.txt.

4. **Minor. The date of [3] is inconsistent.**
   - Text at fault: "LRS3 visual-only WER of 12.8% with non-public data [3] (2023)" against the reference "ICASSP, 2024".
   - The arXiv version is from 2023-02. Crossref confirms the ICASSP 2024 DOI and title.
   - Fix: write "(2023 preprint)" in the text, or use 2024 throughout.

5. **Minor. The SynthVSR author list is truncated without "et al.".**
   - Text at fault: reference [4] lists 6 authors.
   - Crossref lists 12: Liu, Lakomkin, Vougioukas, Ma, Chen, Xie, Doulaty, Moritz, Kolar, Petridis, Pantic, Fuegen.
   - Fix: give the full list in the reference and the .bib, or add "et al.".

6. **Minor. The M11 `behind` names a work outside its population.**
   - Text at fault: "behind the best comparable work: AV-HuBERT and Auto-AVSR, both read, test on LRS3 with human transcripts (Appendix)".
   - The audit excludes Auto-AVSR ("supervised training on automatic transcripts"), so it is not one of the 19.
   - Fix: "AV-HuBERT, the best of the 19 and read, tests on LRS3 with human transcripts; Auto-AVSR, whose head is adopted, does the same."

7. **Minor. An inference is marked as arithmetic.**
   - Text at fault: "with clips cut from shared source videos, seen speakers in the test sets are likely<!--calc-->."
   - Nothing is computed here. The paper does not say whether the clips share source videos or speakers; the review asks this itself under Questions.
   - Fix: drop the marker and write "Because the test clips are random draws from the same corpora, test speakers probably also appear in pretraining and head training; the paper does not say."

8. **Minor. An inference is stated as fact.**
   - Text at fault: "its 6.9 to 10.6 point deficit (Table 6) is domain shift."
   - The arithmetic is correct: 14.29−7.37 = 6.92 and 16.57−5.99 = 10.58. The cause is an inference.
   - Fix: "most likely reflects domain shift rather than representation quality."

9. **Minor. The zero-shot point understates the contradiction.**
   - Text at fault: "The 'zero-shot' test claims gains 'on datasets it has never been trained on' (Appendix C)".
   - The authors are more explicit in Appendix C: "For VSR, neither our model nor the baselines are trained on CelebV-HQ or CelebV-Text". Table 7 and Appendix A list CelebV-HQ, CelebV-Text and RAVDESS in the 758-hour pretraining corpus.
   - Fix: quote that full sentence. Also state that the 50 clips may come from the held-out test portions, so the overlap is at corpus and speaker level rather than at clip level. The point stands either way.

10. **Minor. The venue status needs a citation or must go.**
    - Text at fault: "OpenReview lists the submission (forum HgdXXylDjs) as rejected."
    - The v1 PDF header claim is confirmed. The rejection rests on a URL in notes.json with no quote, and OpenReview did not load for me.
    - Fix: add the OpenReview forum as a reference with an access date, or drop the clause and keep only the header.

11. **Minor. The [concurrent] and [later] labels for USR 2.0 conflict.**
    - Text at fault: the M03 audit excludes arxiv-2602.19316 as "later", while the reference list labels it [concurrent].
    - It was first public 2026-02-22, inside the stated window that runs to 2026-04, so [concurrent] is correct. Calling it "today" is fine.
    - Fix: change the audit reason to "[concurrent]; semi-supervised pseudo-labelling".

## Checked and correct

- Every WER and lead in Table 6 and Table 15.
- The relative gains 9.3%, 3.9% and 2.2%.
- 758 h; 427,956 clips; 128 GPUs for about 15 days; Sapiens-0.3B; frozen wav2vec 2.0 base.
- The Auto-AVSR head (Sec. 4.3); the Whisper Turbo labels, absent from v1; the 100-clip splits; "rather than word recognition" (Sec. 2, quoted in context about the authors' own work).
- 26.9%, 19.1%, 12.8% and 17.6%; USR 2.0 at ICLR 2026 (from its header).
- The DOIs and titles of [2], [3], [4] and [7].
- Format: English only, no banned words before the Appendix, `short` free of slot codes, no M12 section, M11 SOTA cell "–".

## linkedin.txt against the review

It is consistent with the review on every number and claim. It carries findings 1 and 3:
- "What it adds: none of 19 earlier … reconstructs face pixels" presents a transfer as an original objective.
- "16.9% (public data)" omits the external LM.

Fix both with the review.

11 findings: 1 major, 10 minor.
