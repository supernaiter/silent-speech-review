Evaluator: a language model separate from the writer

# Evaluation: Deep word embeddings for visual speech recognition (arxiv-1710.11201)

Sources checked: the target (arXiv v1, 30 Oct 2017, wiki source text, all sections and Tables 1-4); ResNet-LSTM (arxiv-1703.04105 v4: abstract, Secs. 3, 4.4); SyncVSR (arxiv-2406.12233, Table 1 and caption); the CVIU extension (arxiv-1811.01194 v1: abstract, Sec. 6.5, Table 6, Sec. 8.3); Vid2speech (arxiv-1701.00495, Sec. 4, Tables 2-3); Sen et al. 2021 (arxiv-2111.01740, abstract); the published review of arxiv-1811.01194 (origin/main); Crossref for all seven DOIs; the M07 audit in the work dir. A scan of later LRW texts in the collection (2023 onward) found no visual-only LRW top-1 above SyncVSR's 95.0% (with boundaries) or 93.2% (without).

Verified correct: 17.03 - 15.67 = 1.36; 17.03 - 11.92 = 5.11; 15.67 - 11.92 = 3.75; 1 - 1/150 = 99.33% chance error; Table 4 W350-W500 gaps 9.5/9.5/7.1/6.1/5.4; N4-N6 = 0.86, N2-N6 = 1.38 (N2 differs from N6 only in BN); 100 - 15.67 = 84.33; SyncVSR 93.2 ± 0.1 / 95.0 ± 0.0, "averaged across three experiments", and its WB column is the same in/out indicator; ResNet-LSTM quote "without using information about word boundaries during training or testing" and "23 pairs"; Sen et al. 83.2% vs 62.6% top-5; Vid2speech 51.6% / 93.4% / 10.0%, speaker S4, two digits held out per split; all DOIs match title, venue, pages and year; arXiv ids match. Prior/later labels are right: target first public 2017-10-30, so the concurrent window is 2017-04-30 to 2018-04-30; ResNet-LSTM (2017-03) is prior, [6] (arXiv and CVIU, Nov 2018), [3] and [8] are later. The "new best at first public" holds under both conditions: no prior or concurrent LRW visual-only result beats 15.67% (without boundaries) or 11.92% (with).

## Findings

1. **Major. M06 `standard` withholds the component that carries the matched new best.**
   Text: "The back end (M06) is standard: its no-boundary gain mixes five simultaneous changes, ablated only on 350 words." and "Verdict: standard." (M06 section; slots.json M06).
   Evidence: The only like-for-like comparison with the best prior is boundary-free: 15.67% against 17.03% (Table 3 vs Table 1; same LRW 500-word test, split, top-1 metric), a 1.36-point lead, far beyond the run spread known for LRW (SyncVSR reports ± 0.1 over three runs). Four of the five changes (ResNet-18, temporal average pooling, back-end dropout, BN on the embedding) are M06; only Adam is training. SKILL.md step 4: "If the paper's headline result was the best of its time, at least one component is `ahead` under (b) or (c): find which one carries the gain", and "`ahead` ... is never withheld because of ... a missing ablation; state those as separate findings". M07 (by design) and M03 (first demonstration) do not carry the matched gain.
   Fix: M06 `ahead` under (b): "Verdict: ahead on a matched result: without boundaries the system beats the best prior, ResNet-LSTM, by 1.36 points (15.67% against 17.03%, Table 3) [[2]]; the gain is shared among four back-end changes and the switch to Adam, and only pooling (0.86) and normalization (1.38) are isolated, on 350 words (Table 2)." Update the Verdict sentence ("Three components are ahead ..."), slots.json M06 verdict, verdict.json position.

2. **Major. The relationship with arxiv-1811.01194 [6] is misdescribed and its frame-removal control is omitted.**
   Text: "Flagging rather than cutting frames is argued, not tested (Sec. 2.1.2). Later work by the same group shows why flagging helps: out-of-boundary frames alone give 88.86% misclassification against 99.80% for chance [[6]]" and ref 6 "Later, same group."
   Evidence: [6] is the authors' journal extension of this system, not independent later work: its V15 and V16 reproduce N6 and N5 to two decimals (11.92%, 15.67%; [6] Table 6), and V14 equals N4 (12.15%). It also runs the very test the review calls missing: frame removal V17 = 14.94% against 11.92% for the indicator and 15.67% for none ([6] Sec. 6.5, Table 6), so the indicator beats cutting by 3.02 points<!--calc-->. The 88.86% context-only result (V18, Sec. 8.3) shows that context carries word identity; the authors themselves present the reasons for the indicator's advantage as hypotheses (utterance adaptation, linguistic context; Sec. 6.5), so "shows why flagging helps" overstates. The published review of [6] already treats it as re-reporting this paper's networks and asks whether V15/V16 are the same trained models, given that the stated dropout differs (0.4 and 0.2 here, Sec. 2.1.2; 0.30 and 0.15 in [6]).
   Fix: "Flagging rather than cutting frames is argued here, not tested (Sec. 2.1.2; Sec. 3.1.3 asserts the LSTM needs no frame removal). The authors' journal extension [[6]], which re-reports N6 and N5 with the same 11.92% and 15.67%, adds the test: removing out-of-boundary frames gives 14.94%, so flagging beats cutting by 3.02 points, and out-of-boundary frames alone give 88.86% misclassification against 99.80% for chance, so LRW scores with boundaries partly reflect context." Reference 6 annotation: "[later] Journal extension by the same authors; re-reports N5/N6." Optionally ask in Questions whether the networks in [6] are the same trained models.

3. **Major. The standing record and `short` lead with the boundary-given figure against a boundary-free prior.**
   Text: verdict.json standing "paper": "11.92% top-1 error with boundaries (N6, 88.08% accuracy); 15.67% without (N5)" against "prior_best": "17.03% ... without boundaries"; short: "Best LRW lip-reading result of late 2017 (88.08%), but only with word boundaries given at test"; Verdict: "the headline 11.92% ... was a new best, but only with test-time word boundaries".
   Evidence: The only matched comparison is 15.67% against 17.03%. 11.92% has no matched prior (no earlier LRW system used boundaries), so it cannot by itself be "a new best"; and "only with test-time word boundaries" wrongly implies the boundary-free result was not a new best, while it was (84.33% against 82.97%)<!--calc-->. The "basis" field states this correctly, but the fields that feed summary tables (paper, short) compare across conditions.
   Fix: standing.paper: "15.67% top-1 error without boundaries (N5, 84.33% accuracy); 11.92% with oracle boundaries (N6), which has no matched prior"; standing.today: "93.2% without boundaries (95.0% with)". Verdict sentence 1: "At first public (October 2017) the system was the best on LRW under the matched condition, 15.67% top-1 error without word boundaries against 17.03% for ResNet-LSTM [[2]]; the headline 11.92% adds test-time boundaries that no earlier LRW system used; today SyncVSR reaches 93.2% without and 95.0% with boundaries [[3]], 8.87 and 6.92 points above the paper<!--calc-->." short: "Best LRW lip reading of late 2017 without word boundaries (84.33%, 1.36 points over the prior best); its 88.08% needs boundaries given at test. First to enrol unseen words from a few examples."

4. **Minor. M07 "ahead ... by matched result" is not a matched result against prior work.**
   Text: "Verdict: ahead by design and by matched result".
   Evidence: N5 against N6 is an internal ablation; rule (b) requires beating the best prior on a matched task and condition, and no prior LRW system had boundaries. The `ahead` holds under (a) design alone (indicator absent from the 3 prior LRW decoders, all read).
   Fix: "Verdict: ahead by design; the matched rows (N5 against N6) measure what the oracle input is worth, not a lead over prior work."

5. **Minor. The M07 usual approach ignores word-cut clips outside LRW.**
   Text: "none of the 3 earlier LRW decoders gives the recognizer boundary information".
   Evidence: Outside LRW, isolated-word lip reading cuts clips at word boundaries, i.e. uses boundaries by frame removal (e.g. Wand et al. 2016 on GRID, cited by the target as [23]; the review's own M04 row gives "Pre-cut word clips" as usual). The indicator departs from both no-boundary LRW decoders and cut-to-word practice; the denominator of 3 is narrow for an `ahead` by design. Verdict is unaffected.
   Fix: add one clause: "elsewhere words are cut at their boundaries before recognition; the paper instead keeps the context frames and flags them."

6. **Minor. M03 state-of-the-art cell uses a different task.**
   Text: table/slots.json M03 sota "No result on the same held-out words; one-shot, one patient, 83.2% top-5 [[8]]".
   Evidence: eval_common rule 4 and SKILL.md: state-of-the-art cells only for the same task and condition, else "–". Sen et al. is a personalized ALS vocabulary with top-5 accuracy, not LRW held-out words with top-1 error/EER.
   Fix: slots.json M03 "sota": "–"; keep the sentence in the M03 section, where it is labelled "a different measure".

7. **Minor. M03 count is a keyword-hit population, and slots.json violates the n/matched rule.**
   Text: "none of the 11 earlier camera-modality texts matching low-shot or out-of-vocabulary terms enrolls words from examples (Appendix)"; slots.json M03 "n": 11, "matched": null, "matched_tier": "confirmed".
   Evidence: rules.txt: "int n only when matched is set"; counts must be design counts with denominators. "camera-modality texts matching ... terms" is a search-hit population worded in pipeline terms in the body. Known-item recall for this absence claim uses 2 later studies, so it does not test recall over the earlier period.
   Fix: body: "none of the 11 earlier lip-video studies on low-shot, unseen or out-of-vocabulary words enrolls new words from examples (Appendix)"; slots.json M03 "matched": 11 with field "No enrolment of unseen words, 11 of 11 earlier lip-video studies" (or n null); in the Appendix add a recall item from the earlier period if one exists, else state the recall set is later work.

8. **Minor. Vid2speech condition misstated.**
   Text: "had listeners identify them from reconstructed audio: 51.6% against 93.4% when trained and 10.0% chance, one speaker [[7]]".
   Evidence: Table 3 of [7] is the "Audio-visual" condition: listeners saw the original video with the reconstructed audio (Sec. 4.2-4.3).
   Fix: "had listeners identify them from the original video with reconstructed audio: 51.6% ...".

9. **Minor. Body length at the cap.**
   Text: Verdict through References heading excluding the Appendix: 7,029 characters with the rendered table (6,941 without calc markers).
   Evidence: review-format rule 11, "the cap is not a target"; fixes 1-3 add text.
   Fix: when applying 1-3, trim restatement (e.g. the M06 first paragraph's list of what is new, which repeats the paper's Sec. 2.1) to stay under 7,000.

Count: 9 findings (3 major, 6 minor).
