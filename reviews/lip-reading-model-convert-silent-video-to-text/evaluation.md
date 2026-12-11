Evaluator: a language model separate from the writer

# Evaluation: lip-reading-model-convert-silent-video-to-text (wiki irjmets-86256-lipmodel / irjmets-86256-lipread)

Work dir: /home/user/lw/lip-reading-model-convert-silent-video-to-text/ (local fallback). Gate re-run here: check_review.py 0 FAIL, 1 WARN (read budget), body 6,903 characters by the gate's count.

Checked and correct: target quotes ("outperforming earlier lip-reading systems such as LipNet and LCANet", "The model achieved a outperforming prior architectures", "lightweight", robustness/fusion wording); 7.9% WER / 6.8% CER / 30 epochs PyTorch (Sec. IV); 8.2% / 96.7% / 100 epochs (Sec. II); Table 1 values 82.3-89.4%; the LipSyncNet running header inside target reference [4]; LipSyncLite Table VI (LipSyncNet 2 streams, 307,595,340 parameters, 46.8 h, WER 0.082); Jeon et al. 5.059% unseen / 1.011% overlapped (LipNet splits); LinProVSR 0.99% on a 24,750/8,250 split with no speaker condition named; LipSound2 Table VI 1.9/7.3 and 1.5/6.4 (with LM); LipNet 4.8%/11.4% and held-out speakers 1, 2, 20, 22; LCANet 2.9% with 255 sentences per speaker. Arithmetic: 7.9/1.011 = 7.8, 7.9/5.059 = 1.6, Aug 2024 to Nov 2025 = 15 months. M06 tally re-counted from the audit: 37 included, 15 LipNet-family (BiLSTM 6, BiGRU 9), 21 other, 1 not stated. M12 tally: 32 stated / 4 none / 1 unclassified; the "Metipatil and SK 2025" of the Appendix is cseij-15110-hybatten (CSEIJ, Feb 2025, prior). DOIs and arXiv ids resolve to the stated titles; LipSyncNet DOI matches (IEEE Access 12, 110891-110904, 2024); LinProVSR AAAI 40(14) 11505-11513 issued 2026-03 is within the +6-month window, as is LipSyncLite (IJERT, April 2026).

## Findings

1. **major. The 8.2% is stated as LipSyncNet's own published figure, but only a concurrent secondary table supports it, and an independent pointer says LipSyncNet reports a different WER.**
   Text at fault: Verdict "The 8.2% equals the figure reported for LipSyncNet [[4]](#ref-4), listed as 0.082 in a [concurrent] comparison [[5]](#ref-5)"; M12 "The 8.2% is LipSyncNet's published figure [[5]](#ref-5)"; table M12 "8.2% equals LipSyncNet's published figure"; claims-outrun bullet "Result from another paper ... the 8.2% matches LipSyncNet's reported value"; `short` "the 8.2% equals the published figure of LipSyncNet"; verdict.json `prior_best` "LipSyncNet's published 8.2%".
   Evidence: LipSyncNet itself has no source text in the collection and was not read (the Appendix lists [5], not [4], as read). Its abstract (Semantic Scholar / IEEE) gives no number and describes combining visual features "with available audio information"; LipSyncLite Table VI lists it as a 2-stream model. The publisher PDF could not be retrieved here (IEEE refused automated access). A web-search summary of the ResearchGate copy of LipSyncNet reports a speaker-dependent GRID WER of 2.525% and CER of 0.843%, not 8.2%; I could not confirm this from the article, but it is enough to make the "published figure" wording unsafe. A correction notice to LipSyncNet also exists (doi:10.1109/ACCESS.2026.3737550, IEEE Access 2026, p. 149081). 96.7% accuracy is not tied to LipSyncNet anywhere.
   Fix: obtain LipSyncNet's results section (and the correction notice) before keeping the claim. Until then, write it as an attribution to the secondary source: "The 8.2% equals the value that LipSyncLite's Table VI lists for LipSyncNet [5]". Cite [4] only for the name and design. Drop "published figure" from M12, the table, `short` and `prior_best`. Soften the "Result from another paper" bullet to "the 8.2% coincides with the value a later comparison lists for LipSyncNet, and the paper ties it to no experiment of its own". The name and design take-over and the copied running header stand without the number. If LipSyncNet does report 2.525% (speaker-dependent), say so: the target's 8.2% is then not LipSyncNet's figure, and the target is still behind LipSyncNet's own result.

2. **major. "The lowest GRID figure today is 0.99%" misses a lower concurrent result recorded in this review's own M12 audit.**
   Text at fault: Verdict "the lowest GRID figure today is 0.99% ([concurrent])"; M06 "across designs the lowest GRID figure is 0.99%"; Appendix "State of the art: ... 0.99% [3]"; verdict.json `today`.
   Evidence: SIFLip (Li, Xue et al., "Learning Speaker-Invariant Visual Features for Lipreading", arXiv:2506.07572v1, 9 Jun 2025) reports 0.79 on seen speakers and 6.23 on unseen speakers on GRID with LipNet's division (Table 1; the column says CER, but Sec. 4.1.1 says WER is the GRID metric and its LipNet row, 4.8, is LipNet's overlapped WER). 2025-06 is within 6 months of the target (2025-11), so it is [concurrent], like LinProVSR. Unlike LinProVSR, it names its split, so it is the better "today" anchor for overlapped speakers. The M12 audit's other-review keys already carry it (state_of_the_art_lipcoordnet..., state_of_the_art_lipreading-architecture...). Jeon's 5.059% remains the best unseen-speaker figure without target-speaker data (SIFLip's is 6.23).
   Fix: "today, overlapped speakers 0.79% on LipNet's division (SIFLip, [concurrent], column labelled CER, text names WER) and 0.99% with no split named (LinProVSR, [concurrent]); unseen speakers still 5.059% [2]". Add SIFLip to the references as [concurrent].

3. **minor. The standing label contradicts the review's own reasoning.**
   Text at fault: verdict.json `at_publication`: "no shared measure"; Verdict "share no measure with earlier work; under either condition they trail the best earlier results".
   Evidence: both 7.9% and 8.2% are above the best earlier figure for either split (1.011% and 5.059%), so the unnamed split does not change the outcome. The comparison is decidable as behind.
   Fix: `at_publication`: "behind under either split" (basis: split unstated, but both values exceed the best earlier overlapped and unseen figures). Reword the first Verdict clause to match, e.g. "name no split, but under either split they trail ...".

4. **minor. "LipSyncNet's published 8.2%" is filed under `prior_best` with a [concurrent] citation.**
   Text at fault: verdict.json `prior_best` "...; LipSyncNet's published 8.2% [@madhavi2026lipsynclite]".
   Evidence: LipSyncLite (April 2026) is concurrent, and 8.2% is not a best prior result in any case (Jeon's 1.011%/5.059% are lower).
   Fix: remove it from `prior_best`. Keep the coincidence in `position` only, worded as in finding 1.

5. **minor. The count is printed twice in the 13-components table.**
   Text at fault: M06 row "... CTC (15) (15)"; M12 row "... tabulated (32) (32)".
   Evidence: slots.json `field` already contains "(15)" / "(32)", and the renderer appends `matched`.
   Fix: drop the parenthesised counts from the two `field` strings in slots.json and re-render.

6. **minor. The M12 usual-approach cell describes a design that was not counted.**
   Text at fault: slots.json M12 `field` "Test partition or speaker condition stated, published results tabulated (32)".
   Evidence: the audit labels count only "states the test partition or speaker condition". "Published results tabulated" was not labelled for the 36.
   Fix: "Test partition or speaker condition stated (32 of 36)".

7. **minor. Quotes are not verbatim.**
   Text at fault: M06 "Sec. II even leaves the back-end open, "Bi-LSTM or Transformer" and "CTC or Attention"".
   Evidence: the target reads "Bidirectional Long Short-Term Memory (Bi-LSTM) or Transformer network" and "Connectionist Temporal Classification (CTC) or Attention mechanisms".
   Fix: quote exactly ("(Bi-LSTM) or Transformer network", "(CTC) or Attention mechanisms") or paraphrase without quotation marks.

8. **minor. "none of them the proposed network" is an inference worded as fact.**
   Text at fault: M12 "its only comparison table scores five other classifiers at 82.3-89.4% accuracy, none of them the proposed network (Table 1)".
   Evidence: Table 1 names Model-A..E (logistic regression, SVM, random forest, CNN, "Ensemble Hybrid Model"). The paper never says whether Model-E is its system. It reports no accuracy for its network in Sec. IV and gives 96.7% in Sec. II, which matches no row.
   Fix: "five generic classifiers (logistic regression to an 'Ensemble Hybrid Model') at 82.3-89.4% accuracy; none carries the 96.7% the paper gives for its own model, and no row is identified as it".

9. **minor. LipNet and LCANet comparators are with-LM figures, while the target's decoding is unstated.**
   Text at fault: M12 "On overlapped speakers LipNet's 4.8% ... On unseen speakers LipNet's 11.4% is higher".
   Evidence: LipNet's figures without a language model are 5.6% overlapped and 13.6% unseen (LipNet Table, also in LipSound2 Table VI). The target states no LM (M07 not reported). The conclusion does not change.
   Fix: add "(with a language model; 5.6% and 13.6% without)" once.

10. **minor. Pipeline wording before the Appendix.**
    Text at fault: Verdict and M12 "32 of 36 earlier GRID decoders with source text state ..."; the same in verdict.json `position` and <slug>.json `expert_take_long`.
    Evidence: "with source text" describes our collection, not the field. It is a process qualifier of the kind review-format rule 3/8 excludes.
    Fix: "32 of 36 earlier GRID decoders state how their test set was formed (Appendix)". Keep the source-text qualification in the Appendix.

11. **minor. The M05 cell omits the paper's internal inconsistency on face detection.**
    Text at fault: M05 "Mouth crop from Dlib landmarks".
    Evidence: Sec. II overview says faces and lips are detected "using MTCNN or MediaPipe", while the Lip Region Detection subsection says Dlib.
    Fix: "Mouth crop (Dlib landmarks; the overview names MTCNN or MediaPipe), grayscale, 140 x 46". Optionally add one clause to "Internal consistency".

12. **minor. An audit decision mislabels LipSyncNet as the target's reference [4].**
    Text at fault: M06 audit candidate doi-10.1109-access.2024.3436931 detail "target reference [4]".
    Evidence: the target's reference [4] is Li et al. 2023 (Sensors 23(4) 2053), with LipSyncNet's page header attached. The target never cites LipSyncNet. The review body states this correctly.
    Fix: "not cited by the target; its running header appears inside target reference [4]".

Count: 12 findings (2 major, 10 minor).
