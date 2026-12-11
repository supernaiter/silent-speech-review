Evaluator: a language model separate from the writer

# Evaluation: non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg

Date: 2026-12-11. Work dir: /home/user/lw/non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg/ (local fallback for the mount work dir).
Sources checked: target Research Square v1 (wiki `doi-10.21203-rs.3.rs-9916752.v1`, sc_text.txt plus PDF page 27, Fig. 3), Tables 1-2 and Fig. 4 caption; Krishna 2020 (arXiv 2006.01261, Table 2); Jayalath 2025 "Unlocking" (arXiv 2505.13446, Tables 2-3, Table 6); Chen 2025 AugVAE (arXiv 2501.04359); NeuSpeech (arXiv 2403.01748); MAD (arXiv 2406.01512); NeuGPT (arXiv 2410.20916); Krishna 2020a (arXiv 2001.00501); Penny (arXiv 2511.04691); MEG-XL (arXiv 2602.02494) and other Armeni users; Crossref for the Lee 2025 ICASSP DOI. Gate: check_review.py 0 FAIL / 0 WARN, body 6,728 characters.

Checks that passed: every Table 1/Table 2 figure quoted (62.2/65.8/77.1; 67.4/71.5/81.3; 79.3 and 80.9 high-beta PER; LM to GPT-2 WER 80.4->77.1, 85.3->81.1, 84.6->81.3, 90.1->87.7, so 2.4-4.2 points and 2.7-4.9% relative; BERTScore +7.85 to +9.74); the simulated 67% PER at -12 dB, PER 0.674 (Fig. 4A), 1200 ms delays on noise-free simulations, 269 sensors, 80/20 split, 8-fold CV; Krishna 2019 66% CER, Krishna 2020 77.17% WER on 81 sentences from 9 unique, AugVAE 93.23% validation WER and "negligible gains", Unlocking 0.71 vs 0.91 CER, Shortcuts 65.6% vs 73.8% WER; the null sitting near 98% PER (Fig. 3A/3B, checked on the PDF); the target cites none of Krishna 2019/2020, Chen 2025, Lee 2025, Unlocking, MAD or NeuSpeech; prior/[concurrent] labels (window 2025-12 to 2026-12) correct; DOIs and arXiv ids match titles (Lee 2025 ICASSP DOI confirmed; Willett 2023 is Nature 620:1031-1036 as written). "No shared measure" holds: other Armeni users (Unlocking Table 7, MEG-XL, arXiv 2608.22420, 2609.24095) report word classification or segment retrieval, not open text on a sentence split. The 3/12 CTC count matches the per-study design labels in the audit, and "0 of 12 through a pronunciation lexicon" holds within the listened EEG/MEG population.

## Findings

1. **major. M12 should be `behind`, not `standard`. The "No brain-free control" usual-approach cell is contradicted by the review's own population.**
   Text at fault: slots.json M12 `"field": "No brain-free control"`, `"verdict": "standard"`; table row "M12 Evaluation | One 80/20 split, random-phoneme null | No brain-free control | – | standard".
   Evidence: at least three of the 12 prior language-output studies in the M06 population run a brain-free input control: NeuSpeech 2024 (arXiv 2403.01748: "input Gaussian noise into our model ... the well-trained model should not generate text with pure noise as input"), MAD 2024 (arXiv 2406.01512: "A control experiment feeding Gaussian noise into MAD yields a much lower BLEU-1 of 3.87"), and Unlocking 2025 (arXiv 2505.13446, Table 3, "Noise inputs" rows, already read for the review). Wang 2023 (arXiv 2309.07701) also builds chance from null sequences. The missing control undoes a named conclusion: "decoding accuracy was well above chance level" (Sec. 3) and "MEG signals contain recoverable phoneme-level information" (Abstract, Sec. 5). That meets rule 10 and the ≥3-priors rule for `behind`. The review already argues this point in "Where the claims outrun the evidence", so the table contradicts the text.
   Fix: M12 verdict `behind` (yardstick: best comparable work). Usual approach "Noise-input or shuffled control, 3 of 12 prior (NeuSpeech 2024, MAD 2024, Unlocking 2025)" with matched=3, n=12, and the tier in the Appendix. Best read: Unlocking Table 3. Add one sentence to the Verdict, or a short M12 section, naming the conclusion it undoes. Update `short` and `verification_status` to match.

2. **major. The review calls the null "uniformly random phonemes", but the paper never says uniform, and its figure says "permutations".**
   Text at fault: "is tested against uniformly random phonemes, near 98% PER (Fig. 3), which ignores phoneme frequencies and the sentence length the input reveals"; Verdict: "a uniform random-phoneme null near 98% PER".
   Evidence: Methods say only "we generated an empirical null distribution of PER values from random phoneme decoding". The Fig. 3C legend reads "MEG: Random phoneme permutations". A permutation null could keep phoneme frequencies and length. The ~98% centre makes a uniform or length-ignoring null likely, but that is an inference about an undescribed procedure, and the central critique is worded as fact.
   Fix: "against a random-phoneme null (called 'random phoneme permutations' in Fig. 3C) that sits near 98% PER, far above what a frequency- or length-matched guess would score<!--calc-->". Move "uniform" into the Questions ("How were the random phoneme sequences generated, and do they keep phoneme frequencies and sentence length?").

3. **minor. The low-beta leads over alpha are cherry-picked.**
   Text at fault: "on leads of 1.6 and 1.9 PER points over alpha (Table 1)".
   Evidence: Table 1 low beta vs alpha PER: S1 all 67.4 vs 70.7 (3.3), S1 short 62.2 vs 63.8 (1.6), S2 all 70.1 vs 72.0 (1.9), S2 short 68.0 vs 68.6 (0.6).
   Fix: "on leads of 0.6 to 3.3 PER points over alpha across the four participant-by-subset cells (Table 1)<!--calc-->".

4. **minor. The M06 verdict gives the wrong reason for `standard`.**
   Text at fault: "Verdict: standard, because the benefit of phonemes over characters or words is not measured on the same data (Secs. 2-3)."
   Evidence: SKILL.md says `ahead` by design is never withheld because of a missing ablation. In the listened EEG/MEG population the design is 0 of 12. What justifies `standard` is the cross-signal precedent the review cites: Willett 2023 (phoneme CTC plus a large-vocabulary n-gram) and Moses 2016 (listened ECoG phonemes with an n-gram phonemic model). The rules allow counting precedents from any signal.
   Fix: "Verdict: standard: the design is the intracortical route [4] [8] moved to MEG. No listened EEG or MEG study had it (0 of 12, Appendix), but a change of signal alone does not make it new. The missing phoneme-versus-character comparison is a separate gap."

5. **minor. A closer state-of-the-art and standing comparator was missed, and it strengthens the chance critique.**
   Text at fault: M06 State of the art, "The closest listened-MEG text result (2025), 0.71 CER against 0.91 for its random baseline, needs brain segments aligned to word onsets [3]", which is the Gwilliams result.
   Evidence: in the same paper (Unlocking, Table 3) the decoder runs on LibriBrain, a deep single-listener MEG set of Sherlock Holmes audiobooks, the same stimulus family as Armeni. Real inputs give CER .69 (beam+fill). Noise inputs through the trained model give CER .75 (+fill), against .87 for random selection. That is closer in stimulus and depth than Gwilliams, and it shows that most of the CER gain can come without brain data.
   Fix: name the LibriBrain figure (0.69 CER, 250-word retrieval set, word onsets given) as the closest comparator, or add it beside 0.71. Cite the .75 noise-input CER in the chance bullet next to MAD [10].

6. **minor. The review misses an overreach in Sec. 1: prior MEG text decoders are omitted.**
   Text at fault: only "none of the three EEG CTC priors is cited".
   Evidence: Sec. 1 says non-invasive approaches "rely on predefined candidate sets, semantic embeddings, or word-level classification, and do not produce continuous, verbatim sentence transcriptions". Prior listened-MEG text decoders produce sentence text: NeuSpeech 2024, MAD 2024 [10] and Unlocking 2025 [3]. Krishna 2019/2020 produce CTC text from listening EEG. The target cites none of them.
   Fix: extend the sentence: "...and none of the three EEG CTC priors, nor the earlier MEG text decoders [10] [3], is cited, although Sec. 1 says non-invasive work does not produce continuous sentence transcriptions."

7. **minor. A figure-table inconsistency in the target was not flagged.**
   Evidence: the Fig. 4A caption gives "the WER for the empirical MEG dataset across all sentences (WER = 0.804)". Table 2 gives 84.6 (5-gram) and 81.3 (GPT-2) for participant 1 on all sentences. 80.4 is the 5-gram WER for the short subset. The review uses the 0.674 PER from the same caption.
   Fix: add a bullet or a question: "Fig. 4A labels 0.804 WER as all sentences, but Table 2 gives 84.6/81.3 for all sentences and 80.4 for the short subset: which is the reference line?"

8. **minor. The data scale is worded ambiguously.**
   Text at fault: "The paper adds scale (about 10 hours per participant, 3045 to 6412 sentences)".
   Evidence: 6412 is the full set and 3045 the short subset (under 35 phonemes) for each participant (Table 1). The simulation section uses "all 9,204 sentences in the empirical dataset", which is another unexplained count.
   Fix: "(about 10 hours and 6,412 sentences per participant, 3,045 in the short subset)". Optionally ask how 9,204 relates to 6,412.

9. **minor. "language-model-only run" collides with the paper's own term.**
   Text at fault: "yet no language-model-only run sizes the stage".
   Evidence: the paper calls its 5-gram output the "LM-only decoder" (Sec. 3, Table 2), so a reader will think that run exists. The review means the language stage without brain input.
   Fix: "yet no run of the language stage without brain input (shuffled or noise MEG) sizes its share".

10. **minor. The Krishna 2020 comparator is the weakest row, and its condition is not stated.**
    Text at fault: "77.17% WER on nine repeated EEG sentences [2]".
    Evidence: Krishna 2020 Table 2 gives 75.24 (27 test sentences), 74.83 (45), 73.71 (63) and 77.17 (81) for its CTC model. All are random splits of the same 9 unique sentences, so training and test share sentences.
    Fix: "73.7-77.2% WER on random splits of nine sentences repeated across training and test [2]", or keep 77.17 and say it is the largest (81-sentence) test set.

11. **minor. The "3 of 12" CTC count is a main-design count. The review should say so, and CTC appears more often as a baseline.**
    Text at fault: "3 of 12 earlier listened-speech EEG or MEG text decoders already decode framewise with CTC (Appendix)".
    Evidence: Krishna 2020a (arXiv 2001.00501) compares its transformer with a CTC model on the same EEG. NeuGPT (arXiv 2410.20916) reports a Wav2vec2CTC baseline, and MAD lists Wav2vec2CTC among its baselines. These are counted under other designs. The count is accurate as a main-design count, and it understates how familiar CTC is in this population.
    Fix: in the Appendix, say "main decoder design per study". Optionally add in M06: "two more report CTC baselines".

Count: 11 findings (2 major, 9 minor).
