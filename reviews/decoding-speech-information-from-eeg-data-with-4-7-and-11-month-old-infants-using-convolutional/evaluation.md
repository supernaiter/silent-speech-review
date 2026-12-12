Evaluator: a language model separate from the writer

Target: doi-10.1016-j.jneumeth.2023.110036 (journal accepted manuscript, Cambridge repository, sha256 675a4703...), merged with PsyArXiv 10.31234/osf.io/a6qfw v1. The OSF API gives date_published 2021-11-26 for v1 and lists no later version, so the window (prior before 2021-05, concurrent 2021-05 to 2022-05) is right. Tables 2-5 are the same in the preprint and the journal text.

## Points checked and confirmed

- (4) Abstract versus §4.2: confirmed. The abstract says "All three models demonstrated significant levels of performance for delta-band neural activity from 4 months of age". §4.2 says the CNN's group decoding "was significantly higher than chance for all band-age combinations excepting the 4-month delta band data", and its own conservative conclusion is that CNN delta decoding "is reliable at 7 and 11 months". §4.1 confirms that the linear model's 7-month data "did not exceed chance values". The authors state the CNN result themselves in §4.2 and §5 ("7 and 11 months for the CNN model"), so the overreach is in the abstract only. The review frames it that way.
- (3) Ridge parameter: confirmed against the journal §3.1. The text says leave-one-out "repeated across all trials", "exclusively employed to determine the optimal ridge parameter", "Subsequently ... utilised to train the model. Here about 80% of data were used to train". So test trials take part in choosing λ. The text does not state outright that selection came before the split; that follows from the order in which it is described. The sentence about λ selection is in the journal version only; the preprint's §3.1 omits it. The claim is acceptable as written. Optionally, word "before the 80/20 split" as "selected over all trials, then the model trained on about 80%".
- (5) Citations: checked against the DOI records. Attaheri et al., NeuroImage 247:118698 (issue 2022-02), bioRxiv 10.1101/2020.10.12.329326 posted 2020-10-12, so it is prior. Attaheri et al., PLoS ONE 19(12):e0313274 (2024-12-05), bioRxiv 10.1101/2022.11.02.514963 posted 2022-11-03, so it is later (more than 6 months after 2021-11-26). Its text confirms "122 infants recruited, 113 retained" and a backward mTRF. Vanthornhout 2018 JARO 19(2):181-191, Ciccarelli 2019 Sci Rep 9:11538, Zhang et al. Interspeech 2020 pp. 2517-2521, and Liu et al. Trends in Hearing 28 (online 2024-10-14) all match their titles. The target has volume 403, article 110036, issue 2024-03, and its DOI record was created 2023-12-19, which fits "journal version online 2023-12".
- (6) No linkedin.txt is correct. The runbook asks for a LinkedIn text only for reviews of new arXiv papers. This queue entry has priority null, and the target is a journal paper with a PsyArXiv preprint.
- Format: the body from Verdict to the Appendix is 6,859 characters <!--calc-->. There is no pipeline vocabulary before the Appendix, the text is English only, `short` has no slot codes, and every State-of-the-art cell in the table is "–". The Verdict has 5 sentences.
- Numbers checked against the paper: CNN Real 0.012/SE 0.006/p 0.047, intercept 0.101; linear Real 0.005, Delta×Real 0.014, intercept 0.04; MI–CNN ρ(41) = 0.305 at 4 months; 35 infants at all three ages; 30 filters, 75-unit dense layer; 70/10/20 split; 83 phrases of 3.5–6 s; "relatively hard-wired" (§5); "Data will be made available on request"; the three limitations the authors list in §5 (sung stimulus, parameter choices, N = 50).
- Later infant work: no later infant study in the collection uses a network. The later infant studies found by a title screen (Developmental Cognitive Neuroscience 2023 and 2026, Developmental Science 2026, a 2025 DLD preprint) use backward or forward TRFs or no decoder. "Today" holds.

## Findings

1. **major** — M06 verdict reasoning and the authors' §1 statement.
   Text at fault: "0 of the 32 apply a network to infant or child EEG (Appendix), as the authors themselves state for CNNs (§1)" and "the CNN shows no matched gain".
   Evidence: §1 actually says CNNs "have not yet been applied to infant data prior to our project (the Cambridge UK BabyRhythm project, see Gibbon et al., 2021)". Gibbon et al. 2021, "Machine learning accurately classifies neural responses to rhythmic speech vs. non-speech from 8-week-old infant EEG", Brain and Language 220:104968 (DOI record created 2021-06-07), is a same-group network applied to infant EEG. It falls in the concurrent window and lies outside the inclusion rule because it is a classifier without a speech input. The authors do not claim that no network has touched infant EEG. They claim the reverse for their own project. The format allows `ahead` for a first demonstration, so "no matched gain" alone does not answer that route. The verdict `standard` is still right: the per-listener CNN regressor is unchanged from adult work, which has 3 of 32 such regressors, including de Taillez 2017 and Ciccarelli 2019. The infant demonstration also rests on p = 0.047 at the base condition and fails the group test at 4 months in delta, and a same-group CNN on infant EEG appeared at the same time.
   Fix: replace the clause after "(Appendix)" with "and the same project had already applied a CNN classifier to infant EEG [Gibbon et al. 2021, concurrent]". Add one sentence saying why a first demonstration does not earn `ahead`: the network is the adult per-listener regressor unchanged, and the infant evidence is one marginal participant-level effect (p = 0.047) with the 4-month delta group test failing. Add Gibbon 2021 to the references as [concurrent], with doi:10.1016/j.bandl.2021.104968.

2. **major** — Table 4 MI row misdiagnosed as "the same mismatch".
   Text at fault: "The MI row in Table 4 (β = 0.005, SE = 0.007, t = 7.243) has the same mismatch". The fourth question also asks for corrected values for Table 4.
   Evidence: the CNN row (Table 3 Delta×Real: 0.003, 0.006, t 2.275, p 0.023) is copied: its t and p equal the linear row in Table 2 exactly, and 0.003/0.006 = 0.5 (two-sided p ≈ 0.62) <!--calc-->. The MI row is different. Its SE of 0.007 is ten times every other main and two-way SE in Table 4 (0.0005–0.0007). With SE 0.0007, t = 0.005/0.0007 ≈ 7.1 <!--calc-->, close to the printed 7.243. So this is most likely a misprinted SE, not a borrowed t and p. Table 1 supports both readings. For MI, Band × Type is F(1, 381) = 167.92, p < 0.001, so the MI conclusion stands. For the CNN, Band × Type is F(1, 381) = 0.33, not significant, so the CNN's real-data-only delta advantage has no support in the paper's own ANOVA. For the linear model, Band × Type is F(1, 423) = 5.99, √5.99 ≈ 2.45 <!--calc-->, consistent with the 2.275 that also appears in Table 3.
   Fix: "Table 3 gives the CNN's delta-by-real row as β = 0.003, SE = 0.006 with t = 2.275, p = 0.023, the t and p of the linear row in Table 2, although 0.003/0.006 gives t = 0.5 <!--calc-->; the CNN's own band-by-type test in Table 1 is F(1, 381) = 0.33, not significant. The MI row's SE of 0.007 is likely a misprint for 0.0007, which reproduces its t <!--calc-->, and Table 1 confirms the MI interaction." Limit the question to Table 3.

3. **minor** — Verdict overstates what the bad row carries.
   Text at fault: "The CNN's delta advantage rests on a table row that carries the linear model's t and p (Tables 2 and 3)."
   Evidence: the CNN's overall delta-over-theta effect is supported independently: Delta (vs Theta) β = 0.02, t = 3.492, p = 0.0005 (Table 3), and Band F(1, 381) = 70.05 (Table 1). Only the claim that the advantage holds "for the real data only" (§4.2) rests on the copied row.
   Fix: "The CNN's claim that its delta advantage holds for real data only rests on a table row that carries the linear model's t and p, and its own band-by-type test is null (Tables 1–3)."

4. **minor** — Wrong attribution of the "not comparable" caveat.
   Text at fault: "and the authors concede the outputs cannot be compared directly (§1)".
   Evidence: §1 says "it is not possible to directly compare the models due to their different output units". That refers to MI against Pearson r. The CNN and the linear decoder both output Pearson r against the same 1–8 Hz envelope, so the caveat does not cover that pair. The review's real point is its own and is stronger: the chance intercepts differ (0.101 against 0.04), and the two models use different splits (70/10/20 frames against about 80/20 trials). That makes the raw r values incommensurable.
   Fix: "and the two chance intercepts (0.101 against 0.04) show the scores are not on one scale, since the models use different splits and correlation segments (§3.1–3.2)."

5. **minor** — The effect in the M06 section lacks its condition.
   Text at fault: "Its real-minus-permuted effect, 0.012 r (p = 0.047, Table 3)".
   Evidence: with treatment coding and base cases theta and 4 months (§4), this coefficient is the theta-band, 4-month effect. The Verdict states this, but the M06 section drops it. The authors read it as holding "across the sample" (§4.2).
   Fix: add "(theta band, 4 months, the model's base case)".

6. **minor** — An Appendix count that holds only by construction.
   Text at fault: "MI score in place of a decoder 0".
   Evidence: the inclusion rule excludes "forward-only, cross-correlation or phase analyses", which are where MI studies of EEG and speech sit. The target itself says "The early literature was focused on mutual information (MI) and forward linear models (for example, see Gross et al., 2013; Cogan and Poeppel, 2011; ...)" (§1). A zero over a population that excludes MI by rule says nothing about MI's novelty.
   Fix: drop the count, or write "MI analyses fall outside the rule; the target cites earlier adult MI work (Gross 2013; Cogan and Poeppel 2011)".

7. **minor** — An unmatched adult number in the State-of-the-art line.
   Text at fault: "In adults one subject-independent network reaches a mean r of 0.167 on DTU trials [5] ([later], 2024), a different population and protocol."
   Evidence: the rules require State-of-the-art lines to be like-for-like. Adult DTU single-speaker reconstruction with a subject-independent model shares no population, stimulus, split or chance procedure with per-infant sung nursery rhymes. The sentence admits this and then gives the number anyway.
   Fix: delete the sentence, or keep it without the number as context ("adult networks have since moved to subject-independent models [5]"). The line should rest on the infant follow-up [3] alone.

8. **minor** — The clipping inference is worded as fact.
   Text at fault: "Negative per-trial correlations are set to zero for real and permuted data (§3.1)".
   Evidence: §3.1 states the clipping for ρ_m in Eq. 2. §3.4 says the permuted scores were computed "separately for each computational method" but does not restate the clipping. That the clipping also applies to permuted data is an inference, though a likely one.
   Fix: "Negative per-trial correlations are set to zero (§3.1), apparently also for the permuted scores (§3.4)", or put the point to the authors as a question.

Count: 8 findings (2 major, 6 minor).
