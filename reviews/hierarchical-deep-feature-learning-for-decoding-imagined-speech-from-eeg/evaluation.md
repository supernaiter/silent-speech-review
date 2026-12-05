# Evaluator: a language model separate from the writer

Review evaluated: "Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG" (Saha and Fels, AAAI-19 student abstract; arXiv 1904.04352). Date: 2026-12-05.

Checked against the target text, the read papers (Nguyen et al. 2017/2018, Panachakel and Ganesan 2021, Saha et al. ICASSP 2019, Saha et al. Interspeech 2019, Deng et al. 2010, Yoshimura et al. 2016, Min et al. 2016), Crossref records for every DOI, the published SPEAK YOUR MIND review, and the four reused topic tables against the published versions.

Confirmed without change: the dataset is Nguyen, Karavas and Artemiadis (15 healthy subjects, not KARA ONE); the six long-word participants are S2, S3, S6, S7, S9, S11 (Nguyen Table 2); 66.2 ± 4.8% is Nguyen's Table 2 long-word mean; the target's mean of 80.0%, the 13.8-point and 20.9% relative gain, the 1.7 to 26.4 point per-subject range and the implied kappa of about 0.60 (two classes, chance 50%, the same kappa definition as Nguyen and Panachakel Eq. 3) are arithmetically right and marked as inference; Panachakel and Ganesan's mean kappa 0.78 ± 0.01 (long words) and 0.78 ± 0.06 (vowels) under per-subject 10-fold cross-validation with a 15% inner validation split are quoted exactly; the 1-D versus 64×64 conflict is real (ICASSP §2.2 "per-channel 1-D covariance"; target Fig. 1 "64x64"); all nine DOIs resolve to the stated works; the four reused topic tables are append-only against the published versions, with the published tally and ledger_tally keys unchanged; all quotes in the body are exact.

Findings: 4 major, 8 minor.

## 1. Major: the M06 verdict rests on a paper known only from a later citation and its metadata, and it is not the "Zhang et al. 2018" the target cites

- Location: Verdict, sentence 2; M06 section, paragraph 3 ("Parallel convolutional and recurrent EEG branches were published in 2018 ... [3]"); Appendix M06 cnn-recurrent entry; Reference 3; verdict position; row expert_take_long; appended M06 cnn-recurrent table note.
- Evidence: Zhang D. et al., AAAI 2018 (cascade and parallel convolutional recurrent networks) has no wiki folder. The only support is one sentence in Singh and Gumaste (2019, a later paper): "proposed a combination of convolution and recurrent model". That sentence does not say "parallel", "motor intention" or "2018"; those come from the title and record. The open items in verification_status say the reference is described through its title and abstract metadata. Under the rules, a paper not read cannot carry a verdict. The target's own reference "Zhang et al. 2018" is a different work: Zhang X., Yao, Sheng, Kanhere, Gu and Zhang D., "Converting your thoughts to texts: Enabling brain typing via deep feature learning of EEG signals", IEEE PerCom 2018. The target cites it for the autoencoder dimensionality-reduction stage (p. 2, "This leads to further dimensionality reduction of the spatio-temporal encodings (Zhang et al. 2018)"). Readers will take [3] to be the paper the target cites.
- Fix: Remove [3] from the Verdict and from the M06 evidence. "Standard" still holds on the remaining grounds: the covariance input is Nguyen's descriptor and no stage is ablated. Name the PerCom 2018 paper in the Appendix among the priors in the target's reference list, as a cross-signal deep EEG feature-learning prior described through the target's citation and labelled as such. Credit the authors for attributing the autoencoder stage to it (p. 2). Keep the AAAI 2018 cascade paper only if it is read. Otherwise drop it from References, the bib, the row and the appended table note.

## 2. Major: "None of the 14 prior decoders ... runs a deep network" and "the narrow claim ... holds" contradict the published SPEAK YOUR MIND review and the read ICASSP paper

- Location: Verdict, sentence 2; M06 Usual approach; M06 paragraph 3 ("The narrow claim of a first deep-learning manifold ... holds against the 14 priors"); verdict short ("absent from 14 priors").
- Evidence: The published SPEAK YOUR MIND review (same setting, same window, same 14-study population) states in its M06 Usual approach that on KARA ONE the priors had already predicted the five binary categories "with a deep belief network" (Zhao and Rudzicz, ICASSP 2015) "and with neural networks" (Sun and Qin, arXiv 1612.05369, 2016-12). Its Appendix lists both as priors described through the target's citations. The read ICASSP 2019 paper [5] cites both as [18, 19] (§1, Table 3). Sun and Qin's arXiv abstract describes an "end-to-end neural network (NN) based EEG-speech (NES) modeling framework" that maps imagined EEG to phonemes with an RBM feature-learning layer. So deep imagined-speech EEG decoders existed before 2018-10, outside the 14 wiki studies. The 0 of 14 count is correct for the wiki population, but the prose reads it as absence from the field.
- Fix: Keep "0 of 14 (pattern match)" but tie it to the wiki population in the same sentence. Add Zhao and Rudzicz 2015 and Sun and Qin 2016 as earlier deep decoders, described through the [concurrent] ICASSP paper's citations and labelled, as in the published SPEAK YOUR MIND review. Change "holds against the 14 priors" to a narrower statement: the "first ... using deep learning techniques" claim (p. 1) survives only for one manifold over both words and vowels, because earlier deep decoders on KARA ONE targeted phonological categories. Adjust verdict short to "absent from the 14 wiki priors". The body is at 6,878 of 7,000 characters, so make these changes net-neutral, for example by shortening the M06 1-D/64×64 sentence.

## 3. Major: the first-public date and the window are set from arXiv, but the paper was presented at AAAI-19 in January–February 2019

- Location: bibliographic line ("first public April 2019"); Appendix shared setting ("target first public 2019-04; [concurrent] 2018-10 to 2019-10"); plan window; extra component_review date_basis; the four appended at_target_time entries.
- Evidence: The target is an AAAI-19 student abstract (copyright line "© 2019, Association for the Advancement of Artificial Intelligence"). AAAI-19 was held 27 January to 1 February 2019, and student abstracts were presented there. Before arXiv v1 (2019-04-08), the same group's ICASSP paper cited it as "to appear in AAAI, 2019. 2 pg abstract". The Crossref online date (2019-07-17) is later than both. Under the rule (first public date including preprints and proceedings), the earliest public appearance is 2019-01, not 2019-04. The corrected window is prior before 2018-07 and [concurrent] 2018-07 to 2019-07. Effect on the population: the concurrent list stays the same (Jahangiri and Sepulveda 2018-12, Dash et al. 2018-12, ICASSP and Interspeech arXiv 2019-04). Among the 14 priors, only the Rezazadeh Sereshkeh thesis lacks a month (2018). By the dating rule it is "date unresolved", yet date_unresolved is empty. The published SPEAK YOUR MIND review keeps it as prior only with a stated reason: it reproduces 2017 articles.
- Fix: Set first public to 2019-01 (AAAI-19 presentation), with arXiv 2019-04 as the first open text. Restate the window. Either list the thesis as date unresolved or give the same reason the published review gives for counting it as prior. Recheck that the counts (11/14, 10/14, 13/14, 1/14) are unchanged, and say so in the Appendix.

## 4. Major: process labels and banned wording in published text and JSON

- Location: body, M06 paragraph 3 ("(named by citation)"); Appendix shared setting ("DaSalla et al. 2009 (named by citation)"); Appendix M06 cnn-recurrent ("Cross-signal prior named by citation"); Reference 3 note ("named by citation"), and the same note in the bib, the references JSON and the review JSON; component_review note in the review JSON and extra ("Cross-signal prior named by citation"); appended at_target_time note in the published M06 cnn-recurrent table; verification_status open items ("not legible in the text layer"; "described through its title and abstract metadata").
- Evidence: Each of these is a process note on the banned list. The appended table entry will be published with the components table.
- Fix: Where a label is needed, use the house wording "described through the target's citation". Remove the parenthetical in the body, which also saves characters. Rewrite both verification_status items: the first is also factually wrong (see finding 5), and the second goes away once finding 1 is fixed.

## 5. Minor: all six Nguyen values match, not five

- Location: M12 paragraph 2 ("The Nguyen values in Table 1 for S2 to S9 (70.0, 64.3, 72.0, 64.5, 67.8) equal ..."); verification_status open item 1.
- Evidence: Nguyen et al. Table 1(c) (long words) reads S2 70.0 ± 7.8, S3 64.3 ± 6.6, S6 72.0 ± 0.6, S7 64.5 ± 5.5, S9 67.8 ± 6.8, S11 58.5 ± 7.4. The target's Table 1 Nguyen row is 70.0 64.3 72.0 64.5 67.8 58.5.
- Fix: "All six Nguyen values in Table 1 equal the 10-fold means of Nguyen et al.'s Table 1(c)". Add a notes entry for S11. Delete the open item.

## 6. Minor: the copying extends to Fig. 2, and the 80/20 ratio equals one Nguyen fold

- Location: M12 section, paragraph 2; Where the claims outrun the evidence, bullet 2.
- Evidence: Fig. 2 compares the proposed method with "Nguyen et al., Min et al., Dasalla et al., Log+LDA" on vowels (S4, S5, S8, S9, S11, S12, S13, S15) and short words (S1, S3, S5, S6, S8, S12). Nguyen et al. Table 3 compares the same four methods (Log + LDA, DaSalla et al., Min et al., Tangent + ELM) on the same subject sets, under their 10-fold cross-validation. Nguyen §5.2 also uses "80% (160 trials) ... for training and 20% (40 trials) for testing" for long words in each fold.
- Fix: Add one clause saying the Fig. 2 comparator set and subject lists are Nguyen's Table 3 (inference: comparator bars from Nguyen's cross-validation, not rerun). Note that the target's 80/20 ratio equals one Nguyen fold, so the protocol difference is one draw against ten, with the held-out part named validation. This sharpens the "comparison across partitions" point at little length cost.

## 7. Minor: say explicitly how the three-paper rule for "behind" is met

- Location: M12 section, final paragraph ("Deng et al. bound chance ... Yardstick: best comparable work. Verdict: behind.").
- Evidence: For the chance reference, three read comparable priors meet the condition: Deng et al. 2010 (binomial bound, n = 300, p = 1/3), Yoshimura et al. 2016 ("higher than chance level (33.3%)") and Nguyen et al. (kappa against chance on the same data). For repeated partitions, only two read priors meet it (Nguyen, Min, both 10-fold), plus the pattern-match count of 10 of 14 (upper bound). All four are offline closed-set imagined-speech EEG decoders, so they are comparable.
- Fix: Add one clause: "the rule is met on the chance reference by three read priors (Deng, Yoshimura, Nguyen); repeated partitions add Nguyen and Min".

## 8. Minor: the state-of-the-art lines omit conditions that decide the result, and Panachakel's own wording is quoted selectively

- Location: M06 State of the art; M12 State of the art; table rows M06 and M12.
- Evidence: Panachakel and Ganesan feed 64×64×3 MSC/MPC connectivity images to an ImageNet-pretrained ResNet50 with frozen layers (§III-D). They apply sliding-window augmentation to training data only, and report that it raises accuracy "by about 40%" on short-long words (Fig. 5 caption). Long words are two classes, so chance is 50%. Their §V also states "the accuracy for every subject is better than the best in the literature for every type of prompt". The review quotes only "comparable to the method developed by Saha and Fels", beside a computed 0.18 kappa gap, which reads as a contradiction.
- Fix: Add "two classes, chance 50%, ImageNet-pretrained ResNet50 on connectivity matrices, training-only window augmentation" to the M06 state-of-the-art line. Either report both of Panachakel's statements or drop the "comparable" clause.

## 9. Minor: "the lineage's only ablation is in the ICASSP paper" is inaccurate

- Location: M06 section, paragraph 3.
- Evidence: The [concurrent] Interspeech 2019 paper [9] repeats the ICASSP ablation in its Table 2 and names the full mixture "C-L-D: CNN+LSTM+DAE". Its Table 5 adds a token-level ablation on direct EEG covariance (CNN+LSTM 12.44 against CNN+LSTM+DAE 23.45, 10% pooled test). The ICASSP mixture also takes a 2-D cross-covariance input, unlike the per-channel input that ICASSP attributes to this paper (§2.2).
- Fix: "the lineage's ablations are in the [concurrent] ICASSP and Interspeech papers on KARA ONE, with a 2-D covariance input and a pooled shuffled split [5], [9]". The point stands that none isolates a stage under this paper's input and data.

## 10. Minor: the epoch-leakage bullet is speculation, not a claim outrunning evidence

- Location: Where the claims outrun the evidence, bullet 4.
- Evidence: The target never says it uses Nguyen's three overlapping 2-s epochs, and Nguyen partitions at the trial level ("160 trials ... 40 trials"). The bullet is marked as inference, but it is not tied to any statement the paper makes. The split-unit question is already asked under Questions for the authors (bullet 2).
- Fix: Delete the bullet (saves about 170 characters toward findings 2 and 6), or fold it into the existing question.

## 11. Minor: the setting boundary differs from the earlier entry in the same reused table

- Location: Appendix, shared setting; appended at_target_time entries.
- Evidence: The published M06 cnn-recurrent table's earlier entry (target 2021-10) uses "scalp-EEG imagined, covert or inner speech closed-set decoders", with intracranial recordings and MEG excluded. This review's population is "electrophysiological" and its 14 priors include intracranial studies (for example the ECoG word-pair and vowel/consonant decoders). This matches the published SPEAK YOUR MIND review, so it is defensible. The rules ask for one boundary, or an explicit justification of a different one.
- Fix: Add one Appendix sentence: the population follows the published SPEAK YOUR MIND boundary (EEG and intracranial). If possible, add the scalp-EEG-only counts at target time, so that both readings of the reused table are available.

## 12. Minor: row fields and verdict text are inconsistent with the review

- Location: row en fields; verdict position.
- Evidence: The row's en.mode, en.speaker and en.session are "Not stated", and en.task and en.vocabulary are empty. The paper states imagined speech, offline, with 3 vowels, 3 short words and 2 long words over 15 subjects. The verdict position says "the comparator's own descriptor" and "is therefore a comparison", while the body Verdict says "the baseline's own descriptor" and has no "therefore". Readers of the row see a different text.
- Fix: Fill task ("imagined-speech classification, vowels, short words, long words"), vocabulary ("3 vowels, 3 short words, 2 long words; 2–3 classes") and mode ("imagined, offline"). Leave speaker scope as not stated, consistent with M03. Copy the final body Verdict into the position after the fixes above.
