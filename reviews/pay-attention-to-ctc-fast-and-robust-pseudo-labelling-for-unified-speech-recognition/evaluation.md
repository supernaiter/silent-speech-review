Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arxiv-2602.19316 (USR 2.0, ICLR 2026, arXiv v1 2026-02-22). Checked against the target text (wiki papers/arxiv-2602.19316/source/text.txt, Tables 2, 3, 4, 7, 9, 12, 13, Sec. 5-8, App. A.5, C.1, C.5, D), SynthVSR (arxiv-2303.17200, Table 2), DLLM-VSR (arxiv-2605.28456 v1 and v2), Lip2Text (doi-10.21203-rs.3.rs-3852300-v1), the M02 and M12 audits, Crossref (7 DOIs) and arXiv abstract pages (10 ids).

## Checks that passed

- Standing: 17.6% (Table 7, Huge, 656 h labelled, 2,649 h unlabelled, no LM) against SynthVSR 18.2% without LM (SynthVSR Table 2, "SynthVSR Conformer-LARGE ✗ 3,068 - 3,652 18.2") and 16.9% with LM is correct. I found no prior, concurrent or later LRS3 visual-only result below 17.6% with public data and no external LM. Lip2Text's 17.38% (2024) is on a non-standard subset of LRS3 ("a subpart of the LRS3-TED dataset") and is correctly not comparable. ViT3D-CM 17.0% and LP Conformer 12.8% are non-public data. Prior / [later] labels (USR 2024-11 prior, AV-CPL 2023-09 prior, DLLM-VSR 2026-05 [later]) are correct for a 2025-10 first public date.
- M02 `ahead`: in the wiki, only USR and the target match "CTC ... teacher forcing" phrasing, and the in-training pseudo-label studies I found (AV-CPL, USR, Whisper-Flamingo, Omni-AVSR, a Kazakh Whisper paper) do not build attention targets from teacher CTC output. No counterexample found within lip reading / AVSR. The matched Large comparison (26.9 to 23.7, Table 2; same initialisation, App. A.5) is correct.
- Numbers checked and correct: Table 2 (36.0/36.2, 28.4/26.4, 26.9/23.7, 22.3/21.5, ASR 1.2/1.3), Table 3 (15.4/25.3, 25.0/34.7), Table 4 (24.2/35.1), Table 7 (656/433 h, 2,649/1,326 h, USR LM ✓, USR 2.0 LM ✗), Table 9 (38.5 vs Auto-AVSR 38.6 at 3,448 h), Table 12 (47.1 vs 36.2), Table 13 (±0.5, ±0.7), App. A.5 (seed 42). The 223 h and 1,323 h differences are correct calc.
- Citations: all 7 DOIs resolve to the stated titles, authors, venues and pages; all arXiv ids match their titles (2302.10915 is titled "Conformers are All You Need..." on arXiv and "Conformer is All You Need..." at ICASSP 2024; either is acceptable).
- Format: English only; no pipeline vocabulary before the Appendix; body about 6,900 characters from the first heading (under 7,000); `short` has no slot codes; M12 section is tied to named conclusions (the WildVSR and Sec. 6 claims).

## Findings

1. **Major.** Text at fault (Verdict): "With in-domain unlabelled data the gain is gone (36.2% against 36.0% on Base, Table 2), as the authors' note on VoxCeleb2 implies (Sec. 6)." The same claim is repeated in "Where the claims outrun the evidence" ("with LRS3 alone, Base gives 36.2% against 36.0% (Table 2)") and in linkedin.txt ("With only in-domain unlabelled data the gain disappears (36.2% vs 36.0%)").
   Evidence: Table 13 shows the Table 2 USR Base value (36.0) is the 75-epoch run, while USR 2.0's 36.2 is the 50-epoch mean. At equal 50 epochs: USR 37.6±0.7 against USR 2.0 36.2±0.5, a 1.4-point VSR gain beyond both standard deviations. At equal 75 epochs: 36.0 against 36.1. In the same Table 2 row, ASR and AVSR still improve (3.2 to 3.0, 3.0 to 2.9). So "the gain is gone" holds only for VSR at matched 75 epochs. At matched epochs, USR 2.0 reaches the same in-domain VSR WER in two thirds of the epochs, which is the authors' own efficiency claim (App. C.5).
   Fix: "With in-domain unlabelled data the VSR gain is a speed gain: USR 2.0 at 50 epochs (36.2±0.5%) matches USR at 75 (36.0%), and at 75 epochs both reach 36.0 to 36.1% (Table 13), as the authors state (App. C.5)." Apply the same fix to the claims bullet and to linkedin.txt.

2. **Minor.** Text at fault: "\"These robustness gains also translate to improved in-distribution performance\" (Sec. 8) needs out-of-domain unlabelled data".
   Evidence: the Sec. 8 sentence continues "..., since unlabelled data often comes from out-of-distribution sources." The authors attach the condition themselves. The truncated quote then presents their caveat as the review's finding. The rules require quoting claims in full and crediting authors' own caveats.
   Fix: quote the whole sentence and say that the paper scopes the claim to out-of-domain unlabelled data. Keep the Table 13 point as support for that scope, not as an overreach.

3. **Minor.** Text at fault (M02 State of the art): "the [later] DLLM-VSR (2026) reuses its encoder for 19.5% with LRS3 labels only [7]".
   Evidence: DLLM-VSR uses the USR 2.0 Huge encoder (its Table 1: encoder pretraining 3,305 h, which includes LRS2+LRS3 labels), fine-tunes on 433 h of LRS3, and decodes with a 7B diffusion language model. So "LRS3 labels only" is wrong. v2 of the same paper gives 19.4%. The value is also not on the M02 condition (Large, 30 h).
   Fix: "the [later] DLLM-VSR [7] puts a 7B diffusion language-model decoder on the Huge USR 2.0 encoder and reports 19.5% after 433 h LRS3 fine-tuning, a different condition". Alternatively, drop it from the M02 line and keep it only in M12/standing.

4. **Minor.** Text at fault (Verdict): "a lead below the 0.5-point seed spread the paper reports for Base (Table 13)". Also in M12: "is a 0.1-point lead from one run each, so ... is a tie".
   Evidence: Table 13 reports standard deviations for the Base model on in-domain LRS3 (50 epochs), not a spread for Huge on WildVSR. Transferring them to Huge on WildVSR is the reviewer's inference.
   Fix: write "standard deviation" and mark the transfer as the reviewer's estimate with `<!--calc-->`. For example: "a 0.1-point lead, well under the 0.5-point seed standard deviation the paper reports for its Base model on LRS3 (Table 13)<!--calc-->".

5. **Minor.** Text at fault (M12): "1.3% against 1.2% on ASR, so \"matches or outperforms the state of the art\" (Sec. 6) excludes ASR."
   Evidence: in Table 13 the ASR seed standard deviation is 0.1. A 0.1-point difference (1.3 against 1.2 for USR and BRAVEn, Table 2 right, Large) is within it, so "matches" is defensible for ASR.
   Fix: "on ASR it is 0.1 point behind USR and BRAVEn (1.3% against 1.2%), within the 0.1-point seed deviation (Table 13), so the claim holds only as 'matches'".

6. **Minor.** Text at fault (claims bullet 1): "mixes the labelling change with 223 more labelled and 1,323 more unlabelled hours, the Huge size and dropping USR's language model."
   Evidence: Table 7 shows USR with an LM and USR 2.0 without one. Dropping the LM works against USR 2.0, not in its favour, so listing it with the other confounds misstates its direction.
   Fix: "... and the Huge size, while giving up USR's language model, which works against it."

7. **Minor.** Text at fault (M02): "Out of distribution the gap is larger: greedy WER 15.4% against 25.3% on LibriSpeech and 25.0% against 34.7% on AVSpeech (Table 3)".
   Evidence: Table 3 uses greedy decoding. The authors show that beam search narrows the USR/USR 2.0 gap and that very large beams nearly close it (Sec. 5.1, Fig. 3b-c). The reported results use beam 40 (Sec. 4.3).
   Fix: add "under greedy decoding; with beam search the gap narrows, as the authors show (Sec. 5.1, Fig. 3c)".

8. **Minor.** Text at fault (M02): "In audio ASR, Song et al. [8] ... and momentum pseudo-labelling [9] keeps CTC-only targets. The new step is using CTC-conditioned decoder outputs as training targets".
   Evidence: [8] and [9] are not among the papers read (no `read_fulltext` entry, no wiki page), and the population counts only lip-reading/AVSR studies. The sentence reads as a novelty claim across audio ASR without a count.
   Fix: scope the sentence: "Among lip-reading and audio-visual studies (Appendix), the new step is ...". Describe [8] and [9] as cited by the target (Sec. 2), with the target's description.

9. **Minor.** Text at fault (M02 Usual approach): "Unlabelled video is usually labelled once, offline, by an audio model [4]".
   Evidence: no count is given for offline labelling. The only count in the section is "2 of 740" for in-training labels.
   Fix: give a count for offline labelling from the same population, or recast as "The usual way to use unlabelled video is offline labelling by an audio model, as in [4]; 2 of 740 ...".

10. **Minor.** Text at fault (Appendix): "Same-group prior designs: RAVEn, BRAVEn [11], Auto-AVSR and USR".
    Evidence: RAVEn (Haliassos et al., ICLR 2023, arXiv 2212.06246) and Auto-AVSR and USR here are named without citation numbers. Auto-AVSR is [4] and USR is [6].
    Fix: cite RAVEn with a reference entry, and add [4] and [6].

11. **Minor (linkedin.txt).** Text at fault: "At matched data, model size and initialisation it cuts Large-model lip-reading error from 26.9% to 23.7% against USR." Also: "the 17.6% headline also adds LRS2 labels and a bigger model".
    Evidence: 26.9 to 23.7 is the 30-labelled-hour setting (Table 2, left). The headline also adds 1,323 unlabelled AVSpeech hours (Table 7: 2,649 against 1,326). The "gain disappears" line has the epoch mismatch from finding 1.
    Fix: "with 30 labelled hours", "adds LRS2 labels, AVSpeech unlabelled video and a bigger model", and the finding 1 rewording. The rest of linkedin.txt matches the review: the standing, SynthVSR 18.2%, the novelty statement, and WildVSR 38.5 against 38.6.

Count: 11 findings (1 major, 10 minor).
