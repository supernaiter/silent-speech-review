Evaluator: a language model separate from the writer

# Evaluation: MixSpeech (arxiv-2303.05309)

Source checked: wiki `papers/arxiv-2303.05309/source/text.txt` (arXiv v1, 9 Mar 2023, the target itself; the CVF version is also in the wiki). Comparators were checked in the wiki at their tables: AV-HuBERT (2201.02184), Ma et al. (2202.13084 v2), Serdyuk et al. (2201.10439), Prajwal et al. sub-word (2110.07603), RAVEn (2212.06246), Auto-AVSR (2303.14307), SynthVSR (2303.17200), MuAViC (2303.00628 v2), VSP-LLM (2402.15151) and USR 2.0 (2602.19316). STEMM (2203.10426) was checked from the arXiv PDF. All seven DOIs were checked against Crossref: titles, pages and years match.

Points confirmed correct: the first-demonstration standing for lip-to-translation (see below); 18.5/15.1/14.3/17.2 BLEU; +1.3 to +1.6 for the end-to-end model over the cascade and +1.4 to +4.3 for MixSpeech over AV-HuBERT (Sec. 4.3, which itself says +4.3 while the Abstract and contributions say +4.2); AV-HuBERT self-training at 26.9 (433 h) and 28.6 (30 h); Serdyuk 17.0 on LRS3 with about 90k h of YouTube video; Ma et al. LRS2 25.8 ± 0.4 / best 25.5 and CMLR 9.1 CER, with CTCH 22.0 as a CER in Ma's Table 3; Table 8 AV-HuBERT audio at 0 dB En-Es 22.3; the Eq. 3 / Sec. 3.4 / Fig. 3 inconsistency about φ; "labeled audio corpus" with 160K steps (App. B); and STEMM's Jensen-Shannon regularisation and its uncertainty-aware ratio from the average prediction entropy (STEMM Sec. 2.4). MuAViC v1 came out on 1 Mar 2023, eight days before MixSpeech, and has no video-only translation mode, so it is correctly labelled [concurrent]. The M12 section is allowed because it undoes a named conclusion (the Abstract's lip-reading claim). The visible body is about 6,800 characters with links collapsed, and the text is English only. No banned phrases appear before the Appendix.

On "first of its kind": I searched the whole wiki for synonyms that the review's term set lacks ("lip translation", "cross-lingual lip/visual speech", "translat* lip/visual/silent speech", "lip reading … translat*", METEOR, chrF). Every hit dated before 2022-09 was a lipreading review, a silent-speech benchmark, a radar study or a 1971 thesis. None is a lip-to-text translation system. A web search also found no earlier system. The two "visual speech translation" works the target cites itself, [54] and [57], are dubbing and talking-face generation (see finding 5). The ahead verdict for M08 holds.

## Findings

1. **Major. LRS2 and CMLR standing omits stronger earlier results.**
   - Text at fault (M12): "Its LRS2 25.5 equals Ma et al.'s best of ten runs (mean 25.8 ± 0.4), and on CMLR Ma et al. report 9.1% character error rate from CMLR alone [[4]]". The same reference points appear in `verdict.json` `standing.prior_best`: "LRS2 25.5% (best of ten runs) and CMLR 9.1% CER".
   - Evidence, LRS2: the best earlier LRS2 lip-reading result is Prajwal et al., "Sub-word level lip reading with visual attention" (arXiv 2110.07603, CVPR 2022). It reaches 22.6% WER with 2,676 h (LRS2, LRS3, non-public MV-LRS, TEDxext; its Table, line "Ours LRS2, LRS3, MV-LRS †, TEDxext 2,676 22.6 30.7"). The target's Table 3 quotes only that paper's 698-h row (28.9). On LRS2, then, MixSpeech trails a prior result by 3.4 points; it does not tie. This is the same non-public-data comparison the review already makes for LRS3 with Serdyuk's 17.0.
   - Evidence, CMLR: MixSpeech starts from an English model pretrained on 1,759 h. The closer data match is therefore Ma et al.'s pretrained rows: 8.1 ± 0.05 (best 8.0) with LRW+LRS2+LRS3+AVSpeech, and 8.2 (best 8.1) with LRW+LRS2+LRS3. The CMLR-only 9.1 is not that match.
   - Fix: in M12 and `standing.prior_best`, add "LRS2 22.6% with non-public video (Prajwal et al., 2022)" and "CMLR 8.0% CER with public pretraining data [[4]]", keeping 9.1 as the CMLR-only figure. Add Prajwal et al. to the references (arXiv:2110.07603). Reword "equals Ma et al.'s best" to say MixSpeech matches the best public-data LRS2 result and trails the best overall LRS2 result.

2. **Minor. The closest concurrent result under the same data is missing.**
   - Text at fault (M12 and M02 state-of-the-art lines): only AV-HuBERT is cited for "same backbone and data".
   - Evidence: RAVEn (arXiv 2212.06246, Dec 2022, [concurrent]) uses the same 1,759 unlabelled hours with 30 or 433 labelled hours. Its Large model with self-training reaches 24.8 / 24.4% WER without a language model, and 23.8 / 23.1% with one. All four beat MixSpeech's 28.6 / 28.0. Auto-AVSR (arXiv 2303.14307, 25 Mar 2023, [concurrent]) reports 19.1% on LRS3 and 14.6% on LRS2 with public data.
   - Fix: add one sentence to M12: "[concurrent] RAVEn reaches 24.4% at 433 h and 24.8% at 30 h on the same unlabelled data without a language model". Cite it as [concurrent].

3. **Minor. The public-data figure for "today" needs its conditions.**
   - Text at fault: "LRS3 now stands at 12.8% (non-public data) and 17.6% (public data)".
   - Evidence: SynthVSR (arXiv 2303.17200, 2023) reports 16.9% with public audio-visual data, an external language model and 3,652 h of synthetic video (18.2% without the language model). USR 2.0's 17.6% uses no external language model and no synthetic video (USR 2.0 text, line 109 and Table 7). Without those conditions, "17.6% (public data)" reads as the lowest public-data value, which it is not.
   - Fix: write "17.6% with public data and no external language model or synthetic video (16.9% with both, SynthVSR 2023)", in the Verdict, M12 and `standing.today`.

4. **Minor. The M08 usual approach is worded more strongly than the count supports.**
   - Text at fault (M08): "all 460 earlier lip-reading and audio-visual recognition studies transcribe in the spoken language". The Appendix also says "Usual design: transcription only, 460 of 460 prior studies (confirmed per-study labels over keyword matches)", and the JSON tier says "confirmed (per-study labels over keyword matches)".
   - Evidence: the audit decided 9 records at the matching passage (all excluded). The other 451 count only because translation terms are absent from their main text. The term set inside the population (speech-to-text translation, speech translation, BLEU, AVST, VST) lacks "lip translation", plain "translation" and "cross-lingual". Those terms were applied only outside the population in the recall step. My synonym search found no further earlier case, so 0 of 460 holds. But what the evidence supports is "none outputs a translation", not "all transcribe": the population is defined by a lip-reading/VSR/AVSR keyword and can include word classifiers and lip-to-speech records.
   - Fix: Body: "none of the 460 earlier lip-reading and audio-visual recognition studies outputs a translation (Appendix)". Appendix: "9 keyword matches decided at the matching passage, 451 with no translation term in the main text". Add "lip translation" and "cross-lingual" to the stated in-population terms, or state that they were checked over the population. Change the tier label to "keyword matches, all decided" rather than "confirmed".

5. **Minor. The target's own "visual speech translation" citations are not addressed.**
   - Text at fault: M08 names no earlier work that the target calls visual speech translation.
   - Evidence: Sec. 2.1 says "researches [54, 57] on visual speech translation are limited". [54] is Song et al., "Talking face generation with multilingual TTS" (CVPR 2022 demo). [57] is Waibel et al., "Face-Dubbing++: lip-synchronous, voice preserving translation of videos" (arXiv 2022). Both generate faces or dub video. Neither translates from lip input.
   - Fix: add one clause in M08: "the two earlier works the paper calls visual speech translation ([54], [57]) generate dubbed faces from translated speech and take no lip input". This closes the reference-list check behind the first-demonstration claim.

6. **Minor. The first Verdict sentence lacks today's standing for the headline result.**
   - Text at fault: the sentence gives "today" only for LRS3. Translation, the headline, has no "today" figure there.
   - Evidence: rule 6 asks for the headline's standing at publication and today, with numbers. `verdict.json` `standing.today` already has "video-only En-Es 22.7 BLEU on MuAViC".
   - Fix: add "no later system reports on AVMuST-TED; on MuAViC's different test set the best video-only En-Es result is 22.7 BLEU (VSP-LLM, 2024)" to the first sentence, or as the second.

7. **Minor. The Fig. 3 gain is given without its language pair.**
   - Text at fault: "adding 0.3 to 0.8 BLEU over plain audio regularisation (Fig. 3)", in the Verdict and in `standing`/`position`.
   - Evidence: Sec. 4.5 states the range for En-Es only: "When regularizing with mixed speech in En-Es, the translation performance of visual speech improves further by +0.3 to +0.8". Fig. 3 also plots En-Fr.
   - Fix: "adding 0.3 to 0.8 BLEU on En-Es over plain audio regularisation (Sec. 4.5, Fig. 3)".

8. **Minor. An inference is stated as fact.**
   - Text at fault (M02): "Jensen-Shannon regularisation adds 0.6 BLEU over mixed cross-entropy (Table 4), from one training run."
   - Evidence: the paper never states how many runs were made. It gives spreads only for the noise sampling in Table 8 (App. C.1).
   - Fix: "…(Table 4), with no repeated runs reported."

9. **Minor. The M02 state-of-the-art line is a 2022 prior, not today's best.**
   - Text at fault: "**State of the art:** with the same backbone and data, AV-HuBERT's self-training reached 26.9% on LRS3 (2022)". The table cell reads "26.9% LRS3, same data".
   - Evidence: under the same 1,759 h with 433 labelled hours, USR 2.0 Large reaches 21.5% (2026; USR 2.0 text, line 553). At 30 labelled hours it reaches 23.7% (line 532). RAVEn reached 24.4% in Dec 2022 (finding 2).
   - Fix: give the 2026 figure as state of the art, and keep AV-HuBERT's 26.9 as the earlier matched reference point. Update the table cell to match.

10. **Minor. The M12 verdict does not follow from its own text.**
    - Text at fault: "This undoes the lip-reading claim (Abstract), not the translation result. Verdict: standard."
    - Evidence: the section's usual approach is comparison at matched labelled and unlabelled hours, as in AV-HuBERT, RAVEn and Ma et al. The section shows that Table 3 omits the matched self-training rows and is not label-matched. That is a departure below the usual protocol, and at least three earlier works use the matched design (AV-HuBERT, Ma et al., Prajwal et al., and RAVEn as concurrent).
    - Fix: either change M12 to behind, naming the three earlier works and the best one read (AV-HuBERT), or explain in one sentence why the protocol counts as standard despite the omissions.

11. **Minor. An internal inconsistency in the paper is missed.**
    - Text at fault: none; this is missing from "Where the claims outrun the evidence".
    - Evidence: Sec. 4.6 first says that #3 (with L_JSD) beats #2 by "+0.6" on En-Es (18.1 against 17.5). It then says that for #2 "the lip translation performance on En-Es decrease by -0.4 compared to experiment #3 when L_mix_CE is not applied". The same pair cannot differ by both 0.6 and 0.4. Which loss #2 drops is also stated two ways.
    - Fix: add one bullet: "Sec. 4.6 describes the #2-#3 difference as +0.6 for L_JSD and as -0.4 for missing L_mix_CE; the ablation's configurations are ambiguous."

Findings: 11 (1 major, 10 minor).
