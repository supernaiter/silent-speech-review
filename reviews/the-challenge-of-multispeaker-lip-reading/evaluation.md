# Evaluator: a language model separate from the writer

Date: 2026-11-29. Target: Cox, Harvey, Lan, Newman, Theobald, "The challenge of multispeaker lip-reading", AVSP 2008, pp. 179-184.
Review checked: `the-challenge-of-multispeaker-lip-reading.md` (line numbers below refer to it), with `claims.md`, `slots.json`, `refs.json`, the three audits and `population/pop.json`.

Version check: `papers/isca-cox08_avsp/source/text.txt` is the published AVSP 2008 article (ISCA PDF, pp. 179-184; manifest sha256 ab86cab7..., version "published"). Every target number below was checked against it.

## Claim check

| Claim (review line) | Where checked | Result | Note |
|---|---|---|---|
| SI AAM (0.21, 0.05), Sieve (0.06, 0.01), MFCC (0.87, 0.05) (L7, L17, L55) | target Sec. 3, text.txt l.532-535 | correct | These are the speaker-independent, five-fold held-out-speaker results ("maximum mean accuracy"). AAM: 9 states, 1 mixture, [f,Δ,ΔΔ]. Sieve: 5 states, 1 mixture, [f,Δ]. MFCC: 5 states, 5 mixtures. |
| Table 2 held-out column mean 0.083 (inference) (L7) | Table 2, l.566-591 | correct | (0.0669+0.0495+0.132+0.044+0.121)/5 = 0.0827. The caption names multi-speaker training with each speaker held out and "feature mean normalisation [16]", but no feature type. |
| Held-out range 0.044-0.132; MLLR 0.324-0.894; 160 of 182 (L23, L55) | Table 2 and caption | correct | |
| Adaptation counts 160, 145, 160, 115, 160 (L25) | Sec. 4, l.552-555 | correct | The authors themselves call these "substantial fractions of the data available" (see F7). |
| 160 AAM / 1,440 Sieve combinations (L7, L56) | Table 1 caption | correct | |
| "Here we test them all and select the best" (Sec. 2) (L56) | l.236-237 | correct quote, weak locator | The sentence is about the sieve-histogram summing options. The HMM grid search is in Sec. 3 (see F8). |
| Five speakers, single sitting (L7, L17) | Sec. 2, l.71-76 | correct | |
| Multi-speaker "widely adopted" (L13) | Sec. 3, l.419-420 | correct | |
| Mouth-only beats full-face AAM, no number (L33) | Sec. 3, l.296-301 | correct | |
| AAM first fitted at about 6000 pixels (L33) | Sec. 2, l.141-153 | correct, inference too strong | That coarse fit is refined by a full-resolution AAM (see F10). |
| Chance 0.038; speakers 2 and 4 at 0.0495 and 0.044 (L57) | Table 2 | correct | 1/26 = 0.0385. |
| Petridis 36.8% (SD 2.9, ten runs); lists target at 8.3% (L15) | arxiv-1904.01954 Table 4 | correct | The value is the mean over 10 runs; the maximum is 42.6. The protocol is the target's 5-fold speaker-held-out setting. Per-subject mean-image subtraction is used (Sec. 5.2); see F4. |
| Gains of about 16 and about 28 points (inference) (L15) | arithmetic | correct | 36.8-21.0 = 15.8; 36.8-8.3 = 28.5. This compares a mean over runs with a best-of-grid figure selected on the test folds (F4). |
| Makar 14.3%, 3.9-31.9%, target cited at 8.0% (L15, L55) | bguir-2026-makarvsr Abstract, Results | numbers correct; condition wrong | Makar trains on 3 speakers, validates on 1 and tests on 1 (l.425-428). That is not "this protocol" (F3). |
| Meier: "trained on 6 speakers and tested on 1 new speaker", all permutations (L17) | isca-meier97_avsp sc_text l.354-361 | correct | As printed, the SI average (27.6%, Table 3) is not below the SD average (16.3%, Table 2). The precedent is the design only (F14). |
| 9 studies name both partitions; 2 measure them (L17, L78) | M12 audit hand_check | correct as tallied | Earlier speaker-held-out visual-only tests exist but are not used against the authors' central claim (F2). |
| Potamianos & Neti: 48.016 -> 16.667 (MLLR) and 8.531 (Mat+MAP+MLLR) (L25) | isca-potamianos01-impaired Table 2 | numbers correct; condition incomplete | The single subject is speech-impaired, and the HMMs were trained on normal-speech LVCSR data from 239 subjects. The 16.667 is joint-set MLLR; DIGITS-only MLLR is 14.881 (F6). |
| Lucey: MRDCT 42.74 -> 21.03 WER, per-speaker MLLR, test speakers seen (L25) | isca-lucey05_avsp Sec. 4, Table 1 | correct | 4 sequences for training and 1 for testing per speaker. |
| Speaker separation shown for DCT by Lucey (L58) | Lucey Fig. 3, Sec. 5 | correct | |
| Neti JSALT: whole-face AAM "with limited success" (L29) | oa-W3099202502 text l.3097 | correct | |
| Luo 90.45% from 87.91%, 5 min, LRW-ID 20 unseen speakers (L23) | arxiv-2310.05058 Table 4, Sec. 4.1 | correct | 87.91 is the Luo method at 0 min. Baseline at 5 min: 89.96. |
| Zhang 34.6 vs 40.3% WER, 433 h (L31) | arxiv-2205.14295 Table 1 | numbers correct; condition incomplete | The AV-HuBERT pretraining targets come from lip plus audio features (Sec. 3), so audio is used at training time (F5). |
| Ledger counts 79 / 31 / 18 / 15; 19 / 7; 68 / 14 / 0 / 11 (L13, L21, L29) | three audits, target-specific entries | correct as tallied | These are mention counts with denominators, labelled as such. Movellan 1999 is missed by the SI regex (F2). |
| Population dating, 1990s priors (Appendix) | population.py `ym()`, pop.json | correct | Two-digit ISCA years above 50 map to 19xx. The priors include 1990, 1994 and 1996-1999 ISCA items. No 9x-year id sits in [later] or unresolved. |
| DOIs | Crossref API | correct | 10.1016/j.patrec.2020.01.022 (PRL 131, 421-427, 2020) and 10.35596/1729-7648-2026-24-1-75-82 (Doklady BGUIR 24(1), 75-82) both resolve with matching metadata. Zhang lacks its published DOI (F5). |
| Verdicts (all `standard` or `not applicable`) | SKILL verdict rules | consistent | There is no `ahead` or `behind` verdict to test. Priority wording in L7 and L25 overreaches (F1). |

## Findings

1. **major. Location:** Verdict L7 ("MLLR of speaker-independent visual HMMs to an unseen subject [3] came first"); M03 L21-L25; Appendix M03 L80; refs.
   **Evidence:** The target's own reference [16] is G. Potamianos and A. Potamianos, "Speaker adaptation for audio-visual speech recognition", Eurospeech 1999, pp. 1291-1294, doi:10.21437/Eurospeech.1999-330. The target cites it in Sec. 4 (text.txt l.543-546: "feature mean normalisation, ... MLLR ... or ... MAP adjustment as in [16]") and in the Table 2 caption (l.562, "feature mean normalisation [16]"). The ISCA abstract says it adapted audio-only and visual-only HMMs by MAP+MLLR, showed that visual feature mean normalisation "significantly improve[s] visual-only ... ASR", and covered 49 subjects. The paper is not in the wiki or the ledger, and the review never names it. The authors' own credit ("as in [16]") is also left out.
   **Fix:** Name it, labelled as cited by the target (Sec. 4; Table 2 caption) and described from its published abstract. Reword the priority claim: MAP+MLLR and feature mean normalisation of visual-only HMMs appear in [16] (1999); adaptation of speaker-independent visual HMMs to an unseen subject on separate adaptation and test sets appears in [3] (2001). State that the target's Table 2 normalisation is taken from [16]. Add it to the bib with its DOI.

2. **major. Location:** Verdict L7; M12 L13-L17; "Where the claims outrun the evidence" L53-L59; Appendix M12 L78.
   **Evidence:** The authors' central framing is that previous results "focussed on single-speaker or multi-speaker systems" and "have over-estimated the performance" (Sec. 4, l.539-543), and that results "are often presented" on such data (Abstract). The ledger population itself holds earlier visual-only speaker-held-out tests:
   - isca-luettin96_icslp (Tulips1, leave-one-out, 11 subjects for training and the 12th for testing, sc_text l.227-230).
   - isca-vanegas98_icslp ("leave-one-out", 12 subjects, l.312-314).
   - isca-movellan99_avsp (jackknife "leaving a subject out", l.895-897).

   The SI regex misses Movellan 1999, because "leaving a subject out" does not match `leave[- ]one[- ]...out`. So the 31 is not an upper bound, as the Appendix (L76) calls it. The review uses these priors neither to credit nor to qualify the authors' claim. The strongest confound is task size: Tulips1 has 4 words against 26 letters here.
   **Fix:** Add a bullet under "Where the claims outrun the evidence": earlier held-out-speaker visual-only tests already existed (name Luettin 1996, Vanegas 1998, Movellan 1999 with locators), so the "over-estimated" claim holds only for the multi-speaker and speaker-dependent literature, and on small vocabularies held-out results were reported routinely. Add Movellan 1999 to the M12 SI count (31 -> 32 if no other change), or drop "upper bounds" from the Appendix wording.

3. **minor. Location:** M12 SOTA L15 ("under this protocol ... Makar and Vashkevich (2026) report 14.3%").
   **Evidence:** bguir-2026-makarvsr text l.425-428: three speakers train, one validates and one tests in each fold.
   **Fix:** Write "on AVLetters2 with five speaker-held-out folds (3 train / 1 validation / 1 test)" for Makar. Keep "this protocol" for Petridis only.

4. **minor. Location:** M12 SOTA L15 and table row L50.
   **Evidence:** In Petridis (arxiv-1904.01954), Sec. 5.2 subtracts the per-subject mean image, which normalises features on the test speaker's own video. Table 4 gives 36.8 as the mean over 10 runs and 42.6 as the maximum. The target's 0.21 is a "maximum mean accuracy" chosen over the HMM grid on the test folds (Sec. 3, l.532-533).
   **Fix:** State the per-subject mean subtraction and the mean-over-runs condition in the SOTA line. Note that the "about 16 points" compares a run mean with a test-selected best configuration (inference). The maximum against maximum is 42.6 vs 21.

5. **minor. Location:** M05 SOTA L31, table row L43, ref 9.
   **Evidence:** arxiv-2205.14295 Sec. 3 (text l.141-145): in AV-HuBERT the clustering targets are "derived from the entire face and audio" (proposed) or "lip ROI and audio" (baseline), so audio is used in pretraining. The paper was published at ICMI 2022, doi:10.1145/3536221.3556571 (Crossref). Unverified outside knowledge: the best visual-only LRS3 WERs reported since then come from mouth-crop systems well below 34.6%. So "face beats lip" is shown here only at the AV-HuBERT BASE scale.
   **Fix:** Write "with lip-and-audio pretraining targets (AV-HuBERT BASE, LRS3 433 h, audio used in pretraining)". Cite the ICMI 2022 version with its DOI. Optionally add that the best absolute visual-only LRS3 results still use mouth crops (once a read source is in the wiki).

6. **minor. Location:** M03 L25 (Potamianos and Neti).
   **Evidence:** isca-potamianos01-impaired Sec. 4 (sc_text l.975-1004) and Table 2: one speech-impaired subject; HMMs trained on 35 h of normal-speech LVCSR from 239 subjects; the 16.667 is MLLR on the joint LVCSR+DIGITS adaptation sets (DIGITS-only MLLR gives 14.881).
   **Fix:** Write "an unseen speech-impaired subject's visual-only digit WER, from HMMs trained on normal-speech LVCSR, ...". The 48% unadapted figure mixes speaker, impairment and task mismatch.

7. **minor. Location:** M03 L25 ("The defect is protocol: each speaker's best adaptation count ... is picked after the fact"); M12 L17 and Verdict L7 ("no repeated runs").
   **Evidence:** In Sec. 4 (l.552-555) the authors themselves note the counts "are substantial fractions of the data available". Sec. 3 (l.292-295) reports seven-fold cross-validation with standard error, and the SI results carry standard errors (0.05, 0.01, 0.05).
   **Fix:** Credit the authors' remark (Sec. 4), and keep the post-hoc choice and the missing split as the review's addition. Say that standard errors across folds are reported but runs are not repeated.

8. **minor. Location:** L56 ("Selection on reported folds"), L7.
   **Evidence:** The quoted sentence (Sec. 2, l.236-237) refers to the sieve summing options. The state and mixture grid is in Sec. 3, l.268-272 ("varied systematically to find the best classifier"), and the SI figure is a "maximum mean accuracy" over "the best performing classifier settings" (l.531-533).
   **Fix:** Quote the Sec. 3 sentences as the evidence of selection on test folds, and keep the Sec. 2 quote for the feature options.

9. **minor. Location:** "Where the claims outrun the evidence" L53-L59 (missing items).
   **Evidence:**
   - Sec. 3 (l.409-416) concludes that static viseme clustering "is incorrect" because speaker-dependent letter HMMs separate "B" and "P". No confusion matrix is shown, and the result is single-speaker.
   - Fig. 6 caption (l.1189-1191): the viseme groups are an "approximate (manual) segmentation". Yet Sec. 6 says the data-driven clusters "support previous studies".
   - Fig. 4 (l.592-597) rests the speaker-dominance argument on seven repetitions of one letter ("F").
   **Fix:** Add one bullet on the viseme claims (Sec. 3 and Sec. 5/6), and qualify the Fig. 4 bullet as one letter, five speakers.

10. **minor. Location:** M05 L33 ("the AAM is first fitted at about 6000 pixels (Sec. 2), so the value of 1920×1080 is untested").
    **Evidence:** In Sec. 2 (l.141-153) the coarse fit is refined by a full-resolution AAM whose base shape "retains its natural scale". The sieve input is a 250×170 mouth sub-image (l.228).
    **Fix:** Write: "features come from a native-scale AAM fit and a 250×170 mouth crop; resolution is never varied, so the value of 1920×1080 capture is untested."

11. **minor. Location:** M06 row L44, slots.json M06 note ("Inherited from the AVletters feature line"), M12 L13.
    **Evidence:** Same-group priors are not named. Target ref [3] is Matthews, Cootes, Bangham, Cox, Harvey, IEEE TPAMI 24(2), 2002 (Cox and Harvey co-authors). It is the source of both feature types ("As in [3]", Sec. 2, l.94-96), of the 44.6% video-only AVLetters figure (Sec. 1, l.50-52), and of the multi-speaker protocol the authors call "widely adopted" (Sec. 3). isca-matthews98_avsp (Lipreading using shape, shading and scale) is in the ledger priors.
    **Fix:** Name these as same-group priors (TPAMI 2002 via the target's citation, labelled; Matthews 1998 from the wiki). Say that the paper revisits its own group's multi-speaker protocol.

12. **minor. Location:** ref 8 (L95); header L3 against ref 1 (L88).
    **Evidence:** IDIAP RR-00-35 is the report of the 2000 Johns Hopkins CLSP summer workshop. The "JSALT" name is later (unverified as to the exact year). The header gives "Theobald, B.-J." and ref 1 gives "Theobald, B.".
    **Fix:** Title it "Audio-Visual Speech Recognition (Workshop 2000 final report)", IDIAP-RR 00-35. Use "Theobald, B.-J." in both places.

13. **minor. Location:** References L88-L96; Appendix L76-L82.
    **Evidence:** The reference entries carry workflow-role notes: "Target.", "Prior; deciding prior for M12 (...)", "Later; state of the art for M12 (...). [later]", where "later" appears twice. The Appendix carries pipeline notes: "(published table, appended)", "(new)", "index titles filled from wiki manifests", "ligatures normalised and reference lists removed", "Known-item recall 1.0 (published table)".
    **Fix:** Remove the role notes from the reference entries and keep a single [later] tag. Rewrite the Appendix as a plain description of inclusion rule, dating and counts, without the pipeline wording.

14. **minor. Location:** M12 L17 (Meier as precedent).
    **Evidence:** isca-meier97_avsp, Tables 2-3 as printed: the speaker-dependent average is 16.3% and the round-robin speaker-independent average is 27.6% (both labelled "visual word accuracy"). So the earlier study shows the design but not the SD-to-SI collapse.
    **Fix:** Say that Meier precedes the design (a German spelling task, close to this one) while the target is the first in the read set to report a large SD/MS-to-SI drop next to an audio control on the same folds. Note the unclear table labels.

## Required fixes ordered by impact

1. F1: name target ref [16] (1999, MAP+MLLR and feature mean normalisation of visual HMMs), credit "as in [16]", and reword "came first".
2. F2: use the earlier leave-one-speaker-out visual-only tests (Luettin 1996, Vanegas 1998, Movellan 1999) to qualify the "over-estimated" claim, and fix the SI count or the "upper bound" wording.
3. F4, F3, F5, F6: state the deciding conditions of the state-of-the-art and comparator lines (per-subject mean subtraction and run mean; Makar's 3/1/1 split; audio in AV-HuBERT pretraining; the speech-impaired subject).
4. F7, F8: credit the authors' own remark on adaptation counts and the reported standard errors; cite the Sec. 3 grid-search sentences for the selection.
5. F9, F10, F11, F14: add the viseme overreach, correct the resolution inference, name the same-group priors, and limit Meier to the design.
6. F5 (bibliographic part), F12, F13: add Zhang's ICMI DOI, fix ref 8 and the author initials, and strip process notes from the references and the Appendix.

## Scores

- Procedure: 7/10. Version, numbers and counts are traceable and correct. The target's own reference list was not mined for M03 (F1), and one SI regex miss (F2).
- Final text: 7/10. Every target number is right and the internal 0.21 / 0.083 inconsistency is a sound central point. The priority wording, comparator conditions and residual process notes need repair.

Count: 2 major, 12 minor.
