Evaluator: a language model separate from the writer

# Evaluation: Reconstructing voice identity from noninvasive auditory cortex recordings (pmc-12782554-voiceid)

What I checked against the paper's source text in the collection: every number in the Verdict, M12 and M06 sections and in "Where the claims outrun the evidence"; the statistics descriptions in Methods, the Figure 5 caption and the appendix tables; the Discussion priority claim; the public reviews and author responses. I also read the comparators Akbari 2019, Mesgarani & Chang 2012, Park 2023, Mizuno 2026, Aglieri 2021 and Geng 2025, checked DOIs against Crossref and arXiv ids against arXiv, and reran check_review.py (0 FAIL, 1 read-budget WARN, body 6,871 characters).

Confirmed as correct:
- The sensor is fMRI throughout. The review never calls the target MEG; MEG appears only for Faisal 2015.
- The machine tests treat seeds as samples. The Methods say "random classifier initializations of classifiers (2 hemispheres x 20 seeds = 40)", and the Figure 5 caption says the "s.e.m. across 40 random classifier initializations".
- The binomial arithmetic is right. P(X>=3 | n=18, p=1/17) = 0.086. For gender, 13 of 18 are needed: P(X>=13) = 0.048, while P(X>=12) = 0.119.
- Left-pTVA gender is 66.67 ± 0.02 with t = 4.59E+03 and 19 degrees of freedom.
- The listener identity values are right: A1 60.28, mTVA 46.29, pTVA 63.33, aTVA 51.01 and pooled TVAs 53.54 (dof 17), with left A1 at 72.22 (dof 8).
- The gender inconsistency stands: 61.75/55.77 in the Results against 63.06/54.17 in the appendix tables.
- Akbari's 80% listener gender for the DNN-vocoder is correct.
- Mizuno's 7.18% speaker probing accuracy is right: 432 development utterances, chance 1/18, one listener.
- The Discussion priority sentence exists: "to our knowledge, the first fMRI-based voice reconstructions to preserve voice-related identity information".
- The quote "likely corresponding to vowels" is in the Methods.
- The window labels are right: bioRxiv v1 is dated 2024-02-28, so the concurrent window runs 2023-08-28 to 2024-08-28. Park's arXiv 2306.11629 is 2023-06-20 (prior) and Mizuno's arXiv 2608.16360 is 2026-08-17 (later).
- All DOIs resolve to the cited titles, venues and years.

## Findings

1. **Major: earlier fMRI speaker-identity decoding is missing, including a paper by the same group.**
   - Text at fault (M12): "the closest priors are invasive and gender-only [[2]], non-invasive without a speaker test [[5]], or classify the talker from ECoG responses, not from sound [[6]]".
   - Text at fault (Verdict): "this was the first test of speaker identity in sound reconstructed from non-invasive recordings".
   - Evidence: Aglieri, Cagna, Velly, Takerkart and Belin 2021 is in the collection as pmc-7803954-fmriid, and the target cites it ("FMRI-based identity classification accuracy in left temporal and frontal regions predicts speaker recognition performance", Sci Rep 11:489). It classified speaker identity from fMRI patterns with MVPA: N = 40, 3 speakers, chance 33%. Two of its authors, Takerkart and Belin, are authors of the target. Aglieri cites Bonte et al. for the same strategy, and the target also cites Formisano-lineage work. These priors decode identity non-invasively without a reconstruction. They do not undo the reconstruction-specific `ahead`, but the rules require counting the group's own earlier designs. Without them, a reader can take the Verdict's "first test of speaker identity ... from non-invasive recordings" broadly.
   - Fix: add Aglieri 2021 as a same-group prior. Suggested sentence: "speaker identity had already been classified from fMRI response patterns by the same group (3 speakers, chance 33%, N = 40), without a reconstruction". Say the first-ness covers identity carried by reconstructed sound only, and add the paper to References and to the Appendix population note.

2. **Major: the listener test is called sound, but its own statistics pool hemispheres as samples.**
   - Text at fault: "The listener test, with 9 retained listeners as the unit, is sound".
   - Evidence: the identity one-sample tests are t(17) for A1, pTVA and the other combined ROIs, and t(8) per hemisphere. That makes 18 observations from 9 listeners, so each listener's left- and right-hemisphere scores enter as separate samples. Gender and age use t(25) from n = 13 listeners (Results, "n=13"; "55.77±10.84, t(25)").
   - The 18 test stimuli are a fixed set shared by all listeners, so stimulus variance is not in the error term.
   - The 9 listeners were kept after a performance screen on the original stimuli ("9/12 participants performed above the threshold of 64%", Methods).
   - The same objection the review raises against the machine tests (non-independent samples) applies here in a milder form.
   - Fix: replace the sentence. Suggested: "The listener tests also count each listener twice (left and right reconstructions; t(17) from 9 listeners, t(25) from 13) and treat the 18 stimuli as fixed." Then soften "What holds" accordingly.

3. **Major: the A1 contradiction is presented one-sidedly in the Verdict, `short` and M12.**
   - Text at fault: "Listener data contradict the claim ... A1 scored 60.28%, the voice areas together 53.54%"; "from A1 as much as from the voice areas"; and in `short`, "A1 matches the voice areas".
   - Evidence:
     - (a) The pooled 53.54% includes mTVA (46.29%), which the paper itself does not single out for identity ("gender and identity best preserved in the pTVA- and, to a lesser extent, in the aTVA-based reconstructions", Discussion).
     - (b) pTVA alone is higher than A1 for listeners: 63.33% against 60.28%.
     - (c) The A1 listener figure is driven by left A1 (72.22%); right A1 is 48.33%, below chance.
     - (d) In machine identity, A1 is at chance (5.81 ± 6.72%, not significant) against pTVA at 16.18% and pooled TVAs at 10.15%. In machine gender, A1 is 61.11% against pTVA at 63.89%. The Discussion sentence covers both machine and listener results ("better gender, age, and identity classification than those based on A1", citing Figure 5).
   - The contradiction is real for the pooled-TVA listener identity score. It does not support "from A1 as much as from the voice areas" as a general conclusion.
   - Fix: say "pooled voice areas do not beat A1 in listener identity (53.54% vs 60.28%), and A1's score rests on the left hemisphere (72.22% vs 48.33%); pTVA (63.33%) and machine identity (A1 5.81%, at chance) still favour pTVA, within the statistical caveats above". Make the same change in `short`, `standing.basis` and `expert_take_long`.

4. **Major: the comparison with Mizuno 2026 is not like-for-like.**
   - Text at fault (Verdict): "the one later non-invasive test stays near chance, 7.18% against 5.56%".
   - Text at fault (M12 State of the art): "the target is 2.8 times chance against 1.3, on 18 stimuli against 432<!--calc-->".
   - Text at fault (table cell): "[[3]] (2026): 7.18% 18-speaker probing from EEG, chance 5.56%".
   - Text at fault (`standing.today`): the same comparison.
   - Evidence: Mizuno's speaker probing accuracy "measures how much speaker identity is linearly decodable from the encoder latent representation h". It is a linear SVM on utterance-averaged encoder states, with the 18 speakers shared between training and evaluation. It is not measured on reconstructed audio. Mizuno's measure on the reconstructions is speaker-encoder cosine similarity (0.176), which has no chance reference. The target's 16.18% is a 17-way classifier on decoded voice-latent coordinates of 18 averaged test stimuli. Sensor, listener count, stimuli, unit and metric all differ, and the ratio-to-chance sentence presents them as comparable.
   - The audit itself records "measured on encoder states, not on reconstructed audio".
   - Fix: drop the ratio sentence. Set the M12 state-of-the-art cell to "–", or label it "different measure: speaker probing of EEG encoder states (Mizuno 2026), 7.18%, chance 5.56%". In the Verdict and `standing.today`, write: "no later non-invasive study reports a matched speaker-identity test on reconstructions; the nearest, Mizuno 2026, probes EEG encoder states (7.18%, chance 5.56%, one listener)".

5. **Minor: the seed criticism is not credited to the public reviewer.**
   - Text at fault: "Machine significance is overstated: the tests count 40 classifier initializations as samples" and "Two named conclusions fall to the statistics."
   - Evidence: Reviewer #1 (public review and recommendations) wrote that because "logistic regression is a convex optimization problem ... these multiple initializations of the classifier were likely not entirely independent". The authors switched to a Wilcoxon test for Fig. 1c-e only ("we have revised our analyses and used a Wilcoxon signed-rank test", author response). The brain-reconstruction tests in Fig. 5a-c kept the 40-initialization t-tests.
   - Fix: credit the reviewer, and state the review's actual addition: the revision left the Fig. 5a-c tests unchanged, and the stimulus-level count is about 3 of 18.

6. **Minor: the appendix table numbers do not match the paper's own citations.**
   - Text at fault: "(Appendix 1, table 9)" for left-pTVA gender and "(Appendix 1, table 16)" for left-A1 listener identity.
   - Evidence: the Results cite machine gender, age and identity as "Appendix 1—table 8; Appendix 1—table 9; Appendix 1—table 10", and the listener one-sample tests as "Appendix 1—Tables 13–15", with 16–17 for the model and ROI comparisons. In the PMC version, the table captions are offset by one from the table contents. The review followed the captions.
   - Fix: cite by content, e.g. "Appendix 1, machine gender-decoding table" and "Appendix 1, listener identity-discrimination table", or use the Results' numbering (table 8; table 15).

7. **Minor: the repetition count is incomplete.**
   - Text at fault: "averaged over 60 repetitions (Methods; Fig. 4a)".
   - Evidence: the Methods say "6 'test' stimuli were presented 25 times (150 trials)" for participant 3 (notes item t7).
   - Fix: write "averaged over 60 repetitions (25 for participant 3)".

8. **Minor: the standing is dated to the first public version but uses version-of-record numbers.**
   - Text at fault: "At first public (February 2024) ... reached 16.18% ... 63.33%".
   - Evidence: the statistics were revised after the eLife reviews (author responses). The numbers quoted are from the 2026 version of record. bioRxiv v1 could not be fetched (403) to confirm they are unchanged.
   - Fix: confirm the v1 values, or write "in the version of record" for the numbers while keeping the February 2024 priority date.

9. **Minor: the basis for `ahead` should be the design, not the result.**
   - Text at fault: "Verdict: ahead, as a first demonstration."
   - Evidence: the review argues that the machine identity score cannot be separated from chance (finding 2 qualifies the listener test). The `ahead` therefore rests on being the first to introduce a speaker-identity test on reconstructions, which is a design criterion under rule 7.
   - Fix: write "ahead by design: the first speaker-identity test on reconstructions; the size of the identity effect is contested below".

10. **Minor: "not separable from chance" depends on counting 18 items.**
    - Text at fault: "about 3 of 18 stimuli, not separable from chance by a binomial test (p = 0.09)<!--calc-->".
    - Evidence: each stimulus has two hemisphere-specific reconstructions, and the 40 classifier runs span both. Counting 36 reconstructions with about 5.8 correct (16.18%) gives P(X>=6 | 36, 1/17) = 0.018. Hemispheres from the same participant and stimulus are not independent, so 18 is the conservative count and 36 overstates the evidence. The truth lies between the two.
    - Fix: write "at the stimulus level (18 items) p = 0.09; counting the two hemispheres separately gives p of about 0.02, which double-counts each stimulus"<!--calc-->.

Count: 10 findings (4 major, 6 minor).
