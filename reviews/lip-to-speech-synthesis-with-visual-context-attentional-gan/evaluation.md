# Evaluator: a language model separate from the writer

Review: `lip-to-speech-synthesis-with-visual-context-attentional-gan.md` (Kim, Hong & Ro, NeurIPS 2021, arXiv 2204.01726). Date: 2026-12-01.
Checked against: target `sc_text.txt` (Tables 1-9, §1-§5, reference list), Vougioukas 2019 (Tables 2-4, §3.2), Lip2Wav (Table 2, §6), Michelsanti 2020 (Table 3, §2.5), LipNet (Table 2), Kefalas 2023/24 (Tables IV-VIII, S3-S7), Niu & Mak 2023 (§4, Table 2), released code (`test.py`, `train.py`, `src/data/vid_aud_grid.py` on main; SHA-256 match extra.json), Crossref for all DOIs, OpenReview record of the NeurIPS 2021 paper, published reviews in `silent-speech-review/reviews/*/slots.json`.
Gate re-run (read-only): check_review 0 FAIL, 1 WARN (read budget), body 6,996 characters; verify_quotes 84 found, 0 missing.

## Summary of checks

| Claim | Where checked | Result | Note |
|---|---|---|---|
| First public 2021-12 | OpenReview NeurIPS 2021 poster `x6z8J_17LP3`, pdate 2021-11-09 | wrong | Changes the window and the M12 prior count (F1) |
| Table 1 WERs 5.43 / 5.02 / 4.91 / 4.80, gains 0.11-0.41 | target Table 1 | correct | |
| Table 2 1D GAN 26.64% = Vougioukas 26.6% own recognizer | Vougioukas Table 2 (seen, GRID-trained ASR, 4% on real audio); Lip2Wav Table 2 | correct, incomplete | Rows are copied from Lip2Wav Table 2; Lip2AudSpec 32.51% also = Vougioukas 32.5% (F5) |
| Vocoder row ESTOI 0.455, PESQ 1.900 from Michelsanti; 23.33% no stated source | Michelsanti Table 3 | correct, wording | Target says the table's WER is Google API (§4.3.2); "no stated source" overstates (F5) |
| Table 5 1D GAN 38.51% vs source 40.5% | target Table 5; Vougioukas Table 4 | correct | Also ESTOI 0.188 vs 0.198 that Michelsanti Table 3 lists for the same system; Vocoder row ESTOI 0.227 / PESQ 1.230 copied from Michelsanti unseen with a WER (37.97%) not in Michelsanti |
| Table 6 LipNet 2.0 / 5.6 = Baseline-NoLM; LipNet 1.9 / 4.8 | LipNet Table 2, overlapped | correct | Fairness wording (F9) |
| Kefalas: 4.07 vs 5.62 (IV), 4.59 vs 5.10 (V), 16.05 vs 24.52 (VII), 12.90 vs 37.07, 42.38 (VIII); ESTOI 0.510 / 0.505 / 0.283 | Kefalas Tables IV, V, VII, VIII | correct | |
| Kefalas recognizer 0.1% on real GRID audio; authors' samples except Lip2Wav | Kefalas §V, §VI | correct | Lip2Wav row is copied, not re-scored (F3) |
| ESTOI 0.510 below Lip2Wav 0.535 | Kefalas Table IV footnote; Lip2Wav Table 2 | wrong comparison | Different scoring pipelines (F3) |
| Niu & Mak: SLTS 2.92% k-WER vs 8.50%, a-ESTOI 0.592 vs 0.552, ESTOI 0.500 | Niu Table 2, §4 | correct numbers, conditions missing | Retrain capped at 70k iterations, batch 24; k-WER = ad hoc Kaldi ASR (F6) |
| "retrained VCA-GAN gains 0.052 ESTOI once time-aligned, so its output still lags" | Niu Table 2 | unsupported | SLTS gains 0.067 from the same alignment (F7) |
| Real-audio WER: Vougioukas 4%, Mira 4.23%, Oneata 2.8% | the three sources | correct | Oneata missing from the M12 read list and becomes [concurrent] under F1 (F2) |
| "5 of 15 trained on more than four speakers" | pop.json, the read sources | plausible | 4 of 14 after F1; quote scope (F8) |
| Code: val = test list (overlap), best-val-STOI checkpoint, mirror averaging, nb PESQ at 8 kHz | `vid_aud_grid.py` l.42-54, `train.py` l.311, `test.py` l.134-148 | correct | Wording bound (F11) |
| DOIs, volumes, pages | Crossref | correct | Year mismatch text vs reference for [3] (F13) |
| Population 187 = 20 + 8 + 1 + 81 + 77 | Appendix, pop.py | arithmetic correct | 15 + 6 = 21 vs 20 included needs one clause (F14) |

## Findings

### F1 must-fix: first-public date is 2021-11, not 2021-12; window and counts change
- Location: Appendix population paragraph ("NeurIPS 2021, 2021-12"; "first public before 2021-06"; "2021-06 to 2022-06"; "after 2022-06"); extra.json `fixed_version`; reference [10] label; M12 audit `prior_time_tally_*` cutoff.
- Evidence: the OpenReview record of the NeurIPS 2021 poster (forum `x6z8J_17LP3`) has publication date 2021-11-09. Rule: first public date includes online-first. Window becomes 2021-05 to 2022-05. Oneata et al. (arXiv 2105.09652, 2021-05) becomes [concurrent]; arXiv 2206.02050 (2022-06) becomes [later]; Mira et al. (2021-04-27) stays prior.
- Effect: prior population 14 (not 15); M12 real-audio-WER priors 2 of 14 (Vougioukas, Mira), so `behind` fails the ≥3 rule (see F2); "5 of 15 trained on more speakers" becomes 4 of 14; reference [10] becomes [concurrent] and cannot be cited as a prior the paper ignored (§ "Where the claims outrun", bullet 3); every "of 15" count in the text, table and Appendix must be recounted (M06 12 of 15, M02 13 of 15, 0 of 15).
- Fix: set first_public 2021-11 (OpenReview 2021-11-09) in notes, refs, extra.json; recount with cutoff "before 2021-05"; relabel [10] [concurrent]; rerun audit_tally/check_review.

### F2 must-fix: M12 `behind` does not meet the rule as written
- Location: M12 section ("Verdict: behind, against the best comparable work"), Verdict sentence 4, slots M12, Appendix M12 "Read in full".
- Evidence: (a) Under F1 only two prior studies report their recognizer's real-audio WER (Vougioukas 4%, Mira 4.23%); Oneata (2.8%) is [concurrent]. (b) Even at 15 priors, the M12 Appendix read list ([8], [7], [2], [5], [9], [3]) and the audit `tally_*.read_prior` omit Oneata [10], one of the three deciding priors; the M12 text names only Mira and never says how the ≥3 rule is met. (c) "nor seeds" is used as part of the case, but the Appendix gives repeated runs 0 of 15, i.e. no seeds is the field norm. (d) Consistency: the published Lip2Wav review rates M12 `standard` with the identical inherited mixed-recognizer rows ("Two Table 2 WERs match a GRID-trained ASR's values") and no real-audio WER for its Google API scorer; the shared M12 table's usual approach is a listener test (83 of 165, pattern match), which VCA-GAN meets (12 raters, Table 4).
- Fix: change M12 to `standard` (difference not supported well enough to call) and keep the mixed recognizers and copied rows as findings under "Where the claims outrun the evidence"; or find a third prior that reports real-audio WER before 2021-05, read it, name all three with values in the M12 section and in the Appendix read list, and state "rule met: 3 of 14, best comparable work". Drop "nor seeds" from the behind argument. In slots.json, the "Usual approach (count)" cell "Real-audio WER reported (pattern match 3)" labels a 3-of-15 minority as the usual approach; state the majority design (no real-audio WER, 12 of 15, later 12 of 14) and use the tier the Appendix gives ("designs checked in text", not "pattern match").

### F3 must-fix: cross-pipeline ESTOI comparison
- Location: "Where the claims outrun the evidence", bullet 1, last sentence ("At 0.510 the four-speaker ESTOI is below the 0.535 Lip2Wav reports [5] ...").
- Evidence: Kefalas re-scores the authors' samples but copies Lip2Wav's row from the paper (§VI: "except Lip2Wav [25] where we report results as stated in the paper"; Table IV footnote "Reported using Google speech-to-text API"). 0.510 (Kefalas's metric code) and 0.535 (Lip2Wav's metric code) are different scorers, which the skill forbids comparing as like-for-like.
- Fix: delete the sentence (saves ~120 characters), or compare within one pipeline only.

### F4 should-fix: ESTOI non-reproduction needs its condition
- Location: Verdict ("two later scorings put GRID ESTOI about 0.1 lower"), bullet 1.
- Evidence: Kefalas scores the same samples; its PESQ for VCA-GAN (2.03) matches the paper (2.008) while STOI (0.682 vs 0.724) and ESTOI drop, which points to a different STOI/ESTOI implementation or length alignment rather than different outputs (inference). The paper's code computes both with `pystoi` on the reference truncated to the output length (`test.py` l.146-147). Niu & Mak's 0.500 is a retraining under a 70k-iteration cap and batch 24 (§4), not a scoring of the published model. "About 0.1" holds for the two seen splits only (unseen 0.053).
- Fix: "Re-scoring the authors' own samples gives ESTOI 0.510 against 0.609 ... [3], with PESQ unchanged (2.03 against 2.008), so the gap lies in the intelligibility scoring, not the samples (inference)"; label Niu's value "a capped retraining". In the Verdict say "seen-speaker GRID ESTOI".

### F5 should-fix: Table 2 provenance is inherited from Lip2Wav; say so
- Location: M12 section, Table 2 sentence.
- Evidence: target Table 2 rows Vid2Speech, Ephrat, Lip2AudSpec, 1D GAN equal Lip2Wav Table 2 rows exactly (notes c6 shows Vid2Speech; the other three match too); the target writes "following [4]" (§4.3.2). Lip2AudSpec 32.51% also equals Vougioukas's 32.5% from the same GRID-trained recognizer. The published Lip2Wav review already reports this. Separately, "its 23.33% has no stated source" overstates: §4.3.2 states the table's WER is from the Google API; what is unstated is whether the authors re-scored Michelsanti's samples (STOI 0.648 is not in Michelsanti either).
- Fix: "Table 2 copies four rows from Lip2Wav's Table 2 [5], whose 1D GAN 26.64% and Lip2AudSpec 32.51% are Vougioukas et al.'s own-recognizer values [7] ...; the vocoder row mixes Michelsanti's ESTOI and PESQ [8] with a STOI and WER the paper does not attribute." Optional: Table 5 GAN ESTOI 0.188 against 0.198 in Michelsanti Table 3 for the same system.

### F6 should-fix: SOTA lines omit deciding conditions
- Location: M02 "State of the art" (SLTS), M06 "State of the art" and M06 body.
- Evidence: Niu & Mak §4: VCA-GAN retrained "for a maximum of 70k iterations", batch reduced to 24; k-WER from "an ad hoc Kaldi ASR model ... trained on GRID-4S"; SLTS trained without GAN objectives by default; model selection by best validation a-STOI. Retrained VCA-GAN reaches 8.50% k-WER whereas the paper reports 5.83% with its own ASR, consistent with under-training (inference). In M06, the 33-speaker comparison (5.10% vs 4.59%) omits SVTS-S [concurrent] at 2.37% in the same Kefalas Table V, the best row on that split.
- Fix: add "retrained under a 70k-iteration cap, Kaldi GRID-4S recognizer" to the SLTS line; mention SVTS-S 2.37% when stating the 33-speaker gap, or say "best raw-waveform row".

### F7 should-fix: unsupported inference on sync offset
- Location: M02 body, "Niu and Mak ... find GRID, TCD-TIMIT and Lip2Wav pairs out of sync, so the loss learns that offset; the retrained VCA-GAN gains 0.052 ESTOI once time-aligned, so its output still lags (inference)."
- Evidence: Niu Table 2: SLTS itself gains 0.067 ESTOI from the same time alignment (0.525 to 0.592), more than VCA-GAN (0.500 to 0.552); the alignment gain therefore does not show that VCA-GAN's output lags. Niu also reports GRID offsets within ±1 frame (±40 ms). "So the loss learns that offset" is not marked as inference and has no source.
- Fix: delete the sentence (saves ~230 characters) or replace with "Niu and Mak report GRID offsets within one video frame [4], so a gain from a sync loss on GRID is small by construction (inference)."

### F8 should-fix: quote the speaker-count claim in full and fix its scope
- Location: "Where the claims outrun", bullet 3 ("'1 to 4 speakers' (§1) ignores 5 of 15 prior systems ...").
- Evidence: §1 reads "all the above methods focus on handling speech synthesis of constrained speakers (i.e., 1 to 4 speakers)", scoped to the works just described ([1]-[4]). Among those, Lip2Wav [4] itself trained on LRW (with speaker embeddings, Lip2Wav §6, notes c7), so the scoped claim still fails, but through a cited work, not through Oneata (which becomes [concurrent] under F1 and cannot be a missed prior). The stronger target statement is §2 "has rarely been handled in the past", already used in the Verdict.
- Fix: "§1 says 'all the above methods' handle '1 to 4 speakers', yet one of them, Lip2Wav [5], trains on LRW, and the paper's own unseen split comes from two 15-speaker studies it cites (§4.1)."

### F9 minor: LipNet comparison wording
- Location: bullet 2.
- Evidence: correct numbers. The target's recognizer LM use is unstated (§4.3; "modified from [55]"), so the no-LM row may be the closer match; the fault is that Table 6 labels it "LipNet" without saying it is the no-LM baseline.
- Fix: "Table 6 labels LipNet's no-language-model baseline (2.0%, 5.6%) as LipNet; with its language model LipNet reports 1.9% and 4.8% [9], a tie with VCA-GAN."

### F10 should-fix: sync-loss novelty boundary needs one sentence
- Location: Verdict ("the synchronization loss is new (0 of 15 prior synthesizers, Appendix)"), M02 Usual approach, Appendix M02 sync topic.
- Evidence: the authors themselves credit the concept to SyncNet: "we adopt a modern deep synchronization concept [35]" (§3.2); they also cite Wav2Lip [57] (lip-sync expert loss on a generator, 2020, speech-to-video direction) for LSE metrics. The wiki holds UltraSync (isca-eshky19-sync, 2019), a contrastive audio-ultrasound synchronization model, among the 7 hits of the review's own whole-wiki scan. The inclusion rule excludes talking heads but does not justify why novelty is judged inside video-to-speech only, while rules ask that precedents from any signal be counted or the narrower boundary justified. No video-to-speech synthesizer with a sync loss before 2021-05 was found in the wiki texts read (Vougioukas, Michelsanti, Lip2Wav, Mira, Oneata), so the scoped count holds.
- Fix: "new among video-to-speech synthesizers (0 of 14, Appendix); the authors take the contrastive sync idea from SyncNet (§3.2), and Wav2Lip already trained a generator against a sync expert in the speech-to-video direction"; add the boundary reason to the Appendix inclusion rule. The verdict `standard` is consistent with published reviews (for example the memory-bridging review rates its M02 `ahead` only with gains on two datasets; this loss is shown once, Table 1).

### F11 should-fix: code finding wording bound
- Location: bullet 4 ("The released code uses one list for multi-speaker validation and test ... §4.2 states neither").
- Evidence: verified in main-branch code: `build_file_list` reads `overlap_val.txt` for every non-train mode in the overlap setting; `train.py` saves `Best_*` on `logs[1] > best_val_stoi`; `test.py` averages the original and `vid.flip(4)` outputs; PESQ is narrowband at 8 kHz. But the main branch was later extended (README links LRS2/LRS3 code), so it may not be the code behind the NeurIPS tables. "states neither" follows a list of three items. The consequence that matters is unstated: Table 1 (the only evidence for M06 and M02) is in this overlap setting, so its 0.11-point steps were selected on the test list if the code was used.
- Fix: "The released code (main branch) reads one list for multi-speaker validation and test, keeps the best-STOI checkpoint, averages each test video with its mirror and scores narrowband PESQ; §4.2 states none of these, and Table 1's 0.11-point steps come from that setting."

### F12 minor: M06 timing sentence
- Location: M06 body, "... minus Griffin-Lim (§4.3.7)".
- Evidence: §4.3.7 says timing includes the postnet; exclusion of Griffin-Lim is the reviewer's reading (notes t34 "Griffin-Lim not mentioned").
- Fix: mark "(inference)" or cut the sentence (saves ~150 characters; it carries little).

### F13 minor: year consistency and references
- Location: M06/M12 text "Kefalas et al. (2023)" vs reference [3] "2024" (TASLP vol. 32). Reference [1] note "read as arXiv v1 (2022-04-04)" is process wording; use "Version: arXiv v1 (2022-04-04), NeurIPS 2021 text; first public 2021-11 (OpenReview)".
- Fix: use one year (2024, or "arXiv 2023") in text and table cells.

### F14 minor: Appendix population arithmetic and same-group prior search
- Location: Appendix population paragraph.
- Evidence: "20 included" vs "15 prior and 6 [concurrent]" (21) is explained only obliquely by the memory-bridging arXiv/ICCV versions. The same group's "Speech Reconstruction with Reminiscent Sound via Visual Voice Memory" (Hong, Kim, Park, Ro, IEEE/ACM TASLP 29, 2021, doi 10.1109/TASLP.2021.3126925; re-scored as "Visual Voice Memory" in Kefalas Tables IV and VII) is a same-group video-to-speech synthesizer outside the ledger, first public around 2021-11 (date unresolved; [concurrent] at most).
- Fix: one clause making the 20/21 count explicit; name Visual Voice Memory as a same-group [concurrent] synthesizer outside the ledger (not a missed citation).

### F15 minor: fairness on Mira et al. as "uncited prior"
- Location: Verdict sentence 3, reference [2] note.
- Evidence: Mira arXiv v1 (2021-04-27) is prior under the rule, but the target's NeurIPS submission was created 2021-05-21 (OpenReview cdate), under four weeks later. The criticism stands (camera-ready 2021-10/11 could have cited it), but the review should not imply the authors ignored an established prior.
- Fix: keep "prior", drop "uncited" from the Verdict (it is in the reference note), saves ~9 characters.

## Proposed cuts to stay within 7,000 characters
Additions from F4, F5, F6, F10, F11 cost about 450 characters. Cuts: F3 sentence (~120), F7 sentence (~230), F12 sentence (~150), "whose 15.1% WER is a lip-reading decoder's (Table 3 of [8])" (~65), "Table 8 compares whole systems, not the loss" can stay. Net about -100.

## Scores
Procedure 6/10 (date error propagates into every count; M12 rule not met as written; deciding prior missing from the read list). Final text 7/10 (numbers almost all correct against sources; two comparisons cross scoring pipelines or overread an alignment gain).
