Evaluator: a language model separate from the writer

# Evaluation: The First Character-Level Visual Speech Recognition for Bangla (doi-10.21203-rs.3.rs-11207165-v1)

Version check: all five wiki folders for the target (doi-10.21203-rs.3.rs-11207165-v1, doi-10.21203-rs.3.rs-11207165.v1, rs-11207165-bangla-vsr, rs-11207165-banglavsr, rsquare-11207165-banglavsr) hold the same PDF (identical md5). It is Research Square v1, posted 1 October 2026, which is the article under review. Crossref gives the posted date as 2026-10-01.

What I checked against the sources:
- Target numbers: 78.15 ± 1.45 charWER, 21.85 exact match, 63.48 code-point CER, 71.73 CER-g, 30 test speakers p121–p150, 58 units, 509 strings, five seeds, beam 4. All match.
- Target quotes: "No published Bangla system emits characters", "a closed-set choice among the recorded labels", "does not report a character-sequence benchmark" and "does not bound" all match Secs. 2.1 and 6.
- LipBengal (PMC XML): Sec. 4.4 has up to 73 classes, `tf.strings.unicode_split` and StringLookup; Sec. 4.6 has LipNet with CTC, a 60/20/20 split, WER and CER named but no value given, and 84.6%; "maximum 503" words per speaker. The epub date is 25 Dec 2024. All match.
- Cho and Yoon 2024: GER 30.71%, CER 37.27%. Matches.
- Karim et al. arXiv 2612.14327 v1: submitted 9 Dec 2026. Its Table 5 gives 17.13 / 45.83 on LipBengal, and Sec. 3 gives a 90/30/30 speaker split. The review is right to call it [concurrent] (+69 days).
- DOIs: all four resolve to the stated titles, venues, volumes and pages.
- Body length 6,848 characters before the Appendix, which is within 2,500–7,000.

## Findings

1. **Major: the standing for today contradicts the review's own comparability argument.**
   - Text at fault: Verdict, "and nothing later on this split has passed it"; verdict.json `standing.today`, "unchanged; ... not a matched measure".
   - Evidence:
     - The review itself argues (claims section) that charWER is 100% minus exact match, and that every test label occurs in training. On that basis it says 21.85% exact match is "directly comparable with the top-1 accuracy of a 509-way classifier on the same speakers".
     - The [concurrent] study reports top-1 on a LipBengal split of 90 train, 30 validation and 30 test speakers. It calls this split "the dataset's speaker-disjoint split: 90 train / 30 validation / 30 test speakers (60/20/20)" (Karim et al., Sec. 3). It reports 17.13% from scratch and 45.83% with LRS2 pretraining (Table 5).
     - By the review's own reasoning, the target sits above a scratch classifier and below a pretrained one on a speaker-disjoint LipBengal split with the same proportions.
     - "Unchanged" and "not a matched measure" cannot both stand next to "directly comparable".
   - Fix:
     - Change `standing.today` to say: "on a comparable exact-match / top-1 measure over a 90/30/30 speaker-disjoint LipBengal split, the [concurrent] study reports 17.13% from scratch (below 21.85%) and 45.83% with LRS2 pretraining (above); split identity with p1–p90/p91–p120/p121–p150 is not stated".
     - Replace "nothing later on this split has passed it" in the Verdict with the same two numbers.

2. **Major: M12 `ahead` "as a first demonstration" rests on a conjunction whose only new element is the output unit, which the review itself judges standard. It also rests on five prior works the review never read.**
   - Text at fault:
     - M12 section, "the verdict rests on a first demonstration: the first Bangla character-level result measured on unseen speakers".
     - Usual approach, "none of the 6 earlier Bangla decoders reports a character-level error value on speakers held out of training".
     - Table cell, "ahead".
   - Evidence:
     - The criterion can only be met by a system that emits characters, so it restates M08. M08 is judged `standard` because LipBengal already decoded Unicode-split units with CTC in 2024.
     - The protocol elements taken one at a time have precedents, as the review concedes. Two-unit CER follows Cho and Yoon 2024.
     - Speaker-held-out evaluation also has a Bangla precedent missing from the population. The IUT thesis "Transformer-Driven Multimodal Visual Speech Recognition of Bengali Numerals" (Niloy, Farhan, Rabbi, Sep 2025, repository.iutoic-dhaka.edu handle 123456789/2609) builds BND, with 30 speakers and 3,600 videos. Its validation and test sets have "50% unseen speakers" (Sec. 3.1). It trains LipNet and SyncVSR on it (68.2% validation accuracy for SyncVSR, about 46.2% test for LipNet).
     - Five of the six "deciding priors" were classified only from the target's own Table 1. verification_status says so. That breaks the rule that `ahead` needs the deciding priors read.
     - The design elements that may really be new among Bangla priors are seed repetition with spread, vocabulary fitted to training text only, and archived clip-level predictions with a scorer. None of these is counted.
   - Fix (either option):
     - Option (a): rest `ahead` on design. Count the Bangla priors that report run spread over seeds or release per-clip predictions (likely 0 of n), and read at least BenAV and the BND thesis to confirm.
     - Option (b): set M12 to `standard`, and keep "first reported Bangla character error on held-out speakers" as a statement in the standing, not as a component verdict.

3. **Minor: the Verdict presents the authors' own caveat as the review's finding, and says more than the evidence supports.**
   - Text at fault: "The central framing also overreaches: every test label occurs in training (Sec. 3), so exact match here is a 509-way closed-set accuracy".
   - Evidence:
     - The authors state it themselves: "every label used at test time also occurs in training, so the evaluation measures generalization to new speakers rather than to new words. A system that scores well here has not been shown to spell a word it never saw" (Sec. 3; again in Sec. 6).
     - The decoder can and does emit strings off the list (Sec. 3). So exact match is not a closed-set accuracy. It is a stricter quantity that can be compared with one, and a classifier receives the list for free.
   - Fix:
     - Credit the caveat to the authors.
     - Reword to: "because every test label occurs in training (as the authors state, Sec. 3), exact match can be compared with the top-1 accuracy of a 509-way word classifier on the same speakers. That comparison contradicts the claim that the two settings 'cannot be compared' (Sec. 3), and it is the baseline the paper omits."

4. **Minor: the population is missing Bangla visual speech decoders that are prior to the target.**
   - Text at fault: Appendix, "Population: 6 prior (BenAV 2021, ...)"; and the counts "5 of 6", "6 of 6".
   - Evidence:
     - BND thesis, IUT, Sep 2025: LipNet and SyncVSR on Bengali numerals, held-out speakers.
     - BRAC University thesis "Silent voice: harnessing deep learning for lip-reading in Bangla", 2024 (hdl 10361/22768): CNN-RNN on 20 Bangla words from 65 speakers.
     - Both are online, which is within the target's own stated scope (Sec. 2.2: "available online").
   - Fix: add both, with an include or exclude decision for each, and restate the denominators (for example 8 prior). If LipNet on BND uses its original CTC character head, the M08 count of CTC over character units may rise to 2.

5. **Minor: LipBengal's split is described inconsistently.**
   - Text at fault:
     - Table M08 cell, "split not speaker-disjoint".
     - Verdict and M08 text, "split not stated as speaker-disjoint".
   - Evidence: LipBengal Sec. 4.6 says only "The data was loaded individual speaker wise before being partitioned into these sets". The [concurrent] study reads the same passage as "the dataset's speaker-disjoint split" (Karim et al., Sec. 3).
   - Fix: use "speaker separation not stated" everywhere, including slots.json `sota`. Note that the concurrent study treats it as speaker-disjoint.

6. **Minor: the M08 state-of-the-art cell gives a result on a different metric and protocol.**
   - Text at fault: "[[2]] 84.6% word accuracy, LipNet CTC, split not speaker-disjoint".
   - Evidence: rule 4 allows state-of-the-art cells only for the same task and condition. 84.6% is word accuracy under an unstated speaker protocol, not a character error on held-out speakers. The M12 "State of the art" line also cites the target itself as the Bangla value.
   - Fix:
     - Set the M08 cell to "–". If a cell is wanted, use the concurrent 17.13% / 45.83% top-1 on the 90/30/30 speaker split, labelled [concurrent] and "top-1, closed word head".
     - Drop the target itself from the M12 state-of-the-art line.

7. **Minor: the count tier is overstated.**
   - Text at fault: slots.json M08 and M12, `"matched_tier": "confirmed (unique studies)"`.
   - Evidence: 5 of the 6 classified studies were not read. They are classified from the target's Table 1 (verification_status, item 1).
   - Fix: label the tier as classified from the target's citations, or report the counts as 1 read plus 5 cited, in the Appendix wording.

8. **Minor: there are process notes in the JSON and the Appendix.**
   - Text at fault:
     - verification_status: "have no source text in the collection and are classified by the target own Table 1"; "is an inference".
     - Appendix: "no source text in the collection", "all decided".
   - Evidence: the writer lessons ban process notes in JSON values and Appendix parentheticals, including "classified from" and "without text" variants.
   - Fix:
     - Rephrase as plain data, for example "5 of 6 classified from their description in the target's Table 1".
     - Remove "all decided" and the verification_status sentence about the inference.

9. **Minor: one question is already answered by the paper's archive.**
   - Text at fault: "How many parameters does the transducer have?"
   - Evidence: Sec. 7 says the archived run report states the parameter count, and the review's own M13 note says so.
   - Fix: replace it with a request to report the count in the paper. Better, use a question about whether a word classifier was trained on the same split.

10. **Minor: the year of the LipBengal entry is inconsistent.**
    - Text at fault:
      - "LipBengal LipNet baseline (2024)" and "LipBengal 2024" in the M08 section and Appendix.
      - Reference [2], 2025.
    - Evidence: epub 25 Dec 2024; issue Feb 2025 (vol. 58).
    - Fix: keep 2025 in the reference and say "online December 2024" once where the date matters.

Counts: 10 findings, 2 major, 8 minor.
