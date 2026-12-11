Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: bioRxiv v1 (10.1101/2023.09.11.557181, posted 13 Sep 2023); the source PDF and text in the paper folder are that version (sha256 981704e3…). Checked against: the target text and Fig. 2 (rendered from the PDF); Sereshkeh thesis Ch. 4; Wu et al. 2023 bioRxiv; Bhadra et al. 2025 Communications Biology; Wandelt et al. 2024; Nguyen et al. 2019; Chaudhary et al. 2017; Brumberg et al. 2018; Moon and Chau 2022; Guenther et al. 2009; Nalborczyk et al. 2020; Kunz et al. 2025 (Cell); Crossref records for all DOIs. Gate: check_review.py 0 FAIL / 0 WARN, body 6,911 characters.

Points checked and found correct (no finding):
- Fig. 2b: day 1 is about 52.8% and day 5 about 59.0% (SEM bars, dashed regression line). "about 53% on day 1 and 59% on day 5" and "margin above chance grows from about 3 to about 9 points <!--calc-->" are correct.
- Sereshkeh et al. 2017 (thesis Ch. 4): "The online classification of yes vs. no yielded an average accuracy of 69.3%±14.1", twelve participants, 10-s trials. Correct, and the target itself cites this study as the only earlier online EEG imagined-speech BCI ("performance remained below 70%", p. 3). It is the best prior online binary EEG result between two speech units. The higher 75.9% no-vs-rest result in the same study is speech-vs-rest detection, so excluding it is right.
- Wu et al. 2023 is [concurrent] (posted 13 Dec 2023, 3 months after the target). It uses the same scorer, "the percentage of time where the classifier's output matched the cued syllables, for each trial independently" (Sec. 2.6.1). 55.7% vs 52.3%, 20 participants, offline CV 50.4% vs online CV 53.9% (static) are all correct.
- M09 `ahead`. I looked for counterexamples. Guenther et al. 2009 ran 25 feedback sessions and reported improvement, but it is attempted speech ("neural signals generated during attempted speech"), so it is excluded correctly. Wandelt et al. ran online on three session days with no across-day user-learning test; the gain they report comes from more training trials. Nguyen et al. 2019: "Each experiment was conducted in a single day and approximately lasted for 2 hours". Chaudhary et al. 2017 quote verified. Brumberg et al. 2018: three sessions, but driven by limb motor imagery (boundary). Moon and Chau 2022: one online session. The design count (0 of 8 classified priors; 2 unclassified) holds, the deciding priors were read, and there are 15 participants. The verdict stands.
- M04 numbers: T14 = 2.2, F1,59 = 9.35, T14 = -2.78, T59 = 4.21 vs 1.6 (v1, p. 10 and p. 15). The published version's EMG-offline F1,59 = 8.69, the discontinuous-feedback group of 10, the "real-time BCI-control performance increased from 55% to 70%" wording, and the bonus on offline CV accuracy are all verified.
- Labels: Wu [concurrent], Bhadra 2025 [later], Moon and Chau (2022-11) prior, Wandelt (medRxiv 2022-11) prior. All correct for the ±6-month window.
- DOIs: all resolve to the stated titles, venues and years.
- linkedin.txt matches the review: the numbers (53% to 59%, 69.3% per trial vs per sample, 8 classifiable priors, 11 of 15, two EMG vs 61 EEG channels) and the positions. It adds no claim that the review lacks, and it contains no banned or pipeline wording.

## Findings

1. **major**: M09 state-of-the-art line is stale and misses a stronger later closed-loop imagined-speech result.
   Text: "Intracortically, online internal speech reached 79% over eight words in one of two participants [7]."
   Evidence: Wandelt et al. is a prior work (medRxiv 2022-11), not today's best. Kunz et al. 2025 (Cell, 10.1016/j.cell.2025.06.015; in the collection as doi-10.1016-j.cell.2025.06.015) "demonstrated a proof-of-concept real-time inner speech BCI that can decode self-paced imagined sentences from a large vocabulary (125k-words)". With a 50-word vocabulary it reached WERs of 24%, 14% and 33% (T12/T15/T16), and with 125k words it reached 26-54% WER. The topic table excludes this paper as "offline decoder ... or attempted or overt speech", which is a misclassification: it is an online inner-speech decoder. As [later] work it does not affect the prior count or the `ahead`, but the "State of the art" line has to name the best work now.
   Fix: replace the sentence with, for example, "The strongest closed-loop imagined-speech decoding now is intracortical: real-time inner-speech sentence decoding at 14-33% word error rate on a 50-word vocabulary in three participants ([later], 2025) [Kunz]; no later study tests user learning across days." Change the Kunz decision in the topic table to include ([later]) and add the reference.

2. **minor**: The standing is labelled "below the best" on a comparison that is not like-for-like, even though a better-matched bridge exists.
   Text: "below the earlier online EEG yes-versus-no result of 69.3% over 12 participants, scored per 10-s trial rather than per sample" and verdict.json `"at_publication": "below the best"` with basis "the gap is indicative rather than a matched comparison".
   Evidence: Wu et al. 2023 re-scored this target's own five-day dataset (their "Study 1") per trial, with each trial counted as a hit or a miss. The static-classifier PA averaged 55.1% ± 1.98% and the adaptive 60.1% ± 1.74% (Fig. 3d legend). Both are per-trial scores on the target's data, and both are below 69.3%.
   Fix: add one clause, for example "re-scored per trial, the same data give 55.1% (static LDA, five-day mean; [concurrent] [Wu])". Alternatively, set `at_publication` to "no shared measure". A label of "below the best" should not rest on a basis that says the comparison is not matched.

3. **minor**: The "today" part of the standing reads as if a better result exists.
   Text: "today the closest matched result is the same group's [concurrent] adaptive classifier on the same task and scorer, 55.7%".
   Evidence: 55.7% is a two-session mean of naive users. It is below the target's own day-5 value (about 59%, Fig. 2b), and verdict.json basis says "no later study beats the day-5 value".
   Fix: "today no later result on this task and scorer exceeds it; the closest, the same group's [concurrent] adaptive classifier, averaged 55.7% over two sessions [3]."

4. **minor**: M04 "State of the art" names the target itself and misses a prior EMG decoding study that sharpens the confound.
   Text: "**State of the art:** This paper (2023) decodes the facial EMG with the same pipeline as a rival classifier (Results, p. 15)."
   Evidence: Nalborczyk et al. 2020 (PLoS ONE, 10.1371/journal.pone.0233282, cited by the target on p. 4, in the collection) ran a preregistered surface-EMG classification of two phonetic classes during inner speech. Their approach "failed to discriminate inner speech phonetic content based on surface electromyography signals" except in two participants. In the target, two channels decode the offline imagery above chance and beat 61 EEG channels. This contrast suggests overt micro-articulation rather than ordinary inner-speech EMG, and the review's M04 point needs it. The writer lessons flag "target itself as SOTA" as a known defect.
   Fix: "**State of the art:** A preregistered surface-EMG study could not classify the phonetic content of inner speech at group level (2020) [Nalborczyk]; here two channels decode the imagery above chance and beat EEG offline, which points to articulation rather than the usual inner-speech EMG."

5. **minor**: An internal inconsistency in the paper is missed. It bears on the "even from chance" claim.
   Text (paper, Discussion p. 16): "on the first training day performance was below chance in most of our participants". Conclusions (p. 17): "even when starting from chance-level performance".
   Evidence: In Fig. 2a, roughly 4 of 15 participants (P9, P11, P12, P13) sit below 50% on day 1, and P14 is near 50%. The group mean on day 1 is about 52.8% (Fig. 2b). "Most" is contradicted by the paper's own figure.
   Fix: add one bullet under "Where the claims outrun the evidence": "The Discussion (p. 16) says day-1 performance was below chance in most participants, but Fig. 2a shows about 4 of 15 below 50% and a day-1 mean near 53% (Fig. 2b) <!--calc-->; no per-participant chance threshold is given." This also anchors the existing first question.

6. **minor**: The `ahead` rule is labelled "first demonstration" when it is a design difference.
   Text: "Ahead as a first demonstration" (M09 section and Verdict).
   Evidence: The difference is a protocol (an across-day learning test over 5 days), judged against 0 of 8 classified priors with the same design. That is rule (a), design. A "first demonstration" would need a capability that no prior system showed at any accuracy, but online imagined-speech control itself was shown earlier [2], [5], [7].
   Fix: "Ahead by design: none of the eight classified earlier closed-loop imagined-speech BCIs tests user learning across three or more days (Appendix)."

7. **minor**: The absence claim states its denominator without the two unclassified priors.
   Text (Verdict): "none of the eight classifiable earlier closed-loop imagined-speech BCIs tested whether users improve across days (Appendix)".
   Evidence: The Appendix lists 10 prior studies, 2 of them unclassified (Yoo et al. 2004; Gallegos-Ayala et al. 2014). Gallegos-Ayala et al. 2014 is a multi-session fNIRS yes/no BCI in a locked-in patient, the same design family as Chaudhary et al. 2017.
   Fix: write "eight of the ten earlier ... (two unclassified)", or read Gallegos-Ayala et al. 2014 at its methods and results and classify it.

8. **minor**: The other online EEG covert-speech prior is not mentioned in the standing.
   Text: Verdict, first sentence (standing only against Sereshkeh).
   Evidence: Moon and Chau 2022 (prior, cited as [4]) report "an average ternary and online BCI accuracy of 75.3%" (two covert words plus rest, EEG). The class set differs, so this is not the matched comparator, but it is the strongest prior online EEG covert-speech result, and the reader should see why it is set aside.
   Fix: add to the standing basis, or to the M09 section, "a ternary online EEG result (two words plus rest, 75.3%) [4] is not comparable because of the rest class."

9. **minor**: The v1 bonus criterion is stated more precisely than the text supports.
   Text (Questions): "Why did the bonus criterion change from online performance (v1) to offline accuracy (published version)?"
   Evidence: v1 p. 5 says only "for each experimental day in which they performed above chance (50%) and was higher than on the previous day". It does not name online performance. The published version names "CV accuracy during the offline session".
   Fix: "v1 bases the bonus on daily performance without naming the measure (Methods, p. 5); the published version names offline CV accuracy. Which measure decided bonuses in the experiment as run?"

10. **minor**: The standing comparator is cited only through a thesis.
    Text: reference [2] "Rezazadeh Sereshkeh, A. ... PhD thesis, University of Toronto, 2018", cited as "the earlier online EEG yes-versus-no result".
    Evidence: The result was first published as Sereshkeh et al., "Online EEG Classification of Covert Speech for Brain–Computer Interfacing", Int. J. Neural Syst. 27(8):1750033, 2017. Crossref confirms 10.1142/S0129065717500332 for that title, and this is the version the target cites. The year shown for the comparator (2018) is later than the result's first publication.
    Fix: cite the 2017 journal article as the reference and keep the thesis as the source of the passage. If only the thesis entry can be kept, give "2017" in the text where the result is dated.

11. **minor**: Small title mismatch in reference [8].
    Text: "A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis".
    Evidence: The Crossref title for 10.1109/TNSRE.2018.2808425 is "A Noninvasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback".
    Fix: use "Noninvasive".

12. **minor**: `short` drops the scorer caveat on which the comparison depends.
    Text: "…improved over five days (about 53% to 59%), below an earlier 69% yes/no system; …"
    Evidence: The body and the standing both say the 69.3% is scored per trial and the target per sample. Without that, `short` presents the comparison as like-for-like.
    Fix (within 200 characters): "Users of a two-syllable EEG imagined-speech BCI improved over five days (about 53% to 59% per sample; an earlier yes/no system reached 69% per trial); facial EMG beat EEG on the calibration data."

Count: 12 findings (1 major, 11 minor).
