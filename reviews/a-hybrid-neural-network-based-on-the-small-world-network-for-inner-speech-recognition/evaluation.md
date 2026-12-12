Evaluator: a language model separate from the writer

# Evaluation: A hybrid neural network based on the small-world network for inner speech recognition

Checked against: target text (wiki doi-10.54254-2755-2721-42-20230786, source/text.txt); Gasparini et al. 2022 (arxiv-2210.06472, Secs. 4.1-4.2, Tables 2-4); Cooney et al. 2020 (Table 4, Discussion); Kumarasinghe et al. 2021 (pmc-7844055-spikingkinematics); Van Dyck and Van Hulle 2026 (Suppl. Table 4, Nieto 2022 row); Abdalla et al. v3 (ora-16257-phaseinner); Karakas 2026 (doi-10.31796-ogummf.1871961); Radwan et al. 2025 (Merola figures); published topic table components/M06/thinking-out-loud-inner-speech-decoder-family.json at origin/main; Crossref for 9 DOIs.

Overall: the standing call "below the best" survives. The target (per-subject scores, ten participants, four words, all 128 channels, partition not stated) and Gasparini's BiLSTM (per-subject, ten participants, four words, raw data from all channels) are close enough to rank 27.66% under 36.12%, and an 8.5-point gap is far larger than any difference the unstated partition could plausibly explain. The M06 `standard` verdict and the M12 `not reported` section are defensible. The faults are in how the standing and today sentences are worded: one false universal claim, one wrong protocol attribution, and an omitted higher prior figure.

## Findings

1. **Major. False "below every earlier figure".**
   Text at fault (Verdict, first sentence; verdict.json `standing.basis`): "was below every earlier figure on the same recordings" / "its mean is below every earlier figure on the same recordings whatever their protocol".
   Evidence: several earlier figures on the same four Thinking Out Loud words are lower than 27.66%. Gasparini et al. 2022, Table 3, reports SVM 26.2%, LSTM on raw data from all channels 27.2% and LSTM on the most-important-feature channels 26.7%. Merola et al. 2023 [10], as reported by Radwan et al. 2025, gives random forest 27.5% and kNN 25.8%. The review itself cites [10] and the 27.2% LSTM row.
   Fix: "was well below the best earlier figures on the same recordings, 36.1% for a BiLSTM [3] and 29.67% for EEGNet [4], and level with the weaker baselines (25.8-27.9%) [3], [10]". Change `basis` the same way.

2. **Major. Wrong protocol for the 36.1% anchor, and an untrue "today" sentence about nested cross-validation.**
   Text at fault (Verdict): "36.1% for a BiLSTM on raw signals under per-subject four-fold splits"; "while nested cross-validation gives at best 25.2% balanced accuracy against 25% chance". Also in verdict.json `prior_best`, the annotation of ref 3, the M12 **Usual approach** line, and the M12 **State of the art** line ("Under subject-specific nested cross-validation (2026) the best four-word figure on these recordings is 25.2%").
   Evidence: in Gasparini Sec. 4.1, the four-fold splits with "118 to 142 trials in test set" describe the SVM and XGBoost runs. Sec. 4.2 says the deep models "were trained and tested ... on each subject individually, using nested cross-validation". So the 36.12% BiLSTM mean (Table 2) is itself a per-subject nested cross-validation result. That makes "nested cross-validation gives at best 25.2%" false. A later leakage-controlled figure is also much higher: Karakas 2026 reports 54.13% within-subject under 10-fold cross-validation, with LASSO "performed independently within each training fold" and 30 repeated runs. The 25.2% figure is correct, but it is the best nested-CV balanced accuracy among the seven decoders of one benchmark (Van Dyck and Van Hulle, Suppl. Table 4, Nieto 2022 row). It is not a field-wide ceiling.
   Fix: "36.1% for a BiLSTM on raw signals under per-subject nested cross-validation [3]". Replace the today clause with something like: "today the best per-participant figure is 90.23% under 5-fold cross-validation [5]; with selection fitted inside the training folds a later pipeline reaches 54.13%, and a common seven-decoder nested 5x5 benchmark stays at 23.0-25.2% balanced accuracy [6]". Add Karakas 2026 as a [later] reference. Reword the M12 State of the art line the same way. In M12 Usual approach, say that the test sizes Gasparini states belong to its SVM/XGBoost folds.

3. **Major. The M06 state-of-the-art line leaves out a higher prior figure.**
   Text at fault (M06 **State of the art**): "the best earlier figure was 36.1% [3], 8.44 points above this paper". The same problem affects the Verdict's "today the best per-participant figure is 90.23%".
   Evidence: the review's own Appendix lists Wei et al. 2022 [9] as a prior decoder on these recordings at 99.24% (Research Square, 2022-11-23, before the target). As written, the sentence is false. The likely ground for leaving the figure out is that Wei states no partition unit. If so, the text has to say that.
   Fix: "the best earlier figure with a stated trial partition was 36.1% [3], 8.44 points above this paper<!--calc-->; Wei et al. report 99.24% without stating how trials were split [9]". Qualify the 90.23% clause in the Verdict the same way ("best with a stated partition").

4. **Minor. The EEGNet comparison is not like for like.**
   Text at fault (M12): "EEGNet on the Thinking Out Loud words had reached 29.67% [4], so like for like the table places the network last".
   Evidence: Gasparini Table 3 lists van den Berg's 29.67% as "Raw Data (channels left hemisphere)". The target's Table 2 is introduced as using "all channel data". The ranking still holds, because the 36.1% BiLSTM used all channels.
   Fix: "EEGNet on left-hemisphere channels of the same recordings had reached 29.67% [4], and the BiLSTM on all channels 36.1% [3], so the table places the network last". Also add "left-hemisphere channels" to ref 4.

5. **Minor. "Same recipe" overstates the Kumarasinghe precedent.**
   Text at fault (Verdict): "the same recipe was applied to scalp EEG in 2021 [7]".
   Evidence: Kumarasinghe et al. regress continuous EMG and kinematics rather than classify. They use leaky integrate-and-fire neurons (their limitations paragraph) rather than Izhikevich neurons, a Talairach-atlas reservoir rather than one neuron per electrode position, and an eSPANNet readout rather than a CNN. The shared core is brain-coordinate placement, small-world initial wiring, BSA among the listed encoders, and unsupervised STDP before a supervised readout. The `standard` verdict stands: the shared core predates the target, the novelty is a transfer, and no ablation isolates the spiking layer.
   Fix: "a closely related design (brain-coordinate spiking reservoir with small-world wiring and unsupervised plasticity) was applied to scalp EEG in 2021 [7]".

6. **Minor. The recall-versus-accuracy inference leaves out the likelier explanation.**
   Text at fault: "Class-averaged recall departs this far from accuracy only with very unequal test classes, and no class counts are given".
   Evidence: the Thinking Out Loud word classes are balanced by design, so very unequal test classes are unlikely. With balanced classes, macro recall equals accuracy, so the more probable cause is an inconsistent metric computation. The sentence should be worded as an inference.
   Fix: "On the balanced four-word design, macro recall should equal accuracy; an 11-point gap points to unequal test classes or an inconsistent metric computation, and no class counts are given<!--calc-->."

7. **Minor. `short` asserts a negative result that was never tested.**
   Text at fault (verdict.json `short`): "its spiking small-world front end shows no gain".
   Evidence: no ablation was run (as the review says in M06), so the paper gives no evidence either way.
   Fix: "its spiking small-world front end is never shown to add anything".

8. **Minor. The Verdict sentence on the comparison table could name its likely source.**
   Text at fault (Verdict/M12): the LSTM and EEGNet rows are discussed separately.
   Evidence: Gasparini et al. place a Thinking Out Loud comparison (Table 3, LSTM all channels 27.2%) next to an Imagined Speech comparison (Table 4, EEGNet all channels 24.97% from Cooney et al.). The target's Table 2 takes one row from each, citing Cooney's 24.90% mean directly. This is optional, but it makes the "mixes recordings" charge concrete.
   Fix: optional clause in M12: "both rows match Gasparini et al.'s two comparison tables, one per dataset [3]".

## Checks that passed
- Numbers in the target: 27.66, 23.33 (Sub 7), 31.50, 38.90 recall, 46.67/28.70 (Sub 6), Table 2 rows 27.20/24.90, and the quotes "outperforms random chance", "rapid", "physiologically plausible", "exceeds mere probabilistic outcomes", "data from the Imagined Speech dataset". The arithmetic 11.24, 2.66 and 8.44 is correct and marked.
- Cooney et al. 24.90% for EEGNet on six words, chance 16.67%. Van Dyck 25.2% (best nCV column, Nieto 2022 row). Abdalla v3 90.23 ± 10.61% subject-dependent, 5-fold.
- Dates and labels: target online 2024-02-23. Merola (2023-06) and Wei (2022-11) are prior. Lopez-Bernal (online 2024-04-26) is concurrent. Radwan (2025-01), Abdalla v3 and Van Dyck (2026) are later.
- DOIs, titles, venues, volumes and pages match Crossref for refs 1, 4, 5, 6, 7, 10, 11, 12 and 9.
- Format: English only. No banned or pipeline words before the Appendix. Body is 6,763 characters by the gate's count. `short` has no slot codes. The M12 section names the conclusion it undoes (Sec. 5.3), and state-of-the-art cells are "–" outside M06/M12.

Count: 8 findings (3 major, 5 minor).
