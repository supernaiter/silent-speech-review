Evaluator: a language model separate from the writer

# Evaluation: Watch Your Speech (arXiv:2610.01012)

Sources checked: target v1 text and supplement (wiki arxiv-2610.01012, sha256 31b082c3…, matches arXiv v1 1 Oct 2026; arxiv-2610.01012-wys is the same paper); Hegde et al. 2023 (arxiv-2403.01087), LipSody (arxiv-2602.01908), SLD-L2S (arxiv-2602.11477) in the wiki; AlignDiT arXiv:2504.20629 v1/v2 (arXiv HTML); DOIs resolved at doi.org and Crossref.

## Findings

1. **major — a prior that the target cites, with the same design, is missing (M07, M06, Verdict).**
   Text at fault: "Of the three that use lip-reader text at use time, LipVoicer [[2]] and LipSody [[5]] steer a diffusion sampler with an ASR classifier, and Hegde et al. [[4]] feed the text into the synthesizer as an input." Also "154 of 157 earlier video-to-speech studies synthesize from video alone", "The five earlier systems that synthesize from video and text", and the Verdict sentence naming only Hegde et al. as the earlier instance.
   Evidence: AlignDiT (Choi, Kim, Sung-Bin, Oh, Chung; arXiv:2504.20629 v1 29 Apr 2025; ACM MM 2025, pp. 10758-10767) is the target's ref. [7] and a row of its Table 1. AlignDiT is trained on LRS3 audio, video and accurate transcripts, uses conditional flow matching ("we adopt the Conditional Flow Matching (CFM) training objective", Sec. 3.3), multimodal classifier-free guidance, and cross-attention in which audio-video features are the queries and text embeddings the keys and values (Sec. 3.2). For video-to-speech it takes text from an off-the-shelf lip reader: "For a fair comparison with LipVoicer, we adopt the same lip reading model (Ma et al., 2023) to obtain pseudo-text labels" (Sec. 5.4). That is the same Auto-AVSR lip reader WYS uses, and the same combination WYS presents as its contribution (ground-truth text in training, lip-reader text at inference, no external classifier, CFG, flow matching, video-query-to-text attention). The writer lessons require every decoder the target cites to enter the population. AlignDiT is in neither topic population, so the M07 count (3 of 157) and the M06 count (5 of 5) are both short by at least one.
   Fix: add AlignDiT [prior, 2025-04] to both populations and recount (M07: at least 4 prior studies with lip-reader text at use time, 2 of them as a learned input without a classifier). Make AlignDiT the deciding prior for M07 and M06: it is closer than Hegde et al. (flow matching, CFG, ground-truth-text training) and the target cites it. Rewrite the Verdict sentence: "Both are standard: AlignDiT [n], which WYS cites as a baseline, already trained a flow-matching synthesizer on ground-truth text with classifier-free guidance and fed it Auto-AVSR lip-reader text for video-to-speech in 2025, and Hegde et al. [4] did the same with a visual TTS in 2023." Change the Question for the authors to ask why AlignDiT is described only as a "Diffusion transformer based model" and not as a text-guided model in Sec. 5 and Table 8.

2. **major — the standing leaves out a stronger prior result and an internal inconsistency in the target's Table 1.**
   Text at fault: "WYS … was level with the best video-to-speech systems in its own Table 1"; verdict.json `prior_best` and `today`; M07 State of the art "LipVoicer remains the most intelligible system".
   Evidence: AlignDiT's own video-to-speech table gives 19.513% WER against 21.164% for LipVoicer under one protocol (Whisper-large-v3 scorer, Auto-AVSR lip-reader text, LRS3). So the best prior intelligibility result is AlignDiT's, under a scorer other than the target's. WYS's Table 1 lists AlignDiT at 29.6671% LRS3 WER, about 10 points worse than AlignDiT reports, and states neither how the row was produced nor whether lip-reader text was given to AlignDiT. Under the target's own scorer WYS trails LipVoicer on WER on both corpora and Faces-to-Voices on LRS3 LSE-C. "Level with the best" is generous: on intelligibility it is behind the best prior.
   Fix: state the standing as "behind the best prior on word error (LipVoicer 22.24% against 23.73% on LRS3 under the target's scorer; AlignDiT reports 19.51% against LipVoicer's 21.16% under Whisper-large-v3 with the same lip reader), best on LRS2 synchronization." Update `standing.at_publication`, `prior_best` and `short` to match. Add to "Where the claims outrun the evidence": the AlignDiT row in Table 1 (29.67%) disagrees with AlignDiT's own result (19.51% with the same lip reader), and the target does not say whether it gave AlignDiT lip-reader text. Add the matching question for the authors.

3. **minor — the sync "state-of-the-art" claim is misstated for LRS3 LSE-D.**
   Text at fault: "The abstract's synchronization "state-of-the-art" holds on LRS2 only." (Verdict); "sync best on LRS2 only" (`short`); LinkedIn "on LRS3 Faces-to-Voices still scores higher".
   Evidence: Table 1, LRS3 LSE-D: WYS 7.2586, FTV 7.2633, so WYS is best on LRS3 LSE-D by 0.005. It trails only on LRS3 LSE-C (7.0148 against 7.0996).
   Fix: "holds on LRS2 for both measures and on LRS3 only for LSE-D, by 0.005; Faces-to-Voices has the higher LRS3 LSE-C." Apply the same wording in `short` and in linkedin.txt.

4. **minor — the Hegde et al. synchronization comparison cites only LRS2.**
   Text at fault: "Hegde et al. report LRS2 LSE-C 8.083 with another implementation (Table 3, [[4]])".
   Evidence: Hegde et al. Table 1 also gives LRS3 LSE-C 7.886 and LSE-D 6.850, above WYS's LRS3 7.01 and 7.26. That bears directly on the LRS3 claim, though with a different SyncNet implementation (Wav2Lip repository).
   Fix: add "and LRS3 LSE-C 7.886, LSE-D 6.850 (Table 1)", keeping the different-implementation caveat.

5. **minor — the M06 usual-approach count is presented as the whole field.**
   Text at fault: "The five earlier systems that synthesize from video and text (Appendix)".
   Evidence: automated video and movie dubbing from script plus video has many earlier decoders with text-video attention alignment (e.g. Neural Dubber 2021, HPMDubbing 2023, StyleDubber 2024, EmoDubber, AlignDiT 2025). The audit's own fulltext pattern names HPMDubbing, StyleDubber and EmoDubber, but they are not in the population. The verdict (standard) is unaffected, but the count is not a field count.
   Fix: write "Five earlier systems in this topic table …", add AlignDiT (finding 1), and in the Appendix say that dubbing decoders known only by name are counted as having no source text (writer lesson: do not drop known studies).

6. **minor — inferences worded as facts.**
   Text at fault: "the new parts add 0.93 points from one run each" (M06) and the M03 cell "One run per setting".
   Evidence: the target reports no seeds or run counts (Sec. 4.2; nothing in the supplement). The number of runs is not stated, so "one run each" is the reviewer's inference.
   Fix: "the new parts add 0.93 points, with no seeds or repeated runs reported (Sec. 4.2)<!--calc-->"; set the M03 cell to "Runs and seeds not stated".

7. **minor — the authors' concession is overstated.**
   Text at fault: "a ceiling the authors concede (Conclusion)".
   Evidence: the Conclusion says "A current limitation is the reliance on lip-reading accuracy at inference." Sec. 5.3 says the system is "poised to 'scale up'" with better lip reading. The authors do not concede that output WER exceeds input-text WER; that comparison (Table S3 against Table 1) is the reviewer's own.
   Fix: "…a gap the authors do not discuss; they name only the reliance on lip-reading accuracy as a limitation (Conclusion)." Credit Table S3 as the source of the 14.60% and 19.10% lip-reader WERs, with "(Table S3, lip-reader benchmark WER on the test sets)".

8. **minor — length and banned phrase.**
   Text at fault: the body from "## Verdict" up to the Appendix is about 7,140 characters; the Appendix has "plain video-to-speech without text conditioning are excluded".
   Evidence: rule 11 caps the body at 7,000 characters; "without text" is on the banned list.
   Fix: shorten the body by about 200 characters (for example, drop the Table 7(c) LSE-C pair or merge the two MOS bullets); write "plain video-to-speech with no text conditioning".

9. **minor — process note in the JSON.**
   Text at fault: `<slug>.json` → "reading": "Target read in full (text, tables, supplement) with the public code for unstated conditions. Comparators read at the passages holding …".
   Evidence: the writer lessons say no process notes go in JSON values; this field describes the reading process.
   Fix: drop the field, or reduce it to the list of comparator locations cited ("Hegde et al. 2023 Secs. 3.2, 3.2.2, Tables 1 and 3; LipSody Sec. 3; SLD-L2S Table 1").

10. **minor — LinkedIn text repeats the missing prior.**
   Text at fault: "Feeding lip-reader text into the synthesizer without a guiding classifier is the design of Hegde et al. (ACM MM 2023), which the paper does not cite."
   Evidence: see finding 1. AlignDiT (2025, cited by the target as a baseline) used the same design with the same lip reader. The other LinkedIn numbers check out: 23.7 vs 22.2, 20.1 vs 14.6, 20.1 vs 29.4, about 97%, and Auto-AVSR for both the lip reader and the scorer.
   Fix: "…is the design of Hegde et al. (ACM MM 2023, not cited) and of AlignDiT (2025), which the paper lists only as a plain baseline." Also apply the LRS3 LSE-D correction from finding 3.

Checked and correct: all Table 1, 2, 3, 7 and S3 numbers quoted; the 97% and 0.93-point arithmetic; 1.62 against 1.49 points; quotes from Secs. 1, 5.1 and 5.3; the MOS interval overlap (3.92±0.19 against 3.73±0.19); 10 samples per dataset; the shared author Yoori Oh with LipSody; the prior, concurrent and later labels (LipSody and SLD-L2S 2026-02 prior; LipAdapter at Interspeech 2026 concurrent); every DOI and arXiv id matches its title; Hegde et al. venue (MM '23) confirmed by Crossref.

Count: 10 findings (2 major, 8 minor).
