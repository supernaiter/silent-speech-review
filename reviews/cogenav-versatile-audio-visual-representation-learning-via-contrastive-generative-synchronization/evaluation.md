Evaluator: a language model separate from the writer

Evaluation of the CoGenAV review (wiki pid arxiv-2505.03186). Sources: wiki source text of the target (v2, 15 May 2025), arXiv v1 PDF (6 May 2025, fetched for this evaluation), wiki source texts of Whisper-Flamingo (arXiv 2406.10082v3), RAVEn (2212.06246v2), USR (2411.02256), USR 2.0 (2602.19316), VATLM (2211.11275), P&U net (2209.01768v1), Whisperer (isca-prajwal24-lipreaders), SyncVSR (2406.12233), Ma et al. 2021 (2104.05418), AVEC (2301.01456), AD-AVSR (2508.07608), Crossref for all DOIs.

## Findings

1. **major. Standing uses v2 numbers, not the first public version.**
   Text: "At its first release in 2025 ... its 20.5% lip-reading WER trailed RAVEn" (Verdict, `standing`, `short`, LinkedIn); "2.6% WER with babble at 0 dB" (Verdict, M06).
   Evidence: arXiv v1 (6 May 2025, the first public version) reports CoGenAV Large VSR **22.0%** (abstract; Table 1; Sec. 4.1 "our CoGenAV Large achieved a WER of 22.0") and, in Table 2, a 0 dB babble WER of **4.4%** for Large (5.7% Base), with frozen Whisper at 38.17% and fine-tuned Whisper at 20.6%. v1 Table 4 (clean AVSR) does not list Whisper-Flamingo at all, but still claims a new state of the art. v2 (15 May, nine days later) changes these to 20.5%, 2.6% and 34.2% and adds Whisper-Flamingo's 1.4%. Nothing in v2 explains the changes. v2 Table 7 shows the 2.6% depends on the modality-dropping setting (3.0% with the other setting).
   Fix: give the standing at first public with v1 numbers (clean 1.27%; VSR 22.0% against RAVEn's 19.3%; noisy 4.4%). Give the v2 values as the revision. Add a "claims outrun" bullet: the headline numbers moved between versions nine days apart, v1 claimed a clean state of the art without listing Whisper-Flamingo's 1.4%, and there are no repeated runs. Update `standing`, `short`, `position`, the M06 text and LinkedIn.

2. **major. The M06 `ahead` (rule b) rests on a noise condition that is inferred, and the paper's own baselines argue against it.**
   Text: "The noisy comparison is close to matched ... The paper's audio-only fine-tuned Whisper scores 20.6% (Table 2), the figure Whisper-Flamingo reports for its fine-tuned Whisper under MUSAN babble at 0 dB, which points to the same noise condition"; Verdict "ahead on result".
   Evidence: the target never names its test babble source (Table 2 caption; Sec. 4.2.1). Only the 20.6% coincides. All the other baselines differ from Whisper-Flamingo Table A3 (LRS2, Whisper-Medium):
   - The target's zero-shot Whisper-Medium at 0 dB is 34.2% (v2) or 38.17% (v1). Whisper-Flamingo's zero-shot under MUSAN babble at 0 dB is 42.3% (beam 1) or 37.7% (beam 15).
   - The target's clean zero-shot is 6.4%, against 5.2% (beam 1) or 3.9% (beam 15).
   - The target's clean fine-tuned Whisper is 1.5%, against 1.3%.

   Together this points to a different test mixture, or to the 20.6% being taken from Whisper-Flamingo rather than rerun. Other differences: the target decodes with beam 3, Whisper-Flamingo with beam 1. The target trains with MUSAN babble (Sec. 3.1), and any overlap between training and test noise is unknown. Under the other babble sources at 0 dB, Whisper-Flamingo scores 12.9% (LRS3 babble) and 11.9% (MuAViC babble) at beam 1, so 16.4% is its worst LRS2 babble value, not a fixed reference. Rule (b) needs a matched condition, and this one is not shown.
   Fix: delete "close to matched" and "points to the same noise condition". State that the condition is unmatched and give Whisper-Flamingo's range at 0 dB (11.9-16.4%). Then choose one:
   - (i) Re-base `ahead` on design (a). The audit already records that none of the 12 earlier pretrained-recognizer decoders trains one audio-visual encoder end to end behind a frozen recognizer for both lip reading and audio-visual recognition. This needs the recall sample (finding 12), and the text "Ahead on result, not on design" must change.
   - (ii) Set M06 to `standard` and give the noise result as an unmatched claim.

   Either way, keep the question to the authors about the babble source.

3. **major. "9.50% for the best other earlier LRS2 system [4]" is wrong.**
   Evidence: the Audio-Visual Efficient Conformer (Burchi & Timofte, WACV 2023, arXiv 2301.01456; prior) trains with babble and plots LRS2 audio-visual WER against babble SNR (Fig. 6, "AV* LRS2"). The later AD-AVSR paper (arXiv 2508.07608, Table 1) tabulates that system at 5.0% at 0 dB on LRS2. In the same table, AV-RelScore (Hong et al., CVPR 2023, arXiv 2303.08536; prior) is at 6.2%. Both are below P&U net's 9.50%. None of these uses MUSAN babble (NoiseX babble or LRS2 babble), so none is matched either. P&U net also uses an external language model (its Table II caption).
   Fix: replace with "about 5% for the best other earlier LRS2 system with different babble noise [AVEC]". Cite and read AVEC, and drop "best" for P&U net. The gap to 2.6% (v2) or 4.4% (v1) then becomes small. Under v1 numbers it is under one point, so the "strongest result" framing in the Verdict and `short` needs softening.

4. **major. The M02 (and M03 cell) state-of-the-art line is not like-for-like and is not the best.**
   Text: "**State of the art:** the lowest LRS2 lip-reading WER, 15.4% for [concurrent] USR (2024) ... CoGenAV is 5.1 points behind"; M03 cell "USR 15.4% lip reading".
   Evidence: USR Table 6 lists Auto-AVSR at 3,448 labelled hours with **14.6%** (prior, 2023). USR 2.0 (arXiv 2602.19316, ICLR 2026, [later]; in the collection) reports **12.6%** on LRS2 without a language model, with 656 labelled hours (its Table 8). USR's 15.4% uses a language model; its no-LM value is 16.0%, and the target decodes without one.
   Fix: "at 223 labelled LRS2 hours without a language model, the lowest is [concurrent] USR, 16.0%; with more labelled data, [later] USR 2.0 reaches 12.6%". Recompute the gap with `<!--calc-->`: 4.5 points to 16.0% (v2 20.5%), or 6.0 points (v1 22.0%). Put the same conditions in the M03 cell, or use "–".

5. **minor. USR's [concurrent] label is borderline, and its omission from Table 1 should be framed as an internal inconsistency.**
   Evidence: USR arXiv v1 is dated 4 Nov 2024, which is 6 months and 2 days before 6 May 2025. By day it is prior; by the month-level window in the Appendix it is concurrent. Either way, the target cites USR itself ([10]; Table 3, 1.9% AVSR; Sec. 4.2.2) but leaves its 16.0% VSR out of Table 1, the table of "previous works trained exclusively on the LRS2 dataset".
   Fix: say the paper cites USR elsewhere but leaves it out of Table 1, rather than treating it as a missed prior. If the writer moves to day-level dating, the VSR standing comparator becomes USR's 16.0%.

6. **minor. The M06 description conflates two set-ups.**
   Text: M06 heading "a frozen Whisper fed by a trained audio-visual encoder"; SOTA line "CoGenAV itself ... 1.27% clean".
   Evidence: the clean 1.27% uses Whisper* fine-tuned on LRS2 audio, with the CoGenAV backbone frozen and only a 10M-parameter adapter trained (Sec. 4.2.2). Only the noisy result uses the original frozen Whisper (Table 2).
   Fix: say so in one clause. The clean result does not come from the "encoder trained into frozen Whisper" design.

7. **minor. The paraphrase of the Whisper-Flamingo authors overstates them, and the next sentence does not follow.**
   Text: "Whisper-Flamingo's authors blame their weak LRS2 noise gain on AV-HuBERT weights they 'do not update'; CoGenAV updates them, and without its adapter its noisy WER rises from 3.0% to 7.1% (Table 8)."
   Evidence: the authors write "A potential reason could be that ... we do not update its weights" (Sec. 8.3). Table 8 removes the Feature Adaptation module and does not test updating the encoder.
   Fix: "suggest as a potential reason". Drop the Table 8 clause or move it elsewhere.

8. **minor. The heatmap conclusion belongs to the authors.**
   Text: "Without the loss the alignment diagonal is 'notably bright' (Sec. 5.1, Fig. 2), so the Whisper objective does most of the aligning."
   Evidence: Sec. 5.1 says this itself: "our generative synchronization achieves good alignment even when only using L_Gen".
   Fix: credit the authors and quote their sentence.

9. **minor. The Verdict and the M02 section disagree.**
   Text: Verdict "its 2.1-point lip-reading gain rests on one run per setting"; the M02 section says that gain "likely exceeds run noise", and that only the 0.26-point noisy gain does not.
   Fix: put the reservation on the 0.26-point noisy gain in the Verdict, or drop it (rule 10).

10. **minor. M02 misses the closest named prior and has no count.**
    Text: "LRS2 lip readers train on transcripts; a few add frame-level audio targets".
    Evidence: the target positions its contrastive loss against SyncNet [16] and LatentSync [18] (Sec. 2.1). SyncNet's synchronization classifier with temporally offset negatives is the nearest design to the target's misaligned-negative BCE loss. Ma et al. 2021 is self-supervised pre-training, and SyncVSR predicts audio tokens generatively; neither is a sync-classification loss.
    Fix: name SyncNet as a deciding prior (cite it as the target cites it). Replace "a few" with a count and denominator, or with plain wording that makes no frequency claim.

11. **minor. "The strongest result goes unclaimed" (Verdict).**
    Evidence: the paper does claim the 2.6% (Sec. 4.2.1, "an enhancement of over 70%"), but only against audio-only Whisper.
    Fix: "is never compared with earlier audio-visual systems" (as `short` already says).

12. **minor. The `ahead` audit has an empty recall sample.**
    Evidence: `recall_sample` in the M06 audit is `[]`. SKILL step 4 requires the full-text pattern and its recall sample whenever `ahead` or an absence is claimed. Known-item recall rests on 2 seeds.
    Fix: run it, and record the sample in the Appendix, before keeping `ahead`. This is needed especially if it is re-based on design (finding 2).

13. **minor. The later-work check missed a study, and "checked" is process wording.**
    Text: "none of the 8 later LRS2 studies checked is lower"; "no later LRS2 study checked is lower".
    Evidence: USR 2.0 (arXiv 2602.19316) is in the collection and reports LRS2 1.3% audio-visual (level) and 12.6% visual-only. It is not among the 8.
    Fix: add it, so there are 9 later studies. Write "none of 9 later LRS2 studies reports a lower clean audio-visual WER (Appendix)".

14. **minor. The AV-SepFormer bullet is right but weakly supported.**
    Text: "The 1.6 dB gains over 'Av-HuBERT' (Sec. 4.3, 4.4) are gaps to AV-SepFormer".
    Evidence: Sec. 2.3.2 confirms that the CoGenAV features replace AV-SepFormer's "default 512D visual encoder", so 14.4 to 16.0 dB and 7.4 to 9.0 dB are gains over that encoder, not over AV-HuBERT. The only AV-HuBERT-based separator in Table 4, AvSepChain, is 0.3 dB SDRi and 0.4 dB SI-SNRi behind (with a different head), and it has the higher PESQ.
    Fix: cite Sec. 2.3.2, and state that the margin over an AV-HuBERT-based system is 0.3 dB, not 1.6 dB. In LinkedIn, "the separation gains credited to AV-HuBERT" reads backwards; write "the separation gains claimed over AV-HuBERT".

15. **minor. LinkedIn repeats findings 1-3.**
    Text: it repeats "20.5%", "2.6% ... against 16.4% for Whisper-Flamingo with the same Whisper-Medium".
    Fix: update it together with the review.

Checked without a finding:
- The quotes from Whisperer ("keep the Whisper model weights frozen"; fine-tuning of the AV-HuBERT encoder), Ma et al. 2021, SyncVSR ("standard deviation smaller than 0.5") and USR ("greedy pseudo-labelling") match their sources.
- RAVEn's 19.3%/17.9% (LRS2 Table 9), VATLM Large 24.3%, Whisper-Flamingo 1.4%/1.3%, the 433 h LRS3 fine-tuned AV-HuBERT and beam 1 are correct.
- The calculations 0.13, 2.1, 0.26, 84% and 5.1 are correct (5.1 needs redoing per finding 4).
- All 5 DOIs resolve to the right titles, venues and years (Crossref). The arXiv ids match.
- The body is within the length limit, and no pipeline vocabulary appears before the Appendix apart from "checked".

Count: 15 findings (4 major, 11 minor).
