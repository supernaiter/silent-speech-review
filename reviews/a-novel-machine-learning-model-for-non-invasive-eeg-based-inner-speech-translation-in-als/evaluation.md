Evaluator: a language model separate from the writer

# Evaluation: A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS (doi-10.31234-osf.io-g34v7)

Scope checked: review .md, verdict.json, slots.json, <slug>.json, extra.json, both audits, notes.json, plan.json; the target text (PsyArXiv v1, sha256 926994ab...); Chisco descriptor (doi-10.1038-s41597-024-04114-1), the Chisco OpenNeuro record (nemar-on005170-chisco), BrainMosaic (arxiv-2601.20447), MindSpeech (arxiv-2408.05362), EEG2TEXT (arxiv-2405.02165), FAST (arxiv-2504.03762), Rastogi et al. (isca-rastogi25), Kim et al. (arxiv-2510.27247), arxiv-2312.10987, arxiv-2607.18749. First-public dates were checked on arXiv and the DOIs were checked on Crossref. check_review.py gives 0 FAIL and 0 WARN, with 6,752 body characters.

What holds:
- Standing "no shared measure". No study before November 2025 in the collection reports sentence metrics on Chisco. Of the papers that mention Chisco, only arxiv-2601.20447 reports BLEU on it. The later arxiv-2607.18749 uses Chisco texts but reports results on its own COFETT recordings.
- Labels. BrainMosaic v1 is dated 2026-01-28, inside the +6-month window, so it is [concurrent]. Rastogi et al. (Interspeech, 2025-08-17) is [concurrent]. The following are prior: FAST v1 (2025-04-02), MindSpeech v1 (2024-07-25), Jo et al. v1 (2024-05-10) and EEG2TEXT v1 (2024-05-03).
- Numbers. BrainMosaic Table 9 gives 0.0947 and 0.0453 on Chisco. The per-subject 8:2 split is confirmed. 0.0947/0.512 is 0.185, so "under a fifth" is right. MindSpeech participant 1 has 0.265 and 0.224. Table V intervals [0.482, 0.510] and [0.354, 0.380] exclude 0.512 and 0.396. Table III has -0.114 and -0.058. Table II is labelled "illustrative" with a best of 0.452.
- Counts. The design labels in the M08 audit add up to 55 of 60 prior studies with class labels and 0 with free text.
- Quotes. "48-channel dry electrode headset" (Sec. I), "arbitrarily chosen" (Table I) and "very tokenization-sensitive on Chinese" (Sec. III) match the paper. The 5,000 ms reading and 3,300 ms imagery phases, the gel and the 125 channels match the Chisco descriptor.
- M06 standard. The EEG2TEXT quote "under the guidance of functional brain regions" (Sec. 3.4) and the FAST functional-area encoders (Sec. IV-A) are both prior and both present in the text.
- DOIs, arXiv ids, titles and venues all match. Interspeech.2025-2752 carries the right title and pages 5558-5562.

## Findings

1. **Major: the Data bullet, Question 4 and the extra.json open item are wrong.**
   - Text at fault: "'approximately 30,000' sentences from five speakers (§II-B) matches neither the cited descriptor nor the release described in [[2]]"; "Which Chisco release gives about 30,000 sentences from five speakers?"
   - Evidence: the public Chisco release (OpenNeuro ds005170, nemar-on005170-chisco) is "recorded from five participants (sub-01 to sub-05)". [2] itself says "recordings from 5 subjects with over 20,000 samples" (App. A.1). At the descriptor's 6,681 trials per participant, five participants give about 33,400 trials<!--calc-->, which is consistent with "approximately 30,000". Only the 2024 descriptor has three participants. The same release question weakens "Chisco has every participant imagine the same 6,681 sentences" (Verdict, M12, M11 note). The descriptor supports that statement only for its three participants.
   - Fix: delete the 30,000/five-speaker charge and Question 4. Keep the "48-channel dry electrode headset" versus 125-channel gel cap inconsistency. Reword the sentence-sharing claim as "the descriptor's three participants each imagined the same 6,681 sentences [7]". Update the extra.json open item to match.

2. **Major: the 0.512 versus 0.0947 comparison is written as if like-for-like.**
   - Text at fault: Verdict, "a [concurrent] study reports 0.0947 on Chisco ..., under a fifth of the paper's figure"; `short`, "its 0.51 BLEU-1 is five times a concurrent study's"; standing.today, "0.0947 BLEU-1"; the M08 State-of-the-art line and table cell, "0.0947 BLEU-1 on Chisco [[2]]".
   - Evidence, tokenization: BrainMosaic scores Chinese BLEU at the character level ("BLEU-based metrics reward these character matches", App. D.3). The target names only a "subword tokenizer that is a downstream transformer language model compatible" (Sec. II-B) and never states its BLEU unit.
   - Evidence, split: BrainMosaic splits each subject's trials 8:2 at random. Each Chisco sentence occurs once per participant, so its test sentences are unseen within a subject. The target's split is unknown.
   - Consequence: the two numbers share neither metric nor protocol. The table rule allows a state-of-the-art cell only for the same task and condition. Listing a figure five times lower than the paper as "today's" standing, without saying why it is not comparable, reads as either a ranking or an accusation, and neither is argued.
   - Fix: state the standing as "no comparable result at publication or today". Then add one sentence: "the only other Chisco BLEU-1, 0.0947 [concurrent], uses character BLEU on within-subject held-out sentences. A five-fold gap under an unstated tokenizer and split is unexplained and points to a different metric or to test sentences seen in training." Set the M08 state-of-the-art cell to "–", or keep 0.0947 and name both conditions. Rewrite `short` without "five times".

3. **Minor: the M12 leakage argument hides its hinge and misuses the calc marker.**
   - Text at fault: "the fusion credited with 'generalization across subjects' (§II-C), pooling is likely and sentence overlap unexcluded <!--calc-->".
   - Evidence: in Sec. II-C, "promoting generalization across subjects" is said of the anti-collapse regularisation process, not of the fusion. A per-subject random split on Chisco would be sentence-disjoint automatically, because each participant saw each sentence once. The leak exists only if participants are pooled. "<!--calc-->" marks the reviewer's own arithmetic; this sentence is an inference.
   - Fix: attribute the phrase to the regulariser. Add "a per-subject split would hold sentences out; a pooled one would not, and the paper does not say which". Remove the calc marker.

4. **Minor: M12 misses direct evidence.**
   - Text at fault: "Open-vocabulary brain-to-text claims rest on held-out sentences and an input control, as in MindSpeech's permuted-input rows [[4]]".
   - Evidence, split: arXiv 2312.10987 ("Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding", first public December 2023, prior) shows that the cross-subject splits then in use for EEG and fMRI brain-to-text leak test sentences into training and overestimate decoding. That is exactly the mechanism the review raises.
   - Evidence, control: BrainMosaic (Table 8) runs label-random and text-prior baselines on Chisco itself, which is a same-dataset input control.
   - Fix: cite 2312.10987 for the split point and BrainMosaic Table 8 for a same-dataset control.

5. **Minor: the MindSpeech figures need two conditions.**
   - Text at fault: "In MindSpeech (2024) permuted input kept 0.224 of the 0.265 BLEU-1 [[4]] ... most of its BLEU-1 survives when the brain input belongs to another sentence"; also in M08, "conditioned Llama2 on brain input by prompt tuning".
   - Evidence: these are participant 1 values. Participant 2 has 0.308 against 0.253, and participant 3 has 0.191 against 0.189 (Table 2). MindSpeech generates a continuation from a text context: its "context only" row is 0.179 and its "brain only" row is 0.097.
   - Fix: add "participant 1" and "given the opening words as text context". The precedent still stands, but as context-conditioned continuation.

6. **Minor: the M06 State-of-the-art line contains a false absence and an ambiguous citation.**
   - Text at fault: "No matched comparison of decoders on Chisco exists (Appendix); FAST (2025) gave each functional area its own encoder for covert-speech EEG (§IV-A) [[5]]".
   - Evidence: BrainMosaic Table 9 compares three decoders on Chisco with BLEU (Multi-Cls 0.0530, Seq-Decode 0.0453, BrainMosaic 0.0947). Elsewhere "§" refers to the target, so "(§IV-A)" here reads as the target's section. The line also gives no result on the slot's own step.
   - Fix: write "no study compares region-partitioned with whole-montage encoders on Chisco". Write "FAST (2025, its §IV-A) [[5]]".

7. **Minor: the M08 design count includes a simulation and leaves 20 studies undated.**
   - Text at fault: "3 synthesize audio and 2 output sentence text from closed sets"; Appendix, "20 dated without a month".
   - Evidence, simulation: one of the two sentence-text studies is arxiv-1705.07771, whose audit label is "sentence text from synthetic EEG (CTC simulation)". That is not a decoder of recorded imagined speech, which is what the inclusion rule requires.
   - Evidence, dates: the 20 studies with only a year were left out of the denominator without resolving their month. pmc-11802819-stochovf, for example, has an early-2025 PMC id and is likely prior.
   - The zero count for free text is unaffected.
   - Fix: exclude the simulation, or label it in the Appendix, and restate the counts (for example, 55 of 59). Resolve the year-only 2025 records, or state the bound.

8. **Minor: a concurrent open-vocabulary imagined-EEG study is missing.**
   - Text at fault: M08, "a [concurrent] study generated sentences from Spanish imagined-speech EEG [[10]]".
   - Evidence: Kim, Lee, Yin and Lee, arXiv 2510.27247 (October 2025, [concurrent], in the population with no design label) reconstructs "previously unseen sentences across various speech modes", imagined speech among them, from high-density EEG, with or without EMG. The output is speech synthesis. It is an explicit unseen-sentence test, which is the very control the review asks the target for.
   - Fix: name it as a [concurrent] open-vocabulary imagined-EEG sentence reconstruction in M08, and as a design example in "What the field needs next".

9. **Minor: the Table V point can carry evidence instead of only a question.**
   - Text at fault: "How were the Table V intervals computed?"
   - Evidence: for BLEU-1, mean − t(2, 0.975)·SD/√3 = 0.512 − 4.303·0.012/1.732 = 0.482<!--calc-->. That matches the reported lower bound, so the upper bound 0.510 is inconsistent with the same formula, which gives 0.542. The ROUGE-L interval matches neither bound (0.374 and 0.418<!--calc-->).
   - Fix: add one clause to the Controls bullet, with the reviewer's arithmetic marked.

10. **Minor: the Appendix uses a banned phrase.**
    - Text at fault: M06 Appendix, "(pattern match, reference lists removed)".
    - Evidence: the writer lessons allow "pattern match" only as the rendered matched_tier label.
    - Fix: write "(keyword matches in the main text, reference lists removed)".

11. **Minor: "hold only for EEG" is too generous to the §III claim.**
    - Text at fault: "The paper's priority statements (Abstract; §III) thus hold only for EEG".
    - Evidence: the §III statement is "the first presentation of a full sequence-to-sequence framework for non-invasive imagined-speech decoding". It is not limited to open vocabulary. Krishna et al. 2020 [[9]] already decoded sentence sequences from silent-speech EEG with an end-to-end CTC model, closed-set.
    - Fix: write "the Abstract's open-vocabulary claim holds only for EEG; the §III sequence-decoding claim does not hold even for EEG [[9]]".

Count: 11 findings (2 major, 9 minor).
