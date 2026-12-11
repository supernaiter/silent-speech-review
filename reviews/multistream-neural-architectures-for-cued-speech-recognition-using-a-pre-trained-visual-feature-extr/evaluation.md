Evaluator: a language model separate from the writer

# Evaluation: Sankar, Beautemps, Hueber, ICASSP 2022 (arxiv-2204.04965)

Sources checked: the target's text (papers/arxiv-2204.04965/source/text.txt, arXiv v1, 11 Apr 2022); Wang et al. 2021 cross-modal distillation (arxiv-2106.13686-cmkdcs, sc_text.txt); Wang, Gu et al. 2021 hand-shape model (arxiv-2106.14016); Liu et al. 2018 (isca-liu18h_cuedspeech); Liu et al. TMM, arXiv 2001.00854; Heracleous et al. 2009 (isca-heracleous09_cuedrecog); Sankar et al. 2023 (arxiv-2306.08290); EcoCued, Liu et al. 2024 (arxiv-2401.17604 v2); Papadimitriou and Potamianos 2025 (isca-papadimitriou25_interspeech); the published topic table components/M06/cued-speech-pose-feature-representation.json at origin/main b4f4956; Crossref for all 8 DOIs.

## Findings

### 1. Major: the "below the best" standing compares different splits
Text at fault (Verdict sentence 1, verdict.json `standing`, `short`): "the paper's 64.9% phoneme accuracy on a sentence-ordered split [1] was below the best earlier result, 79% from cross-modal distillation (77% for its plain CTC student) [2]"; short: "Below the best ... (64.9% vs 79% phoneme accuracy)".
Evidence: Wang et al. 2021 (Sec. 3.2) use "80% of the data for training, 10% ... for validation, and the other 10% for testing. These three parts of data do not overlap." This describes the parts, not the sentences. The corpus has every sentence twice. The review's own M12 section says the shuffled split adds more than 8 points, and the target measures exactly that (64.9 to 77.1 on the original CSF18, Table 1). The verdict then sets the 64.9% figure from a sentence-ordered split against 79% from a random split. That is the cross-protocol comparison the rules forbid, and it contradicts the review's main finding. On the nearest matched condition (shuffled split, original transcription), the target's 77.1% is 1.9 points below 79%<!--calc-->, inside the paper's stated ~4% interval (Table 1 caption). Wang's 77% plain CTC student is level with it.
Fix: restate the standing as "level within the interval on the shuffled condition (77.1% vs 79%, and 79.6% for the hand-shape model, see finding 2); on sentence-disjoint splits, level with the 2018 CNN-HMM (64.9% vs 61.5%)". Rewrite `short` and `standing.at_publication` the same way, for example "level with the best (within the 4% interval), not ahead".

### 2. Major: a stronger prior in the review's own population is missed (Wang, Gu et al. 2021)
Text at fault: "the best earlier result, 79%" (Verdict); `prior_best` in verdict.json.
Evidence: Wang, Gu, Yu, Li, Fang, Liu, "An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech" (Interspeech 2021, arXiv 2106.14016, first public June 2021, so prior). Table 4 gives phoneme recognition error Te = (ni+nd+ns)/N on the French LM corpus (CSF18): "Ours 20.37". That is 79.63% accuracy including insertions<!--calc-->, the same metric as the target's Acc. Sec. 4.2 says: "we randomly select 80% of the dataset as the training set and 20% ... as the test set. Five groups of data are randomly generated", so the split is random and sentence overlap is not controlled. This paper is one of the 8 priors in the review's own M06 count (counts_at_target_time, pid arxiv-2106.14016), yet its result is not used for standing.
Fix: name 79.6% (Wang, Gu et al. 2021) as the best earlier result on the random-split condition, with the same split caveat as Wang 2021. Add it to the references and bib. Keep the comparison against the target's shuffled 77.1%: 2.5 points, inside the interval<!--calc-->.

### 3. Major: the EcoCued "today" figure is lower than the prior best and is not a matched comparison
Text at fault: "today the best there is 24.8% phoneme-level error on a sentence-disjoint split, about 75% accuracy [4]"; the M06 and M12 State-of-the-art lines; table cells "24.8% phoneme CER, French one-cuer corpus".
Evidence: 1) About 75% is below the 79% and 79.6% priors named above, so "best today" cannot be lower than "best at publication" unless the condition changes, and the review does not say that it does. 2) EcoCued (Sec. IV-A) re-processes the corpus with "35 French phonemes", 30 fps, and a 4:1 split "without repeated sentences". Its Table IV does not rerun the earlier methods: "JLF3 [10] 25.8" is 100 − 74.2, Wang's own frame-level figure from Wang's 80/10/10 split<!--calc-->, and "CMML [14] 24.9" is also copied. EcoCued's 24.8% therefore leads a copied number from a different split and phoneme set by 1 point. 3) The M06 row labels it "French one-cuer corpus" with no condition, although the rules require the conditions that decide the result.
Fix: give the today standing by condition. On the shuffled or random split, nothing later in the collection beats 79.6% on the original transcription. The target's own 79.2% on CSF18V2 uses different references. On a sentence-disjoint split there is EcoCued at 24.8% CER on its 35-phoneme relabelling, which is not like-for-like with the 34-class Acc. In the M06 table cell either state these conditions or use "–".

### 4. Major: the M07 state of the art is an oracle figure
Text at fault: "**State of the art:** 70.7% word accuracy (2023) on CSF22 with lexicon, 5-gram model and rescoring [7]"; table M07 cell "70.7% word accuracy with 5-gram LM, CSF22"; slots.json M07 `sota`.
Evidence: Sankar et al. 2023, Table 1, row "Phonetic decoder + Lexicon + Dict + 5-gram LM + 30-best ... Word 71.4 ± 3.5 70.7 ± 3.5". The text says it keeps "the one for which the accuracy at the word level is maximum ... this configuration cannot be used in practice since the ground truth is not known at decoding time." The best figure a real system can reach is 58.5% word accuracy (lexicon + 5-gram + GPT-based rescoring).
Fix: replace it with "58.5% word accuracy (2023, CSF22, lexicon + 5-gram LM + GPT-2 rescoring) [7]" in the M07 section, the table and slots.json.

### 5. Minor: the M06 priors (Heracleous 2009, Papadimitriou 2021) carry more than they show
Text at fault: "coordinate inputs came earlier [5], [6]" (Verdict); "an uncited 2021 system combined 3D joint embeddings with CTC, as its authors state in a [later] paper [8]"; Appendix "landmark coordinates 0".
Evidence: Heracleous 2009 (Sec. 2.1) used "colour marks ... placed on the speakers' fingers" and painted lips: "For handshape modeling the xy coordinates of the landmarks placed on the fingers were used (i.e., 10 parameters)". The same review's appendix counts this paper under "no tracker-derived multi-joint coordinates". The verdict line should therefore say "marker coordinates", as the M06 body does. Papadimitriou et al. 2021 (UAHCI) is known only from the 2025 paper: Sec. 1 says "our previous works [13, 14], which incorporate 3D joint embeddings", and Table 2 has "TDS-CTC [14] H+M+P+Skel. – 32.58", which is British English only with no French result. The M06 reason rests partly on a paper whose text was not obtained (rules: do not rest a verdict on an unread paper). It is also a known prior with a joint-coordinate design that is left out of the design count, so "landmark coordinates 0 of 8" understates it. The verdict `standard` still holds because the front end is shown once and never isolated, as the review says.
Fix: rest the M06 verdict on "not isolated" and on the marker-coordinate precedent. Report the design count as "0 of 8 in the collection; 1 further known prior (Papadimitriou et al. 2021, British English) with 3D joint embeddings, no source text", and say in the text that it was evaluated on British English.

### 6. Minor: "replaces the CNN crops of all 8 earlier recognisers" is inaccurate
Text at fault (Verdict): "The landmark front end (M06) replaces the CNN crops of all 8 earlier recognisers (Appendix)".
Evidence: of the 8 priors, Aboutabit 2006, 2007 and 2008 and Heracleous 2009 use lip contour parameters and hand markers, not CNN crops. The M06 section itself says "CNN features ... or marker and contour parameters".
Fix: "replaces the CNN crops or marker and contour parameters of all 8 earlier recognisers".

### 7. Minor: the rows appended to the published M06 topic table
Evidence: the comparison against origin/main shows that no published key was changed or removed. Five slug-suffixed keys were added (counts_at_target_time_, usual_approach_, state_of_the_art_, known_item_recall_, read_fulltext_), so the table stays append-only. Defects in the added rows: (a) `read_fulltext_<slug>` labels isca-papadimitriou25_interspeech `"role": "prior"`, but it is a 2025 paper and [later] for this 2022 target. (b) The Wang 2021 quote "two pre-trained CNNs and one pre-trained" stops mid-phrase and does not show the design. (c) `state_of_the_art_<slug>` carries the EcoCued 24.8% figure without the 35-phoneme and copied-baseline caveat (finding 3). (d) `nearest_designs` correctly notes that Heracleous used physical markers, which matters for finding 5.
Fix: set role "later" for the 2025 paper. Quote a full clause for Wang, for example "the architecture of the student model consists of two pre-trained CNNs and one pre-trained artificial neural network (ANN)". Add the condition text to the SOTA row, or replace it as in finding 3.

### 8. Minor: "the only explicitly sentence-disjoint prior" is wrong
Text at fault (verdict.json `standing.basis`): "Against the only explicitly sentence-disjoint prior the paper is level".
Evidence: Liu, Feng, Beautemps, Zhang, IEEE TMM 2021 (arXiv 2001.00854, first public Jan 2020, cited by the target as [7]) also controls repetitions. Its Sec. VI says each repetition goes "either simultaneously to the training set or to the test set", over ten repetitions. It reports 76.63% correctness, a metric with no insertions, so it does not compare with Acc.
Fix: "against the sentence-disjoint priors with the same metric (Liu 2018; the TMM 2021 system reports correctness only)".

### 9. Minor: an author caveat is presented as the review's finding; the abstract figure is mismatched
Text at fault: "'Competes with more complex baselines' (Abstract): 9.3 points below the distillation figure the paper quotes"; Verdict "The abstract's claim to beat the earlier CNN-HMM rests on 3.4 points".
Evidence: in Sec. 3.4 the authors write themselves: "when considering the original CSF corpus, our system performs significantly worse than the one proposed in [13] (64.9% vs. 74.2%)". The abstract's claims are made with the 70.88% CSF18V2 figure, which is 3.3 points below 74.2<!--calc--> and 9.4 above 61.5<!--calc--> on changed references. They are not made with 64.9%.
Fix: credit the authors' Sec. 3.4 admission. State that the abstract's claims use the relabelled-reference figure, and that on matched references the margins are −9.3 and +3.4.

### 10. Minor: "is wrong" overstates the Heracleous point, and the target already cites that work's journal version
Text at fault: "'All previous studies in ACSR focus on phonetic decoding' (Sec. 1) is wrong: Heracleous et al. recognised 50 isolated words at 95.2% [5]"; Verdict "word-level cued speech recognition dates from 2009".
Evidence: Heracleous 2009 used whole-word HMMs on 50 or 100 isolated words (Sec. 2.2, Table 1: 95.2% multistream, normal-hearing cuer). The target's claim (iii) concerns word decoding of continuous sentences via a lexicon. The target cites the same group's 2010 Speech Communication paper as [4] ("Cued speech automatic recognition in normal-hearing and deaf subjects") and describes it only as vowel and consonant recognition.
Fix: "overstated: isolated-word recognition (50 words, 95.2%) existed since 2009 [5]; word decoding of continuous cued sentences is new here". Note that the target's own [4] covers that line of work.

### 11. Minor: body length
Evidence: from "## Verdict" to "## Appendix" the body is 7,252 characters, or 7,208 with the calc comments removed. That is above the 7,000 cap if the table is counted. Without the table it is 5,580.
Fix: if the gate counts the table, trim about 250 characters. The M12 paragraph repeats the 3.4/4.8 arithmetic already given in the Verdict.

### 12. Minor: process notes in the JSON
Text at fault (<slug>.json `verification_status`): "gates": "check_review, verify_quotes and audit_tally at 0 FAIL"; "unresolved": "... its text was not obtained".
Evidence: these are pipeline and process notes, banned in JSON by the writer lessons.
Fix: drop "gates". Reword the unresolved item as a fact about the paper ("Papadimitriou et al. 2021 is characterised from its authors' 2025 description").

## Checked and correct
The numbers 64.9, 70.9, 77.1, 79.2, 63.5, 58.8, 70.2, 68.52, 72.33, 1,105 words, 42 and 21 landmarks, the 6-point and 8-point gains, 60.1 vs 61.5, ~25% word correctness, and ~4% interval all match the target. The Liu 2018 quotes and its 64% training share (80% × 80%)<!--calc--> are correct. The Sankar 2023 quote "are not suitable for recognition" and 27.7 → 52.9 are correct. The 77.5% baseline equals the target's decoder (Sankar 2023 ref [8]). Wang 2021 77% and 79% (Table 2) and 74.2% (Table 1) are correct. All 8 DOIs match their titles, venues, years and pages in Crossref. Prior, concurrent and later labels in the References are correct (Papadimitriou UAHCI, July 2021, is prior). Before the Appendix there are no banned words and no slot codes in `short`. The M12 section names the conclusion it undoes.

Count: 12 findings (4 major, 8 minor).
