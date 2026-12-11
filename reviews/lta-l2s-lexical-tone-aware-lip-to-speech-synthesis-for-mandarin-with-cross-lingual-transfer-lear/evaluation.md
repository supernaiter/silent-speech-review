Evaluator: a language model separate from the writer

# Independent evaluation: LTA-L2S review (revision of 2026-12-11)

Date: 2026-12-11. Inputs: <slug>.md, verdict.json, <slug>.slots.json, <slug>.json, extra.json, <slug>.plan.json, the five topic audits, claims.md, notes.json. Sources checked: the target arXiv 2509.25670 v1 (sc_text.txt in the read-only paper collection), Intelligible (arXiv 2305.19603), V2SFlow (arXiv 2411.19486 v2), LipSound2 (arXiv 2112.04748), Zinonos et al. (arXiv 2303.09455), SVTS (arXiv 2205.02058), Vougioukas 2019, FA-GAN (Sci. Rep. 2024), CNVSRC 2023 (arXiv 2406.10313), NaturalL2S (arXiv 2502.12002), LightL2S (Interspeech 2025); DOIs resolved against Crossref.

## What holds

- Every target number in the body matches the paper: Table 1 (61.2/40.9; Intelligible 74.9/50.3; VCA-GAN 96.5), Table 3 (w/o postnet 61.0/40.7; w/o f0 cfm 63.2/42.0; w/o pitch 61.5/40.9), Table 4 (random init 74.6/49.1; HuBERT unit 64.4/42.8), Sec. 3.1 (original unseen-speaker split; FunASR re-transcription), Sec. 3.4 (FunASR + g2pM; 15 listeners), Sec. 3.3 (official code for VCA-GAN and Intelligible).
- Own arithmetic is correct and marked: 74.6 − 61.2 = 13.4 points, 13.4/74.6 = 18% relative; lead over Intelligible 74.9 − 61.2 = 13.7; HuBERT-unit gap 3.2 CER; f0-cfm gap 2.0 CER / 1.1 TER.
- Comparator numbers check out: LipSound2 Table V speaker-independent ESTOI 0.28 / PESQ 1.21 and "mainly consists of non-tonal languages"; Zinonos Table 1 zh 16.2 (English-only) vs 22.6 (monolingual); V2SFlow Table I 28.5% WER, ground truth 2.5%, Table III w/o c_p 28.5%; Intelligible ground-truth WER 2.5% (LRS3); SVTS uses transcripts of real audio as reference; Vougioukas 2019 "4% WER" on ground truth; FA-GAN Table 3 VCA-GAN 49.70% WER, single-speaker data.
- All ten reference DOIs and venues resolve correctly: Intelligible Interspeech 2023 4349-4353; LipSound2 TNNLS 35(2) 2772-2782 (2024); FA-GAN Sci. Rep. 14, 4525; Zinonos ICASSP 2023; V2SFlow ICASSP 2025 (10.1109/ICASSP49660.2025.10889780); VCVTS ICASSP 2022 7252-7256; CSSMCM ACM MM Asia 2019; SVTS Interspeech 2022 1836-1840; Vougioukas Interspeech 2019 4125-4129; Multi-task ICASSP 2023. VCA-GAN NeurIPS 34, 2758-2770 matches the target's own citation (no DOI, arXiv 2204.01726 correct).
- Format: English only (no CJK characters in md/JSON/bib); no pipeline vocabulary before the Appendix; Verdict has 4 sentences, the first giving the standing; `short` has no slot codes and leads with the standing; no M12 section; SOTA table cells are all "–". The `inherited` key in plan.json is schema-required and not counted.

## Findings

1. **major. Standing "today" ignores a known later Mandarin lip-to-speech study.**
   Text at fault: Verdict "and it still stands, because no later study reports on its re-transcribed references"; verdict.json `"today": null`; M03 "On CN-CVS unseen speakers the paper's 61.2% CER (2025) is the only value (Appendix)".
   Evidence: TriVisionTalk: Mandarin Lip-to-Speech Synthesis with Multiple Visual Pattern Information and Multi-Scale Hybrid Attention (Meng, Fang, Guo, Wei; ICASSP 2026, doi:10.1109/ICASSP55912.2026.11463021, published 2026-05) cites CN-CVS (10.1109/ICASSP49357.2023.10095796), FunASR (Interspeech 2023-1428) and STOI-Net, i.e. very probably a later CN-CVS CER result scored with FunASR. The writer's own extra.json `open_items` names it as "not compared". "Still stands" cannot rest on a later Mandarin CN-CVS study that the review has not opened. The M03 "only value" is also wrong on its face: Table 1 already holds six system values on this protocol, and no Appendix entry counts CN-CVS CER results.
   Fix: read TriVisionTalk's results passage. If it reports CER on CN-CVS unseen speakers, give it as `today` with its split, recognizer and labels, and say whether it is like-for-like. If it is not like-for-like, cite it as [later] and write "no shared measure today" in place of "still stands". Reword the M03 SOTA line as "the best value on this protocol (Table 1)" and drop "(Appendix)".

2. **major. The "best earlier system" is a retrain that is probably weaker than its own source, and the review's arithmetic shows that.**
   Text at fault: Verdict "set the best Mandarin lip-to-speech result ... against 74.9% and 50.3% for Intelligible [2] retrained on the same split"; `standing.at_publication: "new best"`; `short` "Best Mandarin lip-to-speech result of its time".
   Evidence: Intelligible's published best configuration replaces its visual front-end with an English AV-HuBERT encoder (Intelligible Sec. 4.1 and Table 3: LRS3 WER 50.2% → 29.8% "+ AV-HuBERT"). The target follows "the official code" (Sec. 3.3) but never says which front-end it ran. The review computes that LTA-L2S without English initialization reaches 74.6% CER, against 74.9% for Intelligible. With initialization matched, then, the two systems are level (0.3 points)<!--calc-->. SKILL.md lists "a baseline weaker than its own source" as the case that undoes a conclusion. Here the review only asks about it in Questions.
   Fix: state in the Verdict that Intelligible's own paper uses English AV-HuBERT initialization, that the retrain's initialization is unstated, and that with initialization matched the lead shrinks to 0.3 CER (Tables 1 and 4). Then either set `at_publication` to "new best" qualified as "against baselines of unstated initialization", or set it to "level with the best" under matched initialization. Soften `short` the same way.

3. **major. M03 `ahead` does not meet rule (b) as written.**
   Text at fault: "the component earns ahead on result: 13.7 CER points below the best earlier system on a matched split, four times the largest tone-variant gap (Tables 1, 3 and 4)".
   Evidence: (a) Rule (b) asks for a margin larger than "the run spread known for that benchmark". Ablation gaps are not a run spread, and no CN-CVS run spread exists. (b) "Largest tone-variant gap" is undefined. The 13.7/3.2 ≈ 4 ratio leaves out the "w/o unit" ablation (69.2 vs 61.2 = 8.0 CER, Table 3), which gives 1.7×<!--calc-->. (c) The 13.7-point lead is a system-versus-system figure, while the component's own matched contrast is random-init vs English-init. That contrast needs a prior to beat, and English-pretrained transfer into Mandarin video-to-speech is already in LipSound2 (VoxCeleb2 → CMLR, Table V) and English AV-HuBERT initialization for lip-to-speech is in Intelligible (Table 3). By the review's own reading, the component turns a level system (finding 2) into a lead only because the baseline lacks the same component. So the lead is not matched to the baseline.
   Fix: either downgrade M03 to `standard` ("design prior [3][2][5]; the gain is real within the paper, 13.4 CER (Table 4), but the cross-system lead is initialization-mismatched"), or justify `ahead` under (c) by naming the capability (first English-to-Mandarin transfer at CN-CVS scale, 2,529 speakers) and LipSound2 as the closest prior. Delete the "four times" comparison, or define it and say it is not a run spread.

4. **major. The M02 usual-approach counts are mention counts presented as design counts.**
   Text at fault: "Of 28 earlier studies ... 21 name HuBERT units and 8 an F0 target, as V2SFlow does"; table cell "HuBERT units (21)".
   Evidence: In the M02 audit's `dated_design_counts_<slug>.regex`, `hubert_unit_target` is the bare string "HuBERT", which also matches every "AV-HuBERT" encoder mention. `f0_target` is "\bF0\b|pitch (contour|target|predictor)", which matches F0 used only as an evaluation metric (for example MAE_F0). Neither count measures studies that use HuBERT units or F0 as a training target. The 2026-11-25 brief rule requires table counts to be design counts.
   Fix: recount with a target-specific expression (for example "HuBERT (units?|tokens?|clusters?)|discrete (speech )?units") and exclude AV-HuBERT-only matches. Otherwise reword the text as "21 mention HuBERT or AV-HuBERT, 8 mention F0" and set `matched` to null in slots.json.

5. **major. The M11 `behind` verdict aims at the wrong missing number and ignores the corpus's own labels.**
   Text at fault: "The ground-truth row has no CER or TER (Table 1), so the labels' error floor is unknown ... Verdict: behind the best comparable work"; slots M11 field "Corpus transcripts as reference"; Next "real-audio CER and TER against both corpus and FunASR labels".
   Evidence: CN-CVS was released without text. The corpus transcripts came later, for CNVSRC 2023: Paraformer ASR (the FunASR model family) followed by a manual check "to ensure that the CER of the transcriptions remains below 2%" (arXiv 2406.10313, Sec. 2.2.1 and 2.3). If the target re-transcribes with FunASR and also scores with FunASR, real audio scored against those labels is about 0 by construction. A "ground-truth row", as in V2SFlow or Intelligible, would then show nothing. SVTS (which the review cites) argues that real-audio transcripts as reference make WER "a direct measure of the difference in intelligibility between real and generated audio". What the target really changes is that it replaces human-checked corpus labels with unchecked ASR labels, and it never reports how far apart the two label sets are.
   Fix: cite CNVSRC 2023 for the existing checked labels. Restate the M11 gap as "no CER of the FunASR test labels against the CNVSRC-checked transcripts", and check whether at least 3 earlier studies report a label-versus-label figure before keeping `behind`. Otherwise use `not_reported`. Correct the Next item, which should ask for scoring against the checked labels, not "real-audio CER against FunASR labels".

6. **minor. Same-group earlier work is not named.**
   Text at fault: M06 "7 a pitch or F0 predictor, from VCVTS [7] (2022) to V2SFlow [6]"; M03 section.
   Evidence: NaturalL2S (Liang, Liu, Li, Li, Zheng; arXiv 2502.12002 v1, 17 Feb 2025, prior) shares three authors' group with the target and is the target's own ref [5]. It already combines a frozen AV-HuBERT encoder with a video F0 predictor (NaturalL2S lines 140-155). LightL2S (Interspeech 2025, with Kang Yang as co-author, [concurrent]) is the target's ref [11]. The rules require same-group earlier designs to be counted and named.
   Fix: name NaturalL2S as the same-group prior with AV-HuBERT features and a video F0 predictor (M06, and M03 for the encoder) and add it to References. Label LightL2S [concurrent] if it is mentioned.

7. **minor. The Zinonos comparison leaves out the data amounts on both sides.**
   Text at fault: "English-only pretraining gives 16.2% CER against 22.6% for Mandarin-only [5] (2023)".
   Evidence: Zinonos Table 1 has English-only pretraining on 1,333 h and Mandarin pretraining on 65 h. At matched hours (Sec. 5.3) monolingual pretraining beats multilingual, Mandarin included (22.6 vs 24.4). The gap reflects pretraining hours as much as language, and the task is CMLR visual speech recognition.
   Fix: write "English-only pretraining on 1,333 h gives 16.2% CER on CMLR recognition against 22.6% for Mandarin-only on 65 h; at matched hours monolingual wins (Sec. 5.3)".

8. **minor. The M03 "usual approach" is not supported by its own counts.**
   Text at fault: table "Encoder trained from scratch (43)"; text "43 mention training from scratch, 31 cross-lingual or English pretraining and 24 AV-HuBERT".
   Evidence: 43 of 342 is 13%. The pretraining mentions (31 + 24, overlapping) are about as frequent. The population mixes recognition and synthesis, and "from scratch" matches baseline descriptions. No design dominates.
   Fix: say that no single design dominates the 342 studies, or restrict the count to video-to-speech studies. Keep "from scratch" as the usual approach only if the restricted count supports it.

9. **minor. The CN-CVS dataset paper is missing from the standing note.**
   Text at fault: Appendix "Standing: ... the earlier Mandarin video-to-speech results use ESTOI and PESQ on CMLR [3] or WER ... on one speaker [4]".
   Evidence: The target's ref [13], CN-CVS (ICASSP 2023, doi:10.1109/ICASSP49357.2023.10095796), is a dataset "for Large Vocabulary Continuous Visual to Speech Synthesis" on the same split, and the writer's open_items says it "may report its own lip-to-speech baselines". It is the first earlier result on this dataset and split, whatever its metric.
   Fix: check its baseline table and name it in the standing note with its metric, or state that it reports none.

10. **minor. Wrong section location for the re-transcription.**
    Text at fault: Verdict "made by an unnamed FunASR model (Sec. 3.4)".
    Evidence: The re-transcription is stated in Sec. 3.1 ("we re-transcribed the text labels for the test set using FunASR model"). Sec. 3.4 covers CER and TER scoring.
    Fix: "(Secs. 3.1 and 3.4)".

11. **minor. The M02 confound is incomplete.**
    Text at fault: "w2v2-ft was fine-tuned on transcribed speech in an unstated language, HuBERT was not (Sec. 2.2), so text supervision is confounded with the tone content".
    Evidence: Sec. 4.3 describes the HuBERT comparator as "frequently used in English L2S". It is most likely the English LibriSpeech HuBERT. w2v2-ft follows ref [20] (Lu and Chen, SLT 2023, CTC ASR), whose language the paper does not give. So the pretraining language of the unit model is a second confound, alongside text supervision.
    Fix: add "and the HuBERT comparator is presumably English-pretrained, so language is confounded too".

12. **minor. M07 row content is off-slot.**
    Text at fault: slots.json M07 `choice: "Speaker embedding"`, `note: "Test audio unstated."`.
    Evidence: M07 is lexicon and LM. The speaker-embedding source is a claims issue, already raised in "Where the claims outrun".
    Fix: set choice to "No lexicon or LM" and the note to "Unchanged."

13. **minor. The M12 "0 of 131" repeated-runs count rests on a narrow expression.**
    Text at fault: Appendix "repeated runs or seeds named 0"; slots M12 note "No repeats, as in the field."
    Evidence: The regex covers only "random seeds|different seeds|(three|five|ten|3|5|10) (independent|random)? (runs|seeds|trials)|averaged over runs". It misses "multiple runs", "mean and standard deviation over", "repeated" and "runs with different initializations". Zero is plausible for video-to-speech but is a bound, not a count. M12 correctly has no section and is not `behind`.
    Fix: in the Appendix, call it a keyword upper bound on absence (or widen the expression and record a recall sample), and change the note to "No repeats reported."

14. **minor. LipSound2 already stated the Mandarin tone problem, and the review does not credit it.**
    Text at fault: M06 "no earlier Mandarin video-to-speech study reports a tone score"; Where-claims "'A nascent field'".
    Evidence: LipSound2 (discussion after Table V) attributes its weaker Chinese results to F0 not being visible and to VoxCeleb2 being "mainly ... non-tonal languages, ... which makes the pre-training pay little attention to tone production". That is the target's own motivation, stated three and a half years earlier.
    Fix: add one clause to the "nascent field" bullet: "LipSound2 [3] already named tone as the obstacle for Mandarin video-to-speech (Table V discussion)".

15. **minor. Process note in JSON.**
    Text at fault: extra.json / <slug>.json `verification_status.evaluator`: "independent evaluation of this revision pending".
    Evidence: This becomes stale once this evaluation exists. Writer lessons ban process notes in JSON values.
    Fix: replace it with the evaluator type and date of this evaluation, and move the TriVisionTalk and CN-CVS items out of open_items once findings 1 and 9 are settled.

16. **minor. Body length is at the cap.**
    Text at fault: the whole body before the Appendix.
    Evidence: 6,945 characters with citations counted as [n] (6,901 without the calc markers), against a 7,000 cap that "is not a target". Fixes 1-5 add text.
    Fix: trim when applying them, for example by cutting M06's V2SFlow LRS3 SOTA sentence (a different task and language) and the duplicate "LipSound2 and FA-GAN go uncited" in the Verdict, which already appears in Where-claims.

Count: 16 findings (5 major, 11 minor).
