Evaluator: a language model separate from the writer

# Evaluation: NeuroSketch (arXiv 2512.09524)

Date: 2026-12-11. Sources: the review files in this folder; target source text (v2, 2026-09-16; arXiv API: v1 published 2025-12-10); Du-IN (arXiv 2405.11459), BrainStratify (arXiv 2505.20480, v1 2025-05-26), MDM-Tent (arXiv 2509.24700, v1 2025-09-29); bioRxiv API record for Du-IN-v2 (10.1101/2024.10.16.618686); arXiv API and the NeurIPS proceedings page for bibliographic data. My own recomputations: NeuroSketch-Large Table 8 per-subject values against Du-IN App. K Tables 10-12 reproduce the review's +8.9 (SE 3.0, 10/12) and +2.5 (SE 2.8, 8/12). Body length by the gate's rule: 6,839 characters (in range). No pipeline words before the Appendix, no Japanese, `short` has no slot codes.

## Findings

1. **major. A matched prior without pretraining is above 56.29%, so the Verdict number and the "best prior value without pretraining" line are wrong.**
   Text at fault: Verdict "without pretraining on the subject's unlabelled recordings it is the best result on the task, 8.9 points above the dataset authors' encoder trained from scratch (56.29%)"; M06 State of the art "The best prior value without pretraining is 56.29% [3]"; slots.json M06 note "65.2% vs 56.29%"; linkedin.txt "8.9 points above the dataset authors' encoder trained from scratch (56.29%)".
   Evidence: BrainStratify Table 2 (Sec. 4.3) reports the 61-word task with the Du-IN top-10 channels (MC, 10 channels) at 58.24±4.39%, and the text states "We use BrainStratify-Fine (w/o pre-training) as evaluation backbone (Table 2)"; BrainStratify-Fine "adopts the architecture of Neural Encoder in Du-IN" (Sec. 3). Its per-subject values (App. K.1, Tables 12-14, MC row) give NeuroSketch-Large +7.0 points, paired SE 2.6, higher on 10 of 12 subjects (my calculation). Same splits as Du-IN (80/10/10, six seeds).
   Fix: make 58.24% [2] the best prior value without pretraining; write "7.0 points above" with SE 2.6, 10 of 12 subjects <!--calc-->; keep 56.29% only as the dataset paper's own number. The `ahead` survives, but on the new margin. Update slots.json note, verdict.json `standing.prior_best`, `position` and linkedin.txt.

2. **major. A same-group prior decoder on the 61-word task is missing from the population, so "2 of 2" is not a design count of the field.**
   Text at fault: "Both prior decoders on the task (2 of 2, Appendix)" (M06 and M12); Appendix "4 included (target, 2 prior, 1 [concurrent])"; table "(2 of 2 prior decoders on the task) (2)".
   Evidence: Du-IN-v2 (Zheng, Wang, Jiang, Chen, He, Lin, Wei, Zhao, Liu; bioRxiv 10.1101/2024.10.16.618686, posted 2024-10-18, prior) states in its abstract "Our model achieves SOTA performance on both the 61-word classification task and the 49-syllable sequence classification task", with region-level tokens and codex-guided mask modelling, i.e. the same task and the same family. The writer lessons require counting the same group's earlier papers as priors. Its 61-word value could not be retrieved here (bioRxiv full text returned 403), so whether it exceeds 66.44% is open; the standing ("level with the best", prior best 66.44%) rests on it not doing so.
   Fix: obtain Du-IN-v2's 61-word top-1 (Table of main results) and add it to the population (3 priors; usual design then likely 3 of 3), name it in M06, and recheck the standing and the State of the art cell. If it cannot be obtained, list it in the Appendix as a prior with no source text and put the open standing check into `verification_status`.

3. **major. The M06 `ahead` credits the architecture, but the training recipe differs from the comparator it is measured against.**
   Text at fault: "The paper changes the decoder, a small supervised 2D CNN, and that gain holds on 10 of 12 subjects: ahead."; "Fewer training trials work against NeuroSketch, so the gain is not an artefact of more labels."
   Evidence: NeuroSketch trains 500 epochs with "a strong data augmentation strategy" (random shift, Gaussian noise, channel masking p=0.5, time masking p=0.5, mixup p=0.5; App. D.2, Table 7). Du-IN's downstream augmentation is a 0-0.3 s shift only (Du-IN App. D). The target never runs the Du-IN encoder (or BrainStratify-Fine without pretraining) under its own recipe, so the 7-9-point gain is architecture plus recipe. Within the target, the CNN does lead re-run baselines under a shared recipe, which supports the architecture but against weaker comparators (finding 5).
   Fix: say in M06 that labels are matched but augmentation and schedule are not, that the gain over the prior encoder is a system-level result, and add to "What the field needs next" the Du-IN encoder trained under Table 7 settings. Keep `ahead` as "by result, system level" or justify why the recipe confound does not undo it.

4. **minor. The 66.44% state of the art is not at 10 channels.**
   Text at fault: table M06 cell "BrainStratify, 66.44% top-1, 61 words, 10 channels, per subject, pretrained"; verdict.json basis "Same task, channel count and per-subject training on both sides".
   Evidence: 66.44% is BrainStratify-Fine on channels chosen by BrainStratify-Coarse (Table 3), which average 11.33 channels (Table 2); the 10-channel MC result is 66.35±3.86%.
   Fix: either cite 66.35% as the matched 10-channel value (gap 1.2 points stays <!--calc-->) or state "about 11 channels" for 66.44%.

5. **minor. The "lead shrinks" sentence mixes two comparators.**
   Text at fault: "Against EEG-Conformer at that strength the lead shrinks from 25.8 to 19.4 points".
   Evidence: 25.8 is the lead over ConvFormer (65.2 vs 39.4, Sec. 3.2); the lead over the re-run EEG-Conformer is 44.7 (65.2 vs 20.5).
   Fix: "The lead over the strongest re-run baseline is 25.8 points (ConvFormer); over EEG-Conformer at its published 45.82% it is 19.4 points<!--calc-->." Optionally add that the [concurrent] study [4] also re-runs EEG-Conformer at about 46% mean over its 12 subjects (Table 1) <!--calc-->, a third independent value far above 20.5%.

6. **minor. Appendix exclusion breakdown is wrong.**
   Text at fault: "8 excluded (4 reviews; 4 that cite the dataset without evaluating on it or are not decoders)".
   Evidence: the audit's excluded studies after merging are 3 reviews (intracranial narrative review, linguistic decoding review, brain-to-speech systematic review) and 5 others (BrainStack, EEG-to-text, unified brain-to-text, inner-speech network study, Cantonese corpus).
   Fix: "8 excluded (3 reviews; 5 that ...)" in both topics and in extra.json if repeated.

7. **minor. "No later study ... exceeds it" implies later studies exist.**
   Text at fault: "and no later study in the Appendix population exceeds it".
   Evidence: the population has no later study; the only post-target-adjacent study is the [concurrent] MDM-Tent, whose 12-subject mean is 59.1% (Table 1) <!--calc-->.
   Fix: "the Appendix population has no later result on the task; the [concurrent] MDM-Tent averages 59.1% <!--calc-->".

8. **minor. Du-IN reference carries the arXiv DOI under a NeurIPS venue.**
   Text at fault: reference 3 "Advances in Neural Information Processing Systems, 2024, 37, 79996–80033. doi:10.48550/arXiv.2405.11459".
   Evidence: the NeurIPS 2024 proceedings page gives DOI 10.52202/079017-2542 for this paper. Other identifiers (2505.20480, 2509.24700, 2512.09524) match their titles and dates; BrainStratify is 2025-05-26, just over six months before the target, so "prior" is right; MDM-Tent 2025-09-29 is correctly [concurrent].
   Fix: use doi:10.52202/079017-2542 with the arXiv id kept as a second locator.

9. **minor. linkedin.txt says "all eight datasets".**
   Text at fault: "the paper claims state-of-the-art accuracy on all eight datasets".
   Evidence: the claim is "across all evaluated datasets" (Sec. 1); the eight columns of Table 4 are eight tasks from six datasets (Chisco-R/-I and OpenMIIR-P/-I share datasets).
   Fix: "on all eight tasks". Also apply finding 1 to the "8.9 points / 56.29%" sentence; the rest of linkedin.txt matches the review.

Checked and correct: 65.2% (Table 4, v1 identical per notes), 62.70%, 56.29%, 45.82% (Du-IN Table 2; BrainStratify Table 3), 20.5%, 39.4%, 8.5% vs 64.7% (Table 2), 18.3% vs 27.07% (subject 10), 71.04% vs 78.60%, 53% training share, 6.4-point pretraining gain, Tables 9/10 duplicate row, saliency on 115/90 channels, authors' own Sec. 4 caveat credited to them, split/seed protocols of both priors, M12 section tied to the named Sec. 1 claim.

Count: 9 findings (3 major, 6 minor).
