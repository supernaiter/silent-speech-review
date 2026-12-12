Evaluator: a language model separate from the writer

# Evaluation: MindSpeech (arXiv:2408.05362)

Checked against: wiki `papers/arxiv-2408.05362/source/text.txt` (arXiv v1, the only version; abs page: submitted 25 Jul 2024), BrainLLM arXiv v1 PDF (arxiv.org/pdf/2311.09889v1, 6 pages), arXiv abs pages of 2311.09889 v1-v3, 2408.05361, 2610.07120, 1809.00395, Crossref for all 13 DOIs, the two audit files, slots.json, verdict.json, linkedin.txt. Gate rerun read-only: check_review.py 0 FAIL, 0 WARN, body 6,779 characters.

What holds:
- Standing "first of its kind". No earlier fNIRS or diffuse-optical text generator found. A whole-collection main-text scan (fNIRS / near-infrared spectroscopy / diffuse optical / HD-DOT within 200 characters of text/sentence/language generation, open vocabulary, LLM, language model, BART, GPT, continuous/sentence decoding; 660 fNIRS-mentioning records) hits only the target, MindGPT (classification) and two survey copies. A web search turned up no pre-2024-07 fNIRS text generation either; the nearest generative decoders are fMRI/EEG (BrainLLM 2023, UniCoRN 2023, BP-GPT 2024). 0 of 9 prior and 0 of 3 later is supported, and MindGPT is correctly labelled concurrent (same submission date).
- M12 arithmetic: correct. Table 2 p-values: P1 BERT P 0.02, BLEU-1 0.004; P2 BLEU-1 <0.001, METEOR 0.017; P4 BERT F1 0.05, BERT P 0.01, BLEU-1 0.027. That gives 7 of 28 starred and 28 x 0.05 = 1.4. At 0.05/7 = 0.0071 only P1 BLEU-1 (0.004) and P2 BLEU-1 (<0.001) survive. In Table 4 only P3 BERT F1 (0.001) and BERT P (<0.001) survive; P2's 0.011-0.045 do not. Both sentences carry `<!--calc-->`.
- M06: BrainLLM v1 Table II, Pereira's dataset: BLM 0.3333, PBLM 0.3249 BLEU-1. q(FDR) < 0.05 and the split-by-stimuli protocol are in v1. The lead 0.0084 (2.6%) is right. The target's leads 0.041/0.055/0.002/0.024 and ratios 18/22/1/12% are right. Brain-only and context-only values match Table 2. The authors credit BrainLLM (Sec. 1, 2.5, 4).
- Quotes checked verbatim: "three out of four participants" (Abstract), "enhances the decoder performance" (Abstract), "plays a key role" / "not sufficient" (Sec. 5.1), "produced better results", "significantly improve", "open-vocabulary, continuous decoder" (Sec. 6). Also checked: 9.34 words (Table 1 mean), 0.289 vs 0.265, the static 'baseline' word during rest (Sec. 2.2) and the 10% detection gain.
- Date windows: prior < 2024-01, concurrent 2024-01 to 2025-01, from the 2024-07 first-public date. This is correct.
- DOIs: all 13 resolve to the titles, venues and volumes given. ISBI 2025 matches Posso-Murillo, Sanchez-Giraldo, Bae. arXiv 2610.07120 and 1809.00395 titles match.
- linkedin.txt: the link is `https://nao-ki-mura.com/r/linkedin/reviews/<slug>` with the correct slug. Its claims match the review (see finding 7 for two wording faults).

## Findings

1. **major. The standing sentence contradicts the Verdict's own last sentence.**
   - Text at fault: "MindSpeech is the first fNIRS decoder to generate open-vocabulary text" (Verdict sentence 1; `short`; `standing`; LinkedIn) against "\"Open-vocabulary\" is not shown: the decoder completes a sentence whose true opening it is given" (Verdict sentence 5; also Claims section bullet 1).
   - Evidence: the review asserts and denies the same property. The paper (Sec. 2.5.1, Table 3) generates free-text continuations given the true context, so "free-text generation" is shown but "open-vocabulary decoding" in the authors' sense is not.
   - Fix: change the standing to "the first fNIRS decoder to generate free text (sentence continuations from a language model)". Do this in Verdict sentence 1, `short`, `standing.at_publication`/`basis` wording and LinkedIn. Keep the "open-vocabulary is not shown" criticism.

2. **minor. The Bonferroni family is chosen without saying so, and the result depends on it.**
   - Text at fault: "after a Bonferroni correction over the seven metrics, only the BLEU-1 lead of participants 1 and 2 remains" (Verdict; M12).
   - Evidence: the abstract names "key metrics, such as BLEU-1 and BERT P". With a two-metric family (0.05/2 = 0.025), P4 BERT P (p = 0.01) survives, so three of four participants still hold. With all 28 tests (0.05/28 = 0.0018), only P2 survives. Seven metrics per participant is defensible, because the paper tests seven and reports whichever is significant. But the claim that M12 "undoes" the headline depends on that choice.
   - Fix: add one clause with `<!--calc-->`, e.g. "even restricting to the two metrics the abstract names, participant 4 rests on one BERT P test (p = 0.01) and participant 3 on none". Alternatively, state that the seven-metric family is the one the paper itself tests. Also note that P4 BERT F1 is starred at p = 0.05, which is not below 0.05.

3. **minor. The comparator lead is selective.**
   - Text at fault: "against 0.008 (3%) for the fMRI original<!--calc-->" (M06).
   - Evidence: BrainLLM v1 Table II gives BLM vs PBLM leads on all three datasets:
     - Pereira: 0.3333 vs 0.3249 (3%);
     - Huth: 0.1899 vs 0.1668 (+0.023, 14%);
     - Narratives: 0.1375 vs 0.1269 (+0.011, 8%).
   - The smallest lead is quoted, so the fNIRS leads look comparatively large. The next sentence rightly discounts them anyway.
   - Fix: "against 0.008 to 0.023 (3% to 14%) across the three fMRI datasets of the original<!--calc-->". Alternatively, say that Pereira's is chosen because the target follows its segmentation (Sec. 2.5.2).

4. **minor. The BrainLLM v1 title is wrong.**
   - Text at fault: ref [2] note "arXiv v1 title: \"Language generation from brain recordings\"".
   - Evidence: the arXiv abs pages and the v1 PDF title v1 and v2 "Language Generation from Human Brain Activities". "Language Generation from Brain Recordings" is the v3 title (25 Dec 2023).
   - Fix: "arXiv v1 title: \"Language generation from human brain activities\"". Mirror the fix in refs.json/.bib notes if present.

5. **minor. First-public date in the topic tables.**
   - Text at fault: the published candidate entries for arxiv-2408.05362 and arxiv-2408.05361 in both audits carry `"first_public": "2024-08"` (M06 audit lines ~130/145; M12 same). The review, extra.json, notes and plan use 2024-07.
   - Evidence: both arXiv abs pages say "Submitted on 25 Jul 2024" (v1). 2024-07 is right. The labels do not change either way, since the window 2024-01 to 2025-01 covers both months. The same published entry also labels the target's design "regression onto embedding", while this review screens it as "open-vocabulary text generation".
   - Fix: leave the published keys untouched (append-only). Add a slug-suffixed note giving first_public 2024-07 for both pids (arXiv v1 25 Jul 2024) and this review's design label for the target. That way the table and the review do not disagree silently.

6. **minor. `<!--calc-->` is used on an inference, and one comparison is left unmarked.**
   - Text at fault: "a decoder that recognised only the block would still beat a permutation drawn from other topics<!--calc-->" (M12). Also "That spread exceeds participant 3's brain lead and approaches participant 4's." (unmarked).
   - Evidence: the first is a reasoning claim, not arithmetic. It also asserts the permutation is "drawn from other topics", but the paper says only "another sentence randomly chosen in the same participant" (Fig. 3 caption), which can share a topic. The second compares 0.015/0.018 with 0.002/0.024, which is the review's own arithmetic.
   - Fix: reword the first as an inference without the marker: "...would still beat a permutation that mostly pairs sentences from other topics". Move `<!--calc-->` into the second sentence before its full stop.

7. **minor. LinkedIn wording.**
   - Text at fault: "the headline \"significant for three of four participants\"" and "first fNIRS decoder to generate open-vocabulary text".
   - Evidence: the quoted phrase does not appear in the paper; it reads "significant improvements in key metrics, such as BLEU-1 and BERT P scores, for three out of four participants". The second phrase carries the contradiction in finding 1 ("open-vocabulary is not shown" follows two paragraphs later).
   - Fix: quote exactly, or drop the quotation marks. Apply the finding-1 wording.

8. **minor. `n` is null where `matched` is set.**
   - Text at fault: slots.json M06 `"n": null, "matched": 7` and M12 `"n": null, "matched": 8`.
   - Evidence: the denominator 9 is stated only in the `field` string, so the table count has no machine-readable denominator.
   - Fix: set `"n": 9` for both, if the schema uses `n` as the denominator.

Findings: 8 (1 major, 7 minor).
