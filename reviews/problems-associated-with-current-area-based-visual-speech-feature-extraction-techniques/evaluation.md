Evaluator: a language model separate from the writer

# Evaluation: isca-lucey05_avsp (Lucey, Dean, Sridharan, AVSP 2005)

The source checked is the published AVSP 2005 proceedings text: `source/sc_text.txt`, sha256 936287…cdf, which matches extra.json. The version is correct. Every Table 1 value and quote in notes.json matches the source. The gates pass (check_review.py: 0 FAIL, 0 WARN, body 6,792 characters).

Arithmetic I checked:
- Mean removal: 6.92 / 8.33 points and 13.9% / 15.9% relative.
- Vanegas: 39.7 to 33.4 error is a 15.9% reduction.
- Adaptation gains: 14.70 / 19.73 / 23.74 / 21.71 points.
- Test set: 360 test tokens. 6.92% of 360 is about 25 words. 58.21% accuracy is 41.79% error.

DOIs checked against Crossref: Interspeech.2007-297 (Wu & Zhu), Interspeech.2008-664 (Lucey, Sridharan, Dean), ICSLP.2000-643 (Potamianos & Neti) are all correct.

Analysis-paper question: yes. The paper reimplements known PCA/DCT features, with and without mean removal. It diagnoses the problems from one table and two scatter plots. It describes a free-parts representation that has no results. Making M06 the only changed slot, judged `standard`, is right. The proposal and the mean-removal comparison both sit in the feature front end. No other slot carries a new design. M12 does not need a section.

Open-item leak: the Patterson open item appears nowhere in the review text. It appears only in `verification_status.open_items` and in the Appendix exclusion list. Both are allowed places. But the item is not a side issue. It marks the gap that makes the standing wrong (findings 1 and 2), so it should be resolved, not left open.

## Findings

**1. Major. "Today" comparator is wrong: CUAVE held-out-speaker results far above 58.21% exist, one of them in the collection.**
- Text at fault, M06 State of the art: "On CUAVE today the best held-out-speaker figure is 58.21% word accuracy with 12 test speakers (2007) [[2]]". The same claim is in `verdict.json` `standing.today` and in the audit/extra.json `state_of_the_art` (value 58.21).
- Evidence: Papandreou et al., "Adaptive Multimodal Fusion by Uncertainty Compensation…", IEEE TASLP 17(3), 2009 (`doi-10.1109-tasl.2008.2011515`, source text in the collection, Sec. VI-A/B). It reports visual-only CUAVE isolated-digit classification on the normal section, 36 speakers, with six-fold rotation (30 training and 6 held-out test speakers, averaged): "Our visemic AAM with six shape and six texture coefficients performs overall the best (83% WACC), while the maximum performance of the PCA-based technique is 71%."
- More evidence: Ngiam et al. 2011 (`w2076462394-ngiamavsr`, Table 1b) lists further CUAVE video results: 75.7% (Papandreou 2007), 77.08% (Lucey & Sridharan 2006, fused holistic+patch), and its own 68.7% on an odd/even speaker split. Tao & Busso 2014 (`isca-tao14-digitlip`, Sec. 1) cite 85% speaker-independent on 36 CUAVE speakers (Benhaim et al., ICASSP 2013).
- Fix: replace the 58.21% "best today" with Papandreou 2009, 83% word accuracy, held-out speakers, six-fold. Optionally note the later 85% as reported by Tao & Busso. Keep Wu 2007 only as one example on another split. Update `standing.today` and the audit/extra.json `state_of_the_art` to match. Rewrite the sentence "this paper's 42.74% error on seen speakers is no better than that roughly 41.8% error on unseen ones" to use the 83% / 17% error figure, which makes the point much stronger.

**2. Major. Standing "no shared measure": a later result on essentially the same within-speaker split exists, and earlier held-out CUAVE results are left out.**
- Text at fault, `standing.basis`: "later CUAVE visual-only results test unseen speakers, a harder condition than this paper's". In the Verdict: "no earlier study reports this partition, and the closest later CUAVE results, on held-out speakers, are …".
- Evidence (a), later work on the same condition: Kumaravel 2015, Clemson MS thesis (`oa-W650851844`, Secs. 4.1.2–4.1.3, 5.1.3). It uses the CUAVE normal digits with speaker-dependent models. Per speaker it trains on 4 of the 5 repetitions and tests on the fifth, rotated five-fold. Result: "An average recognition rate of 81.03% was obtained over 33 speakers." That is the target's within-speaker split, with per-speaker models: about 19.0% error<!--calc-->, against the target's 21.03% (MLLR-adapted) and 42.74% (pooled). It is a later thesis with an SVM classifier and 33 speakers, so it is level-ish, not like-for-like. Still, it is the closest condition and it undoes the claim that every later result is on a harder condition.
- Evidence (b), earlier work on the harder condition: the target itself cites the CUAVE corpus papers. Patterson, Gurbuz, Tufekci & Gowdy, "Moving-talker, speaker-independent feature study and baseline results using the CUAVE multimodal speech corpus" (EURASIP JASP 2002, open access) gives speaker-independent baselines. Gowdy et al. (ICASSP 2004) reported 53.3% speaker-independent visual accuracy on CUAVE, as cited by Tao & Busso 2014. So before this paper, unseen-speaker CUAVE accuracy was already about 53%, while the target reaches 57.26%<!--calc--> with test speakers seen in training. That is the real standing message: at publication, below the field once the condition is accounted for.
- Fix: keep "no shared measure" for the exact partition, but:
  - name the earlier held-out CUAVE figure (Gowdy 2004, 53.3%, secondary through Tao & Busso, or Patterson 2002 if obtainable);
  - add Kumaravel 2015 as the later same-split comparator;
  - rewrite `basis` accordingly;
  - resolve the open item rather than leaving it in `verification_status.open_items`.

**3. Minor. The 46.88% "closest later" result is connected-digit decoding, not isolated digits.**
- Text at fault, Verdict: "and 46.88% WER from the same group (2008) [[3]]".
- Evidence: notes l1 records the condition: "connected-digit decoding without grammar", with 33 speakers and 25/8 partitions.
- Fix: state the task difference in the sentence, or drop it from the standing in favour of the comparators in findings 1 and 2.

**4. Minor. The free-parts / patch remedy did get a positive same-group CUAVE result.**
- Text at fault, Verdict: "The free-parts remedy has no result here or in the [concurrent] companion abstract [[7]], and the group's 2008 patch study found mouth patches less informative than the whole mouth region [[8]]".
- Evidence: Ngiam et al. 2011, Table 1b, lists "Fused Holistic+Patch 77.08% † (Lucey & Sridharan, 2006)" on CUAVE. The review's own [8] numbers show that fusing the best patch lowered WER from 27.66% to 26.76%. Patches alone were weaker; patches fused with the whole region were not.
- Fix: say that patches alone underperformed, but that patches fused with the whole region improved results in the group's own later work: 2006 on CUAVE, a different split, through Ngiam's table; 2008 on IBM digits. That makes the 2005 proposal partly borne out, not unsupported.

**5. Minor. "Over 20%" is read only as absolute points.**
- Text at fault, claims section: "the claim holds for two of four features".
- Evidence: Sec. 5 says adaptation can "improve the WERs by over 20%". The relative reductions are 28%, 45%, 48% and 52%<!--calc-->, all over 20%. The authors use points for "6-8%", which makes the absolute reading plausible but not certain.
- Fix: "over 20 points holds for two of four features; as a relative reduction it holds for all four". Or drop the bullet.

**6. Minor. Heckmann is mischaracterised as cited "only for the level of their results".**
- Text at fault, M06: "Heckmann et al., cited by the paper only for the level of their results".
- Evidence: the target cites [11] twice. Sec. 1 cites it as recent DCT work: "recent research in this field [10, 11, 12, 13] has looked towards using the computationally efficient discrete cosine transform". Sec. 5 cites it for the result level.
- Fix: "cited by the paper as DCT work and for the level of its results, but not for its shift test".

**7. Minor. The "8 of 29" mean-removal count is mostly one laboratory.**
- Text at fault, M06 Usual approach: "8 of the 29 subtracted the per-utterance feature mean".
- Evidence: the audit `design_labels` list: at least six of the eight are IBM pipelines (Potamianos ×4, Marcheret 2004, Scanlon 2004), plus Huang 2003 and oa-W3099202502.
- Fix: add "mostly IBM's DCT/LDA pipeline". This supports the standard verdict more precisely, since the step came from the very lineage the authors cite.

**8. Minor. The target's own claim to be "around the same level as other similar work [10, 11]" (Sec. 5) is not tested.**
- Evidence: [10] is Potamianos & Neti 2001, IBM, a large multi-speaker corpus. [11] is Heckmann 2003, a small single corpus. Both use different data. Together with finding 2, the parity claim does not hold on CUAVE once speaker overlap is counted.
- Fix: add one bullet to "Where the claims outrun the evidence", resting on the CUAVE held-out figures of findings 1 and 2.

Count: 8 findings (2 major, 6 minor).
