Evaluator: a language model separate from the writer

# Evaluation: LipFormer (arxiv-2302.02141)

Target text checked: wiki papers/arxiv-2302.02141/source/text.txt (arXiv v1, 2023-02-04, the first public version). Comparators checked: Jeon et al. 2021 (pmc-8747278-multicnn), Margam et al. 2019 (arxiv-1906.12170), LipSound2 (arxiv-2112.04748), Ma et al. 2022 (arxiv-2202.13084), Lan et al. 2009 (isca-lan09_avsp), Wu et al. 2024 (arxiv-2403.16071), SIFLip (arxiv-2506.07572), VALLR-Pin (arxiv-2512.20032). Vougioukas et al. 2019 (arXiv 1906.06301v1, fetched 2026-12-11, sha256 e42834895f5f3ccf98957121827ceb7265c4f07000f2700e3b20c0c4fa2851e4) was read only to check LipSound2's split. Dates and venues were checked against Crossref and the arXiv API.

What holds:
- Standing on GRID. Jeon et al. hold out speakers 1, 2, 20 and 22 ("male speakers (1 and 2) and female speakers (20 and 22)", 3,971 test videos), train on GRID alone, and report 5.059% WER unseen and 1.011% overlapped (Table 2). The paper was online on 2021-12-23 (Crossref), more than six months before 2023-02-04, so it counts as prior. Zhang et al. (online 2021-07-29) report 6.2%, and the target cites them as [9]. "Below the best" is correct. Nothing in the population beats 5.059% on this split today: SIFLip gets 6.23 and Wu et al. 10.21.
- CMLR. Ma et al. (arXiv 2022-02, prior) report 9.1±0.05% CER from ten runs, trained on CMLR (61 h) and tested on the official test set. LipFormer's overlap split follows CSSMCM [11], which is the same split. Even Ma's video-only model, at 10.7 (Table S6), is far below 27.79. CTCH-LipNet's 22.0, cited by the target as [34], is also lower. The CMLR finding stands.
- Every target number I checked matches: Tables IV–VII; the 7.86 and 3.35 GRID reductions; the "WER ... reduced by 6.9 %" written for a CER on CMLR; the 340-dimensional angle vector built from 20 lip and 17 contour points; and the side-view future work in Sec. V. The calc items also check out: 91% higher, 1.76 points, 17%/22%/9.7%/3.9% relative, and 0.6/0.3 points.
- The M06 count adds up: 39 prior decoders, 4 unclassified, 35 classified = 33 pixel-only + 1 shape with appearance + 1 geometric only. Lan et al. 2009 does use GRID (15 speakers) and AAM shape plus appearance features.
- M12 "behind" survives the correction in finding 1. Three read priors still list LipNet's published 11.4%: Jeon et al., Zhang et al. and Margam et al. The best of them, Jeon et al., was read. The shortfall undoes a named claim, the state of the art in Sec. I and the 7.86-point gain. The 17.5% LipNet unseen figure is not LipNet's published 11.4%, while the overlap figure in the same row (4.8) is LipNet's published with-LM value.

## Findings

1. **Major. LipSound2 is not on LipNet's held-out speakers.**
   - Text at fault:
     - M12: "Those four report 5.059%, 6.2%, 7.3% (LipSound2, after external audio-visual pre-training) and 8.6% on LipNet's held-out speakers"
     - M12: "9 of the 12 earlier GRID decoders with an unseen-speaker result hold out LipNet's speakers 1, 2, 20 and 22, and the four read ones that beat 9.64% list LipNet's published 11.4%"
     - M12: "The behind rule is met by those four earlier GRID studies"
     - Appendix: "of which 9 on LipNet's speakers; lower unseen-speaker WER than the target 5 (... LipSound2 7.3 ...)"
     - slots.json M12 `matched: 9`; table cell "(9)"
   - Evidence:
     - LipSound2 Sec. V says: "for speaker-independent cases, we follow the same setups for GRID [33]". Its [33] is Vougioukas et al. 2019 (arXiv 1906.06301), whose split is: "We use 15 subjects for training, 8 for validation and 10 for testing. We use the split proposed in [15]."
     - So LipSound2's 7.3% comes from a 10-speaker test set with 15 training speakers. It is not LipNet's 4-speaker test set with 29 training speakers.
     - The audit decision for arxiv-2112.04748 (`lipnet_speakers: true`, basis "same splits as previous works") is wrong.
   - Fix:
     - Set LipSound2 to `lipnet_speakers: false` and change 9 to 8 (of 12) in the text, the table cell, slots.json `matched` and the Appendix.
     - Change "the four read ones" to "the three read ones" (Jeon et al., Zhang et al., Margam et al.). Drop 7.3% from the "on LipNet's held-out speakers" sentence and from the "lower than the target" list, which becomes 4.
     - Optionally keep LipSound2 as "7.3% on a different 10-speaker held-out split after external pre-training".
     - Say "The behind rule is met by three earlier GRID studies on LipNet's split, best Jeon et al." The verdict stays behind.

2. **Minor. The CMLR comparator's conditions are not stated.**
   - Text at fault:
     - Verdict: "its 27.79% character error rate (CER) trailed the 9.1% of a cited study"
     - verdict.json basis: "the CMLR seen-speaker split is the official one used by Ma et al."
     - M12 SoA: "CMLR: 9.1% CER, official split, ten runs (2022)"
   - Evidence:
     - Ma et al. train with auxiliary targets derived from audio and decode with a language model (Table 3 and the audit `state_of_the_art`). Their video-only model scores 10.7±0.06 (Table S6).
     - LipFormer trains on video only and does not state its decoder or language model.
     - The rules require state-of-the-art lines to name the conditions that decide the result.
   - Fix: add "with audio-feature auxiliary targets and a language model; 10.7% without the audio auxiliary task" to the M12 state-of-the-art line and to the standing basis. The conclusion stays the same because both figures are far below 27.79.

3. **Minor. The "not specifically for unseen speakers" claim leans on relative change alone.**
   - Text at fault: "The landmark stream carries the gain, but not specifically for unseen speakers, contrary to the authors' reading (Sec. IV-F): on GRID it cuts WER from 12.35 to 10.24 on unseen speakers, 17% relative, and from 2.82 to 2.2 on seen speakers, 22% relative"
   - The Verdict repeats this: "on GRID the landmark gain is relatively larger for seen than for unseen speakers".
   - Evidence:
     - In absolute terms the unseen gain is 2.11 points against 0.62 (Table VII). On CMLR it is 4.66 against 1.15 (Table VI).
     - Each figure is one run, so a 17% versus 22% gap on GRID cannot establish a direction either way.
   - Fix: write "the ablation does not isolate an unseen-speaker effect". Give both absolute and relative changes and note there are no repeated runs. Replace "contrary to the authors' reading" with "the authors' reading (Sec. IV-F) is not separated from a general gain".

4. **Minor. Priors from the target's own reference list are missing for M06.**
   - Text at fault: the M06 section and the Appendix name only Lan et al. 2009 and Liu et al. 2020 as earlier shape-plus-appearance designs.
   - Evidence: in Sec. II-A the target itself credits "Chan [26] combined geometric features with PCA features" (Chan 2001, "HMM-based audio-visual speech recognition integrating geometric- and appearance-based visual features"). It also cites AAM-feature work as [24]. The rules ask that priors in the target's reference list be named.
   - Fix: in the Appendix, name Chan 2001, cited by the target as [26], as an earlier geometric-plus-appearance decoder outside the GRID/CMLR population. In the M06 text, credit that the authors cite it themselves. This supports "standard".

5. **Minor. The LCSNet date note is unresolved and the JSON holds process notes.**
   - Text at fault:
     - body: "[concurrent] by issue date (Table V)"
     - JSON verification_status: "its online date may be earlier"; "is outside the collection"; "The topic table cmlr-lipreading-comparison-coverage labels LipSound2 as reporting no CMLR CER"
   - Evidence: Crossref gives LCSNet (10.1145/3524620) as published online 2023-01-23, so it is [concurrent] by first-public date.
   - Fix: write "[concurrent]" without "by issue date". Remove the speculative and process-note entries from verification_status, or restate them as plain facts, for example "LCSNet online 2023-01-23".

6. **Minor. One venue is wrong and one same-group label is missing.**
   - Text at fault:
     - ref 7: Wu et al. listed as "*arXiv preprint*, 2024"
     - ref 13: SIFLip has no group label
   - Evidence:
     - The arXiv journal_ref for 2403.16071 is LREC-COLING 2024.
     - SIFLip (Li, Xue, ..., Hong) shares authors with LipFormer, and its table reuses the 17.5% LipNet row. The "today" figures 0.79 and 32.16 therefore come from the authors' own follow-up.
   - Fix: give ref 7's venue as LREC-COLING 2024. Label ref 13 "Same group; [later]". Optionally note in M12 that SIFLip repeats the 17.5% row.

7. **Minor. The language-model condition is missing from the 1.76-point recalculation.**
   - Text at fault: "from LipNet's published 11.4% it is 1.76 points"
   - Evidence:
     - LipNet's 11.4% uses its language model ("LipNet+LM ... 11.4" in LipSound2 Table VI). Without one, the unseen figure listed is 13.6.
     - LipFormer's decoding is unstated (M07). Jeon et al.'s own LipNet re-run gives 16.341% unseen, so a 17.5 row is plausibly a re-run without a language model.
     - Separately, the 4.8 overlap figure in the same row is the with-LM published value, so the row mixes sources. That strengthens the review's point.
   - Fix: write "1.76 points against LipNet's published figure with a language model (3.96 against its 13.6 without one)<!--calc-->". Note that the row pairs a published overlap figure with an unpublished unseen one. Keep the claim within the 7,000-character body.

8. **Minor. An earlier unseen-speaker figure below 9.64 is missing from the population.**
   - Text at fault: Appendix, M12: "lower unseen-speaker WER than the target 5 (...)"
   - Evidence: LipSound2 Table VI lists TVSR-Net (2020) at 9.1 speaker-independent WER, and Jeon et al. Table 2 lists "TVSR-Net + SC-Block". Neither the M12 decisions nor the Appendix mention it.
   - Fix: add a decision for TVSR-Net, either including it with its split or excluding it with the reason. Standing is unaffected because 5.059 is still lowest.

Note: the body is 6,967 characters. Fixes 1–3 and 7 must be written so the total stays at or below 7,000, for example by shortening the CMLR paragraph in M12.

Count: 8 findings (1 major, 7 minor).
