Evaluator: a language model separate from the writer

Evaluation of the GLip review (arXiv:2509.16031; wiki pid arxiv-2509-16031-glip), 2026-12-11.
Sources checked: target text (v2, wiki) and arXiv v1 PDF (all decimal numbers identical to v2); SyncVSR (arxiv-2406.12233) Table 3 and Sec. 3; USR (arxiv-2411.02256) Tables 4-6, 15; USR 2.0 (arxiv-2602.19316) Tables 2, 7, 8 and arXiv record; ES3 (cvf24-zhang_es3) Tables 1, 3; Ma et al. 2022 (arxiv-2202.13084) Tables 1-2; VALLR (arxiv-2503.21408); Crossref for every DOI; arXiv API for dates.

## Findings

1. **major — standing label "level with the best" does not follow the house rule or the closest run spreads.**
   Text at fault (Verdict, verdict.json `standing.at_publication`/`basis`, `short`, linkedin.txt): "level with the best earlier result in that setting, 1.1 points below SyncVSR's 31.2% ..., a lead inside twice the 0.56-point five-seed spread of a comparable LRS3 model"; basis: "Leads of 1.1 (LRS3) and 0.8 (LRS2) points over SyncVSR come from one run each, with GLip's language-model condition unstated".
   Evidence: (a) SKILL.md step 4 rule (b) asks for a lead "by more than the run spread known for that benchmark", not twice it. 1.1 > 0.56, and 0.8 (LRS2) > 0.5. (b) Two spreads are closer to the comparison than USR Base (34.2 ± 0.56, a different model family at a different WER level). SyncVSR's own Table 3 caption says "Reported scores have a standard deviation smaller than 0.5", and that covers the very 31.2/28.9 values being compared. Ma et al. 2022 Table 2 gives an LRS3-only (438 h) Conformer CTC/attention model, the family of GLip's baseline, at 38.6 ± 0.4 over ten runs. On those spreads the 1.1-point LRS3 lead is above twice one SD. (c) The language-model uncertainty cannot shrink the lead. If GLip uses no LM, the matching SyncVSR row is 33.3 (LRS3) / 30.7 (LRS2), leads of 3.2 / 2.6. If it does use one, the leads are 1.1 / 0.8. The basis sentence presents the unstated LM as weakening the lead.
   Fix: relabel `at_publication` as "new best" (narrow: 1.1 points LRS3-only, 0.8 points LRS2-only over SyncVSR's three-seed means, both above SyncVSR's stated SD < 0.5 and Ma et al.'s 0.4/0.5). Keep the one-run caveat as an M12 point ("a lone unrepeated run does not veto"). Then apply "standard is not a default": name the component that carries the gain. Table 2's global-only staged model (28.45) already beats SyncVSR's 28.9, and the region branch adds only 0.35. That points to the staged unit-alignment-then-CTC/attention recipe (M03) together with random image degradation, not M06. Either credit M03 `ahead` under (b) with that reasoning, or state in one sentence why no component can be credited (the two sides differ in input size, 128 vs 96, and in augmentation). The alternative is to keep "level" and write a justification that cites the rule, but the current yardstick choice reads as picked to land inside the band. Change "Level with the best LRS3-only lip reading of 2025" in `short` and linkedin.txt to match.

2. **major — the robustness position rests on one of four conditions, and `short` states the opposite of most of Table 3.**
   Text at fault: Verdict "The robustness claim overreaches: on LRS3 the gain over Auto-AVSR shrinks as blur grows (Table 3)"; `short`/`en.summary` "the robustness gains do not grow with degradation"; linkedin.txt "so the robustness claim is not shown".
   Evidence (relative gains from Table 3)<!--calc-->: LRS3 vs Auto-AVSR: blur 18.4 / 12.8 / 6.6% (shrinks), but pose 13.3 / 14.4 / 17.1% (grows), occlusion 10.3% → 14.4% (grows), illumination B 13.5 / M 14.3 / D 10.7%. LRS2 vs SyncVSR: the largest gains are in the hardest bin of every condition: dark 6.4% vs moderate 0.2%, occluded 4.8% vs 1.7%, blurry 3.1% vs clear 0.2%, large pose 7.1% vs slight 2.2%. The review's own "claims outrun" bullet lists the occlusion gains (14.4 vs 10.3) that contradict the summary line.
   Fix: keep the valid confound and make it the lead. Only GLip trains with random image degradation (Sec. 4.2), the LRS3 comparators are released checkpoints, and no GLip ablation is split by condition, so a condition-specific gain cannot be credited to the global-local design. State the pattern accurately: "gains grow with pose and occlusion on LRS3 and in every hardest bin on LRS2, but shrink with blur on LRS3." Rewrite `short` (e.g. "...; its region branch adds 0.35 points, within run spread, and its condition gains are untested against degradation-trained baselines") and the linkedin sentence.

3. **major — a stronger [concurrent] LRS3-video-only result is missing from the standing.**
   Text at fault: Verdict/`standing.today`: "the [concurrent] USR 2.0 reaches 17.6% on LRS3 and 12.6% on LRS2 with about 3,300 h". This is the only "today" comparator, and its data condition is not matched.
   Evidence: VALLR (arXiv 2503.21408, first public 2025-03-27, ICCV 2025; wiki arxiv-2503.21408 / iccv25-thomas_vallr) reports "a SOTA WER of 18.7 on LRS3" with "just 30 hours of video training data, no self-supervised pre-training". That is less LRS3 video than GLip's 433 h, though it adds a pretrained text LLM. It falls 5.8 months before GLip, so it is [concurrent]. The reader is currently led to attribute GLip's 12.5-point gap entirely to data volume.
   Fix: add VALLR as a [concurrent] result in `standing.today` and the Verdict sentence, naming its condition (30 h LRS3 labelled video, fine-tuned LLM decoder). Keep USR 2.0 as the public-data best with more video.

4. **major — the ES3 DOI points to a different paper.**
   Text at fault: reference 4, `doi:10.1109/CVPR52733.2024.02585` (in .md, .bib, refs.json, .json).
   Evidence: Crossref resolves 02585 to "Mitigating Noisy Correspondence by Geometrical Structure Consistency Learning". "ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations" (CVPR 2024) is 10.1109/CVPR52733.2024.02556. The wiki manifest carries the wrong value.
   Fix: change to 10.1109/CVPR52733.2024.02556 everywhere and rebuild references.

5. **minor — the label for reference 5 contradicts itself.**
   Text at fault: reference 5 note "Later; best public-data LRS3 and LRS2 results. [concurrent]" (.md, refs.json, .json).
   Evidence: arXiv 2602.19316 v1 is 2026-02-22, 5.1 months after GLip's 2025-09-19 v1, so [concurrent] is right and "Later" is wrong. The Verdict's "[concurrent] USR 2.0" is correct.
   Fix: "Concurrent; best public-data LRS3 and LRS2 results."

6. **minor — the Verdict attaches the authors' quote to the wrong comparison.**
   Text at fault: "The region branch adds 0.35 points on LRS2 (Table 2), below the 0.5-point ten-run spread for LRS2 [7], so "local information provides complementary cues" is not shown".
   Evidence: Sec. 4.4.1 draws "complementary cues" from 28.45 → 28.24 (Stage-1 dual path, 0.21 points). The 0.35 is 28.45 → 28.10 (full model). The M12 section pairs them correctly.
   Fix: "The region branch adds 0.35 points overall and 0.21 at the step the authors cite for 'complementary cues' (Table 2), both below ...".

7. **minor — the M12 section holds, but one sentence overstates the surviving comparison.**
   Check: the section names two conclusions of Sec. 4.4.1 and quotes them exactly. "Local information provides complementary cues" rests on 28.45 vs 28.24 (0.21). "Relying solely on local features may lack sufficient contextual understanding" rests on 28.30 vs 28.24 (0.06). Both gaps are well below the ten-run SD of 0.5 for an LRS2-only model (Ma et al. 2022 Table 1, 33.6 ± 0.5; SyncVSR's own SD < 0.5). This meets rule 10. The section is warranted.
   Text at fault: "Only fusion against averaging, 0.84 points, exceeds one standard deviation".
   Evidence: two single runs differ with SD ≈ √2 × 0.5 ≈ 0.71<!--calc-->, so 0.84 is about 1.2 SD of the difference, not a demonstrated effect.
   Fix: "Only CEM against averaging, 0.84 points, exceeds the spread of a difference between two runs, and by little."

8. **minor — the M12 state-of-the-art cell compares a different condition.**
   Text at fault: slots.json M12 `sota`: "[@haliassos2026usr2] LRS2 12.6%, LRS3 17.6%, no LM (2026)".
   Evidence: rule 4 allows state-of-the-art cells only for the same task and condition. USR 2.0 uses 656 h labelled plus 2,649 h unlabelled, against the target's LRS2-only / LRS3-only settings. The other rows use "–".
   Fix: "–", or the matched LRS2-only value (the target's own 28.1 is the best in that setting; no later matched value was found).

9. **minor — `verification_status` carries a process note and an assumption.**
   Text at fault: `first_public`: "values taken from v2 (2025-09-26), same Table 1 rows assumed for v1."
   Evidence: arXiv v1 (2025-09-19) was compared with v2. Every decimal value in Tables 1-4 and the text is identical, including "best performance on both datasets with a WER of 28.1% on LRS2 and 30.1% on LRS3."
   Fix: "first public 2025-09-19 (v1); Tables 1-4 identical in v1 and v2."

10. **minor — linkedin.txt carries findings 1 and 2 and omits the chronology label.**
    Text at fault: "level with the best earlier result in that setting"; "so the robustness claim is not shown"; "USR 2.0 (2026) reaches 17.6% on LRS3 with far more data".
    Fix: apply the fixes from findings 1-3. Label USR 2.0 as concurrent (first public February 2026, five months after GLip) and mention VALLR's 18.7% with 30 h. The rest of the post (ES3 mismatch, 0.35-point region gain, reuse of SyncVSR's loss) matches the review and the sources.

Checked and correct (no finding): all Table 1-4 numbers and the quotes used; ES3 values 30.7/26.7 (LRS2) and 40.3/37.1 (LRS3), with 28.7/37.9 absent from ES3's tables; SyncVSR 30.7/33.3 without LM and 28.9/31.2 with LM, three seeds; USR five-seed 34.2 ± 0.56; Ma et al. ten-run 33.6 ± 0.5; USR 2.0 17.6/12.6, no LM, 656 + 2,649 h; the relative-gain arithmetic (18.4, 6.6, 14.4, 10.3, 4.8, 1.7) and the CAS-VSR-MOV20 deltas (5.01, 3.95); the Appendix counts (7 of 700; 9 of 24; 65 of 72 = 4 + 3 + 65); body length 6,983 characters (under the cap, though near it); no banned or pipeline words before the Appendix; DOIs for SyncVSR, Zhang 2020 FG and Ma 2022 NMI; arXiv ids 2108.03543, 2410.16438 and 2602.19316 match their titles. No stronger matched prior was found in the LRS3-only 433 h setting before 2025-03: the best self-supervised Large models in that setting are ES3 at 37.1 and AV-data2vec at 37.4, and USR Base is at 34.3.

Count: 10 findings (4 major, 6 minor).
