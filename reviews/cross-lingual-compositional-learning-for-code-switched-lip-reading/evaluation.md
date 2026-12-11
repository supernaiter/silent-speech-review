Evaluator: a language model separate from the writer

# Evaluation: cross-lingual-compositional-learning-for-code-switched-lip-reading

Sources checked: target text (wiki papers/doi-10.21437-interspeech.2026-1163/source/sc_text.txt, ISCA PDF sha256 619783f8...; it is the Interspeech 2026 article itself, no earlier preprint found); CSLR NeurIPS 2024 paper (proceedings PDF, Sec. 3.2, 3.3, 5.2, Tables 2-3, checklist 3(c)); M03 audit; notes.json; claims.md; Crossref records of all six DOIs; web searches for later or concurrent CSLR results and for an earlier preprint of the target.

Confirmed correct: 16.48 vs 37.54% MER and the 56% relative reduction; the 21.06-point gap; 12.00% MER for the 1:0 row and 4.48 points / 37% relative; 19.12% for 1:2; Chinese CER 67.03 -> 84.21% (26% relative) and LRS2 WER 58.71 -> 55.51 / 98.97 -> 55.51%; 1.62 and 1.36 points; CSLR's 85,560 clips, 62 speakers, 64,336/21,224 train/test files and 300 designed sentences (CSLR Sec. 3.2); LR-MoE CTC is the best CSLR baseline (CSLR Table 3 MER 37.54%; best in its Table 2 is 40.35%); the CSLR baselines use one fixed seed (CSLR checklist 3(c)). No later or concurrent CSLR result was found, so "new best" at publication and today holds. Concurrent labels are right (Kazakh AVSR published 2026-08; MTC-AVSR Interspeech 2026). All DOIs resolve to the stated titles. Body about 6,940 characters without calc markers.

## Findings

1. **Major: the M03 `ahead` rests on the wrong basis and contradicts the section's own reading.**
   Text: "The 21-point gap<!--calc--> far exceeds any run spread, so the component is ahead on result, but the sides are not label-matched".
   Evidence: rule (b) needs a matched task and condition; the review itself says the conditions are not matched (pretraining, unstated split), and two sentences later shows that the component (composition) raises CSLR MER from 12.00 to 16.48 (Table 2). A result that the component makes worse cannot earn `ahead on result` for that component. The `ahead` is defensible under rule (a), design: 0 of 35 prior studies compose mixed-language clips, with the deciding priors [5] and [6] (and CSLR [2]) read. No repetition across seeds or datasets exists (one CSLR evaluation, one run; CSLR test is multi-speaker), and the text does not say which form of repetition is relied on.
   Fix: "The component is ahead by design: none of the 35 earlier studies composes mixed-language clips (Appendix). It is not ahead on result: the 21-point lead over LR-MoE CTC is not matched in pretraining or split, and composition itself raises CSLR MER (Table 2). The design is shown once, on one benchmark and one run, across CSLR's test speakers." Keep the verdict `ahead`; update the slots.json note accordingly.

2. **Major: the backbone's pretraining data are misstated.**
   Text: "adapts, with rank-32 LoRA, a model pretrained on 540K English and 26K Chinese clips [3]" and "only the target adds a backbone pretrained on about 566K automatically labelled clips<!--calc-->".
   Evidence: Sec. 4.1: "Although the full MultiVSR training set contains 843K English and 41K Chinese YouTube video clips, only 540K English and 26K Chinese clips were publicly accessible and used in our experiments." The 540K/26K are the clips the target uses to compose CoCo-MultiVSR; the backbone is the released pretrained MultiVSR model [19] (Sec. 3.1, 3.3), trained by its authors on their full multilingual set. The 566K figure therefore understates the pretraining gap and assigns it to the wrong data.
   Fix: "adapts, with rank-32 LoRA, the released MultiVSR model [3], pretrained on that corpus's full multilingual training set (843K English and 41K Chinese clips among its languages, Sec. 4.1), and composes from the 540K English and 26K Chinese clips that were publicly accessible" and "only the target adds a backbone pretrained on MultiVSR's automatically labelled multilingual clips". Drop the 566K calc. Also fix the matching verification_status entry in the JSON.

3. **Major: the Table 1 vs Table 3 inconsistency is read on one metric only, which overstates its effect.**
   Text: "the shared row of Table 3 gives 17.85% WER on CSLR, Table 1 with shared adapters (Sec. 3.4) 16.23%. That 1.62-point disagreement exceeds the 1.36-point advantage over language-specific adapters (19.21%)".
   Evidence: Table 3 Shared 16.60/17.85/17.39 (CER/WER/MER), Multiple 19.73/19.21/19.49; Table 1 16.69/16.23/16.48. On MER the disagreement is 0.91 points<!--calc--> against a 2.10-point advantage<!--calc-->; on CER 0.09<!--calc--> against 3.13<!--calc-->. Only on WER does the disagreement exceed the advantage. The plan note says this "undoes the shared-adapter ... conclusions"; it undoes only the WER part of "consistently". Table 3 is also labelled "adapter architectures in the decoder", so the two rows may differ in configuration; the review's question already asks this.
   Fix: "the Table 1 and Table 3 shared rows disagree (WER 16.23 vs 17.85%, MER 16.48 vs 17.39%), and on WER the 1.62-point disagreement exceeds the 1.36-point advantage over language-specific adapters<!--calc-->; on MER and CER the advantage (2.10 and 3.13 points) exceeds the disagreement<!--calc-->, so the shared adapter's lead holds on those metrics but 'consistently' is not shown for WER without repeated runs."

4. **Minor: an inference is stated as fact, and the authors' own concession is not credited where it is used.**
   Text (Verdict, also `short`): "The gain comes from adapting a large pretrained multilingual lip reader [3], not from the composed clips the title names" / "carried by a pretrained multilingual backbone".
   Evidence: Table 2 isolates composition only. It does not separate pretraining from the other differences against the CTC baselines (autoregressive Transformer decoder, beam width 20, fully fine-tuned front end, Sec. 3.3, 4.2). The review itself asks for that control under "What the field needs next". The point that CSLR-only training is best on CSLR is the authors' own (Sec. 4.4: "Training only on CSLR achieves the best CSLR accuracy..."), credited only further down.
   Fix: "Table 2 shows the gain does not come from the composed clips, as the authors acknowledge (Sec. 4.4): on CSLR alone ... 12.00% MER ... We infer that the pretrained multilingual lip reader [3] carries it; no control separates pretraining from the decoder." In `short`: "most likely carried by a pretrained multilingual backbone".

5. **Minor: CSLR's composition is left out, and the boundary-cue inference relies on it.**
   Text: "CSLR's examples switch inside a sentence (Fig. 4)".
   Evidence: CSLR Sec. 3.2: "the proportion of independent Chinese, English, and Chinese-English code-switching samples is maintained at a 1:1:1 ratio", and CSLR Table 3 reports "monolingual and code-switching recognition". So two-thirds of the CSLR MER comes from monolingual clips, and composed clips (two whole clips of different duration, Sec. 3.2) also differ from CSLR's fixed 3-second clips in length. Fig. 4 shows only two code-switched outputs. The size and split discrepancy itself (5K/60 speakers vs 85,560/62/21,224) is verified correct.
   Fix: "a third of CSLR's clips switch inside a sentence; the rest are monolingual (CSLR Sec. 3.2)". Add clip length as a second unmatched cue in the inference sentence.

6. **Minor: the usual-approach count leaves out the closest prior, and two included studies fall outside the inclusion rule.**
   Text: "33 of 35 earlier ... decoders use utterances that are each in one language ...; 2 record mixed-language material".
   Evidence: the CSLR systems [2] (2024-12, prior, read in full) decode recorded intra-sentential Chinese-English and are the most direct prior, but they are placed outside the 35. MultiVSR [3] (prior, one language per utterance) is also left out. Among the 35, LipLearner (doi-10.1145-3544548.3581465: "command label (visual keyword spotting)... text-free labels") and Perception Point (arxiv-2110.06507: viseme classification) are not text decoders under the stated rule. The "0 composed" result does not change: a check of the included sources for concatenat/mixed-language/splic found only feature-level concatenation.
   Fix: either count [2] and [3] in the population (e.g., one language per utterance 33 of 36 and recorded mixed-language 3 of 36, after removing the two non-text decoders: recompute), or state in the body "of 35 in the collection, plus the CSLR systems [2], which record mixed-language sentences". Add concatenation and mixed-language synonyms to the M03 fulltext pattern and record the recall sample.

7. **Minor: wrong page range for the target.**
   Text: "*Proc. Interspeech 2026*, 2026, 2450-2454" (References, refs.json, .bib, JSON citation and fixed_version).
   Evidence: Crossref lists 2450-2455, and the PDF's reference list runs onto page 2455.
   Fix: 2450-2455 everywhere.

8. **Minor: errors in the JSON field values and a process note.**
   Text: en.vocabulary "Open vocabulary; CSLR built from 300 designed sentences"; verification_status "MultiVSR (Prajwal et al. 2025) is described from the target's account; its own paper was not part of this comparison."
   Evidence: a corpus built from 300 designed sentences is a closed sentence set, the opposite of open vocabulary; the review itself relies on that closed set (claims section). The second string is a note about the review's own process (banned in JSON), and the account it refers to was misread (Finding 2).
   Fix: vocabulary "Closed set: 300 designed code-switching sentences (CSLR); open-vocabulary MultiVSR and LRS2 tests". Delete the second verification_status entry, or replace it with a statement about the paper's gap ("MultiVSR pretraining data are described by the target only by citation").

Count: 8 findings (3 major, 5 minor).
