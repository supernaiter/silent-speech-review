Evaluator: a language model separate from the writer

# Evaluation: LibriBrain100 (arXiv:2608.25204, wiki pid arxiv-2608-25204-libribrain100)

The source checked is the target itself: arXiv:2608.25204v1, dated 25 Aug 2026 (text.txt line 53). Numbers checked against the paper: 78.6 h subject-0 training and 80.5 h total (Table 1); 11.4 h of non-Sherlock training (4.9 + 0.8 + 5.7, Table 1); 0.585 / 0.519 / 0.492 for Audiobook (Fig. 2); 0.478 / 0.329 (Fig. 3); 0.739 / 0.585 and 0.478 / 0.328 (Fig. 14); the 100/50/25% split across 12/10/10 subjects (Sec. 4.3); about 20 h per run (App. F.1); session 11/12 validation/test (Sec. 3.2). All match. Also checked: comparators 63.0±0.4 (MEG-XL Table 1, 100% data, LibriBrain), about 74% for d'Ascoli read from the plot (MEG-XL Fig. 3), 73.23% (PNPL 2026 Table 1, deep track), and 22.0% / 22.3% balanced top-1 on subject 0 (timing-shortcut study, Sec. 2). These match too. The chronology labels are right: MEG-XL v1 (2 Feb 2026) is prior, and the competition and timing-shortcut papers (Sept 2026) are [concurrent]. No stronger matched earlier or later subject-0 top-10 result was found. The later LibriBrain100 papers in the collection, the communication measure (2609.02887) and the timing-shortcut study, report balanced top-1 or OVMI, not top-10 over the designed 50 words. The DOIs and arXiv ids of all ten references match their titles, and the venues and years are right. Counted with links collapsed to [n], as the gate does, the body is within 7,000 characters.

## Findings

1. **minor: MEG-XL's split is misdescribed.**
   - Text at fault: "under a sentence-level split [[4]]" (Verdict); "stricter than MEG-XL's sentence-level split" (M12 section); `verdict.json` standing.prior_best "under a sentence-level split"; linkedin.txt "stricter than sentence-level splits".
   - Evidence: MEG-XL Sec. 3 says "We split sequences into train, validation, and test splits in the ratio 80:10:10". The sequences are 50-word blocks of concatenated word windows, not sentences. notes.json holds this passage ("Sequences are split 80:10:10…").
   - Fix: write "a random 80:10:10 split of 50-word sequences" in all four places. The point that it is less strict than a held-out session still stands.

2. **minor: the reading of "only marginally" (Fig. 2) uses a comparison the authors did not make, and an author caveat is presented as the review's finding.**
   - Text at fault: "Sec. 4.1 calls the Sherlock advantage of training without subjects 1-32 'only marginally' better, yet the best model leads the joint one by 9.3 points and the all-corpora one by 6.6"; "...fails on Sherlock, the test shared with earlier LibriBrain work."
   - Evidence: Sec. 4.1 contrasts training with and without subjects 1-32. That like-for-like gap is 0.519 vs 0.492, or 2.7 points. The 9.3-point gap also removes the TIMIT, MOCHA-TIMIT and podcast data. The Fig. 2 caption itself says "Performance improves when training jointly with Subject 1-32 training data, except on the Sherlock subset. Here, training only on Sherlock training data leads to the best performance."
   - Fix: give the 2.7-point like-for-like gap first. Then say that the Sherlock-only model, a third condition, leads by 6.6 to 9.3 points. Credit the Sherlock exception to the authors' caption, and keep as the review's own point only the contradiction with the general claim in Sec. 4.1.

3. **minor: "Breadth pays" mislabels Fig. 3.**
   - Text at fault: "Breadth pays: fine-tuning the 32 shallow participants with subject 0 gives 0.478 against 0.329 without (Fig. 3)."
   - Evidence: Fig. 3 varies whether subject 0's deep data is included when fine-tuning on subjects 1-32. It measures transfer from the deep donor to the shallow participants, not the value of adding breadth. The next sentence ("only the donor's size is new") reads the result correctly.
   - Fix: "Depth transfers: adding subject 0's data when fine-tuning the 32 shallow participants gives 0.478 against 0.329 without (Fig. 3)."

4. **minor: "The paper does not state its windowing" omits the one window the paper does show.**
   - Text at fault: "The paper does not state its windowing (Sec. 4)."
   - Evidence: The loader example in Sec. 3.3 uses `WordClassification(tmin=0.2, tmax=0.6)`, a 0.4 s window. Nothing ties it to the Fig. 2-4 or Fig. 14 runs.
   - Fix: "The paper gives no window for its experiments; the only window shown is the loader example in Sec. 3.3 (0.2-0.6 s), which is not tied to any reported number." Keep the question to the authors.

5. **minor: two state-of-the-art cells or lines do not hold a best result on the slot's own task and condition.**
   - Text at fault:
     - M03 table cell "0.739 supervised, this paper; 73.23% [concurrent] competition".
     - M03 State-of-the-art line "the deepest single-participant speech corpus is 175 hours of EEG during reading aloud (2024) [[7]]".
     - M12 cell "22.0% top-1 with no brain signal vs 22.3% on MEG [[5]]".
   - Evidence: The M03 cell cites the target itself. The 175-hour study is EEG during speech production, so it is a corpus size, not a result on this task (format rule: state-of-the-art cells only for the same task and condition). The M12 entry is a control finding on a different metric (top-1, most-frequent-50 vocabulary per the timing-shortcut study, Sec. 2), not a best evaluation design or result.
   - Fix:
     - M03 cell: "73.23% [concurrent] competition, same participant, own split [[6]]", or "–".
     - Move the 175-hour corpus out of the State-of-the-art line. It is already used correctly in "Where the claims outrun the evidence".
     - M12 cell: "–", or "Overlap-preserving brain-free control [[5]] [concurrent]" stated as a design, without the numbers.

6. **minor: banned wording and a process note in the Appendix and the JSON.**
   - Text at fault: Appendix shared population: "Built from the 36 prior decoders of the 2025-08 screen of the topic table…" and "…are classified from their published descriptions". The same phrases appear in `<slug>.json` and `extra.json` (tier "3 without source text classified from their published descriptions"; note "since the 2025-08 screen").
   - Evidence: writer_lessons lists "classified from" as banned in any published text or JSON. "the 2025-08 screen" describes how the list was built, which makes it a process note.
   - Fix: "Three decoders with no source text in the collection (DeWave, a MEG domain-shift study, CET-MAE) are counted from their published descriptions". Replace "of the 2025-08 screen of the topic table" with "first public before 2025-08 in the topic table". Make the same edits in both JSON files.

7. **minor: the M12 usual approach misstates what the 35 studies do.**
   - Text at fault: "35 of 41 earlier perception decoders report accuracy against chance only".
   - Evidence: The audit's own tier says "the LibriBrain keyword spotter uses a label-permutation null and counts here". Several of the 35 also report statistical tests, as the target does (Mann-Whitney). The design being counted is the absence of a brain-free input control, not a chance-only report.
   - Fix: "35 of 41 earlier perception decoders run no brain-free input control".

8. **minor: one question to the authors is partly answered in the paper.**
   - Text at fault: "How were the 50 words of Table 6 chosen?"
   - Evidence: App. F.2 states that "The 50-word vocabulary was designed to span both high-frequency content and function words", and gives the categories and example utterances.
   - Fix: "What criterion beyond App. F.2's 'high-frequency content and function words' selected the 50 words, and why not the 50 most frequent words used by d'Ascoli et al. and MEG-XL, which would allow a matched comparison?"

9. **minor: the M03 verdict does not say why the record depth itself earns no `ahead`.**
   - Text at fault: "Verdict: behind, against the best comparable work, LibriBrain, which measured its depth payoff; 3 of 41 earlier decoders meet that condition (Appendix)."
   - Evidence: At 78.6 h, the training data exceed every one of the 41 earlier perception decoders (deepest 52.3 h, Appendix). Under the rule that counts precedents from any signal, the 175-hour EEG study blocks `ahead` by design. The section never says so. The `behind` yardstick is a missing analysis (a depth curve), while the data design itself is a record. A reader cannot tell why a record-depth component is `behind` and not `standard`.
   - Fix: add one sentence. For example: "The depth itself is a record for listening (78.6 h against 52.3 h, Appendix), but not for speech decoding, since a 175-hour single-participant EEG corpus came earlier [[7]]; what puts M03 behind is the missing depth curve that three earlier studies by this group ran."

## linkedin.txt

The text agrees with the review apart from the error in Finding 1. Its other figures (104 h; about 80 h and 44 min; 73.9% vs about 74%; 0.329 to 0.478; 0.585 to 0.492; 22.0% vs 22.3% top-1; 27 h) match the paper and the review. Fix only "stricter than sentence-level splits", changing it to "stricter than the random sequence-level splits used before".

Count: 9 findings (0 major, 9 minor).
