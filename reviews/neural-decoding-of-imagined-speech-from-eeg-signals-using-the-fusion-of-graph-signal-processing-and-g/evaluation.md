Evaluator: a language model separate from the writer

# Evaluation: Einizade et al. 2022, GraphIS (doi-10.1016-j.neuri.2022.100091)

Target text checked: wiki `source/text.txt` (version of record, Neuroscience Informatics 2(3):100091, online 2022-06-30). The dataset is the 3rd Iranian BCI Competition (iBCIC2020, NBML; footnote URL nbml.ir). It is not the 2020 International BCI Competition track 3 (Korea; five phrases, "hello" ... "yes"). Papers on that track 3 (for example Shah et al. 2024, doi:10.1016/j.imu.2024.101491, in the wiki) report on different recordings, so they are not matched comparators. Iranian iBCIC2020 papers are, and the review misses them (finding 1).

## Findings

1. **major: standing. A matched prior result on the same recordings is missed.**
   Text at fault: Verdict "has no shared measure, then or now: no other decoder reports on these recordings". The same wording appears in verdict.json `standing.at_publication` = "no shared measure", `standing.basis` "No other decoder reports on these recordings before or after the target", and in `short` and M06 **State of the art:** "No later decoder reports on these recordings".
   Evidence: Hamedi, N., Samiei, S., Delrobaei, M., Khadem, A. "Imagined Speech Decoding From EEG: The Winner of 3rd Iranian BCI Competition (iBCIC2020)." 2020 27th National and 5th International Iranian Conference on Biomedical Engineering (ICBME), Tehran, 26–27 Nov 2020. doi:10.1109/ICBME51989.2020.9319439 (Crossref: title, authors and event match). Its abstract covers the same four classes ("rock", "paper", "scissors" plus resting state) from the iBCIC2020 data on 10 participants. The pipeline is a mutual-information band choice, CSP, NCA feature selection and a stacking ensemble, and it reports "an average classification accuracy of 51.90%±2.73 across all participants". That is a prior result, about 19 months before the target, on the same task and recordings, and it is 1.8 points above the target's 50.10%<!--calc-->. The target does not cite it. Two differences need stating: 10 rather than 15 subjects, and the evaluation split given in the abstract (competition scheme rather than the target's 10-fold CV). Even so, it is far closer than Nguyen et al. (other recordings, no rest class), whom the review uses as the "nearest earlier figure". A second same-data prior exists: Moghaddari, Zolfy Lighvan, Danishvar, "Decoding Speech Imagination for Words of Rock-Paper-Scissors Game using EEG Signals", Journal of Advanced Signal Processing (Univ. Tabriz) 4(2):279–289, 2021, doi:10.22034/jasp.2021.13511 (no Crossref record; the journal page was unreachable). Its abstract reports CSP-based results on the competition words; its exact classes and accuracy need reading before use.
   Fix: set the standing to a matched prior: prior best = Hamedi et al. 2020, 51.90% ± 2.73 on the four iBCIC2020 classes (10 participants). Say the target's 50.10% (15 subjects, 10-fold CV) does not exceed it and does not cite it. Name the subject-count and split differences that keep the match approximate. Read the JASP paper and add it if its task matches. Rewrite `short`, `standing` (prior_best, basis), the first Verdict sentence and the M06 SOTA line. Add Hamedi et al. as a prior decoder in the M06 population: CSP counts as per-channel or spatial-filter, so the denominator goes to 74. Also add it under "What the field needs next" as the baseline a fair comparison must include.

2. **major: M06 "ahead by design". An earlier graph neural network decoder for covert-speech EEG falsifies "none ... uses an electrode graph" (0 of 73).**
   Text at fault: Verdict "none of 73 classified earlier imagined-speech decoders uses an electrode graph"; M06 Usual approach "and none an electrode graph"; Appendix "electrode graph 0" and the "decoders with an electrode graph first public before 2022-12 other than the target: 0" search result; slots.json M06 note "First electrode-graph features for imagined speech"; `short` "first electrode-graph features for imagined speech".
   Evidence: Liu, S., Chan, J. "Testing the Effectiveness of CNN and GNN and Exploring the Influence of Different Channels on Decoding Covert Speech from EEG Signals." CSBio2021 (12th Int. Conf. on Computational Systems-Biology and Bioinformatics), ACM, published 2021-10-14, doi:10.1145/3486713.3486733. Its abstract says a graph neural network was trained on 62-channel EEG for covert-speech classification (ASU "in" vs "cooperate"; KaraOne 11 prompts) and that "the GNN seemed to be unsuitable for time series data". That is prior under the review's own window (before 2021-12). The abstract does not say how the graph was built (geometry or correlation), so this needs one look at the paper. Even so, "0 of 73" and "first electrode-graph features" cannot stand as written. What remains defensible is narrower: the first graph-signal-processing features (a graph Fourier projection on electrode geometry) and smoothness-learned graphs used as features for imagined speech. The only earlier graph-network attempt failed, and the target is the first graph design that is competitive with its own CSP baseline. No earlier GSP or graph-learning imagined-speech EEG decoder turned up in Crossref searches limited to dates before 2022-03 ("graph imagined speech EEG", "graph convolutional imagined speech", "graph signal processing speech imagery EEG", "graph covert speech EEG classification"), so the narrowed `ahead` can hold.
   Fix: add Liu & Chan 2021 to the M06 prior population as a graph-network decoder. Report the count as "graph input 1 of 74 (a GNN that its authors judged unsuitable); graph Fourier or learned-graph features 0". Reword `ahead` as first by design for graph-signal-processing and learned-graph features, not for "electrode graph" or "graph" in general. Fix `short`, the M06 note, the Verdict sentence and the Appendix line to match. Also cite Liu & Chan in References as prior.

3. **minor: concurrent label. "[Concurrent]: no graph decoder" is contradicted.**
   Text at fault: Appendix "[Concurrent]: no graph decoder."
   Evidence: Bakhshali, Khademi, Ebrahimi-Moghadam, "Investigating the neural correlates of imagined speech: An EEG-based connectivity analysis", Digital Signal Processing 2022, doi:10.1016/j.dsp.2022.103435, online 2022-01-29 (inside the 2021-12 to 2022-12 window). Its abstract builds EEG functional connectivity networks for imagined vowels and classifies with graph-theory network features and an SVM. That is a functional graph used as decoder input, the same family as the target's learned graphs.
   Fix: list it as [concurrent], a functional-network-feature decoder, and adjust the Appendix sentence.

4. **minor: population missing a prior connectivity-matrix decoder from the same national community.**
   Text at fault: Appendix "connectivity matrix 9 (covariance 6, coherence 2, covariance and cross-correlation 1)".
   Evidence: Bakhshali, Khademi, Ebrahimi-Moghadam, Moghimi, "EEG signal classification of imagined speech based on Riemannian distance of correntropy spectral density", Biomedical Signal Processing and Control 59 (2020) 101899, doi:10.1016/j.bspc.2020.101899 (Crossref-verified, online 2020-02). It feeds cross-channel correntropy spectral density matrices to a Riemannian classifier. It is absent from the 136 decisions.
   Fix: add it (connectivity matrix 10). Together with findings 1 and 2, the denominator becomes 75, or state which additions are classified.

5. **minor: wording of the fusion-significance count. The 8 of 15 is right, but the paper's 10 and 12 are column counts, not errors.**
   Text at fault: Verdict "the fusion beats both single sets at p < 0.05 in 8 of 15 subjects, not the 10 or 12 the paper states"; claims bullet "Table 2 supports significance against both single sets in 8 subjects".
   Evidence (Table 2, checked): significant against both = subjects 3, 4, 5, 6, 7, 8, 12, 15 = 8. Significant against PS1 = 1–8, 12, 15 = 10. Significant against PS2 = 3–12, 14, 15 = 12. The Fig. 6 caption claims 10 subjects for "the fusion method and only exploiting PS1 and PS2", so 10 matches the PS1 column only, and the "almost 12" in Sec. 4 matches the PS2 column only. The tests are two-sided ANOVA/Bonferroni p-values and do not show direction either.
   Fix: "significant against both single sets in 8 of 15 subjects; the paper's 10 (Fig. 6) and 'almost 12' (Sec. 4) are the counts against PS1 alone and PS2 alone<!--calc-->."

6. **minor: SOTA line "best later" is unsupported.**
   Text at fault: M06 "The best later imagined-speech graph decoder, graph attention with gradient reversal (2026), reaches 31.20%".
   Evidence: Mohan & Anand 2024 [9] reports 0.71 accuracy (wiki record), under a different protocol. A cross-subject LOSO 31.20% on five words cannot be called "best" against within-subject figures, and no protocol is named to rank them.
   Fix: drop "best", for example "The most recent graph decoder, ... reaches 31.20% under leave-one-subject-out testing ...", or name the condition that makes it best (cross-subject).

7. **minor: "kernel width" is the wrong parameter name.**
   Text at fault: claims bullet "The kernel width 0.4 was set 'due to the cross-validation accuracy analysis' (Sec. 3.2)"; Question "Was the kernel width chosen on folds without the test trials?"
   Evidence: Sec. 3.2 says σ = 0.4 is "a parameter (an exponential decay rate)" of the electrode-distance adjacency matrix W, not the RBF-SVM kernel width. The review elsewhere mentions RBF SVMs, so readers will confuse the two.
   Fix: "The decay parameter σ = 0.4 of the electrode-distance graph was set ...".

8. **minor: [10] described as a graph decoder.**
   Text at fault: "[Later] graph decoders kept graph features with conventional classifiers [[9]] [[10]]".
   Evidence: notes l2 supports only "connectivity-based conventional models compared across frequency bands" (Lee et al., Table I). That is connectivity input, not shown to be a graph. The paper is also published as BCI 2025, doi:10.1109/BCI65088.2025.10931366.
   Fix: "connectivity-based conventional classifiers [10]". In References, add the BCI 2025 version of record next to the arXiv id.

9. **minor: citation venue of [9].**
   Text at fault: Ref 9 "*Research Square preprint*, 2024."
   Evidence: the peer-reviewed version is Brain Topography 38(2), 2025 (cited that way in Duraisamy et al. 2025). The preprint DOI matches its title (Crossref, 2024-08-22).
   Fix: keep the preprint DOI and add "published as Brain Topography 38(2), 2025".

10. **minor: length.**
    Text at fault: body from "## Verdict" to "## Appendix" is 7,125 characters with tags, 7,026 without<!--calc-->.
    Evidence: the cap is 7,000 (review-format rule 11), and fixes 1–2 add text.
    Fix: trim, for example the M06 paragraph on later graph decoders and the duplicated CSP-test sentence (Verdict and claims bullet 2 say the same thing).

Checked and correct: 50.10 / 47.86 / 46.10 / 47.10 and SDs 0.38 / 0.53 / 0.24 / 0.56 (Table 1); Table 3 mean 49.8, SD 6.1, range 41–62, subject-independent mean 33.9 against the text's 41.30 / 34.5; 3.0-point lead over CSP; 2.24 points = 4.7% relative; binomial SE 5.0 points at n = 100; three-class stage ≈41% (447/1092, the authors' own arithmetic in Sec. 4); 16 of 63 channels by Fisher score and r = 16 graph Fourier components; quotes "can highly improve", "superior accuracy performance and robustness", "probably" and "not very discriminative" all present. DOIs of refs 1–4 and 6–9 match their titles. Window labels (prior before 2021-12, concurrent to 2022-12, later after) are consistent with online 2022-06-30. No banned or pipeline wording before the Appendix. M12 section correctly absent. SOTA cells "–".

Count: 10 findings (2 major, 8 minor).
