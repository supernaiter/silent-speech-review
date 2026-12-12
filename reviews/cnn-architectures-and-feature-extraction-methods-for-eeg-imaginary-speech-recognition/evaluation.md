Evaluator: a language model separate from the writer

# Evaluation: CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition (Rusnac and Grigore, Sensors 2022)

Sources checked: target source text (PMC9268757 HTML text; Tables 1-9, Secs. 2-6, reference list), Saha et al. Interspeech 2019 (Secs. 3.2, 3.5, Table 5), Panachakel et al. INDICON 2019 (Table I, Sec. V), Panachakel and Ganesan IEEE Access 2021 (abstract, Sec. III), STCCA 2025 (Sec. 3.2, Table 4), MultiDiffNet 2025, Van Dyck 2026 preprint, the two topic audits in the work dir, DOIs via the DOI registry.

What holds: the headline 37.58% (Table 5, C64-128/D64, 0.25 s, B0) and the Table 1 figure of 37.06% are quoted correctly. The protocol claim is correct: "50% of the timeframes from each recording were randomly distributed in the training set and 50% in the testing set" (Sec. 3.2). The quotes check out: Panachakel's "spurious accuracy due to data leakage" (Sec. V), "accidentally creates temporal correlation" (Sec. 2), "approximately 0.7" (Sec. 4.5) and "delays" (Sec. 5.1). The arithmetic is right: 15.8, 19.6, +16.2 / +76%, 1.8, 16 vs 4 windows and 9,984. The internal inconsistencies all check out: Table 3 vs Table 5, Table 6 caption vs header, the three-layer wording in Sec. 4.2, 624 vs 993, and kappa. Saha 2019's 53.36% is on a random 80/10/10 split of whole recordings, so "pooled model on whole held-out recordings" is right. Panachakel 2019's 57.15% is within-participant five-fold with every channel of a test trial out of training. I found no higher earlier 11-prompt KARA ONE figure on whole held-out trials, so 57.15% stands as the best prior. The M06 count of 9 of 70 matches the audit's design counts (7 time-domain, 2 frequency-domain, 0 unclassified). The M12 count of 6 of 10 with whole test trials out of training also holds; see finding 2 for the subgroup labels. Panachakel and Ganesan 2021 (online 2021-09-29) is about nine months before the target, so it is correctly prior. The labels [concurrent] for Proix 2022 and [later] for STCCA 2025 are right. All DOIs match their titles, venues and pages. The body is 6,857 characters. Nothing banned appears before the Appendix, and `short` has no slot codes.

## Findings

1. **Major. The standing "today" is unsupported and cites a weak later result.**
   - Text at fault: "today 57.15% is still the highest whole-trial figure (Appendix), and a [later] decoder reports 25.91% [[4]]". The same claim appears in verdict.json `standing.today`.
   - Evidence: both Appendix populations stop at 2021-12 ("first public before 2021-12"), so the Appendix holds no search of later work that could support "still". Naming only STCCA's 25.91% (six subjects, within-subject five-fold, Sec. 3.2 / Table 4) suggests the field has not moved. Stronger later 11-prompt KARA ONE figures exist under other conditions:
     - The M12 topic table this review appends to records TeleProNet 2025 at 93.84% and Hernandez-Galvan 2023, both few-shot with labelled test-subject support.
     - MVGSF (J. Neurosci. Methods 2025) reports 53.85% on KaraOne (protocol not given in the abstract).
     - MultiDiffNet 2025 gives at best 19.6% seen-subject and 13.8% unseen-subject on the 11 classes.
   - Fix: add a dated later-work screen of KARA ONE 11-prompt decoders to the M12 Appendix entry, using the later candidates already in the topic table. Then write "today" with its condition. For example: "no later 11-prompt result on whole held-out trials exceeds 57.15%. Higher later figures (93.84%, TeleProNet [later]) use labelled data from the test subject." Drop STCCA as the sole "today" anchor, or keep it only as an example of a later whole-trial result.

2. **Minor. Saha et al. 2019 (both papers) is mislabelled as "held-out subjects".**
   - Text at fault: "4 by held-out subjects [[6]], [[2]], [[9]]" (M12 section) and "held-out subjects 4 (... Saha et al. 2019 twice ...)" (Appendix).
   - Evidence: Saha Interspeech 2019 Sec. 3.2: "We randomly shuffle and divide the data (1913 signals from 14 individuals) into train (80%), development (10%) and test sets (10%)". The 28.08% and 53.36% in Table 5 are "on 10% test data". Leave-one-subject-out is used only for the comparison in Table 4 and the confusion matrix. The target's own Table 1 gives "Random shuffled data ... 80-10-10" for the ICASSP paper [9]. The review's Verdict itself calls [2] "whole held-out recordings", which contradicts the M12 label.
   - Fix: re-split the 6 as held-out subjects 2 (Zhao and Rudzicz 2015, Sharon and Murthy 2020) and whole-recording or whole-trial splits 4 (Saha 2019 twice, Panachakel 2019, Singh and Gumaste 2020). The 6 of 10 total and the `behind` verdict are unchanged.

3. **Minor. The prior conditions that decide comparability are left out of the Verdict prose.**
   - Text at fault: "53.36% Saha et al. reported for a pooled model on whole held-out recordings" and "57.15% Panachakel et al. reported on whole held-out trials".
   - Evidence:
     - Saha's figure covers 14 subjects (1,913 recordings), goes through an intermediate stage of six phonological classifiers, and comes from one 10% test split (Sec. 3.2, Table 5).
     - Panachakel's figure is within-participant (8 participants), uses 11 of 62 channels and the first 3 s, and votes across channels (Secs. III-V).
     - The target pools 8 subjects that remain after discarding six sessions (Sec. 3.1).
     The rule requires stating the conditions that decide the result. verdict.json has "within participants" but the prose does not.
   - Fix: add "(14 subjects, phonological-feature stage)" and "(within participant, 8 participants)" to the two clauses.

4. **Minor. Sun and Qin's split is classed inconsistently, and their result above the target is not mentioned.**
   - Text at fault: "split unit not stated 4 (Sun and Qin 2016, ...)".
   - Evidence: the target's Table 1 lists Sun and Qin [8] as "NES-G model; Leave-One-Out", with 41.5% on all 11 prompts. The review accepts Zhao and Rudzicz's "Leave-one-out" (the same table) as held-out subjects. The two cases should be treated alike, or the ambiguity stated for both. Sun and Qin's 41.5% is a prior 11-prompt figure above the target's 37.58%. It uses spoken-phase EEG (Sec. 2), which is why it is not the like-for-like anchor, and the review should say so.
   - Fix: label both "leave-one-out, unit as reported by the target". Add one clause to the Verdict or M06 noting that 41.5% [Sun and Qin, uses spoken-phase EEG] also exceeds the target.

5. **Minor. The closest frequency-domain channel-pair precedent on KARA ONE is missing.**
   - Text at fault: "2 frequency-domain coherence [[8]], [[5]]" and "two in the frequency domain".
   - Evidence: Bakhshali, Khademi, Ebrahimi-Moghadam and Moghimi, "EEG signal classification of imagined speech based on Riemannian distance of correntropy spectral density", Biomed. Signal Process. Control 59:101899 (2020-05). It builds channel-by-channel correntropy spectral density matrices from KARA ONE imagined speech: a frequency-domain cross-channel input on the target's own corpus, two years before the target. It is not cited by the target and is not in the collection.
   - Fix: add it as a prior, labelled as outside the collection, to the M06 narrative (frequency-domain channel-pair input 3, with denominator 71) and to the KARA ONE population (11). This strengthens the `standard` verdict.

6. **Minor. The authors' own earlier work is not identified.**
   - Text at fault: "the 'significant improvement' over 20.80% and 24.19% crosses splits with no significance test".
   - Evidence: 24.19% is reference [11], Rusnac and Grigore, CSCC 2020, which is the same authors' MFCC+CNN system with a "random shuffled data 80-10-10" split (Table 1). The comparison is against their own earlier pipeline, which also differs in filtering (0.5-100 Hz band-pass, Table 1).
   - Fix: write "over 20.80% [Cooney et al.] and the authors' own 24.19% (2020)".

7. **Minor. The state-of-the-art cell and line for M12 drop the deciding condition.**
   - Text at fault: "35.82%, held-out subjects [[9]]" (table) and "35.82% on held-out subjects (2020) [[9]]; the target is 1.8 points above the latter under an easier test".
   - Evidence: the review's own topic table records Sharon and Murthy's condition as "10 channels; spoken-phase EEG used in training". That is not the target's input condition, and the 1.8-point gap mixes the two.
   - Fix: add "10 channels, spoken-phase EEG in training" to the cell and the line, or put "–" in the cell and keep 57.15% as the like-for-like anchor.

8. **Minor. One inference overgeneralizes and one `<!--calc-->` marker is misused.**
   - Text at fault: "unlike the 1-50 Hz band-pass of earlier KARA ONE work (Table 1), so muscle activity during imagery can drive a full-band spectral covariance<!--calc-->".
   - Evidence: Table 1 lists 1-50 Hz for four entries, but 0.5-100 Hz for the authors' own [11] and 1-200 Hz for [8]. The `<!--calc-->` marker is for the review's own arithmetic, and this sentence has none. The claim can be made specific: at 1 kHz, a 0.25-s window gives 4-Hz FFT bins up to 500 Hz, so about 112 of 125 bins (about 90%) lie above 50 Hz. A covariance over bins is therefore dominated by the band that earlier KARA ONE work removed<!--calc-->. The time-domain covariance uses the same notch-only signal, but there low-frequency power dominates.
   - Fix: write "unlike the 1-50 Hz band-pass in four of six Table 1 entries". Replace the marker with the bin arithmetic above (that arithmetic carries the marker).

9. **Minor. The Verdict states an inference as a fact from the paper.**
   - Text at fault: "adjacent windows of one recording go to both training and test (Sec. 3.2)".
   - Evidence: Sec. 3.2 specifies only random 50/50 assignment of windows within each recording. That neighbouring windows cross the split follows from random assignment of 16 windows; the paper does not state it.
   - Fix: write "windows of each recording are split at random between training and test (Sec. 3.2), so neighbouring windows sit on both sides".

10. **Minor. Selection on the test set is not raised.**
    - Evidence: the headline is the maximum over 9 architectures × 3 windows × 3 spectrum smoothings × 2 activations, all reported on the same test set (Tables 3-6). The validation split (75/25 of training, Sec. 3.3) is never said to drive the choice. The spread across architectures at 0.25 s is 34.65-37.58% (Table 5).
    - Fix: add one bullet to "Where the claims outrun the evidence", or add the question "Which split selected the architecture and window?".

10 findings (1 major, 9 minor).
