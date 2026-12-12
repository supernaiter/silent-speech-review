Evaluator: a language model separate from the writer

# Evaluation: decoding-eeg-brain-activity-for-multi-modal-natural-language-processing

Target: Hollenstein et al., Front. Hum. Neurosci. 15:659410 (2021), arXiv:2102.08655v1 (2021-02-17). Wiki pid pmc8314009_eegnlp (journal text from Europe PMC JATS; arXiv v1 PDF text in the aux src folder). Comparators checked: Hollenstein et al. 2019 (arXiv:1904.02682), Muttenthaler et al. 2020 (arXiv:2006.05113), Ren and Xiong 2021 (CogAlign, ACL 2021), Han et al. 2023 (Findings EMNLP 2023, arXiv:2208.06348).

Checks that passed: `check_review.py` gives 0 FAIL, 0 WARN, body 6,956 characters. English only. No pipeline words before the Appendix. `short` has no slot codes. All 5 DOIs and arXiv ids match their titles (Crossref for the target and Han 2023; ACL Anthology for CogAlign; arXiv first pages for the rest). Prior/concurrent/later labels are right: Muttenthaler 2020-06 is more than 6 months before 2021-02, so prior; CogAlign 2021-06 is concurrent; Han 2022-08 is later. The following values match the sources: 0.723 (journal and v1 Table 8), 0.710 (Table 5/8 baseline), 60.3 / 57.2 (2019 Table 1, ternary), 0.913 / 0.915 (Table 4 BERT), 0.731 (v1 Tables 6 and 9) and 0.623 (journal Tables 6 and 9), 0.707 (journal Table 9), the eye-tracking counterexample (0.388 vs 0.368; 0.513 vs 0.509, Table 5), 62.81 (CogAlign Table 2, EEG sentiment), Han 0.816 / 0.784 / 0.748 (Han Table 1, word level), and the 2019 quote "the first application leveraging EEG data to improve NLP tasks". "Five folds" is supported: the paper selects hyper-parameters "across all five-folds". linkedin.txt ends with https://nao-ki-mura.com/r/linkedin/reviews/decoding-eeg-brain-activity-for-multi-modal-natural-language-processing, which is correct.

## Findings

1. **major. The M06 verdict `standard` contradicts the review's own count and the verdict rule.**
   Text at fault: "Neither earlier system fuses EEG at a hidden layer (0 of 2, Appendix), but the paper adopts late fusion from other modality pairs (Sec. 2.3) without running the 2019 input concatenation (Sec. 2.3.3), while the text encoders also changed, so no result isolates the fusion point. ... Verdict: standard."
   Evidence: within the declared population, 0 of 2 earlier systems use the design, and both deciding priors were read. Under rule (a) in SKILL.md that is `ahead` by design. The checklist says "`ahead` by design or first demonstration is never withheld because of [concurrent] work, a single participant or a missing ablation". The review withholds it for exactly that reason, a missing concatenation ablation. The alternative is `standard` because the design already existed. That needs a precedent inside the boundary. The rules say "published reviews count precedents from any signal when deciding novelty — follow that, or justify a narrower boundary explicitly". The Appendix excludes eye-tracking systems without justifying the narrower boundary, and it names no physiological-signal + text system that fuses at a hidden layer. Mishra et al., ACL 2017, "Learning Cognitive Features from Gaze Data for Sentiment and Sarcasm Classification using Convolutional Neural Network" (doi:10.18653/v1/P17-1035) is a likely candidate: separate text and gaze CNN components merged before the classifier, for sentence sentiment. The target does not cite it. Note that the "Mishra et al., 2017" the target does cite is the CoNLL 2016 feature-concatenation paper.
   Fix: choose one of two routes. (a) Widen the boundary to any reading signal (eye tracking included). Read Mishra et al. 2017 at its architecture section. If it fuses at a hidden layer, name it as the deciding prior and keep `standard` with that reason. (b) Keep the EEG-only boundary and rate M06 `ahead` by design (0 of 2). Then state the missing concatenation ablation and the encoder change as separate findings in the same section. Do not keep 0 of 2 together with `standard` justified by an ablation gap.

2. **major. The M12 section uses the wrong evidence for the conclusion it says it undoes, and misses the direct contradiction.**
   Text at fault: "there the best EEG band (0.915) is level with noise (0.913, Table 4), which undoes the claim that BERT models improve with EEG "across all settings" (Sec. 4.3)." The same tie is repeated in the Verdict ("not against the noise input that matches it for binary sentiment with BERT (0.913 vs 0.915, Table 4)").
   Evidence:
   - Sec. 4.3 claims improvement over the text baseline: "In combination with the EEG data, these embeddings achieve improvements across all settings, including the full EEG broadband data as well as all individual and combined frequency bands." A noise row that also improves does not falsify that sentence. It only weakens the attribution to EEG content.
   - The paper's own tables do falsify it. In Table 5 (ternary, recurrent, BERT, baseline 0.710), θ is 0.704, α 0.707 and γ 0.697. In Table 9 (relation, convolutional, BERT, baseline 0.623), θ+α+β+γ is 0.584.
   - The noise tie holds only for the recurrent model. In Table 7 (binary, convolutional, BERT), noise is 0.883, below the 0.893 baseline, and EEG full is 0.926. In Table 8, noise is 0.684, below the 0.710 baseline.

   So the noise argument removes the EEG attribution in one of six BERT task×architecture cells, not "across all settings".
   Fix:
   - In the "claims outrun" list, add: "Sec. 4.3 says BERT models improve with EEG 'across all settings, including ... all individual and combined frequency bands', but three bands fall below the 0.710 text baseline in Table 5 (0.704, 0.707, 0.697) and the combined bands fall to 0.584 against 0.623 in Table 9."
   - Narrow the noise sentence to: "for binary sentiment with the recurrent EEG network and BERT, the best EEG band (0.915) is level with noise (0.913, Table 4), so the EEG gain in that cell is not distinguished from regularisation by added input; with the convolutional network EEG full (0.926) clears noise (0.883, Table 7)."
   - Keep M12 as a section only if it names a conclusion the noise control undoes. The attribution of the Table 4 binary BERT gain to EEG content qualifies. "Across all settings" does not.
   - Apply the same narrowing in the Verdict sentence.

3. **minor. The relation-detection revision is described as a baseline-only change, but the EEG rows also rose.**
   Text at fault: "The text-only BERT baseline changed from 0.731 (arXiv v1) to 0.623 (journal Tables 6 and 9) while the noise (0.625) and eye-tracking (0.644) rows stayed the same ... The +7% (Sec. 4.3) rests on this unexplained revision."
   Evidence:
   - The noise and eye-tracking rows stayed the same only in the BERT column of Table 6.
   - In Table 9, eye tracking with BERT moved from 0.577 (v1) to 0.593 (journal), and the GloVe baseline moved from 0.573 to 0.539.
   - The best BERT EEG value rose from 0.677 to 0.696 (recurrent, Table 6) and from 0.588 to 0.707 (convolutional, Table 9). The convolutional EEG BERT rows in v1 were all 0.564–0.588.

   So the +7% comes from a lower baseline and higher EEG values together. The v1 quotation is also truncated. The full clause is "it was not possible to achieve any improvements unless the task complexity is substantially reduced" (v1 Sec. 4.6). The rules require claims to be quoted in full.
   Fix: "Between arXiv v1 and the journal the relation-detection tables were re-run: the BERT text-only baseline fell from 0.731 to 0.623 while the best BERT EEG model rose from 0.677 to 0.696 (recurrent) and from 0.588 to 0.707 (convolutional); in v1 no EEG model reached the baseline and the authors concluded 'it was not possible to achieve any improvements unless the task complexity is substantially reduced'." Add the v1 values to notes.json.

4. **minor. Han et al. 2023 is not a like-for-like "today" comparator, and its listing of the target is partly wrong.**
   Text at fault: Verdict "today Han et al. report 0.816 [3] [later]"; M06 state of the art "list the paper's model at 0.723 ... 9.3 points higher<!--calc-->"; the table cell "Ternary ZuCo sentiment, text + EEG: 0.816 F1".
   Evidence: Han et al. differ from the target in four ways (App. C.3):
   - class oversampling;
   - frozen BERT features averaged over the last four layers, against fine-tuned BERT in the target;
   - one 80/10/10 split with no repeated runs or spread. The target uses an 80/20 split and five seeds.
   - Han also reports EEG-only 0.784 above text-only 0.748, which no other ZuCo sentiment work shows.

   Han's Table 1 row "RNN-Multimodal (Hollenstein et al., 2021) 0.728 0.717 0.714" is the target's eye-tracking row in Table 5, not an EEG row; the best recurrent EEG value is 0.717. Its relation rows (0.650, 0.668) are the EEG-full rows, not the best (0.707, 0.696). "9.3%" is Han's own claim (abstract), not the reviewer's arithmetic.
   Fix: credit the 9.3 to Han rather than marking it as the reviewer's calculation. Add to the Verdict: "under a different split with class oversampling, so not a matched measure either". Put the protocol in the state-of-the-art cell ("80/10/10, oversampled, frozen BERT features"). Add one sentence that Han lists the target's eye-tracking row as its recurrent EEG model and its EEG-full relation rows rather than the best values.

5. **minor. CogAlign is called a matched-protocol comparison when it is not.**
   Text at fault: Appendix "[[5]] ([concurrent], matched-protocol comparison)". The M06 sentence also compares CogAlign's 62.81 with the target's 0.520.
   Evidence: CogAlign uses 10-fold cross-validation for sentiment (5-fold for relation extraction), GloVe and the 2019 features (Sec. 5.2). The target uses one 80/20 split with five seeds. notes.json labels the CogAlign entry "EEG only", but Table 2 is text + EEG.
   Fix: replace "matched-protocol comparison" with "same sentences and labels, 10-fold cross-validation". Add "(10-fold cross-validation)" to the M06 sentence. Correct the notes.json label.

6. **minor. The priority finding misses the target's sharpest sentence and does not address a charitable reading.**
   Text at fault: "The claim to study EEG augmentation of NLP "for the first time" (Sec. 1.2) is contradicted by the 2019 paper on the same tasks."
   Evidence: Sec. 1.1 of the target says "However, EEG has not yet been leveraged for higher-level semantic tasks such as sentiment analysis or relation detection." In the same paragraph it cites Muttenthaler et al. 2020, who used EEG for relation classification. It cites Hollenstein et al. 2019a twice (Secs. 2.1.3.2 and 2.1.4.2) but never for its EEG results. The "first time" sentence could be read as "first to decode EEG with a dedicated network" (Sec. 1.1, "this avenue has not yet been explored"). The Sec. 1.1 sentence rules out that reading.
   Fix: quote the Sec. 1.1 sentence in the Priority bullet. Note that the target cites both earlier EEG sentiment/relation systems elsewhere. Keep the Verdict sentence.

7. **minor. The M12 usual-approach line credits the target with an eye-tracking comparison that the 2019 paper already had, and the noise-control novelty has no verdict reasoning.**
   Text at fault: "The paper adds noise and eye-tracking inputs in the same architecture (Sec. 2.3.2), beyond that practice." and "Verdict: standard; the noise row exceeds earlier practice."
   Evidence: 2019 Table 1 reports gaze and gaze+EEG rows beside EEG. Only the random-noise input is new against the 2 priors. Muttenthaler 2020 has no noise or shuffled control. A control used by 0 of 2 priors, called "beyond practice" but rated `standard`, needs a stated reason.
   Fix: write "The paper adds a random-noise input in the same architecture (Sec. 2.3.2); the 2019 system already compared EEG with gaze." Then either rate the control `ahead` by design (0 of 2, both read) with the significance-test gap as a separate finding, or say plainly why it stays `standard`. One acceptable reason: noise is reported but left outside the test, so it decides no conclusion.

8. **minor. `short` and linkedin.txt overstate the missing noise comparison and drop the architecture qualifier.**
   Text at fault: short "gains untested against noise"; linkedin "The EEG gains were tested against text alone, never against the random-noise input, and noise matches EEG for binary sentiment with BERT (0.913 vs 0.915)."
   Evidence: the paper compares EEG with noise descriptively in Sec. 4.2 and in Tables 4–9. What is missing is a significance test against noise (Sec. 3). The tie holds only with the recurrent EEG network (see finding 2).
   Fix: short "...gains not significance-tested against the noise input." In linkedin: "were significance-tested against text alone, not against the random-noise input, and with the recurrent EEG network noise matches EEG for binary sentiment with BERT (0.913 vs 0.915)."

9. **minor. The "usual approach" count describes the 2019 system by one of its three integration methods.**
   Text at fault: M06 "Hollenstein et al. (2019) append reader-averaged EEG to the word embeddings (Sec. 4.2)" and Appendix "input concatenation 1 of 2; training-time attention supervision 1 of 2".
   Evidence: the 2019 paper tests three ways of adding EEG. It concatenates features at the input (Secs. 4–5). It aggregates a type-level lexicon that needs no test-time recording (Sec. 5.1). It predicts EEG frequency bands as auxiliary tasks in multi-task learning (Sec. 6). With a population of 2, the design count changes if the 2019 paper is counted as multi-design.
   Fix: write "input concatenation 1 of 2 (the 2019 paper also tests a type-level lexicon and EEG as auxiliary multi-task targets); hidden-layer fusion 0 of 2" in the Appendix, and use one clause in M06.

Count: 9 findings (2 major, 7 minor).
