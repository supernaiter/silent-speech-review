Evaluator: a language model separate from the writer

# Evaluation: accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings

Target: arxiv-2608-18114-natsent (source text is the target article v1; manifest sha256 d34b223d..., matches arXiv 2608.18114v1).

## First-public date (settled)

- arXiv abs page: "[v1] Mon, 29 Jun 2026 15:19:43 UTC"; export API `<published>2026-06-29T15:19:43Z`.
- arXiv OAI-PMH record: `<created>2026-06-29</created>`, `<updated>2026-08-20</updated>`, header datestamp 2026-08-20. The PDF header reads "Date: August 20, 2026".
- arXiv assigns the identifier at announcement, so 2608 means the paper was announced in August 2026. 29 Jun 2026 is when the submission was received. It was held, the PDF was replaced on 20 Aug while still v1, and the paper was announced then. Nothing was public before announcement.
- Conclusion: the first public date is 20 Aug 2026. The review's "August 2026" and its windows (prior before 2026-02, concurrent 2026-02 to 2027-02) are correct. No label changes under either date: Jude et al. (online 16 Mar 2026) and Jayalath & Parker Jones (arXiv 30 Sep 2026) are concurrent under both. The open item in `<slug>.json` verification_status should be replaced by this resolution (see finding 9).

## Findings

1. **major — Standing uses a superseded prior figure; v2 does not beat the published v1 CER.**
   Text: "against 32% CER and no WER for Brain2Qwerty v1 with 0.93 h of MEG per participant [2]; no [concurrent] or [later] work in the Appendix decodes typed sentences." (Verdict). The same claim appears in verdict.json `standing.prior_best` ("32% CER with MEG, 20 participants"), `at_publication: "new best"`, `short`, the M03 State of the art line, the M03 table cell "v1 32% CER", and linkedin.txt.
   Evidence: the Nature Neuroscience version of v1 ("Noninvasive decoding of typed sentences from human brain activity", doi:10.1038/s41593-026-02303-2) was published online on 29 Jun 2026 (Crossref published-online 2026-06-29). That is before v2's 20 Aug 2026 announcement, and the review's own ref [2] carries this DOI. Its abstract reads: "With magnetoencephalography, Brain2Qwerty reaches, on average, a character error rate of 29% ... For the best participants, the model achieves a character error rate of 18%". Its Methods analyse 19 MEG participants. v2's full system has 0.31 CER (Sec. 2.2), so on CER it is above the best prior published figure, not below it. Only the encoder plus n-gram variant (0.26 ± 0.03) is lower, by 3 points, across a different language, cohort and split. The v1 paper (both versions) has no WER, so on WER v2 is the first report, not a better one. The statement that no concurrent work decodes typed sentences also misses that this version is concurrent-dated, even though it is merged as a version.
   Fix: rewrite the first Verdict sentence and `standing` along these lines: "first non-invasive typed-sentence WER (0.39); on CER the full system (0.31) is level with or behind v1's published 29% (18% best participant) [2], and only the n-gram variant is lower (0.26), across language and cohort." Set `at_publication` to a value matching that, e.g. "first WER; CER not better". Change `prior_best` to 29% CER with 19 MEG participants. Update `short`, the M03 table cell and linkedin.txt to match.

2. **major — The M03 `ahead` verdict rests on a wrong, unmatched comparison and misses a deeper-data prior.**
   Text: "Verdict: ahead by result, 0.26 against 32% CER for the same pipeline class over nine participants<!--calc-->."
   Evidence: (a) The prior figure is 29%, not 32% (finding 1), which leaves a 3-point margin against SEM 0.03 (Fig. 3A). (b) The two systems are not the same pipeline class. v1 uses keystroke-locked convolutional windows, a transformer and a character 9-gram trained on Spanish Wikipedia. v2's 0.26 uses a CTC Conformer and a 6-gram trained on WikiText-103 (Sec. 4.2). Language, cohort, sentences and split also differ, so this is not a matched-condition result beyond spread. (c) Counterexample on hours per participant: Jayalath, Landau & Parker Jones 2025, "Unlocking Non-Invasive Brain-to-Text" (arXiv:2505.13446), is one of the review's own 15 public-corpora decoders. It trains MEG brain-to-text scored by WER on "LibriBrain ..., a 50-hour MEG dataset collected from a subject" and on Armeni et al., "3 subjects listening to 10 hours each". So 10 or more hours per participant is not new for non-invasive sentence decoders; what is new is depth in a production (typing) task.
   Fix: re-base `ahead` on design and first demonstration. Make the claim the first production-task non-invasive corpus at about 10 h per participant across nine participants, with the within-paper scaling curve (slope −0.39 CER per decade on a fixed test set, Fig. 1F) and nine-subject repetition. Name Jayalath et al. 2025 as the deeper listening prior that bounds the claim to production tasks, and drop "by result ... same pipeline class".

3. **minor — Fig. 1G is called "internal" evidence, but it has the same confound.**
   Text: "cleaner evidence is internal: ... and at matched sentence count non-repeated sentences give 0.45 against 0.65 (Fig. 1G)."
   Evidence: Sec. 2.1 says the two sets are "one drawn from SpanishBCBL (128 unique sentences × 2 repetitions per participant) and one from EnglishBCBL (256 unique sentences, each typed once)". Language, cohort and sentence style differ, exactly as in the cross-dataset move the review distrusts. Only Fig. 1F is internal.
   Fix: keep Fig. 1F as the internal evidence and present Fig. 1G as a cross-dataset contrast that shares the language and cohort confound.

4. **minor — The Table 1 sentence misstates both the statistic and the logic.**
   Text: "Part of the gain needs the person in training: for a held-out, fine-tuned participant the median WER is 58.6% against 47.8% jointly (Table 1)."
   Evidence: 58.6% and 47.8% are the WERs of the median subject (one of three subjects tested), not a median across participants. Both regimes include that person's data: LOO plus fine-tuning sees it through fine-tuning. The paper's own reading is that "a single finetuning pass on a held-out subject closes most of the gap" (Appendix .3).
   Fix: "For the median of three tested subjects, pretraining on eight others and fine-tuning gives 58.6% WER against 47.8% for joint training from scratch (Table 1)."

5. **minor — The concurrent timing control is not credited as written, and the reviewer's inference is not labelled.**
   Text: "v2 was not tested, and its segment length tracks typing time."
   Evidence: Jayalath & Parker Jones write: "Brain2Qwerty v2 (Zhang et al., 2026), by contrast, does not assume aligned windows." The duration-shortcut concern is the reviewer's own inference and differs from the overlap shortcut they test.
   Fix: quote their statement, then give the segment-length point as an inference, e.g. "segment length, set by the first and last keystroke (Sec. 4.2), would let a brain-free input carry sentence length".

6. **minor — The in-domain LLM wording implies leakage the paper excludes.**
   Text: "the LLM is trained on training sentences from the same generated pool as the test set (Sec. 4.1–4.2)". linkedin.txt has the same wording.
   Evidence: Sec. 4.1 says the split is a hash of the sentence text that guarantees "zero text leakage between splits". The confound is real but concerns style and domain: all sentences come from a Llama-4-generated pool of simple sentences, while the n-gram is trained on WikiText-103.
   Fix: add "disjoint sentences, same generator and style" in both places.

7. **minor — The authors' own novelty claim is left unexamined.**
   Text at fault (absent): Sec. 3 states "To our knowledge, Brain2Qwerty v2 is the first architecture that jointly trains the decoding of characters, words, and sentences."
   Evidence: M07 is judged `standard`, which implicitly rejects that claim, but no prior with joint character and word supervision feeding an LLM is named from the 13 pretrained-LM decoders.
   Fix: under M07, name the closest prior among the 13 that conditions an LLM on brain-derived word-level embeddings and say whether it also has a character CTC head. If none does, the M07 verdict needs another look.

8. **minor — An internal inconsistency sits only in JSON, although a table cell depends on it.**
   Text: the M06 State of the art line "0.23 against 0.25 CER without a language model" and its table note "0.25 vs 0.23 locked".
   Evidence: encoder-alone CER is 0.25 ± 0.03 in Sec. 2.1/Fig. 1E but 0.28 ± 0.03 in Sec. 2.2/Fig. 3A. The writer recorded this in verification_status open_items, not in the review. At 0.28, the locked encoder's lead is 5 points, not 2.
   Fix: add the discrepancy to "Where the claims outrun the evidence" and give the M06 gap as 0.23 against 0.25–0.28.

9. **minor — verification_status in the review JSON contains process notes and a settled date question.**
   Text: "The arXiv stamp of the PDF reads 29 Jun 2026 while the identifier and the paper date point to August 2026; August is used for the window." and "for the Krishna et al. studies only the recorded design fields were available."
   Evidence: both are process narration. The date question is settled above.
   Fix: replace the date item with "first public 2026-08-20 (arXiv announcement; submission received 2026-06-29)" or drop it. Drop the Krishna sentence. Move the Fig. 1E/3A item into the review (finding 8).

10. **minor — The DOI of ref [2] does not match the title shown.**
    Text: ref 2, "Brain-to-Text Decoding: A Non-invasive Approach via Typing." ... 2025. doi:10.1038/s41593-026-02303-2.
    Evidence: that DOI resolves to "Noninvasive decoding of typed sentences from human brain activity", Nature Neuroscience, 2026. The arXiv title and year belong to doi:10.48550/arXiv.2502.17480.
    Fix: cite the Nature Neuroscience version as the main entry (it carries the 29% figure the standing should use), with arXiv:2502.17480 as its preprint. Alternatively, pair the arXiv title with the arXiv DOI. Fix refs.bib and refs.json the same way.

11. **minor — The DOI of ref [6] is for the wrong venue.**
    Text: "Open Vocabulary Electroencephalography-To-Text Decoding ..." *AAAI Conference on Artificial Intelligence*, 2022. doi:10.48550/arXiv.2112.02690.
    Evidence: Crossref gives the AAAI paper as doi:10.1609/aaai.v36i5.20472 (Proc. AAAI 36(5), 2022).
    Fix: use the AAAI DOI and keep the arXiv id.

12. **minor — linkedin.txt carries finding 1 and finding 6.**
    Text: "at release it is the best non-invasive typed-sentence result we know of, 0.39 word error rate and 0.31 character error rate ... Brain2Qwerty v1, reported 32% character error rate and no word error rate"; "The LLM is tuned on sentences from the same generated pool as the test set".
    Evidence: v1 as published before v2 reports 29% CER (18% best), so 0.31 CER is not the best. The pool wording implies leakage (finding 6). The other statements check out against the paper: 0.39 to 0.23 encoder CER, 0.43 n-gram WER, non-causal model conceded in Sec. 3, no no-brain baseline.
    Fix: "the first non-invasive typed-sentence decoder to report word error rate (0.39); on character error rate it is level with Brain2Qwerty v1's published 29%, and only its n-gram variant is lower (0.26)". Add "disjoint sentences" to the LLM point.

Checked and correct: 0.39/0.43/0.55 WER, 0.31/0.28/0.26 CER (Sec. 2.2); 0.39→0.23 and 0.59→0.25 (Sec. 2.1); slope −0.39 CER per decade (Fig. 1F); WER 0.49 without MEG tokens (Fig. S4); "selected by the research team" (Sec. 2.4); agent test WERs 0.42, 0.45, 0.43; twofold claim on "52% for the best subject" (Sec. 3), and v1 reports no WER in either version; segmentation from the first key pressed to the last key released (Sec. 4.2); n-gram on WikiText-103; at least 80% typing accuracy; non-causal model (Sec. 3); Jude 1.6% WER; Jayalath 22.0/22.3 and 6.8/34.9. Design counts add up to their denominators (15+11, 8+9+1+8, 13+6+1+1+5 of 26). Body is 6,887 characters, so fixes must keep it at or under 7,000. No banned wording appears before the Appendix; "WikiText" and "preprint" are false keyword matches. arXiv ids 2608.18114, 2502.17480, 2407.07595, 2002.03851, 2112.02690 and 2609.40359 match their titles.

Count: 12 findings (2 major, 10 minor).
