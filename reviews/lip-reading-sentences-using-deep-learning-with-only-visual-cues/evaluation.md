# Evaluator: a language model separate from the writer

Review: "Lip Reading Sentences Using Deep Learning With Only Visual Cues" (Fenghour, Chen, Guo, Xiao, IEEE Access 8, 2020, doi:10.1109/ACCESS.2020.3040906; date of publication 26 November 2020, first public 2020-11).
Date: 2026-12-06.

Summary: 22 findings: 0 high, 6 medium, 16 low. The body is at 6,985 of 7,000 characters, so each fix below names a cut of similar length where it adds text.

## Checks that hold

- Version: the target text is the IEEE Access article itself (first page: received 9 November 2020, published 26 November 2020, DOI 10.1109/ACCESS.2020.3040906). The two wiki entries are the same article.
- Window: prior before 2020-05, [concurrent] 2020-05 to 2021-05, [later] after 2021-05, correct for a 2020-11 target.
- Exclusions: 108 + 19 + 6 + 3 + 2 = 138, and the per-period exclusions also sum to 138 (56 prior, 9 [concurrent], 59 [later], 14 date unresolved). 626 − 138 = 488 = 93 + 15 + 378 + 2. See finding 3 for how the published text shows this.
- M08: 25 of 93 prior decoders name viseme units, and 0 of the 12 prior LRS2 decoders do. M06: 33 of 93 name CTC or an encoder-decoder, and LSVSR is the only prior decoder with a unit-to-word stage. M07: 0 of 93 name a pre-trained LM. All four are pattern-match mention counts and are labelled that way in the Appendix.
- M07 "standard" rather than "ahead" follows the rule. The absence holds (0 of 93, and the deciding priors Deep Lip Reading and LSVSR were read), but the effect is shown only once: one LRS2 result, no LM ablation, no seeds. See finding 6 for how the text states this.
- The Table 6 header reads "Validation Samples" above 1243. Section IV states "45839 sentences for training and 1243 sentences for testing", and no validation split is named. The γ = 1 row of Table 7 (VER 4.6, WER 35.4, SAR 33.4) is identical to Table 6, so the "validation set" of Table 7 is the 1,243 test sentences. The validation VER curve in Fig. 11 levels near the test VER.
- Gains: 50.0 − 35.4 = 14.6 points (29.2% relative), and 48.3 − 35.4 = 12.9 points (26.7% relative). "15% lower" (Abstract) matches "a reduction of almost 15% compared to the 50%" (§IV), so the authors' 15% is in absolute points.
- 48.3% is not cited by the target: its reference list has no entry for Deep Audio-Visual Speech Recognition.
- The front end and encoder are the weights of [8] (§III-D: "The trained network used in [8] has been applied in this work"; §III-E, reason 3). The target reports no run without GPT.
- Converter [concurrent]: Table 4 of arXiv 2012.07528 gives LRS2, 1,243 sentences, 18.0% WER in Scenario 1 (word boundaries known) and 48.3% in Scenario 2. This matches the body of that paper. Its abstract swaps the two scenario labels, but that does not affect the review.
- "Lexicon-free" appears in the Abstract and §V. Every candidate word is a CMU dictionary entry (§III-F).
- Lighting: 35.4 → 41.5 is +6.1 points (17% relative), and 50.8 → 53.9 is +3.1 points (6% relative). Both are read correctly from Table 7.
- Word accuracy is 64.6% in §IV and 65.5% in §V.
- References [38] (GPU kernels for block-sparse weights) and [40] (Treiman et al., vowel spelling) are misnumbered. See finding 9 for the other misnumbered references.
- State of the art: USR 2.0 gives 12.6% LRS2 V WER with no external LM, 656 labelled and 2,649 unlabelled hours (Table 8; ICLR 2026, authors Haliassos, Mira, Petridis). Auto-AVSR lists CM-aux at 32.9% with no extra data, 223 h (Table 3). Auto-AVSR's own result is 14.6% with 3,448 h, 5,000 SentencePiece units and a Transformer LM. USR gives 16.0% without and 15.4% with an LM (223 labelled and 1,759 unlabelled hours; Table 6). [later] labels are correct. These values agree with the published Auto-AVSR and LSVSR reviews, which use USR 2.0 as the current reference.
- Thangthai et al. (speaker independent, CD-DNN, Eigenlips): visemes 44.60% unit and 19.15% word accuracy; phonemes 31.10% and 42.97%. These match Tables 3–4 and do not conflict with the published review of that paper (M08 standard there too).
- Quotes checked against the sources and exact: "Validation Samples"; "the viseme-to-word conversion would need to be optimised" (§IV); "arbitrary" (§III-F); "the validation loss started to become saturated"; "the validation set"; "the testing set"; "words that have not presented in the training phase" (§I); "generally robust ... like that"; "largest expectation"; LSVSR's "the lexicon (phoneme to word mapping) and language model" (Sec. 4).
- DOIs are correct: 10.1109/ACCESS.2020.3040906, 10.21437/Interspeech.2018-1943, 10.1109/TPAMI.2018.2889052, 10.1109/ICASSP49357.2023.10096889.
- The four reused topic tables (M06, M07, M08, M12) are append-only against origin/main. Every published key is unchanged, the new read entries are appended at the end of the read list, and the five new keys carry this review's slug.
- No banned wording, process notes, model names or CJK characters were found in the review, compact text, claim table, JSON fields, plan, reference notes or appended table entries.

## Findings

### 1. Same-group prior viseme-to-word converter missing (medium)
- Location: M06, the "Usual approach" line ("one names a separate unit-to-word stage (Appendix): LSVSR"). Also the Appendix M06 entry ("unit-to-word stage 1").
- Evidence: §II of the target says: "There is one paper about an LSTM that takes visemes as an input and predicts the words that were spoken by individuals from a limited dataset with some satisfactory results [26], though the individual visemes were already known." Reference [26] is Fenghour, Chen and Xiao, "Decoder-encoder LSTM for lip reading", ICSIE 2019, pp. 162–166. It is a distinct earlier design from the same group: a viseme-to-word stage fed known visemes. The rules count same-group earlier designs as priors and require that priors missing from the ledger be named from the target's reference list, with a label. The wiki does not hold this paper, which is why the pattern count of 1 misses it.
- Fix: in the M06 Usual approach sentence, add after LSVSR: "and, outside the ledger, the authors' own 2019 LSTM that maps known visemes to words (ref. [26] of the target, prior, same group)". Keep the ledger count at 1 and name the extra prior separately. Pay for it by cutting "cited in §II," and shortening the LSVSR quote clause.

### 2. The authors' "no prior viseme-sequence sentence decoder" claim is unchallenged (medium)
- Location: "Where the claims outrun the evidence" (absent); M08 paragraph.
- Evidence: §II says: "To the best of our knowledge, there is no lip reading sentences system that has decoded entire sequences of visemes". The same paragraph files [25] (Thangthai et al.) under work "classifying individual segmented visemes in the form of images or groups of image frames". But [25], which the review cites as [6], decodes TCD-TIMIT sentences with 13 viseme units through a dictionary and LM (Table 3 word accuracy 19.15% speaker independent). The Appendix counts 25 prior decoders naming viseme units (pattern match). The review uses [6] only for the unit-versus-word split and never tests the novelty claim the paper makes.
- Fix: add one bullet to "Where the claims outrun the evidence": "§II says no sentence system had decoded viseme sequences, yet [6], which the paper cites as segmented-viseme work, decodes TCD-TIMIT sentences with 13 viseme units; 25 of 93 prior decoders name viseme units (pattern match, Appendix)." Pay for it by cutting the M08 sentence "No phoneme or character head runs on the same encoder, so the claims of §I are untested." The needs-next M08 bullet already carries that point.

### 3. Population arithmetic cannot be followed from the published Appendix (medium)
- Location: Appendix, population sentence; population field of the review JSON.
- Evidence: the text goes from "633 unique studies" through "versions merged ... non-decoders removed ... (108 + 19 + 6 + 3 + 2 = 138) ... target excluded" to 93 + 15 + 378 + 2 = 488. But 633 − 138 = 495. The missing step (633 to 626 after merging seven further versions by real title, with the target removed) appears nowhere in the review or the JSON, so a reader cannot reconcile the 7-study gap. It is also unclear whether the target is subtracted before or after 626; if after, the total would be 487.
- Fix: write "633 unique studies, 626 after version merging and removal of the target; minus 138 non-decoders (...) = 488: 93 prior, ...". Put the same chain in the population field. This adds about 40 characters to the Appendix, which does not count toward the body limit.

### 4. M06 usual approach leaves out the plurality design, and the verdict reason is not stated (medium)
- Location: M06, the "Usual approach" line and "Verdict: standard"; the 13-components table, M06 row.
- Evidence: the same dated tally gives HMM 79 of 93 prior decoders, against CTC or encoder-decoder 33. The published topic table's own usual approach also names HMMs before the target. The review reports only 33 and omits HMM 79. The tier label is also missing from that line (finding 16). The target matches neither design: it uses a framewise transformer viseme classifier with no CTC and no autoregressive decoder (§III-E), then a separate word stage. Its two-stage layout matches 1 of 93 (LSVSR), so "standard" cannot rest on matching the usual approach. It rests on the second rule branch, "the difference is not supported well enough to call", because there is no comparison against a one-stage head on the same encoder.
- Fix: "Of the 93 prior decoders, 79 name HMMs and 33 CTC or an attention encoder-decoder (pattern match, Appendix); ...". End the section with: "Verdict: standard; a two-stage layout has LSVSR as prior and no one-stage control on the same encoder." To stay within budget, drop "(inference)" and shorten the 18.0% sentence to "the word stage alone costs 18.0% WER (inference)".

### 5. M08 state of the art is not today's best on the same step (medium)
- Location: M08, the "State of the art" line; the 13-components table, M08 row (14.6% WER, subwords [5]).
- Evidence: USR 2.0 [4] decodes "a 1,000-token SentencePiece" vocabulary (Sec. 4 of [4]) to 12.6% LRS2 V WER (Table 8), better than Auto-AVSR's 14.6% with 5,000 subwords. The review uses 12.6% as today's best in the Verdict, M06 and M12, so M08 gives a second "best" value for the same benchmark.
- Fix: "**State of the art:** USR 2.0 (2026) [4] [later] decodes 1,000 subword units to 12.6% LRS2 WER, no external LM (Table 8)." In the M08 table cell use "12.6% WER, subwords [@haliassos2026usr2]". Add a reader notes entry for the 1,000-token sentence. Auto-AVSR [5] stays cited in M12. This is about the same length.

### 6. M07 does not say which part of the "ahead" rule fails (low)
- Location: M07 section, "Verdict: standard."
- Evidence: the rules ask the review to say how the verdict rule is met. The section shows the absence (0 of 93) and the missing ablation, but never says that "ahead" fails only on repetition.
- Fix: "Verdict: standard: no prior decoder names a pre-trained LM (Appendix), but a single LRS2 result without an LM ablation is not repetition." Pay for it by cutting the LSVSR and Deep Lip Reading numbers sentence to one clause (see finding 8).

### 7. "Only [8] [concurrent] repeats the pre-trained LM" is unscoped (low)
- Location: M07, first evidence sentence.
- Evidence: "only" needs a tier and the Appendix in the same sentence. The tally has 1 of 15 [concurrent] decoders and 78 [later] pattern matches, so "only" holds just within the [concurrent] window. [8] is also the same group's converter, not an independent repetition.
- Fix: "Of 15 [concurrent] decoders, only the same group's [8] names a pre-trained LM (pattern match, Appendix)."

### 8. Deep Lip Reading 58.0% versus 50.0% also includes beam search (low)
- Location: M07, "Deep Lip Reading 58.0% greedy and 50.0% with its LM on LRS2 (Table 1 of each)".
- Evidence: the caption of Table 1 in [2] says "Greedy denotes decoding without beam search". The T2 column adds both beam search and the external LM, so the 8-point drop is not the LM's effect alone.
- Fix: "Deep Lip Reading 58.0% greedy and 50.0% with beam search and its LM". Or drop this half and keep only LSVSR's 53.6% versus 40.9%, which isolates the LM (V2P-NoLM keeps a dictionary). Dropping it also gives back the characters needed for finding 6.

### 9. Misnumbered references are wider than 38 and 40 (low)
- Location: "Where the claims outrun the evidence", Inconsistencies bullet.
- Evidence: the beam width of 50 is "like in [27]", but [27] is Bengio et al., curriculum learning. The finite-state transducer and viseme conventions cite [30], which is Botev et al., complementary sum sampling. Frame removal cites [37], Dolan and Brockett on paraphrases. Levenshtein [21] is dated 1996 instead of 1966.
- Fix: "references 27, 30, 37, 38 and 40 point to unrelated works (§II, §III-C to §III-F)". This is about the same length.

### 10. The 48.3% comparison does not state its conditions (low)
- Location: M12 "Usual approach" and "Against 48.3% the gain is 12.9 points (27% relative)"; Verdict "the better prior 48.3%".
- Evidence: TM-seq2seq [3] reaches 48.3% with an external LM, beam width 35 and test-time augmentation. Its networks "are first trained on the frozen features of the pre-train sets from MV-LRS, LRS2-BBC and LRS3-TED" (Sec. 5), which is 1,391 h in Auto-AVSR Table 3. The reused baseline weights were trained without LRS3. The authors' own rerun of [8] on the same 1,243 sentences gives 50.8% (Table 7, γ = 1), not the 50.0% they cite. That rerun is the closest like-for-like figure.
- Fix: in M12, write "48.3% with an external LM and LRS3 pre-training [3] (Table 2)". Optionally add "the authors' own rerun of [2] gives 50.8% (Table 7)". To pay for it, cut "Video data match the reused baseline weights (MV-LRS and LRS2, Sec. 3.2 of [2]); the LM does not."

### 11. "With LRS2 labels only (223 h)" mislabels the 32.9% condition (medium)
- Location: M12, the "State of the art" line.
- Evidence: in Auto-AVSR Table 3, 32.9% is CM-aux, a cited row and not Auto-AVSR's own result. It has no extra data at all, labelled or unlabelled. USR [9] also uses only the 223 LRS2 labelled hours, plus 1,759 unlabelled hours, and reaches 15.4% (Table 6). "LRS2 labels only" therefore describes 15.4% as well, and the gap 32.9 versus 12.6 mixes the effect of unlabelled data with the effect of labels.
- Fix: "with no data beyond LRS2 (223 h), CM-aux reaches 32.9% (Table 3 of [5])".

### 12. "Contradicted" for lighting is stronger than the evidence section (low)
- Location: Verdict, "and lighting robustness by Table 7"; M13 note.
- Evidence: the evidence bullet says the claim "overstates parity". In absolute terms the system stays below the baseline's WER at every γ in Table 7 (41.5 versus 53.9 at 0.5, 40.5 versus 51.4 at 1.5). Only the relative degradation is larger.
- Fix: "and parity in lighting robustness by Table 7". Optionally note in the bullet that absolute WER stays lower at every γ.

### 13. The authors' own beam-search caveat and recommendation are not credited (low)
- Location: "What the field needs next", M07 bullet; M07 section.
- Evidence: §IV says the ground-truth words "are not included within the top 50 results" and "A large beam with would invariably result in a greater conversion rate". §V asks for "different global optimisation methods". The review credits only "arbitrary".
- Fix: in the M07 bullet, write "at several beam widths, as the authors propose (§IV, §V)".

### 14. Author order of reference 8 (low)
- Location: References, item 8; the BibTeX and reference JSON entries.
- Evidence: the first page of arXiv 2012.07528 lists Souheil Fenghour, Daqing Chen, Perry Xiao, Kun Guo. The target's own [44] lists "S. Fenghour, D. Chen, P. Xiao, and K. Guo". The review gives Fenghour, Chen, Guo, Xiao.
- Fix: reorder to Fenghour, S., Chen, D., Xiao, P., Guo, K.

### 15. Location of the authors' conversion caveat in the notes and claim table (low)
- Location: notes entry t23 and claim-table rows 9 and 21 (Location column says "Sec. V").
- Evidence: the sentence "To further reduce the error rate, the viseme-to-word conversion would need to be optimised" is at the end of §IV, before Section V. The review text correctly cites §IV.
- Fix: set the loc of t23 to Sec. IV, p. 215527–215528, and regenerate the claim table.

### 16. Count tier missing in two body sentences (low)
- Location: Verdict ("an LM none of the 93 prior decoders names (Appendix)") and the M06 Usual approach ("33 of the 93 prior decoders ... (Appendix)").
- Evidence: every count must name its tier. Both counts are pattern-match mention counts.
- Fix: write "(pattern match, Appendix)" in both places.

### 17. Same-group [later] follow-up not considered; if used, label it [later] (low)
- Location: M07 evidence.
- Evidence: Fenghour et al., "An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading", Sensors 21(23):7890, doi:10.3390/s21237890, published 26 November 2021, is [later], not [concurrent], by the window. It replaces the GPT converter and says the GPT-based iterator is "highly susceptible to the presence of incorrectly classified visemes". This is the same group's own later concession on the M07 design. Citing it is optional within the character budget. If it is cited, it must carry [later] and cannot count as a prior or a missed citation.
- Fix: optional. If budget allows, add one clause to M07: "the same group later replaced GPT, finding it 'highly susceptible to the presence of incorrectly classified visemes' [n] [later]".

### 18. Thangthai's 13 visemes are a different map (low)
- Location: M08, "On TCD-TIMIT, speaker independent, 13 visemes gave higher unit accuracy ...".
- Evidence: the published review of [6] identifies its units as 13 Neti visemes. The target uses Lee and Yook's 13 (§II, §III-E). Read side by side, "13 visemes" implies the same set.
- Fix: write "13 Neti visemes".

### 19. Second [concurrent] unit-to-word decoder unnamed (low)
- Location: Appendix, M06 entry ("[concurrent]: unit-to-word stage 2 ([8] and one other)").
- Evidence: the other decoder is arXiv 2104.04784, "Lip reading using external viseme decoding" (2021-04, a different group). The same study is one of the two [concurrent] LRS2 viseme-unit decoders in M08.
- Fix: name it by its arXiv id in the Appendix (the Appendix is outside the body limit), or say "one other group's".

### 20. M12 verdict does not say why the selection confound is not "behind" (low)
- Location: M12, "Verdict: standard"; the 13-components table, M11 and M12 rows.
- Evidence: the Verdict calls test-set selection "the strongest confound", yet M12 stays standard without saying why. The rule for "behind" needs at least 3 earlier comparable papers that select on a separate split, with the best of them read. Only [3] is read for that point: it selects beam widths on held-out LRS2 train-val data (Sec. 5.4).
- Fix: add to M12: "Verdict: standard; only [3] among the read priors is shown to select on held-out LRS2 data, short of the three that 'behind' needs." Or tally the prior LRS2 decoders that name a validation split.

### 21. Absence boundary for the pre-trained LM (low)
- Location: Verdict and M07 ("none names GPT, BERT or a pre-trained LM").
- Evidence: published reviews count precedents from any signal when deciding novelty. The 0 of 93 covers only the lip-reading sentence population. The verdict is standard, so this is not decisive, but the boundary should be stated.
- Fix: keep the scoped phrase "prior lip-reading decoders" explicit, or add one sentence to the Appendix stating that the boundary is the lip-reading population.

### 22. Appendix ledger counts for M08 and M12 refer to the published topic patterns, not the population used (low)
- Location: Appendix, M08 ("Ledger: 3,268 ... 139 pattern match") and M12 ("6,960 ... 127").
- Evidence: both topics are classified over the 633-study M06 population, but the ledger line gives the published topics' own pattern counts. A reader may take 139 or 127 as the denominator.
- Fix: add "(published topic pattern; this review classifies the population above)" to each, in the Appendix only.

## Body budget

Findings 1, 2, 4, 5 and 6 add text. These cuts pay for them: drop "cited in §II," in M06; drop "No phoneme or character head runs on the same encoder, so the claims of §I are untested." in M08 (the M08 needs-next bullet carries it); drop the Deep Lip Reading half of the M07 LM-effect sentence (finding 8); drop "Video data match the reused baseline weights (MV-LRS and LRS2, Sec. 3.2 of [2]); the LM does not." in M12. Together these free about 330 characters.
