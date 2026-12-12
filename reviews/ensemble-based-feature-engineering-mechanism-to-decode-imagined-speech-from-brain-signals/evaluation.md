Evaluator: a language model separate from the writer

# Evaluation: ensemble-based-feature-engineering-mechanism-to-decode-imagined-speech-from-brain-signals

Sources checked: the target's source text (wiki doi-10.1016-j.imu.2024.101491, ScienceDirect OA HTML, sha256 e9b9f7d5...), the competition review (pmc-9354666-bcicomp Sec. 2.3.4-2.3.5), Lee et al. 2020 (arxiv-2012.03632), Lee et al. 2021 (TNSRE), Rahimipour Anaraki et al. 2020 (arxiv-2008.07660 Sec. III), Rekrut et al. 2025 (pmc-12263900-elecred), later Track 3 papers in the wiki (pmc-11595501-hybriddl, arxiv-2607.03844, zenodo-22807204-mdrg), the three audits, notes.json, slots.json, verdict.json. DOIs checked: ESWA 2016 (Torres-García), Frontiers Neuroergonomics 2025 (Rekrut), Sci Rep 2019 (Salari) match Crossref; EPFL thesis 7740 resolves via DataCite to Martin. The target's code repository could not be opened from this session.

## Points the caller asked about

- (1) Standing. 82.6% is correctly sourced: pmc-9354666-bcicomp Sec. 2.3.5, "a classification accuracy of 82.6% represented the best performance" (second place 75.5%), on the competition test trials. No later result in the wiki beats it on those trials: the hybrid 3D-CNN/BiLSTM paper reaches 77.8% on word pairs only; the CNN-SNN paper's 80.13% is on the released validation trials ("As the labels for the test set are not available"); MDRG is near 30%. A web search found nothing higher. "No shared measure" is the right label. Wording problems remain (finding 4).
- (2) M12 `behind`. Weak on two counts: the leakage is stated as fact, but the paper does not say which trials the folds use (finding 1); and the three comparators are only partly comparable (finding 2).
- (3) M05 precedents. Rahimipour Anaraki 2020 holds: Sec. III-D says "iterate over the ranked list ... calculate the resulting classification accuracies"; the best top-n is returned per classifier. Its tasks, though, are mostly speech mode, not content. Torres-García 2016 has no source text and was not read (finding 6).
- (4) M03 `not reported`. This holds from the text: Secs. 2.1, 2.2.5 and 3.4 do not give the subject scope of the folds. The public code was read only as far as its README (finding 11).

## Findings

1. **major**: M12 leakage is asserted beyond what the paper states.
   - Text at fault: "The 72% is therefore a post-selection figure, which undoes the Table 4 comparison"; "The 3.4-point drop from selection run to cross-validation shows part of that optimism"; Verdict: "were chosen on accuracy before the 10-fold estimate ... while earlier channel-selecting decoders kept selection inside each training fold".
   - Evidence: the paper never says which trials enter the 10 folds. The review asks exactly this in its own first Question. Selection on "validation data" is stated only for the classifier (Sec. 4). Suppose band, channels and PCA size were chosen on the 750 validation trials and the folds run over the 4,500 training trials: then nothing was selected on the trials that are scored. The fixed choice would carry only a mild bias, not leakage. The 3.4-point gap (75.2% in Table 2 vs 71.8% in Table 5) compares two different evaluation splits; reading it as "optimism" is the reviewer's inference.
   - Fix: say that selection is made once, outside the folds, on trials the paper does not identify. Word the optimism point as an inference. Either keep `behind` only on "selection not nested in the folds", or set the separation to `not reported` and raise it as a finding. The failed Table 4 comparison already follows from the mismatched trial sets, so cite that reason instead.

2. **major**: the M12 `behind` comparators do not meet "3 comparable earlier works" in the target's setting, and a read counterexample is ignored.
   - Text at fault: "these three read earlier decoders nest selection" [7] [10] [8].
   - Evidence:
     - Salari et al. 2019 classifies overt articulator movements from ECoG. That is not speech decoding.
     - The quote recorded for Yoshimura et al. 2016 ("train high-dimensional classifiers without need for advance dimension reduction") shows embedded sparse regression. It does not show a channel search nested in folds.
     - Only Martin 2017 (ECoG, inner-loop CV) clearly qualifies.
     - The fourth "kept off" study is not named.
     - The closest scalp-EEG speech-imagery channel-selection work this review read, Rahimipour Anaraki 2020, chooses top-n channels on its 30% test split (Sec. III-C/D). That is selection on scored data, in the target's own setting.
   - Fix: name three or more speech decoders (preferably scalp EEG) with selection nested in folds, with the best one read. Otherwise downgrade M12 to `standard` or `not reported` and keep the point as a finding. Also mention the Rahimipour design in this section.

3. **major**: a non sequitur in the Verdict.
   - Text at fault: "The 19 channels score 75.2% in the selection run (Table 2) but 71.80% under cross-validation, against 71.50% for all 64 (Table 5), so the claimed 18-point lead (Abstract) does not hold."
   - Evidence: the channel figures say nothing about the 18% lead. That lead is the mean of 12.5 and 23.9 points over studies scored on other trial sets (Table 4). It fails for that reason, which the "claims outrun" section gives correctly.
   - Fix: split the sentence. Keep "19 channels match all 64 (71.80% vs 71.50%, Table 5)". Then say the 18% lead compares results on different trial sets.

4. **minor**: the standing sentence does cross-protocol arithmetic while it declares no shared measure.
   - Text at fault: "sits above the two figures ... and 10.6 points below the 82.6%"; "so the Conclusion's record claim for 73% (Sec. 5) fails".
   - Evidence: rules.txt says "Don't compare numbers across different metrics or protocols as if like-for-like."
   - Fix: drop the subtraction. State that the paper scores none of the three trial sets, and that the only figure on the competition's own test trials is 82.6% [4]. Change "fails" to "is unsupported".

5. **minor**: the M05 denominator is mislabelled.
   - Text at fault: "44 of the 46 earlier imagined-speech EEG decoders with text".
   - Evidence: in the audit's prior_time_tally, the 46 with text include the target itself and works up to 2024-10 (concurrent): 44 + Rahimipour + the target. The usual_approach for that tally gives "44 of 46" with the target in the population.
   - Fix: write "44 of 45 earlier or concurrent studies with text (the target excluded)" or restate the population. Do the same in the slots cell "(44)".

6. **minor**: the M05 `standard` verdict partly rests on an unread prior, and the read prior is only loosely in scope.
   - Text at fault: "a fuzzy multi-objective selection the paper cites (Sec. 1) [5] and top-n channels of filter rankings chosen by SVM or kNN accuracy [6]".
   - Evidence: Torres-García 2016 has no source text and no read entry. Rahimipour Anaraki's datasets are PLT (covert speech vs perception), KARA ONE used as vocalized vs imagined, and a 4-channel vowel set (Table I). Only the last decodes content, and it has 4 channels. The inclusion rule asks for "imagined, covert or inner speech content".
   - Fix: read the Torres-García 2016 passage (ESWA 59:1-12; DOI verified) and record it. Note that Rahimipour's precedent is mainly speech-mode classification. The verdict can stay `standard`.

7. **minor**: the Rekrut state-of-the-art condition is overstated.
   - Text at fault: "these recordings among them, scored on the predefined competition test trials" (also in the slots sota cell and the ref-9 annotation).
   - Evidence: Rekrut Sec. 2.2.1 has "350 trials overall per participant ... 300 trials for training and 50 trials for the test set ... predefined for the BCI competition". 350 = training + one 10-per-class set. Rekrut does not say whether that set is the released validation set or the test set.
   - Fix: write "on the competition's predefined train/test split".

8. **minor**: a quote is stretched across choices it does not cover.
   - Text at fault: "the paper chooses band (Table 1), channels (Table 2), kernel PCA size (Sec. 2.2) and classifier on 'validation data' (Sec. 4)".
   - Evidence: "over validation data" refers only to classifiers (Sec. 4). PCA size is "the smallest that yielded a high classification accuracy" (Sec. 2.2), with the data unstated.
   - Fix: "band, channels and PCA size on accuracy (data not stated), classifier on 'validation data' (Sec. 4)".

9. **minor**: inferences in M06 are worded as facts.
   - Text at fault: "with no scaling or hyperparameters given, that is an untuned baseline"; "one neighbour on randomly folded trials profits from same-subject, same-block neighbours".
   - Evidence: the paper states neither random folds nor pooling (that is the M03 gap), and nothing about SVM tuning.
   - Fix: "suggests an untuned baseline"; "if the folds pool trials at random, one neighbour can profit from ...".

10. **minor**: the M12 usual-approach count has no denominator and is not the plurality, and the population window is short.
    - Text at fault: slots M12 field "Separation from scored data not stated; best comparable work nests selection (5)".
    - Evidence: of the 18 studies, the most common design is an a-priori subset (6). The 5 is a plurality only among the 11 data-driven selections. The population covers studies first public before 2021-04, while the prior window runs to 2023-10-04.
    - Fix: "5 of 11 data-driven selections (18 studies)". State the 2021-04 cutoff in the body, or extend the screen to 2023-10.

11. **minor**: M03 is right as written, but the support is incomplete.
    - Text at fault: M03 row, "Fold scope not stated | Per-subject training".
    - Evidence: the text is silent (notes t14, u1). The code was read only as far as its README (notes target.read.code). The brief asks for code to be checked for conditions the text omits. The usual-approach cell "Per-subject training" has no count; among Track 3 priors, Lee 2021 is per-subject.
    - Fix: check the notebooks for the CV call (StratifiedKFold over pooled trials vs per subject) and keep `not reported` if they are silent. Give "Per-subject (1 of 3 prior Track 3 results)" or "–".

Format: English only. No banned or pipeline words before the Appendix. `short` is 190 characters and has no slot codes. The Verdict has 5 sentences. The DOIs and arXiv ids checked match their titles.

Count: 11 findings (3 major, 8 minor).
