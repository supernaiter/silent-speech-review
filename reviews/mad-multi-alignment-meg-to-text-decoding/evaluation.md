Evaluator: a language model separate from the writer

# Evaluation: MAD: Multi-Alignment MEG-to-Text Decoding (arxiv-2406.01512)

Sources checked: wiki text of the target (v2, 26 Dec 2025, sha256 482a0b86...); arXiv v1 (3 Jun 2024) fetched from arxiv.org/pdf/2406.01512v1 and read in full; Jayalath et al. 2025 (arxiv-2505.13446) Sec. 4, Tables 2 and 6, Fig. 2; NeuGPT (arxiv-2410.20916) Table 3; Jayalath and Parker Jones 2026 (arxiv-2609.40359, wiki pid arxiv-2609.40359-b2t-shortcuts) abstract and Sec. 1; Krishna et al. 2019/2020 papers [4]-[6] and 1911.11610; Makin et al. 2020 (doi-10.1038-s41593-020-0608-8); MEG-MASC data descriptor (pmc-10695966-megmasz); the M02/M12 audits; notes.json; verdict.json; slots.json. arXiv titles, authors and dates for all nine cited arXiv ids checked on arxiv.org; Crossref for [7].

Confirmed correct: 10.44 BLEU-1 in v1 Abstract, Sec. 1, Table 2 and Sec. 6; 6.86 in v2; 6.94 in NeuGPT Table 3 with ROUGE-1 6.93, BERTScore 83.39 and CER 89.82 identical, so "10.44, 6.94 and 6.86 with the other cells unchanged" is accurate. The 34%, 17% and +0.44 calculations are right and marked. Self-BLEU 85.66 vs 85.28, the CER citation to a 1991 phylogenetics paper, the "significantly" quotes, the 5.86/5.49/3.87 values, Table 4 values, the v1/v2 dates, the concurrent labels for NeuSpeech (Mar 2024) and NeuGPT (Oct 2024), the later label for Jayalath 2025 (May 2025), and that MAD does not cite Wang et al. [7] all check out. The prose body is about 5,400 characters without the table; `short` has no slot codes and is 172 characters.

## Findings

1. **Major. The M02 "ahead by design" claim has a direct any-signal precedent that the Appendix says does not exist.**
   Text at fault: "A speech-derived target for a text decoder has no earlier instance among listened-speech decoders (0 of 4, Appendix)" and Appendix "Term search (main text, all signals, first public before 2024): ... same design 0; closest are Défossez et al. ... and HuBERT-unit speech synthesis from ECoG."
   Evidence: Makin, Moses and Chang 2020 (Nature Neuroscience, in the collection as doi-10.1038-s41593-020-0608-8) train an ECoG-to-text encoder-decoder with an auxiliary loss that makes the encoder predict the MFCCs of the speech audio. "The MFCC-targeting provides an 'auxiliary loss' ... during testing, the MFCC predictions are simply discarded." That is a speech-derived, training-only target for a text decoder, which is the M02 design, three and a half years before MAD. It is production ECoG, not listened MEG. Brain2Char (Sun et al. 2020, pmc-9591243-brain2char) is a second candidate from the same group. rules.txt says novelty uses precedents from any signal unless a narrower boundary is justified explicitly. The review does not justify one, and its own Appendix claims the all-signal check found nothing.
   Fix: Name Makin et al. 2020 as the closest prior in the M02 section and the Appendix, and correct "same design 0". Then either (a) rest `ahead` on rule (c): the first time a speech-derived auxiliary target is made to work for a non-invasive listened-speech text decoder, with Makin as the closest prior; or (b) explicitly justify the listened, non-invasive boundary. The current "ahead by design ... 0 of 4" wording cannot stand.

2. **Major. One of the "4 earlier listened-speech text decoders" is a speech-production study, so the denominators are wrong.**
   Text at fault: "Three of the 4 earlier decoders that generate language from listened scalp EEG or MEG train on text labels only [4], [5], [6]"; "Three of the 4 earlier listened-speech text decoders test on sentences that also occur in training ... [4], [5], [6]"; table cells "(3)" with denominator 4; Appendix "5 prior studies, 4 with text output".
   Evidence: [5] (Krishna et al., arXiv 2001.00501) Sec. 3 uses "data set A and data set B used by authors in [2]", where [2] is "Advancing speech recognition with no speech or with noisy speech" (EUSIPCO 2019). It reports "30 unique sentences during test time". The paper mentions listening only when describing other work ([5] in its own intro). The same data sets are described in arXiv 1911.11610: "They were asked to speak the first 30 English sentences" and "data set B was the data set A ..." The audit excludes 1911.11610 as "production only (speaking)" but includes 2001.00501, which uses the same data, as listened.
   Fix: Exclude [5]. The prior listened text-decoder population becomes 3 (K19, K20b, SR23): text labels only 2 of 3, contrastive language-model embeddings 1 of 3, speech-derived 0 of 3. M12 becomes seen-text test without a brain-free control 2 of 3. Two of those three are from one lab on the same 9-sentence USC-TIMIT set, so the "usual approach" is thin; say so in the Appendix. Update the slots (n 3, matched 2), the table, the Appendix ("4 prior studies, 3 with text output"), and drop or relabel [5].

3. **Major. The "best today" standing line is not on the same condition, is qualified by a [later] analysis, and the claim that it uses the same split is doubtful.**
   Text at fault: Verdict sentence 1 "the best result on that split today is 0.18 BLEU for a [later] word-level decoder that uses word onsets, against 0.07 for MAD"; M12 cell "0.18 BLEU with word onsets, same split, 2025 [later]"; verdict.json `today`.
   Evidence:
   - (a) Condition. Jayalath et al. "align brain data segments to word onsets" and "A transformer learns the relationships between the encoded latents" (Fig. 2). They are given word timings, which MAD is defined by not using. format rule 4 says such a cell should be "–".
   - (b) A [later] analysis undercuts it. Jayalath and Parker Jones 2026 (arXiv 2609.40359) report that word-onset windows encoded jointly leak word durations: "major reported improvements in decoding words from non-invasive brain recordings are largely reproducible without any brain data." They list Jayalath et al. 2025a among the works that adopted that setup (Sec. 1). So the 0.18 needs that qualification.
   - (c) Split. Jayalath Table 6 sets Gwilliams validation = Task 0 and test = Task 1. Its caption then says that for the MEG comparison they "validate on Gwilliams task 1 and test on Gwilliams task 0 to match ... Yang et al. [14]". MEG-MASC lists the stories as LW1, Cable Spool, Easy Money, The Black Willow, so task 0 is LW1. The comparison setting would then test on LW1, not on "cable spool fort". The writer recorded this as an open item, but the text states "same split" without qualification.

   Fix: Make the "today" anchor the best result under the same no-timing condition: NeuGPT 12.92 BLEU-1 [concurrent], with its CER (99.8) worse than random sentences (87.30). Mention Jayalath 2025 as the best word-onset result, with the 2026 timing-shortcut finding and the split ambiguity stated. Set the M12 state-of-the-art cell to "–" or to NeuGPT, and drop "same split" for Jayalath.

4. **Major. The review misses that v2 revised the BLEU-1 of the MAD rows only, so its own 1.00-point margin compares revised with unrevised numbers.**
   Text at fault: "MAD leads random sentences by 1.00 BLEU-1 point" (Verdict), "Against random test sentences MAD gains 1.00 BLEU-1 (17% relative)" (M12), and the outrun bullet "The change is not explained."
   Evidence (v1 vs v2 Table 2):
   - The MEG MAD row changed from 10.44 to 6.86.
   - RS 5.86, NeuSpeech 5.49, Noise MAD 3.87, MAD w/tf 12.93 and Noise w/tf 0.19 are identical in both versions.

   In Table 4, every BLEU-1 value changed while the other columns stayed the same:
   - Le 10.09 to 6.42
   - Lm 1.88 to 1.48
   - Le+Lt 6.15 to 4.35
   - Lm(mmd)+Le 9.64 to 5.44
   - Lm+Le+Lt 7.14 to 4.29
   - B+Lo rows 1.13 to 0.67 and 8.33 to 6.13

   The baselines and noise control were therefore not rescored alongside the MAD rows, so the v2 margins over RS (1.00), NeuSpeech (1.37) and noise (2.99) may mix two scorers. v1 Table 4 also had an "Architect." column (Le alone used B+D, without the encoder) that v2 removed. The v1/v2 discrepancy is otherwise reported accurately.
   Fix: Add to the outrun bullet: "Only the MAD rows were rescored: RS, NeuSpeech, the noise control and the teacher-forced rows keep their v1 BLEU-1, and every Table 4 BLEU-1 changed." Word the 1.00-point margin as conditional on a common scorer, and add this to the first question for the authors.

5. **Minor. M03 states "Whisper frozen", but the paper contradicts itself.**
   Text at fault: M03 "brain module trained, Whisper frozen".
   Evidence: v2 Sec. 3.1 says "with its encoder fine-tuned efficiently using AdaLoRA [12]", and v1 Sec. 3.2 says "We used LoRA [26] module to train our architecture". Tables 2 and 4 list Tr = B for the best model, and the B+Lo rows are separate.
   Fix: "brain module trained; the encoder is described as AdaLoRA-tuned (Sec. 3.1) but listed as untrained in Tables 2 and 4". Add this to "claims outrun" or the questions.

6. **Minor. The Verdict pairs MAD with the wrong random baseline in Jayalath's table.**
   Text at fault: "against 0.07 for MAD and 0.04 for random selection".
   Evidence: In Jayalath Table 2, 0.04 is their own random baseline, which "picks a word uniformly randomly from the story vocabulary". The same table quotes the random-sentence baseline that matches MAD's RS ("Random [14]") at .06 BLEU.
   Fix: "0.07 for MAD against 0.06 for the random-sentence baseline quoted in the same table (0.04 for the authors' own random-word baseline)".

7. **Minor. The "first" standing is the authors' own claim and should be credited to them, with its real qualifier stated.**
   Text at fault: Verdict "MAD was the first decoder to generate text from listened MEG on held-out stories without word timings (Appendix)".
   Evidence:
   - v1 claims this itself: "representing the initial implementation of translating raw MEG waves into text for unseen content" (Sec. 1) and "MAD represents the first attempt at tackling this MEG to unseen text translation challenge" (Sec. 3.1).
   - Wang et al. [7] already generated text from listened MEG on held-out (unseen) text, so the only qualifier that separates the two is "without word timings". "Held-out stories" adds little.
   - Jayalath 2025 (Sec. 4) supports the standing: "there are no established works in B2T from MEG, there are a series of recent preprints [12–14]".

   The check of Défossez-style retrieval, DeWave and Wang and Ji (reading EEG, teacher forcing), and NeuSpeech (concurrent, seen text) found no earlier counterexample. The standing holds.
   Fix: "First, as the authors claim (v1 Sec. 1, Sec. 3.1), to generate text from listened MEG on unseen text without word timings; the one earlier listened-MEG text decoder [7] needs word timings (Appendix)."

8. **Minor. The v1 quote is shortened, and the loss it names is left out.**
   Text at fault: "the first public version credited the text loss with 'a crucial role' (v1 Sec. 6)".
   Evidence: v1 Sec. 6 reads "with the triplet loss playing a crucial role in improving the model's robustness and accuracy". v1 Sec. 3.2 defines Lt as cross-entropy, so "triplet loss" is v1's mislabel. v1 Table 4 already showed Lt lowering BLEU-1 (Le 10.09 vs Le+Lt 6.15), so v1's conclusion contradicted its own table.
   Fix: Quote the full clause and add that v1's own Table 4 already contradicted it.

9. **Minor. The M12 prose praises the controls but gives `standard` without saying why.**
   Text at fault: "The controls are better than the field's, and they undo the main conclusion. ... Verdict: standard."
   Evidence: SR23 [7] already tested on held-out data against a brain-free (language-model-only) null, so a brain-free control on unseen text was not new. The random-sentence baseline is a variant of it. The protocol rule in rules.txt ("judge the protocol, not results") needs that reason to be written down.
   Fix: Add "SR23 already scored held-out text against a brain-free null [7], so the protocol is standard."

10. **Minor. The speech-over-text attribution is partly inaccurate.**
    Text at fault: "The 'superiority of aligning with speech over text' (Sec. 1) rests on NeuSpeech, which trains LoRA rather than the brain module".
    Evidence: The authors also rest it on the Table 4 rows that add Lt to the speech losses (Sec. 4.5, "Direct text-level supervision (Lt) harms generalization"). The review cites those rows in the preceding sentence.
    Fix: "rests on adding Lt to the speech losses and on NeuSpeech, which trains LoRA; no Lt-only row trains the brain module".

11. **Minor. Banned wording in the Appendix.**
    Text at fault: "Term search (main text, all signals, first public before 2024): 30 non-invasive and 28 intracranial hits".
    Evidence: writer_lessons bans "term search" and "pattern hits" in any published text.
    Fix: "Keyword matches (main text, all signals, first public before 2024): 30 non-invasive and 28 intracranial studies". Also correct the content per finding 1.

12. **Minor. The citation for [7] omits its venue.**
    Text at fault: [7] "Semantic reconstruction of continuous language from MEG signals." *arXiv preprint*, 2023.
    Evidence: The paper was published at ICASSP 2024, doi 10.1109/ICASSP48485.2024.10448281 (Crossref, issued 2024-04-14).
    Fix: Add the venue and DOI, keeping arXiv:2309.07701 and the first-public date 2023-09.

Count: 12 findings (4 major, 8 minor).
