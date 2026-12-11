Evaluator: a language model separate from the writer

# Evaluation: LiveVSR-Net (doi-10.1038-s41598-026-62988-0)

Scope checked: review .md, verdict.json, slots.json, plan.json, extra.json, row.json, refs; target text (wiki source/sc_text.txt, accepted manuscript, sha256 6ba3cbfd...); comparators Auto-AVSR (arxiv-2303.14307), Ma et al. 2022 (arxiv-2202.13084, NMI version), AV-HuBERT (arxiv-2201.02184), LP Conformer (arxiv-2302.10915), SynthVSR (arxiv-2303.17200), USR (arxiv-2411.02256), USR 2.0 (arxiv-2602.19316), GLip (arxiv-2509.16031), Ma et al. 2021 (arxiv-2102.06657), LipNet (arxiv-1611.01599); Crossref for all DOIs; OpenReview API for USR 2.0 dates. Gate rerun: check_review.py 0 FAIL, 1 WARN (read budget), body 6,965 characters.

## Confirmed (no finding)

- Headline numbers: Table 4 gives 23.5 / 25.1 / 0.9 (LRS2 / LRS3 / GRID); Table 9 LRS2-only 23.5, LRS3-only 25.1, GRID-only 0.9, LRS2+LRS3 22.8 / 24.6; Table 8 LM +1.3, general LM +0.6, random init +11.7; Sec. 5.9 OOV 18%; Sec. 5.1.3 RTF defined against "audio duration"; Sec. 3.2.3 interpolation uses the next frame's ROI; Sec. 6.3 caveat; Conclusion "suitable for production deployment". All match.
- Auto-AVSR mislabel claim holds: Auto-AVSR Sec. 4.3 "our visual-only, audio-only and audio-visual models ... WER of 14.6 %, 1.5 % and 1.5 %"; "best visual-only model has a WER of 19.1 %" (LRS3). The target's Table 4 footnote says "Auto-AVSR uses audio-visual input", Sec. 5.2 says it "relies on the audio modality", Sec. 5.6 credits "the audio modality". Auto-AVSR 818 h: 27.9 (LRS2) and 33.0 (LRS3). Correct.
- Ma et al. 2022 misquote claim holds: Tables 1-2 give best 25.5 (LRS2, 1,459 h; mean 25.8) and 31.5 (LRS3; mean 32.1); no GRID experiment; 26.1 and 32.3 do not occur. Target ref. 11 is this paper.
- AV-HuBERT claim holds: 28.6 and 26.9 are both LRS3 values; no LRS2 result in the paper.
- Standing arithmetic: 25.1-19.1=6.0, 25.1-12.8=12.3, 23.5-14.6=8.9, 30.1-25.1=5.0, 28.1-23.5=4.6, 27.9-23.5=4.4, 33.0-25.1=7.9. GLip 30.1 / 28.1 confirmed (GLip text l.294). No visual-only LRS3 result below 12.8% before or after 2026-07 found in the topic table or the literature checked.
- Alias merge with scirep-62988-livevsr-net is correct: same DOI, identical PDF sha256 (6ba3cbfd...) and text sha256 (e8a60cb6...); both pids listed in extra.json target_pid and reference 1.
- DOIs: all six DOIs resolve to the stated titles, venues, years and pages (Chang 2024 "Conformer is All You Need for Visual Speech Recognition", ICASSP 2024, 10136-10140; SynthVSR CVPR 2023; Auto-AVSR ICASSP 2023; Ma 2022 NMI 4, 930-939; SyncVSR Interspeech 2024, 867-871; target Sci. Rep. 2026-07-25).
- Format: English only; no pipeline words before the Appendix; `short` has no slot codes; M12 section names the conclusions it undoes (Sec. 5.3).

## Findings

1. **major** — Verdict: "The claim to the best vision-only result (Sec. 5.3) holds only because Table 4 labels Auto-AVSR's 19.1% and 14.6% audio-visual"; M12: "Three earlier visual-only LRS3 results below 25.1% were confirmed at source"; Verdict line of M12 "three earlier results below 25.1% are omitted or mislabelled".
   Evidence: the target itself cites USR (ref. 24, Haliassos et al., NeurIPS 2024, arXiv 2411.02256) and BRAVEn (ref. 23) in Sec. 2.2, yet omits them from Table 4. USR reports visual-only 21.5% on LRS3 (433 h labelled, 1,326 h unlabelled, LM; USR Table 5) and 15.4% on LRS2 (223 h labelled, 1,759 h unlabelled; USR Table 6), both below LiveVSR-Net. The same USR tables list further prior results below the target: RAVEn with self-training 23.1% (LRS3) and 17.9% (LRS2), VTP 22.6% (LRS2, 2,676 h); Auto-AVSR Table 4 lists ViT3D-CM 17.0% (LRS3, 90k h) and Auto-AVSR 1,902 h 23.5% (LRS3). So the Sec. 5.3 claim fails through omission of works the authors cite, not only through the Auto-AVSR label; "three" understates the count.
   Fix: rewrite to "The claim ... holds only because Table 4 leaves out earlier visual-only results the authors cite, such as USR's 21.5% (LRS3) and 15.4% (LRS2) [new ref], and labels Auto-AVSR's 19.1% and 14.6% audio-visual"; in M12 and the Appendix give the confirmed count of earlier results below 25.1% (LRS3) and 23.5% (LRS2) with its denominator, adding USR as a reference (prior, cited by the target).

2. **major** — M07 State of the art: "17.6% on LRS3 with no external language model ([concurrent], 2026) [5]; the best earlier result with one is 16.9% [3]"; table cell M07 "17.6% LRS3 WER without external LM"; extra.json M07 state_of_the_art (17.6, "without external LM").
   Evidence: LP Conformer, arXiv 2302.10915, Sec. 4: "No external LM was used." Its 12.8% LRS3 result is therefore the best without an external LM, prior.
   Fix: "12.8% on LRS3 without an external language model, 100k h non-public video (2023) [2]; with public data, 17.6% without one ([concurrent]) [5] and 16.9% with one [3]"; update the table cell and extra.json.

3. **minor** — "[concurrent] USR 2.0" (Verdict, M07, M12, standing.today, ref. 5).
   Evidence: arXiv v1 (2602.19316) is February 2026, inside the window from the target's online date 2026-07-25. But the ICLR 2026 OpenReview submission was created 2025-09-18, its public reviews are dated 2025-10-28 to 2025-10-31 and its acceptance was posted 2026-01-26; under "preprints count" the first public date is probably October 2025, which is more than 6 months before the target, making it prior. If prior and the submitted version carries 12.6%, the LRS2 prior best becomes 12.6% (gap 10.9 points) rather than Auto-AVSR's 14.6%.
   Fix: check the OpenReview submission's numbers; either relabel as prior and update standing.prior_best and the LRS2 gap, or state in the Appendix that dating uses the arXiv v1 date.

4. **minor** — M12 verdict reason: "Verdict: behind; three earlier results below 25.1% are omitted or mislabelled, the best read [2]." and M12 state-of-the-art cell "12.8% LRS3 WER [2]".
   Evidence: the behind rule needs at least three comparable earlier works using the usual design (here, quoting prior values as their sources report them), best one read; the text gives a standing gap instead. The works that meet the rule are already named in the Usual approach line (Auto-AVSR, Ma et al. 2022, SyncVSR). A WER is not a state of the art for an evaluation-protocol component.
   Fix: "Verdict: behind; Auto-AVSR, Ma et al. and SyncVSR all quote earlier visual-only values as their sources report them, with training hours [4], [7], [9]; the target misquotes or mislabels three of seven earlier rows"; set the M12 SOTA cell and slots.json sota to "–".

5. **minor** — M12 lists only the Ma et al. and AV-HuBERT misquotes.
   Evidence: Table 4 also gives Conformer-VSR (ref. 18, Ma et al. 2021) 32.4 / 34.1, while that paper reports 37.9 on LRS2 (arxiv-2102.06657 Table 2) and 43.3 on LRS3; LipNet (ref. 16) is given LRS2/LRS3 values of 48.7 / 51.2 and GRID 6.6, but LipNet reports only GRID (4.8% overlapped speakers, 11.4% unseen speakers).
   Fix: add one sentence to M12: "Conformer-VSR's row (32.4%, 34.1%) differs from its reported 37.9% and 43.3% [new ref], and LipNet never reported LRS2 or LRS3."

6. **minor** — M06: "LiveVSR-Net is 4.4 and 7.9 points lower from less video<!--calc-->".
   Evidence: the labelled data named are LRS3 438 h and LRS2 224 h (Sec. 3.6.3), but the model is initialised from a model "pre-trained on the general dataset Dg" (Sec. 1.2; Table 8 "Random init (no pretrain)" +11.7) whose data are never named, a point the review itself makes elsewhere. "Less video" is not established.
   Fix: "... 4.4 and 7.9 points lower, with 662 h of named labelled video and unnamed pre-training data<!--calc-->".

7. **minor** — M07: "Product talk should not beat general text on news unless the general model is weak or the test sentences overlap the e-commerce corpus".
   Evidence: this is the reviewer's inference, stated as a rule. Sec. 3.6.3 stage 3 also fine-tunes on LRS2/LRS3 data "filtered for e-commerce-relevant transcripts", so the overlap possibility comes from the paper itself.
   Fix: "A product-talk model beating general text on news points to a weak general model or to overlap between the test sentences and the e-commerce corpus, whose source is not stated (Sec. 3.6.2); stage 3 fine-tunes on LRS2 and LRS3 clips filtered for e-commerce transcripts (Sec. 3.6.3)."

8. **minor** — Table row M03: "LRS3, then LRS2, then filtered data; curriculum | ... | not reported".
   Evidence: the paper does report the three-stage recipe (Sec. 3.6.3) and curriculum (Sec. 3.8.3); only the pre-training data are missing. The cell and verdict contradict each other.
   Fix: change the "This paper" cell to "Three-stage fine-tuning reported; pre-training data not stated", or set the verdict to standard with that note.

9. **minor** — Reference 5: "Concurrent. [concurrent]".
   Evidence: the label appears twice.
   Fix: keep one label (and relabel per finding 3).

9 findings (2 major, 7 minor).
