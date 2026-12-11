Evaluator: a language model separate from the writer

# Evaluation: Personalized Lip Reading (arxiv-2409.00986)

Sources checked: wiki source/text.txt (arXiv v2, 2025-01-01) and source/paper.pdf (Fig. 1 rendered); arXiv v1 PDF (2024-09-02, fetched to check the first-public wording); wiki texts of arxiv-2302.08102, arxiv-2302.05907, arxiv-2502.05758 and candidate speaker-adaptation papers; the M03 audit (design_labels, fulltext_check, known_item_recall); Crossref for all 9 DOIs. Gate: check_review.py gives 0 FAIL, 1 WARN (13 papers read besides the target; 7 of them are earlier reads of the topic table, so this WARN is acceptable), body 6,802 characters.

Confirmed correct: every Table 3 value (47.3, 42.5, 42.9, 42.8, 40.2, 40.0, 41.5, 44.7, 44.1, 39.6, 40.9; 0.6M, 0.1M, 11.2M, 170.1M, 181.3M, +0.7M, +4.7M, +0.04M); Table 4 at 5 minutes improves 18 of 20 speakers, not 19 (S7 41.9 to 43.9, S12 37.0 to 37.7); the 1-minute gain is 1.1 points (means 47.275 and 46.175 from the per-speaker rows), not 1.2; 0.74M/181.3M = 0.41%, not "less than 0.1%"; Table 5 values (rank 8/4/2: 38.6/38.9/38.4; baseline 42.2). Table 3 and Table 4 are the same in v1 and v2. All DOIs, volumes, pages and years in the reference list match Crossref. No banned wording before the Appendix. The prior Kim et al. 2022 padding [5] and Kim et al. 2023 prompt-tuning [4] papers are in the 9-study M03 denominator, and their design labels are right: frozen network, encoder-side prompts, LRW-ID and GRID only. Source [4] says itself that "there is no speaker-annotated VSR dataset obtained in the wild". I found no earlier or later English in-the-wild speaker-adaptation result, and no later VoxLRS-SA result, in the collection.

## Findings

1. **Major. The "first of its kind" standing rests on a boundary that only v2 states.**
   - Text at fault: verdict.json `standing.at_publication: "first of its kind"`, task "Speaker adaptation of an English sentence-level lip reader on in-the-wild video", and the bullet "The narrower 'in English' (Baselines for comparisons) holds."
   - Evidence: in the first public version (v1, 2024-09-02), the abstract says VoxLRS-SA "enables the validation of adaptation methods in wild, sentence-level lip reading for the first time". The Baselines section says "the first work to explore the effectiveness of the speaker-adaptive lip reading at the wild sentence level". Neither has a language qualifier, and v1 does not cite LIP-RTVE. "In English" and the LIP-RTVE sentence in Related Work appear only in v2 (2025-01-01). The rules require standing at first public on v1 terms. At v1 the claim conflicts with Gimeno-Gómez 2022/2023 [6], [2] (Spanish, WER) and Luo et al. 2023 [3] (Chinese, CER), and the review's own first sentence says this setting "was already reached".
   - Is the English boundary defensible? Only as a reason why the numbers cannot be compared: there is no shared dataset or language. It does not support calling the paper the first of its kind. The new English benchmark is a contribution as a dataset, not a result that stands first.
   - Fix:
     - Set `at_publication` to "no shared measure". Keep prior_best null and state in `basis` that earlier in-the-wild sentence-level speaker adaptation exists on other languages and datasets.
     - Replace the bullet with: "The first public version (arXiv v1, 2024-09) claimed this validation 'for the first time' with no language qualifier, after Spanish [6], [2] and Chinese [3] results; v2 (2025-01) added 'in English' and cited LIP-RTVE."
     - `short` can keep "first English in-the-wild speaker-adaptation benchmark", because that describes the dataset.

2. **Major. Fig. 1 is misread, and the "contradiction" is overstated.**
   - Text at fault: "Implementation details apply 'the LoRA configuration ... to the attention layers of the LLM' for language-level adaptation, as Fig. 1 draws". In the Verdict: "The paper also contradicts itself on what that step trains (input prompt in Table 3, LoRA on the LLM in the implementation details)".
   - Evidence: the rendered Fig. 1 marks the LLM as frozen (snowflake icon). LoRA appears only on the front-end Conv2d and on W_Q, W_K, W_V inside the Visual Encoder's back-end box. The language level shows only the "Speaker-Specific Input Prompt". The Method section ("input prompt tuning ... optimizes the input prompt") and the Fig. 1 caption also agree with Table 3. Only the one implementation-details sentence mentions LoRA in the LLM. That sentence plausibly gives the setup of the L LoRA comparison row (Table 3, +4.7M on the LLM). The text is ambiguous, not self-contradictory.
   - Fix: delete "as Fig. 1 draws". In the Verdict, write "leaves unclear whether the LLM-LoRA setting in the implementation details belongs to the method or to the L LoRA baseline". Keep the question for the authors. verification_status says Figs. 1-2 were read; correct the reading.

3. **Major. The M03 usual-approach statement fails for one of its own 9 studies.**
   - Text at fault: "All 9 earlier neural lip readers adapted with a target speaker's data adapt the visual encoder or the whole model", and the design label `decoder_or_language_side: false` for arxiv-2302.05907.
   - Evidence: LipLearner (arxiv-2302.05907, CHI 2023, in the denominator) keeps the pretrained encoder frozen and adapts per user "by only updating the liner classifier" on user-defined commands. That is output-side-only adaptation with the encoder frozen.
   - Effect on the verdict: this does not overturn "ahead" for the language-level prompt, because it is a closed-set classifier head, not a language model or open-vocabulary decoder. It does falsify the count sentence and the "language side alone 0" tally as currently defined.
   - Fix: "8 of 9 adapt the visual encoder or the whole model; 1 (LipLearner) retrains only a closed-set command classifier over a frozen encoder". Bound the ahead claim to "adapts a language model (open-vocabulary decoder) alone: 0 of 9". Update the slots.json note and the audit tally under the slug-suffixed key.

4. **Minor. The contribution 1 quote is cut, and the cut changes what it claims.**
   - Text at fault: "Contribution 1 claims the first speaker-adaptive method 'exploring its effectiveness in the wild sentence-level lip reading'".
   - Evidence: the full claim reads "this is the first speaker adaptive lip reading method leveraging multimodal information at vision and language levels and exploring its effectiveness in the wild sentence-level lip reading". It is a conjunction. Because no prior adapts at the language level, the Spanish and Chinese work does not refute it as written.
   - Fix: quote the claim in full, and aim the objection at the unqualified v1 abstract and Baselines claim (see 1).

5. **Minor. The Table 5 argument runs past its evidence.**
   - Text at fault: "LoRA placement and rank were compared on the test clips of speaker S1 (Table 5), where rank 2 (38.4%) beats the rank 8 used (38.6%); without held-out selection or spread, the lead over LoRA alone ... does not show that the method 'surpasses previous methods'."
   - Evidence:
     - The paper says only "tested on the S1 speaker". That these are test clips is an inference from the 42.2% baseline, which equals S1's test WER in Table 4. The review states it as fact.
     - The configuration used (Wc, Wq, Wk, Wv at rank 8) is not the best in Table 5 (38.5% for Wq, Wk, Wv; 38.4% for rank 2), so the table shows no gain from choosing on test data.
     - Table 5 appears only in the v2 appendix; v1 already reported Table 3 without it.
   - Fix: word the S1 test-clip point as an inference ("its 42.2% baseline matches S1's test WER"). Drop "without held-out selection". Rest the objection on the 1.0-point lead with no spread, which the M03 section already makes.

6. **Minor. The metric difference is misstated for LIP-RTVE.**
   - Text at fault: "differ in language, metric and starting point" (M03 State of the art), and "with different language, metric and starting point" (standing.basis).
   - Evidence: LIP-RTVE [2] reports WER, as this paper does. Only CAS-VSR-S68 [3] uses CER.
   - Fix: "differ in language, data and starting point (and in metric for CAS-VSR-S68)".

7. **Minor. A dating label is missing.**
   - Text at fault: Appendix, "Cited by the target and absent from the collection: He et al. 2024 (LoRA in the visual encoder)".
   - Evidence: He et al. 2024 appeared in ICASSP 2024 (proceedings March to April 2024), inside the review's own 2024-03 to 2025-03 window.
   - Fix: label it [concurrent]. Optionally note Zhang et al. 2025 (arXiv 2502.05758, target-speaker lipreading with speaker adaptation, Chinese ChatCLR) as [concurrent]. It does not change the English-only statement.

8. **Minor. Authors' own statements are not credited.**
   - Text at fault: "Its vision-level half, padding prompts plus LoRA, recombines the group's prompts [4] with LoRA".
   - Evidence: the authors present this themselves as combining "padding prompts (Kim, Kim, and Ro 2022) and LoRA (He et al. 2024) ... different from previous speaker adaptive lip reading methods solely relying on prompt or LoRA" (Introduction).
   - Fix: add "(as the authors state, Introduction)", so the recombination is credited to them and not presented as the review's finding.

9. **Minor. Pipeline wording appears in the JSON.**
   - Text at fault: the `verification_status.target_read` value "full text of arXiv v2 ..." in personalized-lip-reading-adapting-to-your-unique-lip-movements-with-vision-and-language.json and extra.json.
   - Evidence: "full text" is on the banned list for published JSON values.
   - Fix: "arXiv v2 (AAAI version with appendix), all sections, Tables 1-5 and Figs. 1-2; Tables 3 and 4 identical in v1". Also note that Table 5 and the Failure Cases section exist only in v2.

Count: 9 findings (3 major, 6 minor).
