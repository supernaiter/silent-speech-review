Evaluator: a language model separate from the writer

# Evaluation: EEG classification of imagined syllable rhythm using Hilbert spectrum methods (Deng et al., J Neural Eng 2010)

Date: 2026-12-11. Sources checked: the target text (published version, sha256 7183c38a...), D'Zmura et al. 2009 (Springer PDF, sha256 2fc2b479..., the same file the writer recorded; all 9 pages of text present), Crossref records for all seven references and for the counterexamples below.

Verified correct (no finding): 22.10% and p = 0.04 (Sec. 3.1); 58.05%, the 42% (126/300) threshold, S6 218/300 = 72.67% (Sec. 3.1, Table 2); Table 1 training 195-238 and testing 150; 720 trials per subject (Sec. 2.1); Table 3 values 38.67 / 40.33 / 66.50 and baselines on S6 only (Sec. 3.2); 408 training and 300 test trials for the baselines (Sec. 2.8), so 66.50% x 300 = 199.5 is not a whole number, which is a valid catch; the 6.17-point gap; Table 4 cue period above imagery period in all seven subjects; the quotes "begins to rival", "far less computational complexity", "ad hoc" and "sustained evoked responses from cueing" (Secs. 3.2, 4.1, 4.3). D'Zmura 2009: four subjects, beta 0.80/0.87/0.68/0.62 of 720 trials, chance 1/6, matched filters from trial averages, no held-out partition described, block-randomized order with 20 trials per condition per session; the 74.25% mean is right. All seven DOIs match their titles, venues and years. Prior / [concurrent] / [later] labels are right for a 2010-06 first-public date. The gate gives 0 FAIL, body 6,982 characters; the only WARN is the reading budget from the reused topic table.

## Findings

1. **Major. The M06 `ahead` by design rests on a population boundary that is too narrow and is not justified, and the review does not name the Hilbert-Huang and EMD precedents in EEG classification before 2010.**
   Text at fault: "The changed component, Hilbert-spectrum features from empirical mode decomposition of blind-source components (M06), is ahead by design: none of the 4 earlier imagined-speech EEG decoders uses it (Appendix)." Also "Verdict: ahead by design, as the deciding prior [2] uses band-pass Hilbert envelopes, not empirical modes".
   Evidence: in Crossref, HHT and EMD features for EEG BCI classification appear before the target's 2010-06 date: Wang, Xu, Wang, Yang, Yan, "Application of Hilbert-Huang transform for the study of motor imagery tasks", EMBC 2008, doi:10.1109/IEMBS.2008.4650049; Huang et al., "Application and Contrast in Brain-Computer Interface between Hilbert-Huang Transform and Wavelet Transform", ICYCS 2008, doi:10.1109/ICYCS.2008.537; Yuan, Yang, Ma, Cen, "Combination of wavelet packet transform and Hilbert-Huang transform for recognition of continuous EEG in BCIs", ICCSIT 2009, doi:10.1109/ICCSIT.2009.5234632; Diez, Mut, Laciar, Torres, Avila, "Application of the empirical mode decomposition to the extraction of features from EEG signals for mental task classification", EMBC 2009-09, doi:10.1109/IEMBS.2009.5335278 (EMD features with LDA, the same classifier family as the target). Rules.txt says novelty counts precedents from any signal unless a narrower boundary is justified explicitly. The review does neither. Four decoders is also a thin population: two of the four (DaSalla, Porbadnigk) were judged from abstracts only, and an abstract is weak evidence that a feature is absent.
   Fix: state the boundary explicitly, name the four EEG-BCI precedents as the source of the technique, and reword the claim as a transfer, e.g. "Hilbert-spectrum features were already used for motor-imagery and mental-task EEG classification (2008-2009, [n]); this paper is the first to apply them to imagined speech, among 4 earlier imagined-speech EEG decoders (Appendix)." Then decide the verdict under SKILL rule (a) with that boundary justified in the Appendix, or move the `ahead` to rule (c) (finding 2). Add the four works to refs.json.

2. **Major. The basis for `ahead` is not stated in the form the rules require, and it sits uneasily beside the review's own finding that the component's advantage is shown only on the best subject.**
   Text at fault: "is ahead by design ... Its advantage is not shown: the conventional methods were run only on S6, the subject chosen as best under the new method (Sec. 3.2)" and "the performance case is unproven."
   Evidence: rules.txt requires `ahead` to rest on repetition across seeds, subjects or datasets, with the form of repetition stated. SKILL step 4 says that a component which existed elsewhere and is first made to work for this task is `ahead` under (b) or (c), not by design. Rule (b) is not met: there is no matched prior value, and the only within-paper gain is 6.17 points on one subject and one split, with a test count that does not reconcile (66.50% of 300). What does repeat is above-chance three-rhythm decoding in 7 of 7 subjects (Sec. 3.1, all at or above 42%), and that is a capability: held-out decoding of imagined rhythm.
   Fix: either (i) ground M06 `ahead` on rule (c), naming the capability (held-out single-trial imagined-rhythm decoding), the closest prior (D'Zmura 2009, no held-out set) and the repetition (seven subjects above the α = 0.001 threshold), and say that no superiority over template matching is claimed; or (ii) if the verdict is to describe the feature design itself, mark it `standard` (a technique transferred from EEG BCI whose benefit over the predecessor's template matching is shown once) and carry the capability in the standing sentence. Either way, state in the M06 section which repetition supports the verdict.

3. **Minor. The Verdict leads with a result the authors call not significant, and it leaves that statement out.**
   Text at fault: "the paper's held-out six-condition accuracy, 22.10% against 16.67% chance (p = 0.04, Sec. 3.1)".
   Evidence: Sec. 3.1: "22.10%, which is not significant (p value = 0.04) against chance level (16.67%) at α = 0.001". The paper's headline is the three-rhythm result (Abstract).
   Fix: open the standing with 58.05% for three rhythms (all seven subjects above the 42% α = 0.001 threshold). Give 22.10% as "which the authors call not significant at α = 0.001".

4. **Minor. "No shared measure" is right for the standing, but the M12 section then treats the two numbers as comparable.**
   Text at fault (M12): "its six-condition 22.10% against the earlier 74.25% mean <!--calc--> suggests how much the earlier figures owed to scoring the trials that built the filters."
   Evidence: the two figures differ in subjects (4 vs 7, overlap unstated, as the review's own open item says), features (beta-band envelopes vs HHT spots) and protocol. A 52-point drop cannot be assigned to protocol alone. The only like-for-like held-out comparison of a 2009-style matched filter is within the paper: 66.50% vs 72.67% on S6 (Table 3).
   Fix: name the confounded differences in that sentence, or replace it with the within-paper held-out matched-filter result. Mention that within-paper comparison in `standing.basis`.

5. **Minor. A same-group earlier report is missing from the Appendix.**
   Evidence: the target says "A preliminary report of these data analysed with conventional spectral analysis methods has been presented elsewhere (D'Zmura et al 2009b)", an SfN 2009 abstract with the same title as the target (target reference list). Rules.txt requires the authors' earlier reports to be found and decided as a version or a prior. If it were treated as a version, the first-public date would move to 2009-10 and change the window: DaSalla et al. 2009 (published online mid-2009) would become [concurrent] and the prior denominator of 4 would shrink. The same-setting prior Wester 2006 (Karlsruhe diploma thesis "Unspoken speech", the base of Porbadnigk et al. 2009) is also not decided.
   Fix: list D'Zmura et al. 2009b in the Appendix as a conference abstract and say why the window is set from the journal article. Decide Wester 2006 as included or excluded.

6. **Minor. The state-of-the-art line names a non-best later result as "nearest".**
   Text at fault: "the nearest later syllable-imagery result (2024) is online binary control at 55.7% against 50% chance over 20 participants [7] [later], a different task."
   Evidence: SKILL says the state of the art is the best matching entry. Wu 2024 is chosen for being online, not for being best, and it is binary rather than three or six classes. Later offline syllable-imagery decoders exist in the 182-study population.
   Fix: say "No later study decodes imagined rhythm (Appendix)" and stop there (the table cell is already "–"). Or name the best later syllable-imagery result with its class count and chance level, and say why it is not matched.

7. **Minor. Wrong location.**
   Text at fault: "each above the paper's binomial threshold of 42% (Table 2)".
   Evidence: the 42% threshold is stated in the Sec. 3.1 text. Table 2 gives only the accuracies.
   Fix: "(Sec. 3.1; Table 2)".

8. **Minor. JSON wording.**
   Text at fault: `verification_status.open_items[0]`: "...are compared from their abstracts; their full texts are not openly available."
   Evidence: writer_lessons bans "full text" in any JSON value, and the sentence is a process note.
   Fix: "DaSalla et al. 2009, Porbadnigk et al. 2009 and Brigham and Kumar 2010: abstracts only." Or move the item to the hand-off.

Count: 8 findings (2 major, 6 minor).
