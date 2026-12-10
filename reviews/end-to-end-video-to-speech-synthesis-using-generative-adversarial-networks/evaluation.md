# Evaluator: a language model separate from the writer

Date: 2026-12-10. Target: Mira et al., "End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks", IEEE TCYB 53(6):3454-3466 (2023), doi:10.1109/TCYB.2022.3162495, arXiv 2104.13332 (v1 2021-04-27).
Sources checked: the target text (v3), Kefalas et al. arXiv 2306.15464 (Tables IV, V, VII, VIII; Sec. V-E, VI), Kefalas et al. arXiv 2307.16584 (Tables III, VI; Sec. I), Lip2Wav arXiv 2005.08209 (Sec. 6.3.2, Table 6), Michelsanti et al. 2020 (Sec. 2.5, Table 3), Lipper arXiv 1907.01367 (User-Study section, Table 12), VCA-GAN arXiv 2204.01726 (Sec. 4.3.2, Table 2), SVTS arXiv 2205.02058 (Table 1), RobustL2S arXiv 2307.01233 (Table II), and the review's own audit keys, slots, verdict, plan, extra, notes and claim table. DOIs checked against the DOI resolver.

Counts: 2 high, 8 medium, 10 low.

## What holds

- Dates and labels. The first public date is 2021-04 (arXiv v1, 27 Apr 2021). The window runs from 2020-10 to 2021-10. Facetron (2021-07) is correctly labelled [concurrent]. [4], [5], [6], [7] and [8] are correctly labelled [later], and Lip2Wav (2020-05) and Vid2Voc (2020-04) are correctly treated as prior. The target DOI resolves to the same title, the six authors, 53(6), 3454-3466, June 2023. All other DOIs in the reference list resolve to the stated works.
- Standing at publication, Table III. The numbers are 7.03% against 21.11% and 22.14%, with Lip2Wav at 14.08 flagged with footnote a. They are exact.
- M02 ablation. Seen speakers go from 7.03 to 9.01 (Table II) and unseen speakers from 23.13 to 22.82 (Table VI). Both are exact. The calc for the 0.27 power critic is correct.
- M12 Lip2Wav numbers. There are 15 participants. The 2019 GAN scores 1.56 for intelligibility and 1.71 for naturalness, against 3.63 for Lip2Wav and 4.95 for real speech (Table 6). All are exact.
- Quotes. "remarkable realism" (Abstract) and "drastically improves when the critics are used" (Sec. VI-A) are exact substrings.
- Re-scored values. The values 4.07, 19.94 and 9.29 are in [4] Table IV, and 4.07 and 9.29 are also in [5] Table III. The values 16.05, 32.76 and 17.84 are in [4] Table VII. 16.05 is the lowest row in both [4] Table VII and [5] Table VI.
- Calcs.
  - 14.08 = 21.11 − 7.03.
  - 5.22 and 16.71 are correct.
  - "No single loss or critic removal costs over 2.51" is correct: the power-loss removal gives 9.54. Full face (+2.91) is not a loss or a critic.
- Population. 189 decisions = 80 included + 109 excluded. 54 systems = 12 + 1 + 4 + 37. The exclusion reasons sum to 109. The audit matches the Appendix.
- Table conventions. `matched` is null for every slot without an audit. `short` has 194 characters and no slot codes. The body is 6,645 characters by the gate's measure.
- No "single run" anywhere, and no Japanese.
- No model names in the review files, the JSON files, notes.json, claims.md or compact.md.

## Findings

### 1. HIGH: the claim that the WER is halved on both GRID splits leaves out Lip2Wav

**Location**
- M06 section, "Verdict: ahead by rule (b): on both GRID splits it more than halves the best earlier WER"
- Verdict, sentence 1
- slots.json M06 note, "Beats all earlier systems on both GRID splits"

**Evidence**
- The "best earlier" value on seen speakers (9.29, Vid2Voc) is the best only among systems that [4] re-scored. [4] says "we report results on the test set samples provided by the respective authors, except Lip2Wav [25] where we report results as stated in the paper" (Sec. VI). So Lip2Wav, the strongest prior by STOI (0.731), was never scored on the shared recognizer.
- [later] VCA-GAN shows how much the recognizer matters on GRID 4 seen. It scores 12.25% with Google STT against 5.83% with a pretrained ASR (arXiv 2204.01726, Sec. 4.3.2), and 5.62% on the shared recognizer ([4] Table IV, against this paper's 4.07%). VCA-GAN beat Lip2Wav by only 1.83 points on Google STT. So a Lip2Wav value on the shared recognizer is plausibly well above 4.07 but not twice it.
- With the target's own recognizer, the unseen lead is 23.13% against 37.10% (Table VII). That is a 38% reduction<!--calc-->, not a halving.

**Fix**
- State the matched comparison per split and name the recognizer each time:
  - seen: 4.07 against 9.29 among systems that were re-scored;
  - unseen: 16.05 against 32.76 re-scored, and 23.13 against 37.10 with the paper's own recognizer.
- Say that Lip2Wav has no shared-recognizer GRID score.
- Drop "more than halves on both splits". `ahead` survives:
  - The unseen split is fully matched, since Lip2Wav reports no unseen GRID result.
  - On seen speakers it survives against all re-scored priors.

The standing sentence should say "best among systems scored with the same recognizer" rather than an unqualified best.

### 2. HIGH: the matched condition is described as "same split" but is not

**Location**
- verdict.json `standing.basis`: "Same split, metric and recognizer on both sides for the re-scored values"
- Appendix line "Comparisons in the review are re-scored ..."

**Evidence**
- [4] scored each prior from its authors' own test samples (Sec. VI, quoted above).
- The 2019 GAN and Vid2Voc each used their own random 90/5/5 split of speakers 1, 2, 4 and 29 (notes c28, c21). These are the same speakers and the same ratio, but the test utterances are not shown to be the same.
- [5] reports a GRID-4 split of 3543/209/209 (its Table II), against this paper's 3576/210/210 (Table I).
- On unseen speakers, the 2019 GAN used 15/8/10 subjects and Vid2Voc 15/7/10 with listed test speakers. The target used "a 50-20-30 % split ratio similarly to [33, 53]" (Sec. VII). Identical test speakers are not established.

**Fix**
- Write: "same speakers, same split ratio and same recognizer; each system scored on its own authors' test samples (about 210 clips on seen speakers)".
- Keep the rule (b) claim, given the size of the margin, but do not call the split identical.

### 3. MEDIUM: the "today" standing overstates a 0.40-point lead and omits extra data

**Location**
- Verdict, sentence 1 ("today 3.67% [5] is lower")
- M06 and M02 state-of-the-art lines
- M02 and M06 table cells ("3.67% WER, GRID 4 seen")

**Evidence**
- The 3.67% value is one of 16 GRID-4 rows in [5] Table III. It is "AV2A-WaveGAN with audio pre-training + modality dropout (GT audio)".
- Every other raw-waveform AV2A or V2A row in that table is at or above 4.28%, and the best mel row is 4.22%. The gap of 0.40 points is about 5 words of roughly 1,254 test words (209 clips × 6 words)<!--calc-->.
- That system adds 3,500 hours of audio-only pre-training and ground-truth audio during training, and outputs 24 kHz audio on a slightly different split ([4] abstract; [5] Sec. I, Table II). The review names none of these conditions. The writer's own audit `state_of_the_art` metric does list them.

**Fix**
- Write: "today level with the best: 3.67% from an audio-visual cascade with 3,500 h of audio pre-training, the best of 16 variants [5], against this paper's 4.07%; on unseen speakers no later system re-scored with the same recognizer beats its 16.05%".
- Set `standing.at_publication` and `today` accordingly.
- Name the extra data in the M06 state-of-the-art line.

### 4. MEDIUM: the M06 `ahead` credits the component with a whole-system gain

**Location**
- M06 heading "direct video-to-waveform generator"
- M06 usual approach and verdict
- Verdict sentence 2 against sentence 6 ("has no tested cause")

**Evidence**
- The audited design (the waveform route) is shared with the 2019 GAN, as the review says itself. So the gain over [2] cannot come from that design.
- Against Vid2Voc, everything changes at once: encoder, losses, critics and output route.
- The ablation gives a sharper attribution than the review uses. The configuration closest to [2]'s losses (PASE and critics, without power or MFCC) gives 9.71%, and removing both critics gives 9.01% (Table II). So the tested changes explain at most about 2.9 of the 14.08 points, and the untested ResNet-18 and two-layer BiGRU (Sec. I) are left to carry at least about 11 points<!--calc-->.
- The labels are matched against [2]: the same speakers, and paired audio with no text. Vid2Voc's VSR variant also uses transcripts, which, if anything, favours the prior.

**Fix**
- Rename the M06 claim as the encoder and temporal-model change, judged `ahead` by result with attribution by elimination, and cite the 9.71% and 9.01% rows.
- Keep sentence 6, but reword it as "attributed by elimination, untested directly", so it no longer reads as contradicting the `ahead`.

### 5. MEDIUM: "an order a later recognizer keeps" is wrong

**Location**: Verdict, sentence 1.

**Evidence**
- Under the paper's recognizer, the order of the two priors is GAN 21.11 < Vid2Voc 22.14 (Table III).
- Re-scored, it flips to Vid2Voc 9.29 < GAN 19.94 ([4] Table IV).
- The gap to the best prior shrinks from 14.08 to 5.22 points<!--calc-->.
- The paper's own Vid2Voc value (22.14%) is far worse than the Vid2Voc authors' samples on the shared recognizer (9.29%). Under rule 10 in review-format.md, that is a baseline weaker than its own source, and it is the M12-type point the review should make here.

**Fix**
- Write: "only its first place survives re-scoring; the paper's Vid2Voc baseline (22.14%) is weaker than that system's own samples (9.29%)".
- Add this to "Where the claims outrun the evidence".

### 6. MEDIUM: the M12 listener-test count is 7 of 12, not 6 of 12

**Location**
- M12 usual approach ("6 of 12")
- M12 verdict ("6 earlier systems")
- Table cell "Listener test (6)"
- slots.json M12 `matched: 6`
- Appendix M12 list
- extra.json and the audit `design_counts`

**Evidence**: Lipper (arXiv 1907.01367, classed as "objective metrics only") runs a user study. Its text says: "we gave reconstructed speech of 25 speakers to 10 different annotators who were given 4 options ..." (User-Study section, Table 12 "User studies for the reconstructed audios").

**Fix**: Change the count to 7 of 12 (objective only 5) everywhere. `behind` stands: at least 3 earlier systems run a listener test and the best one (Lip2Wav) was read.

### 7. MEDIUM: the M02 unseen-speaker caveat is the authors' own, and is overstated

**Location**
- Verdict, sentence 3 ("its critics help seen speakers and not unseen ones")
- M02 section

**Evidence**
- The authors write in Sec. VII-A: "we observe that the WER remains at a similar value with the removal of both critics".
- In the same paragraph they report that PESQ, STOI and MCD do improve with the critics on unseen speakers, and Table VI confirms it: 1.43 to 1.47, 0.516 to 0.523, 38.48 to 37.91.

**Fix**
- Credit the caveat to the authors (§VII-A).
- Restrict the claim to WER: "the critics' WER gain on seen speakers (9.01 to 7.03) does not appear on unseen speakers (22.82 against 23.13), as the authors note (§VII-A)".

### 8. MEDIUM: the mouth-versus-face comparison uses a different metric

**Location**: "Where the claims outrun the evidence", "Mouth crop" bullet.

**Evidence**
- Michelsanti et al.'s WER values (14.4, 15.1, 51.6 and 69.3) come from the VSR decoder's text output: "For the systems having the VSR decoder, we also provide the word error rate". They are not an ASR run on synthesized speech.
- The target's 7.03 against 9.94 is ASR on the generated audio.
- On speech quality, Michelsanti et al. found the mouth slightly better on seen speakers (ESTOI 0.455 against 0.447, Table 3).

**Fix**: Either use ESTOI and PESQ, or label the values as the lip-reading branch's WER and drop the claim that the effect is "split-dependent" for speech WER.

### 9. MEDIUM: the LRW comparison crosses metrics

**Location**: "Where the claims outrun the evidence", "LRW" bullet.

**Evidence**
- Lip2Wav's 34.20% is a Google STT transcription WER (Table VIII, footnote a).
- The target's 42.51% is the error of a 500-class word classifier. This is notes t101, from the released evaluator code, and the review's own verification_status says so.
- Presented side by side, the two read as an ordering.

**Fix**: Keep the point that Lip2Wav already produced intelligible LRW speech from a jointly trained network with Griffin-Lim (c10, c11). Present the two numbers as different measures, or drop the numeric contrast.

### 10. MEDIUM: the M12 state of the art is the target itself and is not an evaluation result

**Location**
- M12 "State of the art" line
- Table cell "16.05% WER, GRID unseen, re-scored [4]"
- Audit `state_of_the_art` for M12

**Evidence**
- The writer brief lists "target itself as SOTA" as a known defect.
- The cell must be a result on the same task and condition. A WER is not the state of the art for the evaluation component.
- Later GRID systems do run listener tests: Kim et al. 2023 (arXiv 2308.15256) reports MOS for naturalness and intelligibility with 95% confidence intervals on GRID (Table 1), and Sheng et al. 2023 (arXiv 2305.14359) reports MOS.

**Fix**: Name a later listener-tested GRID evaluation as the M12 state of the art, or put "–" in the cell.

### 11. LOW: internal procedure vocabulary before the Appendix

**Location**: M06 verdict line "by rule (b)" and M12 verdict line "above the rule's 3".

**Evidence**: A reader has never seen the verdict rules. These are internal tags, in the spirit of rule 8 of review-format.md.

**Fix**
- For M06, write "ahead by result on a matched condition".
- For M12, write "seven earlier systems ran listener tests".

### 12. LOW: one comparison lacks its calc mark, and one gap number is ambiguous

**Location**: M06 verdict line ("more than halves") and Verdict sentence 6 ("14.08-point gap").

**Evidence**
- The halving is the reviewer's own arithmetic but has no `<!--calc-->`.
- The 14.08-point gap is numerically identical to Lip2Wav's 14.08% WER, which the same review cites twice. Readers will conflate them.

**Fix**
- Add the calc mark.
- Write "the 14.08-point gap in Table III (15.87 when re-scored)<!--calc-->".

### 13. LOW: the M06 state-of-the-art runner-up on unseen speakers is not the closest

**Location**: M06 state-of-the-art line, "below SVTS (17.84%)".

**Evidence**: The same table ([4] Table VII) has V2A-WaveGAN-SP with basic fine-tuning at 17.08%, which is closer than 17.84%.

**Fix**: Name 17.08% as the next-best result.

### 14. LOW: process and pipeline words in plan.json

**Location**: plan.json.

**Evidence**
- `population` contains "candidate folders" and "keyword-matched folders" ("folders" twice) and "one ledger title".
- The key `dropped_from_draft` contains "draft".
- Its M13 value is a process note: "no usual approach could be tallied".
- plan.json says 188 candidates, while the review and the audit say 189.

**Fix**
- Write "entries", "title match" and a key such as `not_audited`.
- State the reason as a fact about the slot.
- Change the count to 189.

The `inherited` key is required by SKILL.md and is fine.

### 15. LOW: process word in a notes.json key

**Location**: notes.json key `prep_comparators`.

**Evidence**: "prep" is on the banned list for JSON.

**Fix**: Rename the key, for example to `cited_comparators`.

### 16. LOW: "appended" in the Appendix

**Location**: the three Appendix topic lines, "(topic table, appended)".

**Evidence**: This is process wording about how the table was maintained.

**Fix**: Write "(topic table)".

### 17. LOW: unclassified prior not carried into the body counts

**Location**: body counts "11 of 12" and "6 of 12".

**Evidence**: The Appendix gives 13 prior systems with 1 unclassified (MyLipper). The lessons ask that every count state the number unclassified.

**Fix**: Write "11 of 12 classified (13 prior, MyLipper unclassified)" once, in the M06 usual-approach line.

### 18. LOW: row fields are misleading or empty

**Location**: row.json and `<slug>.json`, `en`.

**Evidence**
- `speaker`, `session` and `mode` are "Not stated", although the paper states seen-speaker and unseen-speaker splits (Sec. VI, VII).
- `task`, `vocabulary` and `key_result` are empty.

**Fix**
- `speaker`: "Seen (GRID 4, 33) and unseen (GRID 33, 50/20/30)".
- `vocabulary`: "GRID 51 words; LRW 500 words".
- `key_result`: "7.03% WER, GRID 4 seen (own recognizer)".

### 19. LOW: bibliographic gaps

**Location**: References [7] and [9].

**Evidence**
- LipSound2 is in TNNLS 35(2):2772-2782 (2024).
- Facetron is in EUSIPCO 2023, pp. 281-285.

**Fix**: Add the volume and pages.

### 20. LOW: claim table rows

**Location**: claims.md rows 4, 15 and 16.

**Evidence**
- In row 4, the t105 quote is cut before "replace the GRU ... layer". The "one GRU" detail is in the source (Sec. I), but the quote is too thin to show it.
- Rows 15 and 16 split one sentence at "e.g.".

**Fix**
- Extend the t105 quote to "we replace the GRU (Gated Recurrent Unit) layer following the encoder with two bidirectional GRU layers".
- Merge rows 15 and 16.

## Counterexample hunt (rule (b), before 2021-04)

- No prior system with a GRID-4-seen or GRID-unseen WER on the shared recognizer is below this paper's value.
- Prior GRID-4 Google STT values from later tables are all above Lip2Wav's 14.08%:
  - Vid2Speech 44.92;
  - Lip2AudSpec 32.51;
  - Ephrat 2017 27.83;
  - 2019 GAN 26.64;
  - Vid2Voc 23.33
  (VCA-GAN Table 2; RobustL2S Table II).
- Lip2Wav is the only prior that cannot be ranked on the same recognizer (finding 1).
- Two GRID systems are absent from the collection, and neither is prior:
  - Yadav et al.'s VAE system, cited as "VAE-based [11]" in VCA-GAN Table 2, is described in those later tables as 2020-11 and ICASSP 2021, so [concurrent]. Its arXiv identifier is unverified.
  - Visual Voice Memory (TASLP 2021) is [concurrent] or [later].

Neither affects `ahead`.

## Scores

- Procedure: 7/10.
- Final text: 6/10. The verdict is close, but findings 1–3 change how the standing sentence should read.
