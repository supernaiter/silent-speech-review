Evaluator: a language model separate from the writer

# Evaluation: Towards Sentence Level Imagined Speech Generation from EEG signals (isca-rastogi25-imagsent)

Sources checked: target text (wiki `papers/isca-rastogi25-imagsent/source/text.txt`, sha256 9071793c…, identical article to `isca-rastogi25_interspeech`), Krishna et al. 2020 (`arxiv-2002.03851`), Kim et al. 2025 (`arxiv-2510.27247`), EEG-to-Voice (`arxiv-2512.22146`), both topic audits, notes/claims, verdict.json, slots.json, extra.json, linkedin.txt, Crossref for the DOIs. `check_review.py`: 0 FAIL, 0 WARN, body 6,875 characters.

## Checked and correct

- 48.92% is the training figure: Table 2 has "Masked Accuracy" next to "Validation Masked Accuracy" (27.27%), and Table 1 labels the matching columns "Training Masked Accuracy" / "Validation Masked Accuracy". The relative drop of 44% is correct ((48.92−27.27)/48.92 = 44.3%).
- Krishna et al. 2020: 83.34% WER for "72 total sentences or 30 unique sentences" (Sec. 6, Table 1), random 20% test, four subjects reading in the mind, CTC with an external 4-gram LM. The numbers and conditions are right, and it is the prior.
- Kim et al. 2025: 474 trials split 444/30 with unseen test sentences (Sec. II-A). 31.35% imagined phoneme accuracy is Table V, delta band, "from a representative subject". arXiv 2510 and TNSRE 33:4338-4348 are about 2 months after the August 2025 target, so the [concurrent] label is right.
- DOI: 10.21437/Interspeech.2025-2752 is printed on p. 5558 of the paper and resolves at Crossref to this title, pp. 5558-5562. 10.21437/Interspeech.2025-2670 returns 404 and appears only in the sibling wiki manifest `isca-rastogi25_interspeech/source/manifest.json`. The review correctly uses 2752.
- M12 section is justified: the missing sentence-disjoint test undoes named conclusions, "generalizes well to new subjects as well as unseen words and sentences" (Sec. 1) and "able to construct words and sentences beyond those present in the training set" (Sec. 5).
- The other DOIs and arXiv ids match their titles (Dash, Chisco, Wang & Ji AAAI 36(5) 5350-5358, EEG2TEXT, Yin, NeuGPT, Jo).

## Findings

1. **major**. Text: "7 of 9 earlier decoders of covert sentence material from scalp EEG or MEG already generated tokens" (Verdict; repeated in the M06 Usual approach, the table and linkedin.txt).
   - Evidence: in the audit's own prior population, all 7 token generators are silent reading of displayed text: five ZuCo natural-reading decoders (2112.02690, 2405.02165, 2501.06326, Jo et al.), Yin (ZuCo plus fMRI listening), NeuGPT (EEG reading) and Krishna (sentences shown on screen, read in the mind). Both imagined-speech decoders, Dash (MEG phrases) and Chisco, classify. The audit's `imagined_speech_subset` reports that 1 of 3 imagined-speech priors generates tokens.
   - Why it matters: for the target's actual condition (imagined production), the authors' contrast with "the conventional classification based approach" is broadly right, and the review overstates the case against it. `standard` still holds by precedent, because Krishna (CTC + LM) and Wang & Ji (pretrained generator) predate the paper.
   - Fix: give both counts in the Verdict and in the M06 opening, e.g. "7 of 9 priors generate tokens, all from silent reading of displayed text. Of the 3 imagined- or inner-speech priors, 2 classify and 1 (Krishna et al.) generates." Keep `standard` on the ground that generation from covert-sentence EEG existed. Soften "fits the word and vowel studies it cites, not Krishna" to concede that the contrast holds for imagined speech apart from Krishna. Mirror this in linkedin.txt.

2. **minor**. Text: "Verdict: behind the best comparable work: Krishna et al. (held-out trials), the three sentence-disjoint studies and Jo et al. (noise input) each meet a condition the paper lacks".
   - Evidence: the paper does report a held-out score, 27.27% "Validation Masked Accuracy" (Table 2), on a random 80:20 split (Sec. 3.2). That is the same kind of partition as Krishna's random 20% test, so held-out trials are not a condition the paper lacks. Only its headline lacks it. `behind` survives on sentence-disjoint testing: exactly 3 of 9 priors (Wang & Ji, Yin, NeuGPT), all reading tasks, with the best one (Wang & Ji) read.
   - Missed support: Krishna also tested on an unseen subject, 92.55% WER training on three subjects and testing on the fourth (Sec. 6). That prior meets the "new subjects" condition the target claims.
   - Fix: drop Krishna's held-out trials from the list. State that the rule is met by 3 sentence-disjoint priors (silent reading) with Wang & Ji read. Add Krishna's leave-one-subject-out test against the new-subject claim.

3. **minor**. Text: "The 80:20 split runs within subject clusters over trials of the same 30 sentences (Sec. 3.2), so every validation sentence and subject is also in training." Also linkedin: "Validation trials repeat the same 30 sentences and subjects seen in training".
   - Evidence: Sec. 3.2 says only "the data from each cluster was split into training and validation set in the ratio 80:20" and does not state the unit. Subject overlap is an inference. It is supported by the Abstract's "mixed subject approach for both training & evaluation", which the review does not cite.
   - Fix: cite the Abstract phrase and word the subject part as an inference ("the Abstract's 'mixed subject approach' implies validation subjects also appear in training"). The sentence overlap can stay, since 30 sentences with 312 recordings each cannot be absent from an 80% random split.

4. **minor**. Text: Verdict/standing "the best result today, 31.35% phoneme accuracy on imagined sentences absent from training for one representative subject [3]".
   - Evidence: this is a harder condition (unseen sentences, a single subject's band analysis) than the target's closed set of repeated sentences. A concurrent matched-condition result is missed: EEG-to-Voice (arXiv 2512.22146, Dec 2025, about 4 months after the target, so [concurrent]). It decodes imagined speech from scalp EEG on a closed set of 10 words and sentences, random 2:1:1 trial split with every class in each split, subject-specific, 23 participants. It reports imagined-speech WER 0.4346 ± 0.0525 (4-s condition) and 0.4748 ± 0.0947 (2-s), against Krishna's 83.34%. The audit lists it as concurrent but the review never uses it.
   - Fix: give two "today" anchors in standing and in the M06 State of the art. For the closed set with held-out trials (the target's own condition), cite 43.46% WER [concurrent] (2512.22146). For unseen sentences, cite 31.35% phoneme accuracy, one representative subject [concurrent] (Kim).

5. **minor**. Text: "The strongest confound is the 5 s listening period inside each trial, which the input appears to include." The bullet also says "with no imagery window named".
   - Evidence: the paper gives enough to state this without hedging. Trials are 11 s (5 s perception, 1 s preparation, 5 s imagery; Sec. 3.1), and all trials are interpolated "to 11s (2750 data points)" at 250 Hz (Sec. 3.2). 2750/250 = 11 s, so the stated input length equals the whole trial, listening included.
   - Missed reference: the target's own reference [29], Valle et al. 2024 (J. Neural Eng. 21:056044, "Identification of perceived sentences using deep neural networks in EEG"), is from the dataset's authors and identifies perceived sentences from EEG. It directly supports the confound and is not named.
   - Fix: replace "appears to include" with the 2750-point arithmetic (marked <!--calc-->), and name Valle et al. through the target's citation as evidence that perceived-sentence identity is decodable.

6. **minor**. Text: "whose EEG features pass through a transformer into pretrained BART [[7]]".
   - Evidence: [7] is EEG2TEXT (Liu et al. 2024), a later prior, not the source of BART or of Wang & Ji's design. The citation reads as attribution of BART.
   - Fix: "...into pretrained BART, as do later priors such as EEG2TEXT [7]". Alternatively, move [7] to the count sentence.

7. **minor**. Text: "Masked accuracy is the share of masked tokens the fine-tuned BERT predicts (Sec. 4.2), a score of the pretraining stage, not of generated sentences."
   - Evidence: Sec. 4.2 defines it as "the ratio of the masked tokens correctly predicted by the fine-tuned BERT model to the total number of masked tokens". Attributing it to the pretraining stage is an inference from its placement under "Learning Masked Representations". The review's own Question 2 shows the referent is unclear.
   - Fix: "reported under the masked-representation stage (Sec. 4.2), not a score of freely generated sentences".

8. **minor**. Internal inconsistency not raised.
   - Evidence: Sec. 4.2 says performance "reduces with the increasing complexity" for the number of heads (Fig. 3c tests 4, 8 and 16), yet the selected configuration uses 8 heads.
   - Corroboration for the review's worst-value reading: the same configuration (pooling 2, embedding 1024, others at worst) appears twice, at 40.30%/22.73% in Table 1 row 1 and 40.12%/22.73% in Table 2 row 4. This also shows a training spread of about 0.2 points between runs.
   - Fix: add to the claims-outrun bullet on ablations, or to Question 3.

9. **minor**. Text: Verdict "The claims of a first demonstration and of generalisation ... are untested."
   - Evidence: the review's own bullet says the first-demonstration claim "is contradicted by Krishna et al. ... and by Chisco".
   - Fix: "The first-demonstration claim is contradicted by earlier work, and the generalisation claim (Sec. 1, Sec. 5) is untested."

10. **minor**. Text: verdict.json `short`: "with no sentence ever generated or tested".
    - Evidence: the paper reports a held-out validation score (27.27%).
    - Fix: "with no generated sentence scored" (or similar).

11. **minor**. Text: Appendix "Ledger counts: …", "531 unique studies by keyword matches over the ledger". Also extra.json `verification_status.open_items`: "a group mean for imagined EEG alone was not located" and "attached to a second copy of this paper".
    - Evidence: writer_lessons ban "ledger" in any published text and ban process notes in JSON values.
    - Fix: write "Counts:" and "keyword matches over the collection". Remove or rephrase the two process notes (e.g. drop the second-copy DOI note, and state "Kim et al. report imagined-speech accuracy only for one representative subject (Table V)").

12. **minor**. Table: M04 has the verdict `not reported` with a filled cell ("Imagined sentence after hearing it"), and M13 has `not applicable` with the cell "Not reported".
    - Evidence: SKILL checklist, "no `not_reported` with a filled cell". M13 reports nothing, which is `not reported`.
    - Fix: M04 → `standard`, with the missing imagery window kept as a finding (it already is). M13 → `not reported`.

13. **minor**. References.
    - [10] Jo et al. lacks the article number. Crossref: Sci. Rep. 16, 350 (issued 2025-12-01).
    - [3] carries a doubled label ("Concurrent. [concurrent]").
    - Fix: add ", 350"; keep a single [concurrent].

Count: 13 findings (1 major, 12 minor).
