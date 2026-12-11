Evaluator: a language model separate from the writer

Date: 2026-12-11. Scope: `vallr-pin-...md`, `verdict.json`, `slots.json`, `<slug>.json`, both audits, `notes.json`, `claims.md`, `plan.json` and `linkedin.txt`. I also checked the Ma et al. CMLR figures against the sibling review `cascade-free-mandarin-...` without editing it.

Sources I used:
- Wiki texts for the target. Both pids hold arXiv v2, with sha256 3654…4e40.
- arXiv v1 of the target, fetched again. Its sha256 is 40a884d7…8774, the same as `extra.json`. The v1 Table I header reads "CNVSRC-Multi.Eval" and its values equal v2.
- The arXiv abstract pages for v1 dates.
- Wiki texts of arxiv-2202.13084, arxiv-2506.02010, arxiv-2506.02012, arxiv-2408.02369, arxiv-2401.06788, arxiv-2403.05583, arxiv-2504.15066 and arxiv-2506.07572.
- Crossref records for 12 DOIs.

## What holds

- **Standing.** No prior or later system reports a lower CER on the CNVSRC-Multi development or validation split.
  - The CNVSRC 2023 and 2024 winners' own Dev figures are 41.39% (arxiv-2401.06788) and 43.23% for the best single system (arxiv-2408.02369, Table 1).
  - I found no system paper from CNVSRC 2025.
  - "New best" against the 31.91% challenge baseline is therefore right, as is "no later study".
- **Target arithmetic.** All of it is correct: 3.52, 2.48 (8.0% relative), 1.37 (3.5%), 1.74 of 3.11, 0.63, 1.21 and 0.11.
- **Values and quotes.** These match the paper: Tables I–V (v2) and v1 Table I; CNVSRC 2024 Tables 4–5 (52.42/58.77 Valid, 52.20/58.37 Eval, 34.29% Rank 1); Ma et al. Table 3; Liu et al. Table 4 (38.18%, Qwen2.5-32B-Instruct, CNVSRC.Single); the MONA LISA quote; and the LipFormer quote.
- **DOIs.** All 12 match their titles, venues and years: [2] [4] [5] [6] [7] [8] [9] [11] [12] [13] [14] [16].
- **Format.**
  - The body from the first heading to the Appendix is about 6,870 characters after the calc markers are removed.
  - There is no Japanese and no pipeline vocabulary before the Appendix.
  - `short` is 180 characters and has no slot codes.
  - The Verdict has 5 sentences.
  - There is no M12 section.
  - The state-of-the-art cells are "–" except M06 and M07.

## Findings

1. **Major. Liu et al. [10] and CNVSRC 2024 [6] are labelled [concurrent], but both are prior. The M07 counts, the M07 usual-approach line and the LinkedIn claim all rest on that error.**
   - Text at fault:
     - "Liu et al. [[10]](#ref-10) [concurrent] make Qwen2.5 the decoder".
     - Appendix: "Prior designs: large language model stage 0 … [concurrent]: 1 ([[10]](#ref-10))".
     - "42 of 43 earlier Mandarin lip-reading decoders have no large language model stage".
     - The [concurrent] tags on [6] and [10] in the References.
     - Audit `dated_counts_…`: "first_public": "2025-06" for both.
   - Evidence:
     - Both wiki texts carry the v1 stamps "arXiv:2506.02012v1 [cs.CV] 27 May 2025" and "arXiv:2506.02010v1 [cs.CV] 27 May 2025".
     - The target's first public date is 23 December 2025 (v1).
     - 27 May 2025 is about 7 months earlier, so both papers are prior even at month granularity (2025-05 is before the 2025-06 window start). They were dated from the arXiv id prefix, not from v1.
     - At day granularity, the ±6-month window starts on 23 June 2025. SIFLip (arxiv-2506.07572, v1 9 June 2025) and TD3Net (arxiv-2506.16073, v1 19 June 2025) also fall before it and are prior.
     - With these corrections, the prior Mandarin population is 45 studies at month granularity, or 47 at day granularity. One prior study (Liu et al.) has an LLM stage: the LLM is the decoder and it iteratively polishes its own transcript (Sec. 2.3, CNVSRC.Single).
   - Fix:
     - Re-date the four studies from their v1 stamps and relabel [6] and [10] as prior.
     - Recount the M06 and M07 prior designs. For M07 this gives "large language model stage 1 (Liu et al., LLM as decoder), N-best rewriting 0".
     - Rewrite the M07 usual-approach sentence as, for example: "44 of 45 earlier Mandarin lip-reading decoders have no large language model stage; the one that does, Liu et al. [10], makes Qwen2.5 the decoder and has it polish its own first pass (Sec. 2.3) on a single-speaker set" (exact numbers from the recount).
     - Update `slots.json` M07 (`matched` and `n`), `extra.json` and the audit's suffixed keys.

2. **Major. The stated reason for M07 `ahead` no longer holds, and the target's own pinyin-aware LLM-correction prior is not named.**
   - Text at fault:
     - "Verdict: ahead, as the first LLM correction stage shown to work for multi-speaker Mandarin lip reading (Appendix), giving the best result on its split."
     - Verdict sentence 2: "which no earlier Mandarin lip-reading study in the Appendix has".
   - Evidence:
     - Once Liu et al. is prior (finding 1), the "first" claim survives only through the added "multi-speaker" boundary. That boundary is not part of the inclusion rule.
     - Rule (b) is not met:
       - On the matched split there is no prior system result, only a challenge baseline.
       - The target gives no run spread.
       - Table I does not separate the LLM from the pinyin decoder: 30.87 → 28.39 covers both stages.
     - The target cites Li et al., "Large language model should understand pinyin for Chinese ASR error correction" (ICASSP 2025, target ref. [16]). That is an earlier LLM corrector that takes pinyin together with Mandarin ASR hypotheses. It is the closest prior to the "with the predicted pinyin" part of the design, and the review does not name it.
     - The target also cites ProGRes, an LLM over ASR N-best lists (ref. [15]).
   - Fix:
     - Rest `ahead` on rule (a), design: "No earlier Mandarin lip-reading decoder (Appendix) rewrites an N-best list with predicted pinyin through an LLM fine-tuned on its own checkpoints' errors; the closest, Liu et al. [10], uses the LLM as the decoder on one speaker."
     - Name Li et al. 2025 as the acoustic-ASR origin of pinyin-conditioned LLM correction, cited as the target cites it (target ref. [16]). Avoid the banned phrase "described through".
     - Drop "giving the best result on its split" as a reason for the slot verdict, and keep it in the standing only.

3. **Minor. The headline attribution "the gain sits in the language stage" outruns the data.**
   - Text at fault:
     - Verdict: "The gain sits in the language stage (M07, ahead)".
     - LinkedIn: "Our component review finds that the gain comes from the language stage."
   - Evidence: The split between the two stages exists only on the self-collected set. There the LLM gives 1.74 of 3.11 points (56%) and the pinyin decoder gives 1.37 (44%)<!--calc--> (Tables III–IV). On CNVSRC and CMLR the stages are not separated.
   - Fix: "Most of the measured gain, on the self-collected set only (1.74 of 3.11 points), comes from the language stage; on CNVSRC and CMLR the two stages are not separated."

4. **Minor. The CMLR comparison omits the conditions that decide it, and "CMLR-only" is an inference stated as fact.**
   - Text at fault:
     - Verdict: "the 7.89% CMLR result … is 0.11 points below the best of Ma et al.'s ten runs, 8.0%".
     - M06: "adds both of its stages to Ma et al.'s CMLR-only 9.10% model (Table II)".
     - Table cell: "[[2]] 8.0% CMLR CER, best of ten runs".
   - Evidence:
     - Ma et al. Table 3 gives 8.0% as the best of ten runs (mean 8.1±0.05) with LRW+LRS2+LRS3+AVSpeech pre-training, 1,520 h in total.
     - The 61-h CMLR-only row is 9.1±0.05 (best 9.1).
     - Their Mandarin LM is trained on CMLR plus news2016zh, 153 M characters (Suppl. S4).
     - The target's Table II says only "Ma's model 9.10". The 61-h attribution follows from the matching value, not from the target.
     - The target's 7.89% is one run with a Qwen3-4B stage.
   - Fix:
     - Verdict: "… 0.11 points below Ma et al.'s best of ten runs (8.0%, mean 8.1±0.05, with 1,520 h of extra audio-visual pre-training), and 1.21 points below the 9.1% of their CMLR-only model, which the value 9.10 in Table II matches<!--calc-->".
     - Add "1,520 h pre-training, external-text LM" to the M06 cell.

5. **Minor. The test partition is inferred, but the review words it as fact.**
   - Text at fault:
     - "Results thus come from a held-out part of the development set".
     - M11 cell: "Held-out part of CNVSRC-Multi.Dev".
     - `short`: "the test partition is a dev subset".
   - Evidence:
     - Only the 2023 and 2024 baseline rows equal the CNVSRC 2024 Valid values.
     - The paper never names the partition for the 31.91, 30.87 or 28.39 rows.
     - v2 Sec. III-A b still calls CNVSRC-Multi.Dev "the official multi-speaker evaluation set".
   - Fix:
     - "The 2023 and 2024 baseline rows equal the CNVSRC 2024 validation values, not the Eval ones, so Table I appears to report the validation part of CNVSRC-Multi.Dev<!--calc-->."
     - Add v2's "official multi-speaker evaluation set" wording as a further internal inconsistency.
     - In `short`, write "the test partition appears to be a development subset".

6. **Minor. The source for the CNVSRC 2024 winner is not the system's own paper, and the prior Dev-split figures are missing.**
   - Text at fault: "the CNVSRC 2024 winner reached 34.29% on Eval with less data (Table 5) [[6]](#ref-6) [concurrent]".
   - Evidence:
     - The winning system, T237 (NPU-ASLP), published its own report on 5 August 2024 (arxiv-2408.02369, prior).
     - That report gives 34.2955% on T2 Eval after ROVER fusion of eight systems, and T2.Dev values down to 43.23% for a single system. It trains on CN-CVS plus CNVSRC-Multi.Dev only.
     - These are the strongest prior Dev-split numbers, and they would make the standing comparison concrete.
   - Fix: Cite arxiv-2408.02369 as prior for the 34.29% Eval figure. Add to the standing basis that the best prior Dev figure from a challenge system is 43.23% (one system, S1-type data).

7. **Minor. The authors' own earlier Mandarin lip-reading paper is neither counted nor named.**
   - Text at fault: the Appendix population for M06/M07 (43 prior). The audit mentions Luo et al. only in `named_by_target_citation`.
   - Evidence: Luo, Xie D., Zhang, Xie W., Sun, "Hard sample semantic reconstruction for Mandarin visual speech recognition", Digital Signal Processing 160:105066 (2025), is target ref. [3] and comes from the same group (D. Xie, W. Xie). The rules require same-group priors to be counted.
   - Fix: Add it to the prior population as a study with no source text (design unclassified). Name it in the Appendix as the same group's earlier decoder. If its method has an LLM or a pinyin stage, obtain the abstract and revisit finding 2.

8. **Minor. ROVER is listed as hypothesis rescoring.**
   - Text at fault: "Hypothesis rescoring is older: GPT-2 in lip reading … ROVER in Mandarin audio-visual recognition [[13]]".
   - Evidence: ROVER is system combination by voting across recognizers, not language-model rescoring of one recognizer's hypotheses.
   - Fix: "Rescoring with a language model is older (GPT-2 in lip reading [11] and cued speech [12]; LLM stages in brain-to-text decoding [14], [15]); system combination by ROVER appears in Mandarin audio-visual recognition [13]."

9. **Minor. The incidental slots have no component sections.**
   - Text at fault: `extra.json` "incidental": ["M11", "M12", "M13"], but only M06 and M07 have `###` sections.
   - Evidence: review-format.md asks for "one ### per changed or incidental component".
   - Fix: Either reclassify M11–M13 as table-only (they are covered in "Where the claims outrun the evidence"), or add a short M11 section, since the partition issue is the review's main reservation.

10. **Major. linkedin.txt repeats the incorrect absence claim and drops conditions.**
    - Text at fault:
      - (a) "None of the 43 earlier Mandarin lip-reading studies we checked had a large language model stage".
      - (b) "the gain comes from the language stage".
      - (c) "the baselines are CNVSRC validation numbers".
      - (d) "sits 0.11 points below the best earlier value".
    - Evidence:
      - (a) Liu et al. (27 May 2025) is a prior Mandarin VSR system with an LLM decoder (finding 1). One of the 43 also had no source text, so "checked" overstates.
      - (b) See finding 3.
      - (c) Only the 2023 and 2024 baseline rows were matched to validation values.
      - (d) The 8.0% figure uses 1,520 h of extra pre-training and is a best of ten runs (finding 4).
    - Fix:
      - (a) "Before this paper, only one Mandarin lip reader used a large language model, as the decoder itself on a single speaker [Liu et al. 2025]; none rewrote an N-best list with predicted pinyin."
      - (b) "most of the measured gain, on the authors' own set, comes from the language stage".
      - (c) "the 2023 and 2024 baseline rows are CNVSRC validation numbers".
      - (d) "0.11 points below Ma et al.'s best run, which used 1,520 hours of extra pre-training video".

## Ma et al. 2022 CMLR figures: this review against the sibling

Both reviews quote Ma et al. correctly. They cite different rows, so neither is wrong on the numbers:
- Main Table 3, CMLR-only (61 h): mean 9.1±0.05 over ten runs, best 9.1.
- Main Table 3, LRW+LRS2+LRS3+AVSpeech pre-training (1,520 h): mean 8.1±0.05, best 8.0. A third row, LRW+LRS2+LRS3 pre-training, gives 8.2±0.06 and best 8.1.
- Suppl. Table S6, "pre-trained VSR model": 10.7±0.06 (61 h). This is the same architecture "but does not include any predictors" (Suppl. S3), so it has neither the audio nor the visual auxiliary targets. "Without audio targets" is true but incomplete; "predictor-free" is the exact term.

The like-for-like comparator differs between the two targets:
- **VALLR-Pin.** Its own Table II baseline "9.10" matches the 61-h row. The matched comparison is therefore 9.1 → 7.89; 8.0 is the best prior CMLR figure overall, with extra data. This review's "8.0% best, 8.1±0.05 mean" is right as the overall best but should carry the 1,520-h condition in the Verdict (finding 4).
- **Cascade-free target.** It trains on CMLR only, so 9.1±0.05 is the right matched comparator, and 10.7% is the right figure for a model without auxiliary targets. One sibling sentence is wrong, though. Its M06 state-of-the-art line, "the best prior without an LLM is 9.1% (2022)", is not the best prior without an LLM: Ma et al.'s 8.0% (best; mean 8.1±0.05) with 1,520 h of pre-training also uses no LLM. It should read "the best prior without an LLM on CMLR-only training is 9.1%; with 1,520 h of extra pre-training video, 8.0%".
- **Cross-review labels.** VALLR-Pin is labelled [concurrent] in the sibling (2025-12 against 2026-03), which is correct.

10 findings: 3 major, 7 minor.
