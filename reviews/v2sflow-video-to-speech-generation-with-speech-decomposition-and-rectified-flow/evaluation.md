# Evaluator: a language model separate from the writer

Date: 2026-12-10. Target: Choi, Kim, Li, Chung, Liu, "V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow", ICASSP 2025 (arXiv 2411.19486).
Checked against: the target's v2 text and the v1 copy, the source texts of DiffV2S, Intelligible, Let There Be Sound, VCVTS, LipVoicer, ReVISE, SLD-L2S, From Faces to Voices, ReSound, LightL2S, LipAdapter and HiCoDiT, the three topic audits, notes.json, claims.md, slots.json, verdict.json, extra.json, row.json, plan.json, refs.json, the DOI registry and the arXiv listing.

Findings: 16 (high 2, medium 4, low 10).

## What holds (checked, no change needed)

- First public date: arXiv v1 was published on 2024-11-29 (arXiv listing); v2 is dated 2025-05-30. All 174 decimal values in v1 and v2 are identical, so the Table I-V values are the same in both versions. The DOI 10.1109/ICASSP49660.2025.10889780 resolves to this paper, with the same five authors.
- Labels: From Faces to Voices (arXiv 2025-03-21) falls inside the window from 2024-05 to 2025-05, so [concurrent] is correct. SLD-L2S (arXiv 2026-02-12) is correctly [later]. Every [concurrent] and [later] work stays out of the prior counts.
- Standing numbers: UTMOS 3.780 against 2.989 (Table I), naturalness 4.60±0.10 against 3.28±0.16 (Table II), WER 28.5 against 29.8 (Table I) and LRS2 3.648 against 2.877 all match the source. DiffV2S is the best earlier UTMOS result on this split among systems measured with UTMOS. LipVoicer scores lower in later tables (2.4540 in SLD-L2S Table 1) and uses a lip reader. ReVISE has no UTMOS on this split (see F4).
- Front end and data: Intelligible uses "A V-HuBERT LARGE ... by freezing A V-HuBERT" with the SVTS split ("We follow the data splits of [8] to simulate the unseen speaker test setting"). DiffV2S uses "publicly available LARGE AV-HuBERT" with "the unseen data splits of [33]". V2SFlow uses frozen AV-HuBERT Large on the SVTS split. So the claim that all three share the same front end and training data is true.
- My checks of the reviewer's arithmetic: 3.534 − 2.989 = 0.545; 3.780 − 2.989 = 0.791; 3.780 − 3.596 = 0.184; 29.8 − 28.5 = 1.3; 27.73 − 27.55 = 0.18; 4.60 − 0.10 = 4.50 < 4.42 + 0.12 = 4.54 (the intervals overlap). All are correct, and every one carries `<!--calc-->`.
- Absence of flow matching before 2024-05: I ran my own check over the whole collection. I searched for "flow matching" or "rectified flow" together with video-to-speech terms. The earliest of the 21 papers it finds is arXiv 2410.05301 (October 2024, audio-visual enhancement). Every other hit is the target or later. The claim holds (see F9 for the missing audit step).
- M02 ablation: without pitch tokens WER stays at 28.5 and MAEF0 goes from 0.251 to 0.255 (Table III). Without content tokens WER is 106.4, and without the speaker embedding SECS is 0.587. All are correct.
- The M12 topic table was appended to, not changed. Every published key is unchanged, and read_fulltext grew from 93 to 94 entries with all earlier entries kept. This review's values are under slug-suffixed keys.
- Population arithmetic: 37 + 2 + 1 + 6 + 8 = 54 systems; 80 included + 109 excluded = 189 entries, with the exclusion reasons adding up to 109. The 14 cited systems are all in the population.
- New rules: the standing comes first, with numbers. There is no pipeline vocabulary before the Appendix. `short` has no slot codes. `matched` is null for every slot without an audit. "Single run" does not appear. The body has no Japanese and no model names. The `inherited` class in plan.json is fine. Every notes quote appears in its source except p7, which is split by a line-break hyphen ("vari- ations").

## Findings

### F1 (high): the DiffV2S DOI points to a different paper
- Location: References [2]; refs.json; the .bib; the .refs.json; `references` in the slug .json.
- Evidence: doi:10.1109/ICCV51070.2023.00618 resolves in the DOI registry to "Representation Disparity-aware Distillation for 3D Object Detection" (pp. 6692-6701). A bibliographic search returns DiffV2S as 10.1109/ICCV51070.2023.00718, pp. 7778-7787.
- Fix: change the DOI to 10.1109/ICCV51070.2023.00718 and the pages to 7778-7787 in every reference file, then rebuild the references.

### F2 (high): the "today" comparison and the 0.18-point WER gap come from a different test set and a different model variant, not just a later recognizer
- Location: Verdict sentences 1 and 4; claims bullet 2 ("shrinks to 0.18 on re-scoring"); M02 **State of the art**; verdict.json `standing.today` and `standing.basis` ("re-scores all systems with one recognizer"); `short` ("now passed by SLD-L2S").
- Evidence:
  - SLD-L2S says: "We only use the LRS3-TED corpus for training, following its of- ficial pre-defined splits for training, validation, and testing". That is not the SVTS unseen-speaker split that V2SFlow uses.
  - Its ground-truth UTMOS is 3.5721. V2SFlow Table I gives 3.519 on the SVTS split, and ReSound gives the same 3.519 on that split. So the test clips differ, not only the recognizer.
  - SLD-L2S marks its V2SFlow row with ∗ ("methods utilizing reference speaker embedding"), and its SECS of 0.851 equals V2SFlow-A in Table I. So the 3.6939 / 27.55% row is the reference-audio variant. The standing compares it with V2SFlow-V (3.780) at publication.
  - The two sides of the 0.18 comparison (V2SFlow-A against Intelligible, both ∗) do share the same speaker-embedding condition.
- Fix:
  - Write "on LRS3's official test partition, re-scored with AUTO-AVSR" wherever the review now says "re-scoring", "later common recognizer" or "one recognizer".
  - Name the SLD-L2S V2SFlow row as the reference-audio variant, and do the same in `standing.today`.
  - In the Verdict, say that the gap shrinks on a different test partition and recognizer, rather than putting it down to the recognizer.

### F3 (medium): the State of the art cells do not state their condition, and M02 names the target itself
- Location: 13-components table, M06 and M02 rows; M02 **State of the art**; extra.json M02 `state_of_the_art`.
- Evidence:
  - The M06 cell "UTMOS 4.2096, LRS3 [4]" leaves out three conditions: a reference speaker embedding from audio (∗), the official split and 10 steps.
  - The headline condition (V2SFlow-V, speaker from video, SVTS split) has its best result today in From Faces to Voices: UTMOS 4.031 at 10 steps, with a video-driven speaker embedding, on the same speaker-disjoint split ("We split the dataset in accordance with previous works [5, 6, 52]"). It is [concurrent].
  - The M02 cell "27.55% LRS3 WER, no use-time text [4]" has three problems:
    - It is the target's own system-level number, not a result on the M02 step.
    - It comes from the reference-audio variant (F2).
    - It belongs to one later table.
  - The rule is that State of the art cells hold results on the same task and condition only.
- Fix:
  - Add the conditions to the M06 cell: "UTMOS 4.2096, LRS3 official split, reference-audio speaker embedding [4]". Mention 4.031 with a video-derived speaker [8] as the result under the headline condition.
  - For M02, set the cell to "–" or name a later system that uses decomposed targets, with its condition. Drop the target from its own State of the art line.

### F4 (medium): the review does not reconcile its own ReVISE counterexample with the M06 `ahead`
- Location: M06 section (the verdict sentence); claims bullet 3; Verdict sentence 1 ("most natural speech yet measured").
- Evidence:
  - ReVISE (prior, 2022-12) scores MOS 4.13±0.02 against 4.38±0.02 for target audio on the LRS3 test set (Table 1), about 94% of ground truth<!--calc-->. DiffV2S scores 3.28 against 4.42 in V2SFlow Table II, about 74%<!--calc-->. So ReVISE was the strongest earlier naturalness result, in a different listener test: 50 clips and at least 15 raters, on the standard LRS3 test.
  - ReVISE does not reproduce the speaker: "ReVISE does not aim to infer the speaker iden[tity]" (ReVISE appendix). DiVISe also notes that "ReVISE ... loses speaker identity due to its unit-based" vocoder.
  - So ReVISE does not take away `ahead` under rule (b), because the condition differs. But bullet 3 says the naturalness lead is "untested against the closest unit-resynthesis system", which leaves the M06 verdict looking unsupported.
- Fix:
  - In the M06 section, name ReVISE as the counterexample and say why it is not the matched prior: no speaker identity and a different test, against a matched baseline (DiffV2S) on the same split, LRS2 and listeners.
  - Add the speaker-identity point to bullet 3.

### F5 (medium): the two deciding priors for M02 are described wrongly (one understated, one overstated)
- Location: M02 **Usual approach**; Verdict sentence 3.
- Evidence:
  - Let There Be Sound predicts more than "pitch and energy". It also has a "linguistic predictor ... to estimate the cluster indices" of quantised HuBERT features with a CE loss, which is the same content-token design as V2SFlow. It also adds a speaker embedding "from an embedding table" (speaker ID).
  - VCVTS predicts only the content units from lips (Lip2Ind). Its speaker representation comes "from a reference utterance", and its F0 comes from the voice-conversion pitch predictor, not from video.
  - So "VCVTS predicted content units, a speaker representation and F0" overstates what VCVTS takes from video, and Let There Be Sound is the closer prior.
- Fix: rewrite the sentence along these lines: "Let There Be Sound [6] already predicted quantised HuBERT units, pitch and energy from video, with a speaker embedding. VCVTS [5] used the same three streams but took the speaker from reference audio and predicted only the units from video." The verdict stays `standard`.

### F6 (medium): "without use-time text" is a legitimate condition but is not stated clearly
- Location: Verdict sentence 1; M02 **State of the art**; `standing.task` and `standing.today`; row `en`.
- Evidence:
  - LipVoicer (20.62%), ReSound (20.06% on the SVTS split with AUTO-AVSR; "text predictions from an L2T model") and LipAdapter (21.2%) get their text from a lip reader run on the same silent video. Nobody supplies text at use time. What separates them is a lip reader trained on transcripts.
  - The 27.55% row also uses reference audio at use time (F2).
  - Among the later results I checked, none is lower than 27.55% without a lip reader. HiCoDiT reports 28.98-29.41 and From Faces to Voices 30.45, each with a different recognizer. But "still the lowest" holds only inside SLD-L2S Table 1.
- Fix:
  - Write "among systems without a lip reader trained on transcripts (LipVoicer and ReSound use one)".
  - Write "lowest in that table" instead of "still the lowest".
  - Name the reference-audio condition of the row.

### F7 (low): "Table I is matched up to the decoder" overstates the match
- Location: M06 section, sentence 1.
- Evidence: The Table I rows also differ in training targets, which is the decomposition the review itself separates out. They also differ in speaker conditioning and training schedule (DiffV2S uses a vision-guided speaker embedding; "w/o Decomp." has none). The supported claim is "same front end, training data and split".
- Fix: write "matched in front end, training data and split", and keep the decoder attribution to the "w/o Decomp." row.

### F8 (low): M02 leaves out the positive ablation of the whole decomposition and the small pitch reversal
- Location: M02 section.
- Evidence: "w/o Decomp." gives 3.534 UTMOS and 30.4 WER, against 3.780 and 28.5 (Table III). The M06 section says the decoder accounts for at least 0.545 of the 0.791 gap, which leaves up to 0.246 for the decomposition<!--calc-->. Without pitch, UTMOS rises slightly (3.796 against 3.780).
- Fix: add one sentence saying that the decomposition as a whole helps (0.246 UTMOS and 1.9 WER points) while the pitch stream does not, and that removing pitch raises UTMOS slightly. The verdict stays `standard`.

### F9 (low): the audit does not record the step behind the absence claim
- Location: M06 audit (`fulltext_pattern` null, `recall_sample` empty); Appendix M06.
- Evidence: The rules require the full-text step with a recall sample over the whole collection for an absence claim such as "none of 37 ... names flow matching". My own run over the whole collection found no earlier hit (the earliest is October 2024, an enhancement paper), so the claim is correct but its basis is not in the audit.
- Fix: run the full-text step with "flow matching|rectified flow" over the whole collection. Record the matches and the recall sample under slug-suffixed keys, and give the count in the Appendix.

### F10 (low): GlowLTS is counted as a prior but left out of the 37
- Location: Appendix population sentence and every "Of 37" count.
- Evidence: The Appendix says that GlowLTS "counts as prior, unclassified", but every prior denominator is 37. The target describes GlowLTS as a normalizing-flow system ("normalizing flows [13]").
- Fix: write "38 prior systems, 1 (GlowLTS) without source text, unclassified", or classify GlowLTS as a normalizing flow from the target's citation and label it that way. Keep the denominators consistent.

### F11 (low): the two "date unresolved" systems can be dated
- Location: Appendix ("2 with year 2024 and month unresolved").
- Evidence: osf-ncdtp_v1 states "Conference Paper · November 2024" on its first page, which makes it [concurrent]. w7217544707-ijisae is IJISAE 2024, 12(2), an issue from early 2024, which is probably prior.
- Fix: date both and update the prior and concurrent counts.

### F12 (low): claims-table quotes do not cover several claims
- Location: claims.md rows 4, 6, 15 and 16.
- Evidence:
  - Row 4: the LipVoicer quote for classifier-free guidance is a WER row, and the DiffV2S quote for diffusion is about concatenation. The source has "conditioned on a face image and a mouth region video ... using classifier-free guidance".
  - Row 6: there is no DiffV2S split quote, although the source has "We follow the unseen data splits of [33]".
  - Row 15: the quote for "no repeated run" is a training-schedule sentence. It should point to the `unstated` seeds entry.
  - Row 16: "LipVoicer uses lip-reader text" is backed only by a WER row.
- Fix: replace each with the passages named above.

### F13 (low): bibliographic consistency
- Location: the line below the title; References [1] and [4].
- Evidence:
  - The line below the title gives "Kim, J.-H." but reference 1 gives "Kim, J.".
  - The same line repeats the year ("ICASSP 2025 · 2025").
  - SLD-L2S's venue, "arXiv preprint (AAAI 2026 copyright line)", reads as a working note.
- Fix: use "Kim, J.-H." in both places, drop the repeated year, and write "arXiv preprint, 2026" for SLD-L2S.

### F14 (low): the body sits at the length cap
- Location: the whole body.
- Evidence: The text before the Appendix is 7,054 characters with citations counted as [n], or 6,988 without the markers. That is at or over the cap of 7,000, and the cap is not a target.
- Fix: the changes for F2-F6 add text, so cut the repeated WER-gap sentence (it appears in both the Verdict and bullet 2) and shorten the first Verdict sentence.

### F15 (low): unclear wording in the JSON text
- Location: verdict.json `position`; row `expert_take_long`.
- Evidence: "the WER lead is within one run per system" does not parse as a claim.
- Fix: write "the WER lead rests on one run per system and shrinks to 0.18 points in a later table on another test partition".

### F16 (low): overlapping intervals are used as evidence even though their meaning is unknown
- Location: claims bullet 1.
- Evidence: The review itself asks what the ± values in Table II denote. If they are 95% intervals, overlap does not show that there is no difference.
- Fix: write "the margin (0.18) is within the reported ± ranges, whose meaning the paper does not state".

## Answers to the specific checks

- Is DiffV2S the best earlier comparable on UTMOS for LRS3 unseen speakers? Yes, under the matched condition. LipVoicer uses a lip reader trained on transcripts and has a lower UTMOS in later tables. ReVISE has no UTMOS and does not reproduce the speaker, but on human MOS relative to ground truth it was the strongest earlier result (F4).
- Do the "today" claims hold? SLD-L2S does report 4.2096 against 3.6939 and 27.55 against 27.73, but on the official split and for the reference-audio variant (F2). Excluding systems with a lip reader is a legitimate condition but needs restating (F6). I found no lower later result without a lip reader, but the claim holds only inside that one table.
- Does M06 `ahead` stand? Yes, on a label-matched result. The front end, training data and split are the same, and the lead repeats on LRS2 and with listeners. The arithmetic is correct, and the absence of flow matching before 2024-05 holds. The ReVISE counterexample does not undercut it, because the condition differs, but the text has to say so (F4).
- Does M02 `standard` stand? Yes, after rewording: Let There Be Sound is the decisive prior and VCVTS is overstated (F5). The pitch ablation (WER 28.5 with and without pitch) is correct.
- Does M12 hold? There is no M12 section. The M12 point is tied to a named conclusion ("significantly outperforms" and the WER lead), which is acceptable, and `standard` fits. The source of the 0.18 gap is correct (SLD-L2S Table 1), but the explanation given for it is not (F2).
