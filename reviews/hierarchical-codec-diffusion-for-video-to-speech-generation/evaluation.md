Evaluator: a language model separate from the writer

# Evaluation: Hierarchical Codec Diffusion for Video-to-Speech Generation (arXiv 2604.15923)

Sources checked: target arXiv v1 (first public 2026-04-17), the wiki copy of the source text (sha256 689da254…, matches the manifest); Faces-to-Voices (arXiv 2503.16956 and the CVF text), V2SFlow (2411.19486), ImaginTalk (2503.14928), Metis (2502.03128), Watch Your Speech (2610.01012, v1 2026-10-01), DiffV2S (CVF 2023 text); arXiv API for DEmoFace (2502.01046), AlignDiT, SLD-L2S; Crossref for the AlignDiT DOI. Published reviews read from origin/main (f0024532): V2SFlow, SLD-L2S, NaturalL2S, LipVoicer, beyond-intelligibility (C3LS). There are **no** Faces-to-Voices or Watch Your Speech reviews on origin/main or on any remote branch. The only versions are the unpublished work-dir drafts in /mnt/project-files/automation/work/{from-faces-to-voices-…, watch-your-speech-…}/, which were used for the consistency check (finding 14).

Body length (Verdict to before Appendix, calc tags removed): 6,987 characters, inside the limit. English only. No banned or pipeline words before the Appendix.

## Findings

**1. Major. The standing anchor is dismissed on a false split claim.**
Text: "while V2SFlow-V reported 28.5% on another split [[3]]" (Verdict), and "V2SFlow-V 28.5% on the SVTS split" (verdict.json `prior_best`).
Evidence: Faces-to-Voices §4.1 says "We split the dataset in accordance with previous works [5, 6, 52] [DiffV2S, Intelligible, SVTS], ensuring no speaker overlap". V2SFlow §III-A says "we adopt the unseen train-test split from SVTS". The two papers use the same LRS3 split. What differs is the recognizer: ground-truth WER is 2.29% in FTV's Whisper Medium setup and 2.5% in V2SFlow's Table I. The unpublished FTV draft review also calls V2SFlow-V a result "with its own recognizer", not on another split. V2SFlow-V (28.5%, Nov 2024) is therefore the lowest prior video-only WER on this split, and it is below HiCoDiT's 29.41%, although under a different scorer. Under one scorer (Auto-AVSR in WYS), the order flips: FTV 29.14% against V2SFlow-V 29.61%.
Fix: "while V2SFlow-V reported 28.5% on the same speaker-disjoint split under its own recognizer [[3]], and under one Auto-AVSR scoring Faces-to-Voices and V2SFlow-V swap order (29.14% against 29.61%) [[4]]". Update `prior_best` and `basis` in verdict.json to match.

**2. Major. The M12 section does not validly undo the conclusion it names, because two of its "three scorings" come from one scorer.**
Text: "Faces-to-Voices scores 30.45%, 30.37% and 29.14% under three scorings [[2]], [[4]], a 1.31-point spread, larger than HiCoDiT's 0.96-point lead<!--calc-->". Also "30.37% … in the same table, 30.45% … in its own paper" (verdict.json) and "Faces-to-Voices 30.37% … in its own Table 1" (Verdict).
Evidence: FTV Table 2 reports 30.45% at 10 steps and 30.37% at 1000 steps, both scored with Whisper Medium. The 0.08-point gap comes from sampling steps, not from the scorer. The target's FTV LRS3 row (30.37, UTMOS 3.99) is FTV's own 1000-step row. The target's ground-truth rows (2.29 / 8.93) and its DiffV2S rows (41.07 / 54.86) are also identical to FTV's Table 2. The target says DiffV2S is "cited in their original publications" (§5.1), but DiffV2S's own paper reports 39.2% on LRS3 and 52.7% on LRS2 (DiffV2S Table 1). The DiffV2S rows are therefore FTV's re-scoring. Every Table 1 row is thus on FTV's Whisper Medium footing, so a cross-paper scorer spread cannot reverse the within-table ordering.
What does undo "leading performance on key metrics, including overall speech quality (UTMOS, DNSMOS), intelligibility (WER)" (§5.2) is the paper's own data:
- UTMOS on LRS3 is 3.84 against FTV's 3.99 (Table 1).
- On LRS2, FTV has both lower WER and higher UTMOS (Table 2), despite "Similar trends are observed on LRS2".
- The 0.96-point LRS3 lead comes from one run with no test-set size.

Fix: rebuild the M12 section on those facts and on the copied-row inconsistency. Drop the "three scorings" sentence and its calc, and correct the verdict.json `basis`. Alternatively, drop the M12 section and leave M12 to the table, because the LRS2 reversal is already in the Verdict.

**3. Major. "Trained without LRS3" overstates the cross-corpus strength.**
Text: "Matching LRS3-trained systems after training only on VoxCeleb2 is its real strength" (Verdict). Also "trained without LRS3" (`short`), "the target is trained on VoxCeleb2 only" (standing.task), "No LRS2 or LRS3 training data" (M01 note), and in linkedin.txt "without training on LRS3 at all" and "That cross-corpus result is the paper's real strength".
Evidence: the lip features come from "AV-HuBERT-Large" (§5.1; ref [47]). Every released AV-HuBERT Large checkpoint is self-supervised-pretrained on LRS3 plus VoxCeleb2-En (Shi et al., ICLR 2022). The VSR checkpoints are also fine-tuned on LRS3 transcripts. The paper does not say which checkpoint it uses. This is an inference, so word it as one. LRS3 training data therefore entered the frozen front end. The same front end is used by V2SFlow and DiffV2S (V2SFlow §II). The no-LRS3 claim holds only for the generator.
Fix: "Matching LRS3-trained systems with a generator trained only on VoxCeleb2 (the frozen AV-HuBERT front end was pretrained on LRS3) is its real strength". Apply the same change to `short`, standing.task, M01 and linkedin.txt. Add a question on which AV-HuBERT checkpoint was used.

**4. Major. A same-group prior that the target itself cites is missing, and the level-split novelty is not bounded against it.**
Text: "The level split is new (Appendix)" and "No prior study assigns different visual cues to different codec levels (read: [[5]], [[6]])".
Evidence: target ref [63] is Ye, Cao, Shan, "Emotional Face-to-Speech", ICML 2025 (arXiv 2502.01046, v1 2025-02-03). Its abstract describes "a discrete diffusion transformer … built upon a multi-level neural audio codec", "tailoring vocal styles based on facial emotion and identity", "a coarse-to-fine curriculum learning algorithm for multi-level token processing" and "enhanced predictor-free guidance". HiCoDiT uses that guidance ("enhanced predictor-free guidance [63]", §4.4). DEmoFace is text-conditioned, so it falls outside the codec screen's population. Even so, the rules require naming same-group earlier designs and the target's own cited priors, and it is the closest prior for "face cues and codec levels". It is also the cited ancestor of the ImaginTalk/HiCoDiT backbone.
Fix: read DEmoFace and state whether it assigns cues per codec level. Add it to M06 as a same-group prior (text-input, excluded from the video-only count) and to the Appendix codec screen. Bound "The level split is new" to video-only systems, or retract it if DEmoFace already splits cues by level.

**5. Minor. The UTMOS gap is wrong.**
Text: "HiCoDiT, at 64 steps, is about one point lower in WER and 0.15 lower in UTMOS<!--calc-->".
Evidence: against the cited 10-step FTV (4.031), the gap is 4.031 − 3.84 = 0.19. The 0.15 figure is the gap to the 1000-step row (3.99).
Fix: "0.19 lower in UTMOS".

**6. Minor. The Metis prompt is misdescribed.**
Text: "adds a prompt cut from the target utterance [[6]]" (M06) and "with an audio prompt from the target utterance" (Appendix).
Evidence: Metis §4.2 (lip-to-speech) uses a prefix of the target only in training. At test it says that "directly using part of the target audio as a prompt may lead to information leakage" and uses "speech randomly selected from SeedTTS test-en as prompts".
Fix: "with an audio prompt (a target prefix in training, unrelated SeedTTS speech at test)". Its LRS3 WER, 31.03% (Metis Table 5), can be given as another condition.

**7. Minor. The panel size is stated in the paper.**
Text: "rests on a 53.9% to 45.5% A/B split with no stated panel size (Table 4)". Also the question "how many listeners and pairs entered the A/B test?"
Evidence: §5.2 states "subjective evaluation with 20 participants" and "30 samples from the test set". The A/B paragraph does not say whether the same panel was used.
Fix: "…a 53.9% to 45.5% A/B split (Table 4), from a 20-listener, 30-sample study whose A/B pairing is not described". Narrow the question accordingly.

**8. Minor. Systems are grouped by condition inconsistently, and LipVoicer is missing.**
Text: "a [concurrent] one-recognizer table puts video-only systems at 29.14% to 29.67%" (Verdict, M12, linkedin), with AlignDiT counted as video-only and "text-conditioned systems reach 22.2% and 23.7%, another condition".
Evidence:
- AlignDiT synthesizes video-to-speech from Auto-AVSR lip-reader text in its own paper. The unpublished WYS draft quotes AlignDiT §5.4, and the published C3LS review calls it a "lip-and-text flow-matching synthesizer". In WYS Table 1 it is not stated whether AlignDiT received that text.
- LipVoicer is cited by the target ([64], §2) but not compared. The published V2SFlow, NaturalL2S and SLD-L2S reviews all name it (21.4% own ASR, 20.62% Auto-AVSR) as the lip-reader-guided bound.

Fix: "video-only systems at 29.14% (FTV) and 29.61% (V2SFlow-V); AlignDiT (29.67%) and LipVoicer (22.24%), cited by the target but not compared, use lip-reader text".

**9. Minor. The claim is quoted only in part.**
Text: ""HiCoDiT introduces the first discrete diffusion model for VTS trained from scratch" (Sec. 2)".
Evidence: the full sentence continues ", which explicitly integrates the speech hierarchy prior, bridging the gap between video and speech." The rules require quoting claims in full. The relative clause is non-restrictive, so ImaginTalk still refutes the main clause, but the reader should see the whole sentence.
Fix: quote the full sentence.

**10. Minor. The efficiency comparison mixes FTV rows.**
Text: "64 Euler steps (Sec. 5.1) is over six times the 10 of Faces-to-Voices [[2]]".
Evidence: the FTV row that the target beats (30.37 / 3.99) is FTV's 1000-step output (FTV Table 2). Against that row HiCoDiT uses fewer steps. The 6.4× ratio holds only against FTV's 10-step row (30.45 / 4.031), which HiCoDiT also beats on WER.
Fix: "64 steps against FTV's 10, whose 10-step output (30.45%, 4.031) is within about a point of HiCoDiT; the target's FTV row is FTV's 1000-step output".

**11. Minor. The M05 note overstates the overlap with ImaginTalk.**
Text: "Same face cues as ImaginTalk [@ye2025shushing]" (slots.json M05).
Evidence: ImaginTalk takes lips from its own discrete lip aligner (vq-wav2vec tokens refined by RoBERTa) and identity from ArcFace plus FaceNet. HiCoDiT uses AV-HuBERT-Large lips and ArcFace alone. Only Poster2, ArcFace and the GE2E target are shared.
Fix: "Poster2 expression and ArcFace/GE2E identity as in ImaginTalk; lips from AV-HuBERT instead of ImaginTalk's lip aligner".

**12. Minor. Citation details are wrong or missing.**
Text: ref 7, AlignDiT, given as "*arXiv preprint*, 2025". Ref 3, V2SFlow, has no DOI.
Evidence: Crossref lists 10.1145/3746027.3754577 as AlignDiT, *Proceedings of the 33rd ACM International Conference on Multimedia*, pp. 10758–10767, and the target cites it as ACM MM'25. The published V2SFlow review gives doi:10.1109/ICASSP49660.2025.10889780. All arXiv ids match their titles: 2604.15923, 2503.16956, 2411.19486, 2610.01012, 2503.14928, 2502.03128 and 2504.20629.
Fix: correct the venue, pages and DOI for AlignDiT in the .md, .bib and refs.json. Add the V2SFlow DOI.

**13. Minor. The table and the "Usual approach" lines give no counts, and the M12 state-of-the-art cell is not a protocol.**
Text: "Usual approach:" for M06 and M12 have no counts. slots.json gives `matched: null` for M06 and M12 although both have their own audits. The M12 state-of-the-art cell reads "[[4]] (2026): 29.14% WER, one recognizer".
Evidence: review-format.md rule 5 asks for "the default design, with counts". The audits support design counts with denominators, for example 2 prior codec generators from video out of the 165-study population, and the evaluation protocols. 29.14% is FTV's re-scored result, not an evaluation protocol of WYS.
Fix:
- Put one design count with its denominator into each Usual approach line, and set `matched` and `n` from the audits.
- For M12, either name the protocol ("one Auto-AVSR scorer for all baselines on LRS2/LRS3") or use "–".

**14. Minor. Consistency with the sibling reviews.**
The Faces-to-Voices and Watch Your Speech reviews are not published on origin/main. Their work-dir drafts agree with this review on HiCoDiT's 29.41% against 30.37% and on the [later]/[concurrent] labels:
- HiCoDiT is [later] in the FTV draft.
- WYS (v1 2026-10-01) is [concurrent] to HiCoDiT (v1 2026-04-17), at 5.5 months.
- The published SLD-L2S review calls HiCoDiT [concurrent] (SLD-L2S v1 is 2026-02-12, two months earlier), which matches.

They disagree on two points, covered by findings 1 and 8: V2SFlow-V's split (the FTV draft says "its own recognizer") and AlignDiT's input (the WYS draft says lip-reader text). The published SLD-L2S review repeats "without LRS3 training" for HiCoDiT. If finding 3 is applied, that wording becomes a cross-review inconsistency to fix later; there is nothing to change here.

**15. Minor. linkedin.txt carries findings 2, 3 and 8.**
Text: "without training on LRS3 at all"; "That cross-corpus result is the paper's real strength"; "Under one recognizer, video-only systems sit between 29.14% and 29.67%, so a sub-point lead is not a ranking."
Evidence: see findings 3 and 8. HiCoDiT is not in WYS's table, so the one-recognizer range says nothing direct about HiCoDiT's rank. The point that does hold is that the 0.96-point lead comes from one run, alongside the LRS2 reversal and the lower UTMOS.
Fix: "Its generator never saw LRS3, though its AV-HuBERT lip encoder did. The lead over Faces-to-Voices is under one point from one run, its UTMOS is lower, and on LRS2 Faces-to-Voices wins on WER and UTMOS." The rest of linkedin.txt (the 1.24 / 4.58 ablation, ImaginTalk, the open questions) matches the review and the paper.

Checked and correct: all Table 1, 2, 3, 4 and 5 numbers quoted (29.41, 30.37, 3.84, 3.99, 38.09, 39.99, 3.88, 3.68, 0.5368, 0.5222, 30.65, 44.57, 29.60, 3.92, 53.9, 45.5, 3.07); the calcs 1.24, 4.58, 4.0%, 10.3%, 0.96, 1.31 (arithmetic only) and 6.4×; the ImaginTalk quotes ("12 linear heads for 12 level tokens", "Dual-adaLN across channel and temporal"); the authorship overlap (Ye, Shan); that ImaginTalk is uncited; the 261.5 h, 64 steps and 200k iterations; and the authors' concession on speaker similarity and expressiveness (§5.2).

15 findings: 4 major (1, 2, 3, 4), 11 minor.
