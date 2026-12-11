Evaluator: a language model separate from the writer

# Evaluation: Leveraging LLMs in VSR (arXiv 2506.02012)

Source checked: `papers/arxiv-2506.02012/source/text.txt` (arXiv v1, 27 May 2025; this is the target paper). Comparators read: arxiv-2408.02369 (NPU-ASLP 2024), arxiv-2506.02010 (CNVSRC 2024), arxiv-2406.10313 (CNVSRC 2023), arxiv-2401.06788, arxiv-2312.07254 (GUA-Speech), arxiv-2410.16438 (AlignVSR), arxiv-2409.12319 (Llama-AVSR), arxiv-2511.07253 (Omni-AVSR), arxiv-2509.14880 (Jain and Harte), arxiv-2401.06390 (LCB-NET), arxiv-2401.09759 (SlideAVSR), arxiv-2403.05583 (Benster et al.). The work dir audits were also read.

## Verified without change

- All numbers in the body match the paper's Tables 1-4 and Sec. 3.1 (49.32, 45.20, 42.94, 42.50, 41.86, 43.20, 38.94, 44.75, 41.35, 42.87, 38.18; 182 characters; 30 s; 2,881 / 2,882 / 23,064 clips; 10 h). All `<!--calc-->` arithmetic is correct: 7.71, 3.91, 2.00 (4.4%), 2.92 (7.0%), 2.26, 0.44, 0.45 / 0.51 (about 1%), 0.33 / 0.76, and 9.66.
- Quotes "presumed to be available" (Sec. 2.4), "relatively limited" (Sec. 4.3), "careful post-analysis" (Sec. 4.2), "LLMs significantly outperform the Transformer decoder baseline" (Sec. 4.1) and "relatively small" (Sec. 1) are verbatim.
- Is the evaluation set matched? Yes. The 2,881 clips equal the official CNVSRC-Single Eval set (CNVSRC 2023 Table 2, CNVSRC 2024 Table 2: 2,881 videos, 8.41 h). NPU-ASLP 2024 reports 30.47% on "T1.Eval" (R2 ROVER) and 34.27% for M8 Eval.FT. CNVSRC 2024 states that the 2024 evaluation sets "remain consistent with CNVSRC 2023". The training data also lines up: the target's 23,064 + 2,882 clips are a split of Single.Dev (25,947). The track does not line up (finding 2).
- Weak-baseline finding: confirmed. CNVSRC 2024 Table 4 gives 39.66% Eval for the 2024 single-speaker baseline, and the target uses "the pre-trained baseline model provided by the CNVSRC 2024 challenge for the single track" (Sec. 3.3). The Transformer decoder gets 49.32% and the best context-free LLM gets 41.86%. Encoder freezing is not stated anywhere in the paper. Supporting evidence the review could add: the same group's AlignVSR [7] Conformer baseline gives 49.92% on "CNVSRC.Single.Test" (Table 1). The group's in-house baselines sit about 10 points above the challenge baseline.
- M06 `standard` holds. VSP-LLM (arXiv Feb 2024) and Llama-AVSR (arXiv Sep 2024) are prior and read. Llama-AVSR Table II gives "AV-HuBERT LLM + enc 28.3 25.3", and Sec. III says "LLama3.1-8B surpasses Llama2-13B" for ASR. Both are correct as cited.
- Chronology: target first public 2025-05, so the concurrent window is 2024-11 to 2025-11. The labels for NPU-ASLP (2024-08, prior), AlignVSR (2024-10, prior), CNVSRC 2024 (2025-06, concurrent), Jain and Harte (2025-09), Omni-AVSR (2025-11) and Yuan et al. (ICCV 2025) are right. "Nine months earlier" is right (Aug 2024 to May 2025).
- DOIs checked against the publisher registry: APSIPA (pp. 1904-1909), VSP-LLM, Llama-AVSR, CNVSRC 2023, CNVSRC 2024, AlignVSR (ACM ICCIP 2025), Omni-AVSR, Jain and Harte (pp. 18717-18721) and Yuan et al. all resolve to the stated titles and venues.
- Format: body is 6,908 characters by the gate's count, within 2,500-7,000. English only. No pipeline words before the Appendix. `short` has 168 characters and no slot codes. State-of-the-art cells are "–" except M06, which has the same task and set.

## Findings

1. **Major. M07 absence count includes context designs it classified as none.**
   Text at fault:
   - "none of the 440 earlier lip-reading studies gives the decoder a transcript of preceding discourse (Appendix)"
   - "Each clip is decoded from its video alone, with at most a language model over the current utterance"
   - Appendix: "topic or keyword prompt 3 hits, 0 designs"
   - Verdict and linkedin.txt: "absent from all 440 earlier lip-reading studies"

   Evidence: the 440-study population is "visual or audio-visual speech recognition studies", not lip-reading studies. It includes two January 2024 prior works that both carry `decision: include` in the M07 audit and are dated prior by their arXiv ids:
   - LCB-NET (arXiv 2401.06390) "adopt[s] a bi-encoder architecture to simultaneously model audio and long-context biasing" from video slides.
   - SlideAVSR / DocWhisper (arXiv 2401.09759) is "an AVSR model that can refer to textual information from slides" via OCR. It reports "up to 14.3%" improvement over Whisper.

   Both give the recognizer text beyond the current clip at use time, which is exactly the inclusion rule's "topic, keyword or description prompt" class. The audit counted SlideAVSR only for merging consecutive utterances. The narrow claim still holds: no prior gives a lip-video recognizer a transcript of preceding discourse. The usual-approach sentence, the "0 designs" count and the "lip-reading studies" label are wrong as written.

   Fix:
   - Either restrict the population to recognizers that take lip or face video and restate the denominator, or keep 440 and call it "visual or audio-visual recognition studies".
   - Record LCB-NET and SlideAVSR as 2 prior use-time text-context designs (slide text, audio-led AVSR). Cite them as the closest priors read.
   - Keep `ahead` by design narrowed to "a transcript of the preceding discourse given to a lip-only recognizer".
   - Change the usual-approach sentence to "...at most a language model over the current utterance; the two earlier designs that add text at use time take it from on-screen slides for audio-led recognition [n][n]".
   - Apply the same wording in linkedin.txt.

2. **Minor. Standing matches the set but not the track, and the best result on the set in the cited report is missing.**
   Text at fault:
   - verdict.json `today`: "30.47% [@wang2024npuaslp]; no later study in the Appendix reports this evaluation set"
   - `basis`: "Same 2,881-clip evaluation set and metric; the earlier system used no LLM and no context..."

   Evidence: CNVSRC 2024 Table 5 lists 30.46% for the NPU-ASLP 2024 system (team T237) in the T1 Fixed Track (challenge data only). The target adds an externally pretrained Qwen2.5 LLM and transcripts from an external ASR system (PaddleSpeech, Sec. 3.1). Those are open-track conditions. The same table, in the review's own reference [5], gives the T1 Open Track best as 30.06% (team T170) on the same evaluation set. That is lower than 30.47%. The class "below the best" does not change.

   Fix:
   - Name the track in `basis`: "fixed-track system; the target uses external pretrained LLM and ASR, as in the open track".
   - Set `today` to "30.06% open track, CNVSRC 2024 leaderboard [@liu2025cnvsrc2024] [concurrent]; 30.47% fixed track [@wang2024npuaslp]".
   - Add one clause in the Verdict's first sentence: "the challenge report gives 30.06% in the open track [5]".

3. **Minor. The M06 denominator for earlier systems on this set is wrong.**
   Text at fault:
   - "all three earlier systems read on this evaluation set use one [6] [7] [2]"
   - Table: "3 of 3 earlier systems on this set (3)"
   - slots.json `n: 3, matched: 3`

   Evidence: the Appendix itself lists four earlier systems read on the set (it adds NPU-ASLP-LiAuto [11], 34.76%). The population also includes GUA-Speech (arXiv 2312.07254, Dec 2023). GUA-Speech is a CTC plus bi-transformer system with "a CER of 38.09% on the Eval set" in the fixed track. The CNVSRC 2023 leaderboard (Table 4) has five T1 fixed entries, from 34.76% to 41.62%. GUA-Speech also shows that a 2023 fixed-track entry without an LLM (38.09%) already edged the target's best (38.18%). The context-free 41.86% would have ranked last among the 2023 fixed-track entries.

   Fix:
   - Count 5 of 5 published earlier systems on the set: CNVSRC 2023 baseline, NPU-ASLP-LiAuto, GUA-Speech, AlignVSR and NPU-ASLP 2024. All use CTC/attention. Set `n` and `matched` to 5, add GUA-Speech to the Appendix and references, and optionally add the 38.09% comparison to the M06 section.

4. **Minor. A prior lip-conditioned LLM corrector is dated as unresolved.**
   Text at fault: Appendix second-pass topic, "LLM error correction 0 lip-reading designs. [Concurrent]: LLM error correction for audio-visual recognition in 2 studies."

   Evidence: the audit bins LipGER (in24-lipger / isca-ghosh24b) as `date_unresolved`. It is Interspeech 2024 (arXiv June 2024), so it is prior. It is an LLM generative error corrector conditioned on lip video. The writer lessons require checking the real year of index-year-empty candidates. With 146 of 739 studies unresolved, that bin is large.

   Fix: date LipGER as prior and name it in the Appendix as "1 prior audio-visual LLM correction design (LipGER, lip-conditioned correction of an audio recognizer)". Resolve years for the other date-unresolved hits in both M07 topics. The verdict does not change, because polishing is not claimed `ahead`.

5. **Minor. The identity of the test set is stated as fact in the Verdict but treated as open elsewhere.**
   Text at fault:
   - Verdict: "On the CNVSRC-Single evaluation set (the paper's 2,881-clip test set)"
   - M11 cell: "not named as the official set", verdict `not reported`
   - Question 1

   Evidence: the paper never says "evaluation set" and gives 10 h, not 8.41 h. The identity is an inference from the clip count. M11 is also marked `not_reported` while its cell describes a reported test set. The SKILL checklist forbids `not_reported` with a filled cell.

   Fix:
   - Verdict: "On the 2,881-clip test set, which matches the official CNVSRC-Single evaluation set in clip count, ...".
   - Set M11 to `standard`, with the note "official Eval clip count, hours misreported". Keep the question.

6. **Minor. The source of the context audio is misattributed.**
   Text at fault: "ASR output from the audio of the same broadcast, which a silent user cannot supply and the challenge withheld from participants [5]".

   Evidence: [5] says that "the text and audio of the evaluation data remain confidential". The target's context is "a 30-second audio segment preceding each video clip ... retrieved from the raw video" (Sec. 3.1). That segment lies outside the evaluation clips and outside any released data. The authors co-organised the challenge, which is why they had the raw videos.

   Fix: "...which a silent user cannot supply; it comes from the raw broadcast outside the released challenge data, whose evaluation audio was withheld from participants [5]".

7. **Minor. An untested-context claim overlooks the authors' footnote.**
   Text at fault: "Context built from the reader's own outputs is not tested (Tables 2 and 4)."

   Evidence: footnote 1 (Sec. 2.4) reads: "Our experiments showed that there is not much difference for various types of contexts, as long as it contains sufficient indicating words for the topic." The authors claim to have tried several context types but report neither the types nor the numbers.

   Fix: "The authors report that 'various types of contexts' made 'not much difference' (footnote 1, Sec. 2.4) but give neither the types nor the numbers. No table shows context built from the lip reader's own outputs."

8. **Minor. The M07 component name is inconsistent.**
   Text at fault: the heading "### M07 Use-time auxiliary information: ..." against the table row "M07 Lexicon and LM".

   Fix: use the rendered slot name in the heading, "M07 Lexicon and LM: preceding transcript and self-refinement".

9. **Minor. The Omni-AVSR paraphrase is slightly stronger than its source.**
   Text at fault: "Omni-AVSR (2025) finds VSR gains growing up to 32B but favours 1-3B models for cost [8]".

   Evidence: Sec. III says "performance improves with larger LLMs, with higher gains observed on more challenging tasks (e.g., VSR) ... LLMs in the 1–3B parameter range represent a favorable trade-off". It does not say that VSR gains grow all the way to 32B.

   Fix: "finds that performance improves with LLM size up to 32B, with larger gains for VSR, but favours 1-3B models for cost [8]".

Count: 9 findings (1 major, 8 minor).
