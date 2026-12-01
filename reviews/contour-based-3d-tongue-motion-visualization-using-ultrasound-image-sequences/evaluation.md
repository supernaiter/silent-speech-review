# Evaluator: a language model separate from the writer

Target: Xu et al., "Contour-based 3D tongue motion visualization using ultrasound image sequences", ICASSP 2016 (doi:10.1109/ICASSP.2016.7472705, arXiv 1605.05967). Wiki text `papers/arxiv-1605.05967/source/text.txt` is the target article itself (version check passed).

Gate re-run: `check_review.py` gives 0 FAIL, 0 WARN, body 6,950 characters (limit 7,000; only 50 characters of headroom, so each fix below has to replace text, not add it).

Verified as correct: 1,000 shapes, four manually chosen constraint nodes with 2 DOF each, random displacement with manual removal of unphysical shapes, nearest-shape selection by MSD plus a spacing penalty (alpha 0.8, beta 0.2, n = 12), no error value, 1.2 s per frame on an i7 3.7 GHz desktop against the real-time sentence in §2, visual overlays only (Figs. 3–4), no speaker, utterance or frame counts, and Atal et al. 1978 listed as [18] but never cited in the text. Dating: ICASSP 2016 (Crossref issued 2016-03) is the anchor. Csapó & Lulich (2015-09-06), CLP 2016 (online 2016-01-20) and James et al. (Interspeech 2016-09) each fall within ±6 months, so all three are correctly labelled [concurrent]. Fabre 2017 and UltraUNet are correctly labelled [later]. Crossref resolves every DOI in the References with matching title and pages, including 10.21437/Interspeech.2015-486 for Csapó & Lulich. No Japanese, model names, disclaimers or process notes appear in the .md, .json, .row.json, verdict.json, extra.json, or the fields that fix_row.py writes. "Pipeline" in the row is used in its technical sense. Recount from audits: 11 prior unique systems = direct constraints 5 (Lu 2009, Steiner 2012 arXiv, Steiner 2013, Katz 2014, Xu 2014), parameter fit 3 (Badin 2008, Engwall & Wik 2009 AVSP, Engwall & Wik 2009 Interspeech), interpolation 2 (Lundberg 1998, Wrench 1998), regression 1 (Fabre 2014). M11 external 8/11, M12 quantitative 9/11 and M13 offline-or-unstated 8/11 match the audit candidate labels. The contour topic has 13 unique studies, 9 of them CNNs. All counts carry a pattern-match label and a denominator.

## Findings

### 1. High: the same-group prior ICPhS 2015 [8] is mischaracterized and left unused. It is the closest prior and decides M06 and M13.
- Location: M06 section ("the group's speckle-tracked points on the same constraint nodes [[2]]"; "Same-group priors: [[2]], [[8]] …"), M13 section, Appendix population.
- Evidence: arXiv 1605.06106 v1 (Xu et al., ICPhS 2015, cited by the target as [2]) §2.4: "The displacements of the nodes obtained from the speckle tracking are applied as a linear constraint". §3: "Although only four constraint nodes are used to describe the motion of the tongue in the ultrasound image". It also reports "the simulation throughput is 43.2 fps" and a volume-change test ("less than 2% in most cases", §4). Xu 2014 [2] says only "several constraint nodes" (Sec. 3), so "the same constraint nodes" belongs to [8], not [2]. Neither [8] nor Yang et al. 2013 [9] is in the wiki. Both meet the M06 inclusion rule: Xu 2014 [2] (Sec. 1) states that Yang [3] "drives the tongue model with EMA". The Appendix population does not name either one.
- Fix:
  - M06: name ICPhS 2015 [8] as the direct baseline. It is the same four-node direct-constraint drive, which this paper replaces with a lookup.
  - Attribute "same constraint nodes" to [8].
  - M13: state that the group's own 2015 platform reported 43.2 fps simulation throughput, about 50 times the 0.83 frames per second implied by 1.2 s per frame (inference).
  - M12: note that the group's 2015 paper at least ran a quantitative volume check.
  - Appendix: list [8] and [9] as priors outside the ledger, each described through the target's citation and labelled, outside the ledger count. Add the [8] quotes to notes.json (prior, read).

### 2. Medium: the M13 verdict "standard" does not use the yardstick applied to M11 and M12
- Location: M13 section and table row, verdict.json, row `position_in_field`.
- Evidence:
  - The usual design "offline or not stated" (8/11) treats unstated runtime as offline.
  - Three ledger priors show or claim real time: Wrench 1998, Katz 2014 (read, "operates in real-time on a standard PC", Sec. 2.2) and Xu 2014 (claimed). That meets the ≥3 "behind" rule with the best comparable work read and named, which is the same yardstick the review applies to M11 and M12.
  - The target itself claims real time (§2) and names articulation training as a use (§1). Its two same-group predecessors, outside the ledger, were real time (finding 1).
  - The M13 "State of the art" cell cites a 2014 prior and a 250 fps contour step. The contour step is not M13's own step (display latency).
- Fix: either set M13 to behind (yardstick: best comparable work, Opti-Speech [5]) and say how the rule is met, or state explicitly why the real-time priors are not comparable. Keep 250 fps as context only.

### 3. Medium: population hygiene in the shared 11-system set behind M06, M11, M12 and M13
- Location: Appendix M06/M11/M12/M13 entries and every "of 11" count.
- Evidence:
  - Engwall & Wik 2009 AVSP ("Can you tell if tongue movements are real or synthesized?") and Interspeech 2009 ("Are real tongue movements easier to speech read than synthesized?") test the same KTH EMA-driven animation, so one system is counted twice.
  - Both papers and Badin et al. 2008 are perception (tongue-reading) studies. The rules exclude perception studies when the setting is production.
  - Lundberg & Stone 1998 reconstruct static surfaces for "19 static English sounds as a precursor to reconstruction of 4D tongue surfaces" (Sec. 1). That fails "frame by frame … during speech".
- Recount:
  - With the Engwall duplicate merged: 10 systems. Direct 5, parameter fit 2, interpolation 2, regression 1. M11 external 7/10, M12 quantitative 8/10, M13 offline-or-unstated 7/10.
  - With the perception studies and Lundberg also removed: 7 systems. Direct 5, interpolation 1, regression 1. M11 external 4/7 (Lu, Wrench, Katz, Fabre 2014). M12 quantitative 5/7. M13 offline-or-unstated 4/7, real time 3/7.
  - M06 standard and M11/M12 behind still hold. The M13 "usual approach" becomes a near-even split, which supports finding 2.
- Fix: apply the population rules (dedupe the same system, exclude perception studies and static reconstruction) or justify the wider boundary explicitly. Update the counts in the text, the table, slots.json and the Appendix.

### 4. Medium: the Csapó & Lulich comparison leaves out the condition that decides it
- Location: M06 section ("EdgeTrak averaged 3.11 mm … AutoTrace 1.76 mm [[11]]").
- Evidence: Table 1 and §4.1 of isca-csapo15b_interspeech:
  - AutoTrace 1.76 mm is the speaker-matched test ("AutoTrace3.5": trained on 7 of 8 sequences, including the test speaker's other repetition of the same sentence).
  - With speaker-mismatched training, AutoTrace scores 7.11 mm, worse than EdgeTrak 3.11 mm and TongueTrack 2.87 mm.
  - All values are grand means of log-transformed RMSE, measured against the mean of 7 manual tracings, over 4 speakers each saying one sentence.
- Fix: give both AutoTrace conditions, or drop the implied ranking of DBN above snake.

### 5. Low: the Fabre 2014 metric and the yardstick numbers need their conditions
- Location: M11/M12 section ("69.1 ± 9.9% decoder accuracy … 75.1% … 0.36 mm … 40–80% hit accuracy").
- Evidence: isca-fabre14_interspeech §2.4 and Table 1:
  - 69.1 ± 9.9% is articulatory recognition accuracy, Acc = (N−D−S−I)/N, from an HMM phonetic decoder trained on the reference speaker's EMA. The ± is a 95% confidence interval.
  - Setting: E1 (88 VCV for training, 5 folds), one source speaker, with place groups {t d n}, {s z}, {ʃ ʒ}, {k ɡ} merged. The decoder's ceiling on the reference speaker's own data is 87%.
  - 75.1% is the figure after experts re-assessed only the items the decoder rejected.
  - Katz's 40–80% is talkers' target-hit rate in a training task (subjects 1–3, no feedback), not display fidelity.
  - Lundberg's 0.36 mm is the average error of static sparse-against-dense reconstructions. Worst-case error was 1.20–1.85 mm.
- Fix: define the metric and give the 87% ceiling and the single speaker. Say that the three numbers use different metrics and are not like-for-like, or drop Katz's figure.

### 6. Low: the "behind" rule is not stated explicitly for M11/M12
- Location: M11/M12 "Yardstick" paragraph.
- Evidence: the rules require "say explicitly how the rule is met". The text gives the counts 8 and 9 and three examples. However, Katz's "rater-judged productions" and the Badin and Engwall listener tests do not score the displayed shape. The comparable shape references are Lu 2009 (MRI), Lundberg 1998 (denser imaging) and Fabre 2014 (EMA), or Wrench 1998 (calibration) if Lundberg is dropped under finding 3.
- Fix: add one clause, e.g. "rule met: at least 3 earlier comparable systems score the display against an external reference (Lu 2009, Wrench 1998, Fabre 2014); best comparable work Fabre 2014 [[3]], read".

### 7. Low: the authors' own §5 claim about evaluation is not credited or answered
- Location: Verdict, M12 section, and row evidence item 4.
- Evidence: §5 says "As there is no effective quantitative evaluation method for the 3D tongue motion visualization presently". This is the claim the M12 verdict rebuts with the quantitative priors, but the review never quotes it. Row evidence item 4 attributes the sentence to §6 Discussion. It is in §5.
- Fix: quote the claim in full with its location and set it against the count of quantitative priors. Correct the evidence location to §5.

### 8. Low: reference-list priors missing from the ledger are not named
- Location: Appendix (both M06 topics).
- Evidence:
  - The target cites Yang & Stone 2002 [15] ("geometry data-driven method"; title: temporal registration of three-dimensional tongue surface motion from multiple utterances). It is a 3D tongue-motion reconstruction from measured data, it is not in the wiki and it is not named.
  - For the contour topic, the ledger holds 1 prior at the target time. The target cites six earlier trackers, [5]–[10]: Akgul 1999, Li 2005 (EdgeTrak), Roussos 2009, Fasel & Berry 2010, Jaumard-Hakoun 2015 and Tang 2012. The audit note records them, but the Appendix does not name them.
- Fix: name them in the Appendix as reference-list priors outside the ledger, described through the target's citation and labelled.

### 9. Low: "Read in full" overstates partial reads
- Location: Appendix "Read in full" lists.
- Evidence: extra.json `verification_status.sources_read` records partial reads: Fabre 2014 Secs. 2–3; Lundberg Secs. 1–2, 5; Katz Secs. 2–4; Fabre 2017 Secs. 1, 4.1–4.3; Csapó Abstract, Secs. 1, 4.1; UltraUNet Abstract, Sec. 3, Table 1.
- Fix: write "Read" with section ranges, or read the papers in full.

### 10. Low: M03 is "not_reported" although its cell is filled
- Location: 13-components table and slots.json, M03.
- Evidence: the cell says "Generic model, no speaker calibration". The abstract states "a generic 3D Finite Element Model". The checklist forbids `not_reported` with a filled cell.
- Fix: either mark the cell "Not stated", or keep the content and change the verdict (standard or not applicable). The row's "Image-to-model scaling not stated" note already belongs under M06/M11.

### 11. Low: the real-time quote is truncated, and the Verdict and claims section frame it differently
- Location: Verdict ("Real-time tongue visualization" (§2)) and claims bullet 1.
- Evidence: the full sentence in §2 is "the use of modal reduction and modal warping techniques allows real-time tongue visualization". The claims section says this concerns the simulation. The 1.2 s is the frame-to-shape association (§5).
- Fix: quote the claim in full. Say once that the 1.2 s per frame for the association step (§5) contradicts the claim for the pipeline as a whole, even if the simulation alone runs in real time.

### 12. Info: wrong DOI in the wiki manifest (no change to the review)
- Location: wiki `papers/isca-csapo15b_interspeech/source/manifest.json`.
- Evidence: the manifest DOI 10.21437/Interspeech.2015-169 resolves on Crossref to "Interactivity-aware playout adaptation". The review's 10.21437/Interspeech.2015-486 is correct.
- Fix: none in this review. Record it for wiki maintenance.
