# Evaluator: a language model separate from the writer

Review: open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification (body 6,977 / 7,000 characters; check_review.py 0 FAIL, 0 WARN on the current files).
Sources checked: wiki arxiv-2112.02690 text.txt (arXiv v3); released code copy in work/code/ (README.md, model_decoding.py, model_sentiment.py, eval_decoding.py); pmc-12770527-eegtotext text.txt (Jo et al. Tables 1-3, 5 and footnotes); arxiv-2603.03312 sc_text.txt (SemKey Tables 1-3, Appendix C); doi-10.1038-s41586-021-03506-2 sc_text.txt (Willett); arxiv-2009.04765 sc_text.txt (Brain2Word); doi-10.1038-s41593-020-0608-8 text.txt (Makin); arxiv-2312.10987 text.txt (Yin et al.); arXiv abs pages for the 2112.02690 version dates and the 2405.06459 v1 date; the work dir screen_map.py, audits, slots, extra.json.

Count: 0 critical, 8 major, 13 minor.

---

## 1. Major: the code location does not show test-time teacher forcing

- Location: M12 body ("the released forward pass passes the reference ids as labels (model_decoding.py:78-79)"); notes k2; M12 audit read_fulltext (target, model_decoding.py:78-79).
- Evidence: model_decoding.py:76-81 is the generic `forward()`, which training also uses. Passing `labels=` to BART there is normal training practice. It does not show how test text was produced. The archived main branch's eval_decoding.py has two test paths chosen by a `--tf` argument (lines 152-156): `model.generate(..., num_beams=5, do_sample=False, repetition_penalty=5.0)` when `teacher_forcing` is false (lines 65-75), and the forward pass plus argmax over the logits when it is true (lines 80-86). `BrainTranslator.generate()` (model_decoding.py:41-73) uses `generation_config`, `assistant_model` and `negative_prompt_ids`, which are 2023-era transformers arguments. The files read are therefore the revision made after the bug report, not the 2021 evaluation code, so code alone cannot show which path produced Tables 3 to 5. The finding itself holds on other evidence: Jo et al. say in the Table 1/2 footnotes that "w/tf denotes results obtained using teacher-forcing during evaluation as utilized in the original study" (notes j5); the README says the bug "causes an inaccurate assessment of the model's true capability" and points to arXiv 2405.06459 (k1); and the v3 footnote 1 adds the bug note (t12). For Table 6, model_sentiment.py:132-133 is direct evidence, because that is the pipeline's only path: forward with `target_ids_batch_converted`, then `logits2PredString` (top-1 argmax).
- Fix: In M12, replace "the released forward pass passes the reference ids as labels (model_decoding.py:78-79)" with "the authors' 2024 note concedes an evaluation bug, and Jo et al. identify the original evaluation as teacher-forced [3]; the released sentiment pipeline classifies the argmax of a forward pass given the reference ids (model_sentiment.py:132-133)". In notes k2 and the audit, cite eval_decoding.py:80-86 as the teacher-forced path, and state that the archived revision also has a beam-search path. Similar length.

## 2. Major: the authors' own concession reads as the reviewer's finding

- Location: Verdict, sentence 2; M12 body; "Where the claims outrun the evidence", first bullet.
- Evidence: The authors flagged the problem themselves. The v3 footnote 1 (2024-01-08) reads "There is an unintentional bug in the original evaluation code which makes the results in the paper not as expected". The README update (6/29/2024) says the bug "causes an inaccurate assessment of the model's true capability", thanks Yang and Jo et al., points to arXiv 2405.06459, and archives the repository (k1). The Verdict states the teacher forcing as the review's own finding, and M12 gives the footnote only as an afterthought. The rules say to credit the authors' caveats and not present them as the reviewer's findings.
- Fix: In Verdict sentence 2, write "test text was scored with the reference tokens fed to the decoder, an evaluation bug the authors acknowledged in 2024 [3]" and cite [3] in that sentence (it now cites only [2]). In M12, move the footnote quote ahead of the code evidence. This is about +45 characters; see the cuts at the end.

## 3. Major: the sentence-disjoint count is wrong, and Willett 2021 also tested on unseen sentences

- Location: M12 body ("The sentence-disjoint split is matched by 1 of 22 priors (Appendix)"); Appendix M12 ("test on sentences absent from training 1 (confirmed)").
- Evidence: Willett et al. (read; sc_text.txt, Results and Fig. 2 legend): "each day containing 4 evaluation blocks of 7–10 sentences that the RNN was never trained on (thus ensuring that the RNN could not have overfit to those sentences)". Fig. 2b: "decode readily understandable text on sentences it was never trained on". Together with Brain2Char (b3, b4), at least 2 of 22 priors test on sentences absent from training. Willett also refutes the target's Appendix C claim (t11) that "no Sequence-To-Sequence generation on unseen sentences has been explored".
- Fix: Change the M12 body to "2 of 22 priors ([7], [8])" and the Appendix to "test on sentences absent from training 2 (confirmed: Brain2Char, Willett et al.)". Add a notes entry for the Willett quote. In M08, the refutation can cite [7] and [8] together ("character decoders tested on sentences absent from training [7], [8]").

## 4. Major: the sentence-disjoint split may not be disjoint once tasks are pooled

- Location: Verdict, last sentence ("The sentence-disjoint split (Sec. 4.1) is a real strength"); M12 body.
- Evidence: Sec. 4.1 splits "each reading task's data into train, development, test (80%,10%,10%) by unique sentences". The split is made within each task. The best row (Table 3) pools SR v1.0, NR v1.0 and NR v2.0, and another row adds TSR v1.0. ZuCo repeats stimulus sentences across paradigms and datasets. SemKey (Appendix C, Data split) says "Recognizing the benchmark's intentional text overlap across different subjects, reading paradigms, and source datasets, we first aggregated all such overlapping samples exclusively into the training set". Yin et al. 2023 (arXiv 2312.10987, [later], in the wiki) re-evaluated EEG2Text (Wang and Ji) on ZuCo and report text-stimulus leakage under the cross-subject splits in use (Table 2: TSLR 13.07% for random signal splitting, 12.88% for per-story splitting). Per-task splitting therefore does not guarantee that a test sentence of NR v2.0 is absent from the training part of NR v1.0 or TSR v1.0 (inference). The overlap count for the target's exact split is not established here.
- Fix: Ask the reader one question: does the target's per-task split leave cross-task duplicates of test sentences in training (Yin et al. Sec. 3 and Table 2; ZuCo 2.0 sentence provenance)? Until that is settled, replace "is a real strength" with "is sentence-disjoint only within each task; ZuCo repeats sentences across tasks [5], so pooled training can contain test sentences (inference)". Add a question for the authors: "How many test sentences of the pooled model appear in another task's training set?" Similar length if the Verdict clause is shortened.

## 5. Major: "all trained only on brain data" contradicts the notes

- Location: M06 Usual approach ("15 of 22 ... used a CTC decoder (8 ...) or a closed-set classifier (7), all trained only on brain data"); table M06 field "Brain-only decoder"; audit usual_approach design "decoder trained only on brain data".
- Evidence: notes b5 (Brain2Char): "CTC is incorporated with a 4 gram language model as the text decoder network". Notes c4 (Krishna et al. 2020): "beam search decoder and an external 4-gram language model, known as shallow fusion". The screen entry for arxiv-2002.03851 reads "CTC with external LM". Willett uses a 50,000-word bigram model (h1), and Moses et al. 2019 use context priors. Several members of the "brain-only" 15 use n-gram LMs trained on text. The contrast the review needs is "no pretrained neural language model", not "brain data only".
- Fix: Write "15 of 22 ... used a CTC decoder (8 ...) or a closed-set classifier (7), trained from scratch with at most an n-gram language model ([7], [9])". Change the table field to "Decoder from scratch (n-gram LM at most)". About +20 characters.

## 6. Major: the M08 usual approach rests on an inconsistent closed/open split

- Location: M08 Usual approach ("11 of 22 priors emit a closed set (utterance classes 7, phones 2, training-lexicon words 2)"); table M08 "Closed output set (confirmed 11)"; Appendix M08.
- Evidence: The review counts characters as an open output set ([4], [7], [8]) but counts phone sequences as closed. Phone or phoneme sequences (Moses et al. 2016, phoneme likelihoods with a phoneme n-gram; arxiv-1912.05869, continuous phone recognition) are no more closed than characters, unless the decoding is constrained to a closed lexicon or sentence set. If phones count as open, closed sets fall to 9 of 22, below half, and closed output is no longer the usual approach. Even as written, 11 of 22 is exactly half, not a majority. The audit records `n_confirmed: 1` (only Makin read), yet slots.json labels the count "confirmed".
- Fix: State the rule for phones. If the phone decoders searched a closed lexicon or sentence set (true for Herff et al.'s dictionary), say so and keep them closed with that reason. Otherwise recount: closed 9, open-capable 13 (Krishna 8 mixed, phones 2, characters 2, GPT-2 1). Then call the usual approach "no majority: closed classes 9, sub-word sequences 13" and keep the verdict standard, since open sets had precedent either way. Fix the tier as in finding 7.

## 7. Major: the "confirmed" tier is applied to screened counts

- Location: slots.json M06, M08 and M12 `matched_tier: "confirmed (22 prior studies screened)"`; table cells "(confirmed 15)", "(confirmed 11)", "(confirmed 22)"; Appendix M12 "22 (by decoder class; 4 autoregressive decoders confirmed)".
- Evidence: The audits record `n_confirmed` 6 (M06), 1 (M08) and 4 (M12). The other studies were classified from ledger or title text during screening, and the M12 count of 22 is inferred "by decoder class". The brief requires table counts to be design counts in the stated tier, and in the glossary "confirmed" means verified against the source.
- Fix: Use a separate screening label in slots.json, for example "screened (22 prior studies; 6 read)". Or keep "confirmed" only for the read counts and put the screened totals in the Appendix. In the M12 Appendix, write "22 of 22 by decoder class (screened); 4 read".

## 8. Major: Brain2Word is not a comparable autoregressive yardstick for "behind"

- Location: M12 body ("Behind (Appendix): 4 earlier autoregressive decoders, all read, decoded from their own predictions"); M12 audit usual_approach pids (Makin, Krishna 2019, Krishna 2020, Brain2Word).
- Evidence: The M12 audit's `read_fulltext` has no Brain2Word entry. Its passages were read for M06 and M08 only, and they say that decoded fMRI words "guide language generation with the GPT-2 model" (w1, w2). The brain-decoded output there is a 180-concept classifier. GPT-2's free generation is a demonstration and is not scored as test text against reference sentences on the target's metric, so it is not the same yardstick. The rule is still met by three read priors that decode text from their own predictions: Makin (m1), Krishna et al. 2019 (r1, beam search) and Krishna et al. 2020 (c4, beam search). The body does not name these three or the yardstick, which the rules require ("say explicitly how the rule is met").
- Fix: Write "Behind on the best comparable work: three earlier text decoders, all read ([2], [4], [9]), decoded from their own predictions, and [2] added a noise control." This is about the same length. In the Appendix, change "4 comparable autoregressive priors" to 3.

## 9. Minor: Suppes et al. 1999 is named as a prior but not counted

- Location: Appendix ("One prior study lies outside the ledger pattern (Suppes et al. 1999, EEG closed-set sentence classification)"); known-item recall 0.89 (missed: Suppes et al. 1999).
- Evidence: pmc-23179-invariance ("Invariance between subjects of brain wave representations of language", PNAS 1999, doi 10.1073/pnas.96.22.12953) is in the wiki. Its ledger describes "prototype classification of which sentence/word was heard". It meets the inclusion rule: a heard-language, closed-set sentence decoder, first public 1999. The Appendix calls it a prior but leaves it out of the 22, so the population is inconsistent. pmc-25146-brainwave (1997, words) is correctly excluded as an isolated-unit decoder.
- Fix: Count 23 priors (closed-set classification 8; M06 usual 16 of 23; M08 closed 12 of 23; M12 23 of 23). Alternatively, state an exclusion reason that the rule supports. Update the slot counts and the Appendix together. No body-length change.

## 10. Minor: the M06 design counts sum to 23, not 22

- Location: Appendix M06 ("CTC sequence decoder 8, closed-set classification 7, phone or phoneme models with Viterbi search 3, attention encoder-decoder trained from scratch 3, recurrent character classifier 1, pretrained language model steered by decoded words 1").
- Evidence: 8 + 7 + 3 + 3 + 1 + 1 = 23. Krishna et al. 2019 (arxiv-1908.05743) reports both CTC and attention models, so it appears in two classes: the screen's Krishna 8 = 7 CTC + 1 Transformer, and the attention 3 = Makin, Krishna 2019 and Krishna 2020.
- Fix: Add "(Krishna et al. 2019 in both CTC and attention)" to the Appendix.

## 11. Minor: the SemKey comparisons omit a scoring condition and an identity that would strengthen them

- Location: M06 State of the art ("its BLEU-1 of 21.30 is below the 22.01 of a model with chance retrieval"); M12 State of the art ("an earlier model stays at 2.04% on both").
- Evidence: In SemKey, BLEU-1 21.30 against 22.01 is scored with augmented references (MTV). Table 2 gives standard scoring as 8.98 (SemKey) against 11.90 (prior model). The "Prior Model (w/o TF) [41, 5, 26]" row includes reference [41], which is Wang and Ji 2022, the target itself (SemKey reference list). That row is a second, independent re-evaluation of the target's model family without teacher forcing: retrieval exactly at chance (50.00/25.00/10.00/4.17) and identical content recall for real EEG and noise (2.04%). It supports the central claim beyond Jo et al.
- Fix: In M06, write "below the 22.01 (augmented-reference BLEU) of the target's own model family without teacher forcing, which retrieves at chance [5]". In M12, write "the target's model family without teacher forcing stays at 2.04% on both [5]". About +40 characters.

## 12. Minor: the Jo et al. numbers come from a reproduction on its own split

- Location: Verdict ("the same model on the paper's best task combination scores BLEU-1 11.6 with EEG and 11.8 with random numbers"); M06 ("a rerun gives 41.2 ...").
- Evidence: The numbers are correct (Jo et al. Table 2: BART EEG/EEG 11.6 ± 0.7; Random/Random 11.8 ± 0.7, also Random/EEG 11.8; BART w/tf EEG/EEG 41.2 ± 1.1; the target reports 40.1 in Table 3). Jo et al. retrained the model on a different split: SR v1.0 has 3,609 training samples in Jo et al. Table 5 (notes j9) against 3,391 in target Table 2. The random condition is "trained and tested" on standard-normal numbers. Jo et al. report no significant EEG/random difference (Table 1 footnote, paired bootstrap). First public date: arXiv 2405.06459 v1, 10 May 2024, so [later] is correct.
- Fix: In the Verdict, write "a reproduction of the same model (own split) scores ... 11.8 when trained and tested on random numbers [3]". About +25 characters.

## 13. Minor: Table 6 is described as having a "random decoder"

- Location: "Where the claims outrun the evidence", sentiment bullet ("with a random decoder recall is 33.3 (Table 6), chance for three classes (inference)").
- Evidence: The Table 6 row is "w/o pretrained + CLSBART", a decoder trained without pretrained weights, not a random one. Its values (precision 10.0, recall 33.3, accuracy 30.0) match the neutral share of 30.0 (Table 7 ground truth) exactly, which means it labels every sentence neutral (inference). That is a sharper point than "chance".
- Fix: Write "the pipeline with a decoder trained from scratch labels every sentence neutral (precision 10.0, recall 33.3, accuracy 30.0 = neutral share; Tables 6-7; inference)". This is the same length if "chance for three classes" is dropped.

## 14. Minor: Tables 4 and 5 are both called examples

- Location: M08 body ("The open-output examples (Tables 4, 5) are teacher-forced").
- Evidence: Table 4 holds the decoding examples. Table 5 holds named-entity type matching scores (LCS and multiset).
- Fix: Write "The examples (Table 4) and entity scores (Table 5) are teacher-forced".

## 15. Minor: the GPT-2 part of the open-vocabulary refutation is weak

- Location: Verdict ("the first-open-vocabulary claim fails against character and GPT-2 decoders"); M08 Usual approach ("GPT-2's 50,257 tokens [6]").
- Evidence: In Brain2Word, the brain-decoded output is one of 180 concepts. GPT-2's open vocabulary sits only on the language-model side (w1-w3). The refutation stands on Brain2Char (characters, sentences absent from training, b3-b4) and Willett (characters, sentences never trained on; see finding 3).
- Fix: In the Verdict, write "fails against character decoders tested on unseen sentences [7], [8]". This saves about 10 characters. Keep Brain2Word in M08 as GPT-2 steering, not as an open decoder.

## 16. Minor: the M08 state-of-the-art cell lacks its metric and repeats M12

- Location: Table M08 SOTA "2.71% vs 0.04% noise, 2026"; M08 State of the art.
- Evidence: The cell does not name the metric (content recall), the chance level or the conditions, and the same number serves as the M12 state of the art. The rules require each state-of-the-art line to give a result on that slot's own step, with its conditions.
- Fix: Change the cell to "Content recall 2.71% (noise 0.04%), no TF, 2026". In M08, tie it to output content: "recovers 2.71% of reference content words without teacher forcing (0.04% on noise) [5]".

## 17. Minor: the year of Jo et al. in Reference 3

- Location: References 3 ("Scientific Reports, 2025, 16, 350"); bib entry.
- Evidence: The wiki text front matter (pmc-12770527-eegtotext) reads "front 16 2026", so volume 16 is the 2026 volume, article 350. The DOI 10.1038/s41598-025-29587-x is correct. The article was published online in late 2025.
- Fix: Write "Scientific Reports, 2026, 16, 350". Keep the arXiv 2405.06459 link, and keep the [later] label based on the 2024-05 first public date.

## 18. Minor: process narration in the published References

- Location: Reference 1 ("Read as arXiv v3 (2024-01-08), which adds a note on an evaluation-code bug; released code read.").
- Evidence: "Read as" and "released code read" describe what was read, which the rules forbid. The fact about v3 is useful. The arXiv history confirms v1 on 2021-12-05, v2 on 2021-12-23 and v3 on 2024-01-08.
- Fix: Write "Target. arXiv v3 (2024-01-08) adds the authors' note on an evaluation-code bug." Reference 10 ("outside the wiki; described through the target citation") follows the labelling rule and can stay.

## 19. Minor: process wording in verification_status (extra.json and <slug>.json)

- Location: extra.json and the row `verification_status.open_items` ("The released repository is archived and its history could not be listed ..."; "taken from the target repository README").
- Evidence: This is process narration ("could not be listed") in a published JSON field, and the brief asked for this to be flagged. The open item is real (see finding 1) and can be stated as data.
- Fix: Write "Code: archived main branch, fetched 2026-12-02 (sha256 in component_review.code); this revision has both teacher-forced and beam-search test paths; the evaluation mode of the paper tables rests on the authors' 2024 note and Jo et al. (Tables 1-2 footnotes)." Drop the README sourcing sentence, because the arXiv id of Jo et al. is on the paper itself.

## 20. Minor: the eye-tracking requirement is stated, not "unstated"

- Location: "Where the claims outrun the evidence" ("Word boundaries come from eye-tracking fixations (Appendix B), an unstated use-time requirement").
- Evidence: Appendix B and the Fig. 1 caption state the gaze synchronization. What the paper does not discuss is that any use would need an eye tracker.
- Fix: Write "a use-time eye-tracker requirement the paper does not discuss". Same length.

## 21. Minor: typo in verdict.json position

- Location: verdict.json and <slug>.verdict.json `position` ("noise-controlled test of Makin et al..").
- Fix: Remove the double period (in the Markdown the citation link follows, so only the JSON is affected).

---

## Checked and correct (no action)

- Jo et al. Table 2 values (11.6, 11.3, 11.8, 41.2), the footnote quote "as utilized in the original study", the Table 3 example ("’s a a bad good movie, but it is it bad bad. one." for EEG and Random w/tf), and the "at least three times higher" quote. The target's Table 3 gives 40.1 and 24.7 (w/o pretrained weights). The 72% relative drop (41.2 to 11.6) is correct.
- SemKey Table 1 (21.30; 29.56 at 10-way, chance 10.00; 22.01), Table 3 (2.71%/0.04%; 2.04%/2.04%), the seven seeds with t-tests (Appendix A), and the unique-sentence split (Appendix C). arXiv 2603, so [later] is correct.
- Makin: test-time feedback of the predicted word, the Gaussian-noise retrain control, and 50 sentences with about 250 words (MOCHA-1).
- Brain2Word: GPT-2 frozen and steered by adjusting next-token scores (w1-w3). The wording "re-weighted GPT-2's next-token scores toward decoded fMRI words" is fair, and the claim that none of the 22 priors fine-tunes a pretrained language model as its decoder holds in the population. A title and ledger search of the wiki up to 2021 found no counterexample (Gauthier and Levy 2019 and Sun et al. 2020 are not in the wiki and decode to embeddings, not text). M06 "standard" for a new design whose benefit is shown only under teacher forcing fits the rule ("difference not supported well enough").
- Target quotes t3, t5, t9, t12, t15-t28: present (line breaks aside). Table 6 (55.6, 15.4, 77.4) and Table 7 (19.3/54.4/26.3; 37.5/30.0/32.5) match. The seed is 312 (Appendix A). Test subjects appear in training (Sec. 4.1, Table 2 caption).
- DOIs and arXiv ids for references 1-10 resolve to the stated works. arXiv 2112.02690 v1 is dated 2021-12-05, so a first public date of 2021-12 is correct.
- No Japanese and no model names in the md or JSON files. "inherited" appears only as a key in plan.json, which is not published. No "unscreened" or "redrawn" wording.

## Length budget (body 6,977 of 7,000)

The fixes add about 130 characters (findings 2, 5, 11, 12). Suggested cuts that keep every claim:
- M08 Usual approach: drop "such as Makin's 50 sentences with about 250 unique words [[2]](#ref-2)" (about -60). [2] is still cited earlier.
- Verdict: the change in finding 15 (about -10).
- M12 body: drop "(Section 3.1, 4.2, Appendix A)" after "The text does not state how test output is generated", because notes u1 already holds the locations (about -32).
- "Where the claims outrun": drop the last bullet ("The authors concede that most fine-grained entities are not reconstructed (Sec. 4.2)"), or merge it into the M08 body (about -85).
