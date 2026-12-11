Evaluator: a language model separate from the writer

# Evaluation: zero-shot-keyword-spotting-for-visual-speech-recognition-in-the-wild

Sources checked: target text (wiki `arxiv-1807-08469-zeroshotkws/source/text.txt`, arXiv v2 = ECCV text, so the version is correct); Kalantari et al. 2015 (`isca-kalantari15b-std`); Momeni et al. 2020 (`arxiv-2009-01225-wakewords`, v1); Prajwal et al. 2021 (`arxiv-2110-15957-vkwsattn`, v1); notes.json; both audits; plan.json; <slug>.json; verdict.json; slots.json. DOIs were checked against Crossref and arXiv first-public dates against the arXiv API.

Summary of the three focus questions:
- **"First of its kind" / M06 ahead vs Kalantari 2015.** The line "without a recognizer" is a principled one. It is the ASR-based vs ASR-free split that the target (Sec. 1, Sec. 2) and Audhkhasi et al. use. Kalantari's system is a phone recognizer plus lattice search, and its search terms were not tested as unseen-in-training words. The first-demonstration claim for *visual* recognizer-free spotting therefore survives. Two weaknesses remain. The review leaves out that Kalantari reports a visual-only operating point (finding 4). More important, the "first demonstration" basis conflicts with the rule that novelty counts precedents from any signal, and the review itself names an audio precedent (finding 3).
- **"0 of 2" prior population.** It is too small. At least four earlier audio-visual keyword spotters are named in the related-work sections of two papers this review read: Liu et al. 2004, Liu et al. 2014 (ICRA), Liu et al. 2014 (ICPR) and Wu et al. 2016 (IEEE TMM). The audit even flags Wu and Liu and then drops them. With these four, the usual approach at the time is a fixed keyword set, so "No design prevailed" is wrong (finding 1).
- **Best-today figures.** KWS-Net 5.7% vs reimplementation 8.9% EER is correct and like-for-like (same Table 2 in Momeni et al.). Two details are missing: KWS-Net's 5.7 is a mean of the last 5 checkpoints, ±0.2, and the 8.9 is one value. Transpotter's 72.5% mAP is not an unseen-keyword result (finding 2).

## Findings

1. **Major: prior population omits known earlier visual/AV keyword spotters; usual approach misstated.**
   - Text at fault: "No design prevailed: of the 2 earlier lip-video studies that spot words or handle unseen words (Appendix), 1 searches … and 1 enrols …". Also the M06 table cell "Lattice search 1 of 2; enrolled examples 1 of 2", the M02 "0 of 2", and the Appendix "Prior designs (confirmed, per-study labels): … fixed keyword set 0".
   - Evidence: Kalantari et al. 2015, Sec. 1 (read for this review), describes three earlier audio-visual keyword spotters: Liu, Xiong, Chu, Zhang, Huang, "Audio visual word spotting", ICASSP 2004; Liu, Fan, Wu, ICRA 2014; Liu, Fan, Wu, ICPR 2014 (Mandarin). It says their "set of search terms were specified at indexing stage", which makes them fixed-keyword systems. Momeni et al. 2020 (read), related work, names Wu, Liu, Li, Fan, Zhang, "A novel lip descriptor for audio-visual keyword spotting based on adaptive decision fusion", IEEE TMM 2016. It also names Ding et al. (ICIP 2018, [concurrent]) and Yao et al. 2019 ([later], 1000 Mandarin keywords).
   - The audit's full-text step itself notes "Wu et al. 2016 and Liu et al. (fixed-keyword audio-visual spotters) are named by earlier papers but are not in the collection" and then excludes them. That breaks the lesson "Do not drop known studies … just because no source text exists".
   - Fix:
     - Include these as prior studies with no source text, labelled from the descriptions in the citing papers: fixed keyword set 4. The prior population becomes 6: fixed keyword set 4, phone-lattice typed query 1, enrolled examples 1, recognizer-free typed query 0.
     - Add Ding 2018 as [concurrent] and Yao 2019 as [later].
     - Rewrite the Usual-approach line as: "The usual design was a fixed keyword set modelled before search (4 of 6 earlier audio-visual or visual spotters); one earlier system searched typed queries in phone lattices [4] and one enrolled examples [5]; none matched a typed query without a recognizer."
     - Update the M02 count to "0 of 6", update the table cells, and update the Appendix.
     - Recompute known-item recall. The seeds note says the seeds are "decoders named in the related-work sections of the target and of its two [later] successors", but Momeni's related work names Wu 2016, Ding 2018 and Yao 2019, and none of them is a seed. Recall 1.0 (5 of 5) is overstated.

2. **Major: Transpotter's 72.5% mAP is not an unseen-keyword result, and "looser query set" misdescribes it.**
   - Text at fault: "the best LRS2 visual spotter reaches 72.5% mAP on a looser query set [3]" (Verdict; same in verdict.json `today`). Also "Transpotter (2021) reports 72.5% mAP with every test word of at least 3 phonemes as a query [3], a protocol with no number for this paper."
   - Evidence: Prajwal et al. Sec. 4.1 builds the query vocabulary from "all the words occurring in the test set transcriptions with above a certain phoneme length np … np ≥3". Nothing removes test words from training; the text never mentions unseen or zero-shot queries. So most queries are seen words.
   - Shorter queries (np ≥ 3) are harder, not looser. Prajwal Fig. 2a and Momeni Sec. 5.1 both report better performance for longer keywords.
   - The VTP backbone is trained on LRS2 and LRS3 (Sec. 3.4).
   - In the same table, KWS-Net scores 41.0 mAP, against 53.9 in Momeni's own unseen-keyword protocol. That gap shows the two protocols are not comparable.
   - Rule: state-of-the-art statements must be for the same task and condition.
   - Fix: present Transpotter as the best LRS2 visual spotter *on seen and unseen words mixed*, in the words "queries include words seen in training, keywords of 3+ phonemes, mAP without location scoring". Or drop it from the Verdict and keep KWS-Net 5.7% as the matched zero-shot state of the art. Apply the same change in verdict.json `today`, the M06 State-of-the-art line, and "What the field needs next".

3. **Major: the M06 `ahead` rests on "first demonstration" although the review names an earlier demonstration in another signal; the narrower boundary is not justified.**
   - Text at fault: "Ahead under the first-demonstration rule: no earlier system detected a typed, never-trained word from lip video without transcribing it … The design existed for audio, and the authors credit it (Sec. 2) [6]". The Appendix adds "audio-only spotters are excluded", with no reason given.
   - Evidence: the rules state that novelty counts precedents from any signal unless a narrower boundary is justified explicitly. Audhkhasi et al. 2017 is a typed-query, recognizer-free spotter for unseen words (audio), and the plan records it as `out_of_modality_prior`.
   - A stronger basis is already in the review. Frame-level fusion of the query embedding vs the utterance-level fusion of the audio design gives 6.46% vs 32.09% EER on the same data, split and scorer (Table 1). That is a matched-condition result, and a 25-point gap is far beyond any plausible run spread. It is also a design difference that the target spells out (Sec. 2, "learns how to correlate visual information with keywords from low-level visual features rather than from video-level representations").
   - Fix: rest `ahead` on design plus matched result ("frame-level query fusion; 6.46% vs 32.09% EER against the reimplemented audio design, same protocol, Table 1"). Keep "first visual demonstration" as a secondary point, with one sentence explaining why the visual boundary matters (the visual front end cannot borrow audio phone recognisers). Or state the narrower boundary explicitly in the Appendix.

4. **Minor: the distinction from Kalantari et al. is fair but incomplete.**
   - Text at fault: "the lattice search of Kalantari et al. took open-vocabulary typed queries over lip video in 2015 (Appendix) [4]" and the Verdict's "ran through phone lattices on a 14-speaker laboratory corpus".
   - Evidence: Kalantari Sec. 4.5 / Figs. 3–4 report audio weight 0.0, "which represents the visual-only system" (notes a2). The 26 terms are "chosen randomly from a pool of words that occur at least once in the test data" (Sec. 4.2), so being unseen in training was never tested.
   - The target does not cite Kalantari, yet its abstract says the setting "has received no attention by the community".
   - Fix: add that Kalantari reported a visual-only operating point, and that the target does not cite it. Also state the principled line in one clause: the target's claim holds for recognizer-free spotting and for the tested unseen-word condition, and Kalantari never separated unseen words. This belongs under "Where the claims outrun the evidence", as an omission in the authors' related work.

5. **Major: the Verdict misstates the M02 evidence ("tie at Top-1").**
   - Text at fault: "The training-only pronunciation targets (M02) are standard: a 0.8-point EER gain over grapheme targets from one run each, with a tie at Top-1" (also in verdict.json `position`). In M02: "Ranking does not separate the variants: decoder-only training matches joint training at 34.14% Top-1".
   - Evidence (Table 2): grapheme targets (Joint-G2G) reach Top-1 31.16% vs 34.14% for Joint-G2P, and Top-8 65.75% vs 67.70%. The tie at 34.14% is between G2P-only and Joint-G2P, which both use *phoneme* targets. So phoneme vs grapheme targets do separate on ranking, by 3 points at Top-1.
   - Fix (Verdict): "a 0.8-point EER and 3-point Top-1 gain over grapheme targets (7.26%→6.46%, 31.16%→34.14%), one run each<!--calc-->". In M02, replace "Ranking does not separate the variants" with "Joint training adds nothing at Top-1 over a separately trained pronunciation decoder (34.14% both); grapheme targets trail by 3 points at Top-1 but localise best, 97.86%". Re-check that `standard` still follows. It does: the gain is small, with one run each, and the decoder itself matters more (8.46%).

6. **Minor: R@1 is relabelled as Top-1; the reversal compares different metrics and different lip readers without saying so.**
   - Text at fault: "with a stronger one the [later] Top-1 ordering reverses, 41.9% against 22.8% for the reimplemented model [2]".
   - Evidence: Momeni et al. report R@1, defined as the share of clips containing the keyword that appear in the first N retrieved, with a location-correct criterion (Sec. 4). The target's Top-N counts the negatives ranked above each positive pair (Sec. 5.1).
   - Visual-ASR [5] is Afouras et al.'s distillation model, the "state of the art on LRS2 for training only on publicly available data". Momeni note it "benefits from context of surrounding words" (Sec. 5.1).
   - Fix: write "R@1" and add "on the successor's location-scored protocol". Optionally add that KWS-Net itself stays below that lip reader at R@1 (37.9% vs 41.9%) but beats it on mAP (53.9% vs 51.3%).

7. **Minor: the run-spread inference is borrowed and stated as fact.**
   - Text at fault: "KWS-Net reports checkpoint spreads of 0.2 to 0.4 points on LRS2 [2], so the gap is real but small".
   - Evidence: these are standard deviations over the last 5 checkpoints of a *different* model, not seed spreads of the target.
   - Fix: "if the target's run-to-run spread resembles the 0.2–0.4-point checkpoint spread KWS-Net reports, the 0.8-point gap is small but probably real<!--calc-->."

8. **Minor: the localisation "overreach" is stronger than the evidence.**
   - Text at fault: "The strongest overreach is localisation 'without any information about the location of the keywords' (Sec. 5.3), since the front end was fine-tuned on clips cut at LRS2 word boundaries (Sec. 3.2)". Also the bullet "Location without supervision … holds for the back end only".
   - Evidence: Sec. 3.2 uses word-centred 1.5 s clips of the 2000 most frequent LRS2 pretrain words, and the boundaries are "(estimated)", not annotated. The query list drops every word that appears in the training sets (Sec. 5.1), and the pretrain set is a training set (Sec. 4.1). So none of the 635 queries had location supervision. The front end learned word-centred features in general; it did not learn keyword positions.
   - The paper's wording ("the algorithm is trained without any information about the location of the keywords") refers to the spotting network and is literally true for the keywords.
   - Fix: present this as an inference ("the front end's word-centred training likely helps peak placement; the claim holds for the keyword network but not for the system as a whole"). Change "annotated" to "estimated". Consider replacing it as "strongest overreach" with the ASR-baseline comparison (71.4% WER, no EER), which is better supported.

9. **Minor: question 1 and one "next" item are already answered by the paper's construction.**
   - Text at fault: "Do any of the 635 queries appear among the 500 LRW words or the 2000 LRS2 words used to train the front end (Sec. 3.2)?" and "with front-end training words removed from the queries".
   - Evidence: the 2000 front-end words come from the LRS2 pretrain set. Sec. 5.1 removes "Keywords appearing in the training and development sets", and Sec. 4.1 lists pretrain among the training sets. So overlap with the 2000 words is excluded. LRW words are frequent and almost surely appear in the LRS2 pretrain transcripts too.
   - Fix: drop the question or narrow it to LRW words absent from LRS2 transcripts. Remove the redundant clause from the M11 "next" item.

10. **Minor: Kumar et al. is mislabelled [concurrent].**
    - Text at fault: Reference 8 "Concurrent … [concurrent]" and the Appendix "[Concurrent]: … synthesised examples for unseen classes 1 [8]".
    - Evidence: the target's arXiv v1 is dated 2018-07-23 and Kumar et al.'s arXiv v1 (1901.10139) is dated 2019-01-29, more than 6 months later. The month-level window "2018-01 to 2019-01" lets it in, but the day dates put it outside.
    - Fix: label it [later] and adjust the counts: concurrent becomes 1 (plus Ding 2018 per finding 1), later becomes 11.

11. **Minor: process notes in JSON.**
    - Text at fault: <slug>.json `verification_status.open_items`: "Figure-only values … are not used as numbers"; "… only the existence of the visual-only operating point is used".
    - Evidence: the writer lessons forbid process notes in JSON fields.
    - Fix: empty `open_items` or restate them as gaps in the paper (for example, "Fig. 3 curves are given without tabulated values").

12. **Minor: body length at the cap.**
    - Text at fault: the body from Verdict to the start of the Appendix.
    - Evidence: about 7,009 characters excluding comments, 7,042 including them. The rule is 2,500–7,000, and the cap is not a target.
    - Fix: findings 5, 8 and 9 free up space. Trim to about 6,500.

Citations: all DOIs match their titles (Crossref: ECCV 2018 pp. 536–552; BMVC 2021 10.5244/C.35.212; Interspeech 2015 pp. 558–562; ICASSP 2018 pp. 4974–4978; JSTSP 11(8) pp. 1351–1359; WACV 2018 pp. 150–159; AAAI 34(03) pp. 2645–2652). The arXiv ids match their titles. Prior/later labels are correct apart from finding 10. All numbers checked against the papers are correct: 6.46, 7.26, 8.46, 32.09, 34.14, 31.16, 97.86, 24.51, 71.4, 635, 873, 8.9, 6.3, 5.7±0.2, 5.1, 41.9, 22.8, 72.5, and 14 speakers.

Count: 12 findings (4 major: 1, 2, 3, 5; 8 minor).
