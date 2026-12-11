Evaluator: a language model separate from the writer

# Evaluation: decoding-semantics-from-natural-speech-using-human-intracranial-eeg

Sources checked: the target main text (PMC11844374.1, bioRxiv v1, the only version: the bioRxiv API lists v1 only, 2025-02-11, not yet published in a journal), the Supplementary Materials and Methods (media-1 text in the work-aux folder), notes.json, both audits, slots.json, verdict.json, linkedin.txt. I also searched the collection and the web for counterexamples (Zada 2024 Neuron and Goldstein 2025 NHB on conversation: encoding only, so correctly not counted) and checked every DOI against Crossref.

Numbers checked against the paper and found correct: 20.9 ± 3.4%, 10% chance, 10.0% permutation, 26.50%, 14 participants, 16–92 min, 2,696 / 621 words, 15.9% vs 15.1% across seven consonant classes for the first phoneme (Supp.), 23.3% FastText, 20.7% GloVe, 16.4% three-region, 19–23% across windows (Fig. S3), 1908 channels, Wilcoxon one-vs-all selection described separately from the stratified 5-fold split (Supp.), Table S2 contents (a numbers cluster, a cluster with "uh, um, phew, ugh, oh, ah", and function words), and the "insufficient for any clinically useful decoding system" quote. The prior values (Jamali 31% / 11% over 9 domains; Nagata 73.1%, with per-fold Wilcoxon selection; Card 97.5%; Herff 28 left / 40 right) match notes.json. All ten DOIs resolve to the stated titles, venues and years.

## Findings

1. **Major. The M04 `ahead` and the "first decoder of word meaning" standing depend on a population boundary that the review's own main critique weakens.**
   Text at fault: "At publication this was the first decoder of word meaning from unscripted conversation", "The task (M04) is ahead by design: none of 5 earlier intracranial decoders of word meaning used unscripted speech (Appendix), though text decoding in self-paced conversation already existed [[3]]", and slots.json M04 `"verdict": "ahead"`.
   Evidence: M04 is the use-time action. Card et al. already decoded every word an intracranial user produced in self-paced, unstructured conversation (97.5% word accuracy; "prompted and unstructured conversational settings", Introduction; preprint first public 2023-12-26, so prior). The usual approach on M04, conversation versus presented items, therefore already existed in prior intracranial decoding. It is new only inside a population that excludes word-identity decoders by its inclusion rule. That exclusion matters here: the target's labels are a fixed function of word type (Supp.: clusters are built over the participant's unique words). Any decoder that recovers the word also recovers its cluster, so Card's output gives each conversational word's embedding cluster at far higher accuracy. The review's own central reservation is that the target's decoder may be using word identity, frequency or part of speech rather than meaning. Given that reservation, "first decoder of word meaning" and "ahead by design" claim more than the review itself says the evidence supports. Rule (a) asks that no earlier study have the same design at this component, and Card does at M04. Neither the Appendix nor the M04 section justifies why the boundary excludes word decoders for this slot. The writer rules say to apply one setting definition and to count precedents from any signal.
   Fix: either (i) set M04 to `standard` (conversational use-time decoding: Card 2024, prior) and place the novelty under rule (c) as the first demonstration of decoding embedding-cluster labels from conversation with non-motor sEEG coverage, naming Card as the closest prior; or (ii) keep `ahead`, but add an Appendix sentence that justifies the boundary, and reword the standing to "first report of decoding word-embedding clusters from unscripted conversation". In either case the Verdict should say that a word decoder such as Card's gives these labels trivially, and that the target has not shown that its signal goes beyond word identity. Update verdict.json `standing.basis`, `short` and linkedin.txt to match.

2. **Major. The prior population misses an intracranial semantic-category decoder, so "none of 5" / "4 of the 5" and the known-item recall are wrong.**
   Text at fault: "none of 5 earlier intracranial decoders of word meaning", "4 of the 5 earlier studies decoded experimenter-defined categories", the Appendix "Prior population: 5 unique studies … Known-item recall 1.0 (5 of 5)", slots.json M04/M06 `n: 5`, and linkedin.txt "none of 5 earlier".
   Evidence: Wang, Degenhart, Sudre, Pomerleau, Tyler-Kabara (2011), "Decoding semantic information from human electrocorticographic (ECoG) signals", EMBC 2011, pp. 6294–6298, doi:10.1109/iembs.2011.6091553 (Crossref-confirmed). Four ECoG subjects named pictures of objects from different semantic categories, and the categories were classified with Gaussian naive Bayes and SVM. It falls inside the stated inclusion rule (decoders that classify word meaning from intracranial recordings under any task; picture naming counts as cued production, the same task as the included Rogers 2021 and Cox 2024). It is cited by Nagata 2022, a prior the review read, and appears in the reference lists of several papers in the collection (grep "Decoding semantic information from human electrocorticographic"). Under the lessons, a known study without source text is counted, not dropped. I also checked the senior author's own earlier work: Chan, …, Cash, Halgren 2011 (J Neurosci) uses statistical contrasts, not a classifier, so it correctly stays out.
   Fix: make the prior population 6. M04: listening 2, covert judgment 1, cued naming 3, conversation 0, so the conclusion "none used unscripted speech" holds as "none of 6". M06: experimenter-defined categories 3, so the usual approach is "5 of 6" fixed categories or semantic-space regression. Update the Verdict, table cells, slots.json n/matched, extra.json, the Appendix and linkedin.txt, and lower the known-item recall or report it on the corrected set.

3. **Minor. The Card preprint date is wrong.**
   Text at fault: Reference 3, "Prior; preprint posted April 2024."
   Evidence: medRxiv 10.1101/2023.12.26.23300110 v1 was posted 2023-12-26, and v2 on 2024-04-10.
   Fix: "Prior; medRxiv preprint first posted December 2023." The label stays prior.

4. **Minor. The word-type leakage critique is sound but stated a notch too strongly, and it picks a weaker comparator than it could.**
   Text at fault: "folds are stratified over tokens (Supplementary Methods), so the same words sit in training and test", "frequent words sit in both training and test folds" (Verdict), and "Goldstein et al. designed their test so a frequency-only guesser scores at chance [[4]]".
   Evidence: the supplement says only "observations were first split into training and testing sets using a stratified 5-fold split". The reading that observations are tokens, and so with about 4.3 tokens per type repeated types fall on both sides, is near-certain, but it is still an inference. The critique itself holds. Labels are a fixed function of type (clusters built over unique words, Supp.), and one cluster gathers fillers ("uh, um, phew, ugh, oh, ah", Table S2), whose production differs from content words in timing and prosody. That would let the decoder learn identity or word class rather than meaning. Goldstein's classification also kept repeated words (≥5 repetitions) in both training and test, so it shares the type overlap. It is a valid comparator only for the frequency baseline, which is how the sentence uses it. A stronger like-for-like contrast is the same group's Jamali 2024, which tested on "randomly selected subsets of words not used for training" (notes p17).
   Fix: write "a stratified split over word tokens almost certainly places repeated words in both training and test", and add the Jamali held-out-word test as the design this paper did not keep. Optional: a public PREreview (prereview.org, review 15165844) already raised the interjection and non-content-word confound. Crediting it is not required, but avoid implying the filler point is new.

5. **Minor. The class-balance baseline is unexamined.**
   Evidence: clusters hold "between 2% and 20% of the produced words" (Results). With a raw accuracy metric, a majority-class guesser could approach or exceed 20.9%. The permutation control at exactly 10.0% implies balancing or a balanced metric, and the paper does not state which. The review asks about the filler cluster but not this.
   Fix: add to Questions: "Is accuracy balanced across clusters, and what does a majority-class or frequency-weighted guesser score?"

6. **Minor. The M12 cell contradicts the body.**
   Text at fault: the M12 choice "Accuracy vs permutation; selection placement and fold structure not stated" against the body's "folds are stratified over tokens (Supplementary Methods)".
   Fix: "fold grouping (by word type or segment) not stated".

7. **Minor. The `<!--calc-->` marker is used on an inference rather than on arithmetic.**
   Text at fault: "which is also what slow topic-level activity would give when neighbouring words share clusters<!--calc-->".
   Fix: drop the marker and keep the sentence worded as an inference ("would also be expected from …"). Also note that 500 ms pre-onset windows of adjacent words overlap in fluent speech, which strengthens the point and is checkable by the authors.

8. **Minor. The authors' own priority claim is not credited.**
   Evidence: Discussion: "this work represents a crucial first step in decoding lexical semantic features during natural speech production" (notes t21). The standing presents "first" as the review's own finding.
   Fix: attribute the claim ("The authors call it a first step (Discussion); within intracranial word-meaning decoders the review confirms …").

9. **Minor. The state-of-the-art cells cite the target itself.**
   Text at fault: M04 and M06 state-of-the-art cells "20.9% over 10 clusters … (this paper, 2025)".
   Evidence: the target listed as its own state of the art is a known defect of the preparation step. With no other result on the same task and condition, the cell rule gives "–".
   Fix: use "–" and keep the "only result" statement in the prose.

10. **Minor. linkedin.txt carries findings 1 and 2.**
    Text at fault: "Standing: 20.9% over 10 word2vec clusters against 10% chance is the first result of its kind; none of 5 earlier intracranial decoders of word meaning used unscripted speech" and "Against the field: the task is ahead".
    Fix: after the review is corrected, say "none of 6", phrase the standing as the first report of embedding-cluster decoding from conversation, and drop "the task is ahead" if M04 changes. The rest matches the review: the numbers, Card's 97.5%, the reservations and "none has followed" (no later conversational meaning decoder found in the collection or by web search). One wording fix: "same frequent words appear in training and test folds" should read "almost certainly appear", for the reason in finding 4.

Format checks passed: English only, and no banned or pipeline words before the Appendix (the "prep" hit is the word "preprint"). Body without the generated table is 5,469 characters. `short` has no slot codes. The M12 discussion undoes a named conclusion (the meaning claim). Labels are prior / [concurrent] / [later] within ±6 months of 2025-02, all correct apart from finding 3.

Count: 10 findings (2 major, 8 minor).
