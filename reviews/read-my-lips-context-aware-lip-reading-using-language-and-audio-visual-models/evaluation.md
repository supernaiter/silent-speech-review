# Evaluation: Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models

Evaluator: a language model separate from the writer

Date: 2026-12-05. Target: arXiv 2611.33117v1, first public 2026-11-24. Checked against the target's full text (all sections, Tables 1-25, Appendices A-F, reference list), the source texts of the named priors where a claim depends on them, the topic tables, and the published USR 2.0, MMS-LLaMA, VALLR and Auto-AVSR reviews.

Severity counts: 5 major, 7 medium, 8 minor (20 findings).

## Checks that pass

- Dating: prior is before 2026-05 and [concurrent] is 2026-05 to 2027-05. DualHyp (arXiv 2510.13281, 2025-10), LipGER (Interspeech 2024), USR 2.0 (arXiv 2602.19316, 2026-02), AlignDiT (arXiv 2504.20629, 2025-04), ReVISE (2022-12), Morrone et al. (2020-10) and Montesinos et al. (2023-06) are all prior. None is labelled [concurrent] or [later], which is correct.
- M07 counts match the dated tally: 539 prior of 633; neural language model 70; LLM named 69; LLM N-best correction 7 unique studies (10 pattern matches, minus 2 false matches and 1 duplicate key); audible-context gap filling 0.
- The missing no-context arm is a real gap. Table 24 (App. D.9) varies only the list shown to the language model and always keeps the context: context only, another video's list, h1 only, first five, all ten. Table 5a has no R→L row without context. No condition gives the N-best list without the context.
- M06 counts match the tally: population 92 (84 prior, 5 [concurrent], 3 date unresolved); mask or filter 54; generative resynthesis 26; gap inpainting 3 after the design check. Montesinos et al. report PESQ 2.21 on GRID with 160-1600 ms gaps (Table 1, Sec. 3.1). The AlignDiT values 35.7 against 39.3 match Table 2. AlignDiT has no wiki page, and its reference entry is labelled as described through the target's tables. The vote figures 39.3 against 38.6 match Table 5a.
- Target numbers match the source: Whisper fills four roles (Sec. 4.2 context; App. B.2 evidence; App. A.3 filter; Sec. 5 scoring). Verified cuts are 91% and 85% (875/958 and 1,217/1,424, Table 6). Context only gives 3.2%. On the hard set, context only gives 23.3% against 8.6% for the lip reader. The USR 2.0 reader gives 43.8% against 35.8%. Noisy WER is 25.5% against 52.0%, with 104.3% under the competing talker. VisualVoice ties under the competing talker. The hard set has 44 windows from 23 scenes, 16 of them from films and animation. The split is by video (App. A.1). The SoA figures are correct: USR 2.0 Huge reaches 17.6% LRS3 VSR with about 2,500 h unlabelled (Sec. 1), and Auto-AVSR reaches 19.1% with 3,448 h (Tables 1-2).
- The DOIs for LipGER, Morrone et al., Montesinos et al., AlignDiT and Auto-AVSR resolve to the stated titles, venues and pages. The arXiv ids match the wiki ids.
- The body is 6,987 characters. The mechanical gate gives 0 FAIL. Its single WARN is the read-count budget, which the reused tables explain. No CJK characters, no tool model names and no listed banned words appear in any review file. The appended M07 and M12 table entries are append-only against origin/main: no candidate, earlier decision or earlier read entry was changed, only new keys and the used_by entry were added.

## Findings

### 1. Major: M12 denominator counts two studies the table itself excludes
- Location: M12 section (Usual approach), the 13-components table (M12 row), Appendix M12 entry, the M12 slot record, component_review M12 entry, and the dated-count and usual-approach entries appended to the published M12 table.
- Evidence: the review says "ASR WER on the synthesized speech in 6 of 7 prior text-and-video-to-speech studies", with "9 unique studies (7 prior, 1 [concurrent], 1 date unresolved)". The dated bins come from all 9 ledger keys of the pattern. The table's own decisions exclude two of them: SLD-L2S (arXiv 2602.11477, lip-to-speech without text) and Mattheyses et al. (AVSP 2010, audiovisual synthesis). Both are dated prior, so both sit inside the 7. The table's population note lists 7 included unique studies: LipVoicer, Hegde et al., VSpeechLM, FunCineForge, DiFlowDubber, Watch Your Speech ([concurrent], 2026-10) and LipAdapter (Interspeech 2026, date unresolved). That leaves 5 included prior studies, not 7. So the counts 6/7 (ASR WER), 7 (listener test), 4 (SyncNet) and 0/7 (confidence interval) are taken over the wrong base.
- Fix: recount over the 5 included prior studies and give the denominator 5. Restate the population as 7 included unique studies (5 prior, 1 [concurrent], 1 date unresolved). Correct the appended published-table entry before publishing, because it carries the wrong base. Use the same base in the slot record (n = 5).

### 2. Major: misquoted claim, and the authors' own concession is not credited
- Location: Where the claims outrun the evidence, bullet 2.
- Evidence: the review quotes "Best results across all metrics" (Sec. 5.1). Sec. 5.1 actually says the method "achieves the best results across all word-accuracy and span-recovery metrics". The quote drops the restriction to word-accuracy and span-recovery metrics. The same paragraph also concedes the tie the review raises: with Auto-AVSR the method is "already on par with or above the stronger USR 2.0 itself". App. D.1 states it outright: "with which it is statistically tied on the pooled cuts".
- Fix: quote the sentence exactly. Say the authors concede the tie in Sec. 5.1 and App. D.1. Keep the reviewer's point as a separate one: the headline is not significant for the Auto-AVSR configuration, and the 8-point USR 2.0 gain has no interval reported in the main text.

### 3. Major: the "strongest confound" leaves out the authors' own checks against Whisper
- Location: Verdict, last sentence; M12 section ("Its weakness is the reference chain ..."); Where the claims outrun the evidence, bullet 4; verdict position text; the LinkedIn draft.
- Evidence: the authors test the Whisper dependence in four ways.
  - Without the verification filter (Table 19, App. D.6), all 2,328 cuts are scored except the 54 with incorrect references. Every score falls, "but differences from the baselines remain within a point and a half of those on verified cuts, with the same significant comparisons".
  - Under Parakeet in place of Whisper (Table 20, Table 21), the 15 noisy-speech methods "retain their ranking". On silenced speech, Parakeet "preserves the relative significance pattern on both verified cut sets", including Parakeet-verified cuts (2,066).
  - Listener preferences track the WER differences "with a Spearman correlation of 0.71 over the 120 windows of the study".
  - The selection's dependence is shown by the authors themselves: its lead over fixed R→G is "not significant under Parakeet" (App. D.6).
  The review says that only Whisper-verified cuts are scored, and presents the four roles as an unexamined confound. What remains open is narrower: Whisper still builds the context and the audio evidence, and the Parakeet check holds those fixed.
- Fix: report the authors' checks first, with their locations. Then restate the remaining issue: the context and the selection evidence both come from Whisper, and only the selection-versus-R→G lead fails the independent scorer. Change the M12 sentence so that it no longer says only verified cuts are scored. Apply the same correction to the verdict position and the LinkedIn draft.

### 4. Major: "What the field needs next" asks for checks the paper already runs
- Location: What the field needs next, bullet 2 (M11 and M12).
- Evidence: the bullet asks for "scoring by a recognizer outside the pipeline, human-checked references". Parakeet plays no role in the pipeline and re-scores all outputs (App. D.6, Tables 20-21). App. A.2 reports manual reference correction: "Where a manual review corrected a reference, the corrected words take the time span of the words they replace". Table 19 excludes "the 54 with incorrect reference transcripts".
- Fix: replace the bullet with something the paper does not do. Two options: an independent scorer for the selection evidence as well, so that the context and the evidence are not both Whisper; or human-transcribed references for the TalkVid test videos, instead of corrected WhisperX output. Keep the speaker-disjoint split request. VoxMM already gives a cross-source test.

### 5. Major: "none conditioned on a transcript" is contradicted by a prior the review itself cites
- Location: M06 Usual approach ("speech-gap inpainting from video and audio context in 3, none conditioned on a transcript"); Appendix M06 ("transcript conditioning 0").
- Evidence: AlignDiT (ACM MM 2025, first public 2025-04, prior) is cited as [9]. The target's Table 7 shows that in the silenced task it receives video, audio, the span location and a transcript. The target's Sec. 3 also cites text-guided inpainting and editing that "regenerate a marked span of a recording from its transcript while keeping the voice" (SpeechPainter, Interspeech 2022, and VoiceCraft, among others). So the absence holds only inside the ledger population, which does not contain AlignDiT. Read as a statement about the field, it is wrong. AlignDiT actually strengthens the standard verdict: video-and-transcript-conditioned span regeneration predates the target.
- Fix: limit the absence explicitly to the 84 ledger studies, and name AlignDiT, plus SpeechPainter as audio-only text-conditioned inpainting, as transcript-conditioned span-regeneration priors from the target's reference list, labelled as described through the target's citation. Make the M06 standard verdict rest on that. In the Appendix, give the transcript-conditioning pattern count, which is 1 (an image-model reference), before the design check reduces it to 0.

### 6. Medium: "The title's claim is not shown" overstates the gap
- Location: Verdict, sentence 3; verdict position text.
- Evidence: Table 24 shows the context carrying information. On the hard set, context only gives 23.3% against 8.6% for the lip reader. With only h1 plus context, the LLM gives 32.0% against 30.7%. App. D.9 also reports that of the spans recovered with the full list, "9% in none of the ten" hypotheses. What is missing is narrower: the context's increment over context-free LLM N-best correction on TalkVid and VoxMM.
- Fix: replace the sentence with the precise gap, for example: "The context's increment over LLM N-best correction without context is never measured; only on the 44-window hard set does context alone match the full list (Table 24)."

### 7. Medium: the authors' own positioning and caveats are presented as the reviewer's findings
- Location: Verdict, sentence 2; M07 paragraph 3; Where the claims outrun the evidence, bullet 3; M06 paragraph 3.
- Evidence:
  - Sec. 3 already places the language stage after GER, LipGER and DualHyp: "or let the LLM combine separate audio and visual N-best lists [27]". It places the generator after audio-visual inpainting: "fills gaps of only up to 1.6 s in a recording from the speaker's face, without a transcript [38, 39]".
  - Sec. 5.2 states "VisualVoice, a model built specifically for speaker separation, comes level with ours", and that at −5 dB babble "USR 2.0 (AV) comes closest to ours".
  - Sec. 5.6 says the selection "is close to the best on silenced speech".
  - App. D.9 concludes "The language model thus treats the list as candidates, which it chooses among and edits using the context", which the M07 paragraph restates.
- Fix: credit each point to the authors with its location, then give the reviewer's addition. For example: the priors show the authors' stated difference is narrow; the VisualVoice tie and the near-tie at −5 dB undercut the "outperforming all baselines" sentence in Sec. 5.2.

### 8. Medium: the noisy-speech average is not "driven by" the competing talker
- Location: Where the claims outrun the evidence, bullet 3.
- Evidence: in Table 3, without the other-talker condition the four-condition means are 26.6% (ours, USR 2.0 as R) and 38.9% (USR 2.0 AV) (inference). USR 2.0 AV still trails by 22.3 points at −10 dB babble and by 14.8 points with seen sound effects. The competing talker accounts for about 16.6 of the 26.5-point average gap (inference). −5 dB babble is the one condition near parity, and the authors flag it themselves (Sec. 5.2; App. D.1, −0.6, CI [−4.5, 2.6], for the Auto-AVSR configuration).
- Fix: say the competing talker inflates the average gap, then give the four-condition comparison with its starting points. Present −5 dB babble as the exception the authors name, not as a typical case.

### 9. Medium: the M12 SoA line cites no work, and the SoA timing in the JSON is wrong
- Location: M12 section (State of the art); the M12 slot record (sota "–"); the component_review M12 state_of_the_art entry.
- Evidence: the SoA line says "the paper exceeds this practice (2026)" and cites no result on the slot's own step. The rules require one. The table's SoA is DiFlowDubber (arXiv 2603.14267, LSE-C 8.31), and the component_review copies it with timing "concurrent". For this target it is prior (2026-03 is before 2026-05). The verdict "standard" also sits next to "exceeds this practice" with no reason given for not calling it ahead.
- Fix: cite the best matching protocol, for example the [concurrent] Watch Your Speech study, which the table records as reporting a confidence interval, or DiFlowDubber's protocol (prior). Correct the timing to prior. Add one clause on why the verdict stays standard, for example that the deciding priors for an absence were not established on the 5-study base.

### 10. Medium: three slots use three different populations without a stated boundary
- Location: Appendix; M12 section; component_review setting.
- Evidence: M06 defines the setting as audio-visual restoration (84 prior). M07 counts the sentence-level lip-reading population (539 prior). M12 counts text-and-video-to-speech studies, which are visual TTS and dubbing (5 prior after finding 1). The rules require one setting definition across slots, or an explicit justification for a narrower one. The target's evaluation (span recovery, window WER under interference, bootstrap over videos) belongs to the restoration population, not to dubbing.
- Fix: either count M12 evaluation practice on the M06 restoration population, for example ASR-scored WER, PESQ or STOI only, intervals, and an independent recognizer, or state in one Appendix sentence why the M07 and M12 populations are used.

### 11. Medium: the M07 SoA needs its data condition, and the two sides are not like for like
- Location: M07 State of the art; the 13-components table (M07 row).
- Evidence: USR 2.0's own comparison table lists LP Conformer at 12.8% LRS3 VSR with 100,000 h. The published Auto-AVSR review cites ViT3D-CM at 17.0% with 90,000 h. So 17.6% is the best result with public data at about 3,300 h, not the best LRS3 VSR result. The Auto-AVSR 19.1% decodes with an external language model trained on 166 million characters (Auto-AVSR Sec. 3.3). The review names "no external language model" only for USR 2.0. Hours also differ across published reviews: the Auto-AVSR review gives USR 2.0 "656 labelled and 2,649 unlabelled hours" (USR 2.0 Table 7), while this review gives "about 2,500 h" (USR 2.0 Sec. 1).
- Fix: write "best LRS3 VSR result from public data (about 3,300 h)". Name the language-model condition on both sides. Give the hours as 656 labelled and 2,649 unlabelled, with "about 2,500 h" as the abstract's rounding, so the figure matches the Auto-AVSR review.

### 12. Medium: the M06 population is a raw pattern set that includes off-rule studies
- Location: M06 Usual approach ("54 of 84 prior audio-visual restoration studies"); Appendix M06.
- Evidence: none of the 108 candidate folders has an include or exclude decision. The design check itself identifies a talking-face video inpainting study (arXiv 2510.10069, dated prior), which the inclusion rule excludes as talking-head generation, and a reference-list match (arXiv 2310.19644). Both remain in the 84. The mask regex also matches "masking" in any sense. "Mentions included (upper bound)" is stated, but the prose calls all 84 restoration studies. The Appendix reports gap inpainting as 3 without the 6 pattern matches.
- Fix: write "84 prior pattern matches (upper bound; at least one off-rule study included)". Give 6 pattern matches and 3 after the design check for gap inpainting, as the M07 entry already does for LLM correction.

### 13. Minor: process wording in published text
- Location: M06 paragraph 3 ("AlignDiT, named by citation and given ..."); M07 paragraph 3 ("as in the read priors"); verdict position ("since read priors already correct ..."); LinkedIn draft ("earlier read precedents").
- Evidence: these phrases describe the reviewer's reading process, not the field. The label on the AlignDiT reference entry is the required form and can stay.
- Fix: in the prose, drop "named by citation" and "read". For example: "AlignDiT [9], given the same LLM transcript plus the span location, ...", "as in the priors", "since priors already correct ...".

### 14. Minor: Whisper values set beside a Parakeet significance statement
- Location: M06 paragraph 3 ("its noisy-speech lead over fixed R→G (27.2% against 29.0% WER) is not significant under Parakeet scoring").
- Evidence: 27.2 and 29.0 are the Whisper-scored values (Table 5a). Under Parakeet they are 28.8 and 29.3, Δ −0.5 [−1.0, 0.0] (Table 20).
- Fix: give the Parakeet values with the interval, or name both scorers.

### 15. Minor: "no spread reported" conflicts with the reported intervals
- Location: Where the claims outrun the evidence, last bullet; the M12 slot note ("no spread reported").
- Evidence: the paper reports paired-bootstrap 95% intervals over source videos for every comparison (App. A.3, Tables 13-24). What is missing is spread over generator seeds (App. B.1: "a fixed seed"). A cluster rerun is reported (App. D.2: "changes WER by no more than 0.1 points").
- Fix: write "no spread over generator seeds".

### 16. Minor: ReVISE carries an M06 claim but is not among the papers read
- Location: M06 Usual approach ([8] cited among the three inpainting priors and in "none conditioned on a transcript"); Appendix M06 ("Read in full: [5], [4]").
- Evidence: the read entries for this topic cover only Montesinos et al. and Morrone et al.
- Fix: either support the ReVISE characterisation from its source text and list it, or cite it only as a pattern-match member, without the "none conditioned on a transcript" claim attached.

### 17. Minor: DualHyp DOI missing
- Location: References [2].
- Evidence: the venue and pages (Findings of ACL 2026, 544-564) are given but the DOI is not. Crossref resolves 10.18653/v1/2026.findings-acl.26 to this paper.
- Fix: add the DOI.

### 18. Minor: the closest DualHyp feature is not used
- Location: M07 Usual approach.
- Evidence: DualHyp's RelPrompt "offers the temporal reliability of each modality stream" (Abstract): a Clean, Noisy or Mixed token per segment, given to the LLM with the ASR and VSR lists. That is the nearest prior analogue to the target's gap placeholder with its duration (Sec. 4.2). The note for it is already in the notes but is not used.
- Fix: add one clause. It sharpens the "standard" call without adding length beyond what is cut elsewhere.

### 19. Minor: "no LRS2 or LRS3 number places the lip-reading stage" points at the wrong stage
- Location: Verdict, sentence 3.
- Evidence: both readers (Auto-AVSR, USR 2.0) have published LRS3 results. What is unplaced is the R→L transcript, as the review's own "What the field needs next" (M07) says.
- Fix: write "no LRS2 or LRS3 number places the R→L transcript".

### 20. Minor: a 13% share is called the "usual approach"
- Location: M07 Usual approach; the 13-components table (M07 row).
- Evidence: a neural language model is named in 70 of 539 prior studies (13%). Most of the population names no use-time language model. This is consistent with the VALLR review's form, but the prose reads as if it were the majority practice.
- Fix: write "the most frequently named design, in 70 of 539 (pattern match)".

## Note on length

The body is at 6,987 of 7,000 characters. Findings 3, 5 and 7 add text. Shorten bullet 4 of "Where the claims outrun the evidence", since finding 3 merges it into the Verdict, and shorten the M12 "weakness" sentence to make room.
