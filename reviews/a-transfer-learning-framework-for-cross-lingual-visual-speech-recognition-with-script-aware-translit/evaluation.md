# Evaluator: a language model separate from the writer

Review: a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit (target arXiv 2612.14327v1, 9 Dec 2026). Evaluated 2026-12-10 against the target text (work-aux arxiv-2612.14327/text.txt) and the source PDFs or XML of Daou et al. (arxiv-2402.11520), Uddin and Arif (rs-11207165-banglavsr), LipBengal (pmc-11750490-lipbengal), Zero-AVSR (arxiv-2503.06273), LipCH-Net (doi-10.1609-aaai.v33i01.33019211), Ma et al. 2022 (arxiv-2202.13084) and LRWR (arxiv-2109.06692).

Gates rerun read-only: check_review.py 0 FAIL / 0 WARN (body 6,703 by the script; 6,946 characters from Verdict to Appendix by direct count, within 2,500-7,000); verify_quotes.py 30 found, 0 missing. Published topic tables M02, M03 and M12: every published key present and unchanged. Audit candidates: 0 null pids (278 + 112 added, 578, 18). DOIs: all six DOIs resolve to the cited title, authors and year.

Severity counts: 2 major, 6 moderate, 5 minor.

## Findings

### 1. Major: M12 `behind` does not meet the ≥3-comparable-works rule
- Location: Verdict sentence 3; M12 section ("Verdict: behind, against the best comparable work"); 13-components table row M12; slots.json M12; verdict.json `position`; extra.json `verdicts.M12`; audit `verdict_<slug>`.
- Evidence: SKILL.md step 4 table: `behind` needs "At least 3 earlier ledger papers meet a condition the target does not, with the best of them read and named." All five LRW-AR comparators come from one paper: Daou et al. Table 3 (Petridis 78.60, Zhao 79.85, Ma 83.23, FusionNet 85.85) and Table 7 (VO 83.45). Petridis 2018, Zhao 2020 and Ma 2021 never evaluated on LRW-AR; Daou re-ran their architectures. The review's own Appendix says "LRW-AR: one earlier study, five systems", and extra.json `verification_status` repeats it. "Five earlier systems, from four earlier designs" counts systems, not works. On the slot's own audited design (run spread), the paper is in the majority: 24 of 30 report none, so that count makes it `standard`. The weak scratch baseline does not undo the within-pipeline 9.01-point gain, which compares identical preprocessing and architecture. It undoes only the authors' extrapolation that the gap to 85.85% "isolates the cost of script-agnostic transfer" (Sec. 4.2), and it weakens their guideline to transfer frontends, because a video-only network with no pretraining described reaches 83.45%. Under SKILL.md line 113 that justifies an M12 section, but not a `behind` verdict.
- Fix: Set M12 to `standard` in the slots, the table, extra.json, row.json and the audit verdict key. Keep the M12 section as an incidental point, or move it to "Where the claims outrun the evidence". Rewrite Verdict sentence 3, for example: "The evaluation (M12) is standard, one run each as in 24 of 30 earlier cross-lingual studies, but its from-scratch LRW-AR baseline, 70.76%, sits below all five systems Daou et al. trained on that split (78.60% to 85.85%), so the 9.01-point transfer gain is measured from a baseline the field had already passed." With M12 at `standard`, an all-`standard` verdict is acceptable because the paper was below the best of its time. The LinkedIn line "The weakest point is the evaluation" can stay.

### 2. Major: "trails three of them by 3.46 to 6.08 points" is wrong
- Location: M12 section, sentence 3; claims.md row 17; audit M12 `lrw_ar_results_prior.note` ("one ties it (79.85)").
- Evidence: Daou Table 3 gives Zhao et al. 79.85%, and the target's best is 79.77% (Table 5). 79.85 > 79.77, so the transferred model trails four of the five systems, by 0.08 (Zhao), 3.46 (Ma 83.23), 3.68 (VO 83.45) and 6.08 (FusionNet 85.85) points. The sentence is the reviewer's own arithmetic but carries no `<!--calc-->`. The same paragraph cites "(Table 3)" for "78.60% to 85.85%" and for "five systems", but 83.45% is in Daou Table 7, not Table 3.
- Fix: "The transferred model still trails four of them, by 0.08 to 6.08 points<!--calc-->, and three by more than 3 points: the two video-only networks without landmarks (83.23%, 83.45%) and FusionNet". Change the locator to "(Tables 3 and 7)". The "isolates" rebuttal is stronger with this wording: two landmark-free visual networks already beat 79.77%.

### 3. Moderate: the target's own non-Latin transfer precedent and the "intra-script" mislabel are missed
- Location: M03 section, paragraph after State of the art (the "first systematic" claim).
- Evidence: Sec. 1 says "Prior transfer-learning studies focus on intra-script pairs (English–French, English–Japanese) [12, 16, 18]". Sec. 2 then reports "English-to-Japanese transfer reduces CER from 0.277 to 0.197 with limited target data [13]". Japanese is a non-Latin script, so the target calls a cross-script precedent it cites itself "intra-script". The review rebuts the "first" claim with Ma et al. (Mandarin) and LRWR (Russian) but does not name [13]. The audit counts [13] (kondo-tamura-2024-sigul) among the 17 transfer studies. The authors also limit their own claim to the benchmarks ("we are not aware of prior cross-lingual VSR work that reports visual-only transfer results on either benchmark", Sec. 1). The review's "holds only for this benchmark pair" therefore repeats the authors' limit and should credit it.
- Fix: Add one sentence naming Kondo and Tamura 2024 as the target's own reference [13], reported in the target's Sec. 2 and labelled as such (do not use the banned "described through"), and the Sec. 1 "intra-script" mislabel (as an item under "Where the claims outrun the evidence"). Credit the benchmark limit to the authors (Sec. 1).

### 4. Moderate: the standing sentence and the M12 rebuttal do not credit the authors' own comparison
- Location: Verdict sentence 1; M12 section.
- Evidence: Sec. 4.2 reports 85.85% for Daou et al. and says "The only published recognition results on these benchmarks use different settings, so we report them for context rather than as head-to-head baselines", with "the ∼6-point gap is expected". The review presents "below the best ... and still is" as its own finding. The new content is the 83.45% and 83.23% visual-only comparators, which the authors do not give. Same split, checked: Daou gives 80% train, 10% validation and 10% test of 20,000 clips (Sec. 4.2 of Daou), which is 16k/2k/2k, and the target states 16k/2k/2k (Sec. 3.2). Neither paper states speaker overlap. Daou trains every configuration for 2000 epochs (Sec. 5.1), while the target's ablations run 100 epochs and its full protocol up to 600 epochs with early stopping. This training-budget difference bears on the 70.76% baseline and is not named.
- Fix: In sentence 1 or the M12 section, add "which the authors themselves report as context (Sec. 4.2)". Name the training-budget difference (2000 epochs in Daou et al., Sec. 5.1, against 100 or up to 600 here) as part of why the scratch baseline is low, and add it as a question for the authors (which budget the Scratch row used).

### 5. Moderate: "a level the field had passed without transfer" overstates the evidence
- Location: Verdict sentence 3.
- Evidence: Daou et al. describe no pretraining (Sec. 5.1), but do not state that the re-run Petridis, Zhao and Ma architectures were trained from random initialisation. extra.json `verification_status` concedes this ("if any used LRW weights ..."). The M12 State of the art line words it correctly: "with no pretraining described".
- Fix: Replace "without transfer" with "with no pretraining described".

### 6. Moderate: a quoted phrase is not exact
- Location: M12 section ('does not "isolate the cost of script-agnostic transfer" (Sec. 4.2)'); claims.md row 17.
- Evidence: The source reads "the ∼6-point gap is expected and isolates the cost of script-agnostic transfer" (Sec. 4.2). "isolate the cost" is not a substring of the source.
- Fix: 'so the gap to 85.85% is not what "isolates the cost of script-agnostic transfer" (Sec. 4.2)', or quote the full clause.

### 7. Moderate: the 600-epoch versus 100-epoch item misses the authors' own statement and the sharper inconsistency
- Location: "Where the claims outrun the evidence", item 4; Questions, item 3.
- Evidence: The equality is stated by the authors: "here the best setting is frontend transfer at learning-rate 1.0×, so 20.23% is directly recoverable from the learning-rate ablation (Table 7)" (Sec. 4.2). Sec. 3.4 gives "up to 600 epochs with early stopping", which offers an explanation the review does not address. The real conflict lies among three LRW-AR transfer rows:
  - the Table 2 note says "The 63.00% frontend-transfer row in Table 6 reflects the full training protocol", so the Table 6 frontend-transfer rows (LRW-AR 22.98% WER) are full-protocol;
  - the 100-epoch LR 1.0× ablation row reaches 20.23% (Table 7), better than that full-protocol row;
  - the 100-epoch freezing ablation reports no freezing as optimal at only 70.81% accuracy (Sec. 4.3), against 79.77% for the LR 1.0× ablation and 70.76% for scratch.
- Fix: Credit the equality to the authors (Sec. 4.2). Restate the item as the conflict among the three transfer rows above (22.98% WER full-protocol, 20.23% WER at 100 epochs, 70.81% accuracy in the freezing ablation), all LRW-AR frontend transfer.

### 8. Moderate: a learning-rate inconsistency in the target is missed
- Location: M03 section ("The learning-rate result is solid").
- Evidence: Table 4 and Sec. 3.4 give "Peak / min learning rate 5×10−5 / 5×10−6" and "Peak LR during differential fine-tuning is 5×10−5". Sec. 3.4 also gives "base LR 10−4 (varied by multipliers {0.1, 0.5, 1.0})". Table 7 ("base 10−4") and Sec. 4.2 make the best configuration LR 1.0×, i.e. 10−4. The reported best configuration and the stated transfer hyperparameters therefore disagree by a factor of two in peak learning rate. This bears directly on the paper's "prioritize learning-rate tuning" guideline, which the review calls "solid".
- Fix: Add the conflict (Table 4 and Sec. 3.4 against Table 7 and Sec. 4.2) to "Where the claims outrun the evidence" or to the Questions, and soften "solid" to the size of the swing only.

### 9. Minor: denominators differ across slots without an explanation in the Appendix
- Location: M02 "27 of 30", M12 "24 of 30", M03 "17 of 32"; Appendix.
- Evidence: M03 classifies the two studies without source text (Kondo and Tamura 2024 as transfer, MultiVSR as other) from the target's Sec. 2. M02 and M12 leave them unclassified. The reason appears only in extra.json `verification_status`.
- Fix: One Appendix clause for M03: "the two prior studies without source text are classified from the target's own description of them (Sec. 2)". Avoid the banned "described through".

### 10. Minor: cross-system spread comparison in M03
- Location: M03 section, "dwarf the 1.45-point seed spread on LipBengal [3]".
- Evidence: 1.45 is the standard deviation of exact-match accuracy for a different model (a transducer, no pretraining) in the concurrent study. The 20.13- and 15.80-point swings are WER differences of the target's model. Different system, metric and protocol.
- Fix: Drop the comparison, or write "far larger than the 1.45-point seed spread a different LipBengal system reports [3]".

### 11. Minor: LipBengal split attribution in the target is not flagged
- Location: M02 section (the 84.6% "random split" clause); "Where the claims outrun the evidence".
- Evidence: The target says "We adopt the dataset's speaker-disjoint split" (Sec. 3.2) and dismisses LipNet's 84.6% as "phoneme/fewer-class granularity" (Sec. 2, Sec. 4.2). LipBengal says "The dataset was then randomly split into training and test sets" and attributes the 84.6% to "correctly identifying spoken Bengali words". The review already says "random split". The difference that matters is random against speaker-disjoint split, not granularity, and the speaker-disjoint partition is not the dataset paper's.
- Fix (optional): Add half a sentence to the 363,150 item or the M02 paragraph.

### 12. Minor: the retroflex contradiction can carry its strongest evidence
- Location: "Where the claims outrun the evidence", item 3.
- Evidence: The item is verified: Sec. 3.3 says "Retroflex (t., d.) and dental (t, d) pairs receive distinct Latin digraphs to preserve phonemic contrasts relevant to lip shape", and Sec. 4.5 says "inherently invisible". Table 9 also lists "Retroflex" as its own viseme group, which contradicts Sec. 4.5 inside the error analysis itself.
- Fix (optional): Add "(and Table 9 gives retroflex its own viseme group)".

### 13. Minor: year inconsistency for Daou et al.
- Location: M03 State of the art "(Daou et al., 2025 ...)"; extra.json and audit `state_of_the_art` year 2024.
- Evidence: arXiv v1 is February 2024 (2402.11520), and the journal version appeared on 9 Jan 2025 (Technologies 13(1) 26). The two places use different years.
- Fix: Use one convention, the first public year 2024 or the journal year 2025, in both places.

## Checked and correct (no fix)
- 100.18% WER native-script run: Table 2 and Sec. 3.3 ("effectively random performance"). 35.23 points (100.18 to 64.95) is correct. The position that this was a failed run is supported by the 73-class CTC baseline on LipBengal [6] and by the concurrent native-script model's 78.15% charWER [3].
- 363,150 counts phoneme utterances: LipBengal "Total Number of Phoneme Utterances", "150 speakers uttering maximum 503 Bengali words, resulting in a total of 363,150 utterances". The estimate 488 × 150 = 73,200 is marked `<!--calc-->`. It agrees with the concurrent study's 72,910 processed clips. 87 = 43,749 / 503 training clips per word. "∼20" is the target's Sec. 1 wording.
- Top-10 share: 14.87 / 20.23 = 73.5% → 74%; 28.90 / 54.17 = 53.4% → 53%. "∼15–30%" is the exact source wording, and the sentence is marked `<!--calc-->`.
- LipBengal standing: Uddin and Arif report 21.85 ± 1.45% exact match, unrestricted characters, no pretrained weights, five seeds, speakers p121–p150 with 14,431 test clips, posted 1 Oct 2026, which makes them [concurrent]. The target's 45.83% is a closed-vocabulary top-1. "No shared measure" is fair.
- LRW-AR same split: 80/10/10 of 20,000 matches 16k/2k/2k (see finding 4 for the credit and budget caveats). No later LRW-AR result appears in the collection: the only other mention is a Persian dataset paper that cites it.
- M02 counts: audit design counts give 27 native-script or word-class and 3 Roman or phonetic (Luo 2020, Tujia 2023, Zero-AVSR 2025) of 30 classified, plus 2 without source text, out of 32 prior. Zero-AVSR Table 2 gives Ara 81.4% WER for MuAViC AVSR. LipCH-Net (AAAI 2019) uses picture-to-pinyin. Hunt for earlier transliteration targets: in the collection, the earliest pinyin item is LRW-1000 (arXiv 1810.06990, 2018), whose pinyin-named word classes are counted as word classes under the stated boundary. CSSMCM (1908.04917) is also 2019. A search for transliteration, romanization, uroman, Arabish, romaji and Buckwalter found no earlier Roman-target VSR. "Since 2019" stands.
- M03: 17 of 32 matches the audit. LRWR Table 2 gives D3D LRW-pretrained 54% against none 49%. Ma et al. CMLR 9.1 ± 0.05% is the no-extra-data row, correctly used as native-character evidence, and the ten-run SD is verified.
- Quotes: "exceeds practical CTC vocabulary sizes", "inherently invisible", "∼20", "∼15–30%" and "The first systematic visual-only transfer study (to our knowledge) ..." are exact. Only "isolate the cost" fails (finding 6).
- Rules 6-11: the first Verdict sentence gives the standing with numbers; `standing` is filled; `short` has no slot codes; no pipeline vocabulary before the Appendix (the "wiki" strings occur only in the References links); `<!--calc-->` marks are present on the estimates, except the sentence in finding 2. No model names, no `reader_model` field, no Bengali, Arabic or Japanese script in the review, JSON, notes or linkedin.txt. plan.json uses the class value "inherited", which is the schema term in SKILL.md step 2 and is not published text.
- linkedin.txt: English; 3 sentences plus the link line; not promotional; link https://nao-ki-mura.com/r/linkedin/reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit; 3 hashtags; consistent with the review. After finding 1, it still holds: it says "weakest point is the evaluation" but never "behind".

## Required fixes, by impact
1. M12 `behind` → `standard` everywhere; rewrite Verdict sentence 3 (finding 1).
2. Correct "three of them by 3.46 to 6.08" to four, by 0.08 to 6.08, with `<!--calc-->`; locator to Tables 3 and 7 (finding 2).
3. Name the target's own English-to-Japanese precedent [13] and its "intra-script" mislabel; credit the authors' benchmark limit (finding 3).
4. Credit the authors' Sec. 4.2 comparison in the standing; add the 2000-epoch budget difference (finding 4); "without transfer" → "with no pretraining described" (finding 5).
5. Make the "isolates the cost" quote exact (finding 6).
6. Reframe the 600/100-epoch item around the conflicting transfer rows and credit the authors' Sec. 4.2 statement; add the 5×10−5 against 10−4 learning-rate conflict (findings 7, 8).
7. Minor: denominator note, cross-system spread comparison, LipBengal split attribution, Table 9 retroflex, Daou year (findings 9-13).

Scores: procedure 7/10; final text 6/10.
