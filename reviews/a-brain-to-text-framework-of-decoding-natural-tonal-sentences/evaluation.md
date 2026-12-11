Evaluator: a language model separate from the writer

# Evaluation: A brain-to-text framework of decoding natural tonal sentences (doi-10.1101-2024.03.16.585337)

Sources checked: bioRxiv v1 text (posted 2024-03-18) and Cell Reports text in the wiki; Feng et al. bioRxiv 10.1101/2023.11.05.562313 (version history from the bioRxiv API: v1 2023-11-05 "A high-performance brain-sentence communication designed for logosyllabic language", v2 2024-03-13, v3 2024-03-26); Qian et al. 2025 Sci. Adv. text; Liu et al. 2023, Tan et al. 2023, Metzger 2022, Willett 2023 texts; Crossref/DOI content negotiation and arXiv for all references.

## What holds

- The language model does include the test sentences. Methods, "Language model": "Since not all the transfers in our task appeared in CCL corpus, we also incorperate the transfer probability of our own task corpus into our language model", and the n-gram states are built from the 29 task phrases ("We extracted all n-grams with n ∈ {1, 2, 3, 4} from each phrase in our task corpus"). Evaluation trials 13-16 repeat the same ten sentences (Methods, Data splitting). Even the CCL part counts only transfers between the 29 phrases. The review's wording "built partly from the test sentences and searching only 29 task phrases" is accurate.
- M07 `ahead` against prior work holds. Counterexample hunt: Zhang et al. 2012 EMBC (two-sentence identification by DTW), Liu et al. 2023 (8 tonal monosyllables), Tan et al. 2023 (Utah array, Mandarin phonemes/isolated units), Herff 2015 and the UCSF/Stanford English decoders, the sEEG tone works of Wu et al. (bioRxiv 2023-11-12, concurrent) and H2DiLR (arXiv 2410.12866, later, monosyllables), Du-IN (2024, later, words). No intracranial tonal-language sentence decoder is first public before 2023-09-18. The only earlier-dated one is Feng et al. v1 (2023-11-05), inside the ±6-month window, so it is concurrent and does not undo `ahead` under the prior-only rule. Repetition across five participants is real. See finding 1 for how the "first" wording must change.
- Detected-onset exclusion is supported (Cell Reports Methods: "For those time points cannot match with any real onset time points, no labels will be given..."; the v1 text has the same passage).
- DOIs, arXiv ids, venues and years all match their titles (Zhang 2012 EMBC pp. 3292-3295; Chakrabarti 2015 thesis; Feng 2025 Cyborg Bionic Syst 6:0257; Qian 2025 Sci Adv 11(45) eadz9968; Lu 2023 Nat Commun 14:6917; Cell Reports 43(11) 114924; arXiv 2603.12628, 2305.08354, 1908.04917, 1909.01401).
- English only; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art table cells are "–" where no same-condition result exists.

## Findings

1. **Major. The flat "first" in the standing conflicts with an earlier-posted intracranial Mandarin sentence decoder.**
   Text: "When posted in March 2024 this was the first character-by-character decoder of tonal-language sentences from intracranial recordings" (Verdict); verdict.json `at_publication: "first of its kind"`; `short`: "First character-level decoding of Mandarin sentences from brain implants"; linkedin.txt: "it was the first character-by-character decoding of tonal-language sentences from intracranial recordings".
   Evidence: Feng et al. v1 was posted on bioRxiv on 2023-11-05, four months before the target's v1 (2024-03-18). It decodes sEEG into Mandarin sentences character by character (initial, tone and final models plus a language model). Its abstract claims "we are the first to report brain-to-sentence decoding for logosyllabic languages over full character set". The review labels it [concurrent] correctly and lets M07 stay `ahead` under the prior-only rule. But "the first ... when posted" is false as a plain statement of fact, and the reference to [17] gives only the 2025 journal version, so a reader can't see that it came first.
   Fix: "When posted in March 2024 it was, with a concurrent sEEG preprint posted four months earlier [17], the first ... ; no decoder posted before September 2023 had done it." Use the same qualification in `standing.at_publication` (e.g. "first among prior work; concurrent with Feng et al. (bioRxiv, Nov 2023)"), in `short` and in linkedin.txt. In M07 write "ahead, as a first demonstration against prior work, shared with the concurrent [17]". In reference 17 add "bioRxiv v1 2023-11-05, doi:10.1101/2023.11.05.562313". Feng is not in the M07 topic's candidate list (it appears only in the M06 audit). Add it there with an include/exclude decision as [concurrent].

2. **Major. The "today" half of the standing misdescribes the later result and leaves out the result that bears on the main confound.**
   Text: "the same group's later online system reaches 73.1% character accuracy over 394 syllables in one participant" (Verdict, verdict.json `today`, linkedin.txt).
   Evidence: In Qian et al. 2025, 394 syllables is the coverage of the isolated-character syllable decoder (71.2%). The 73.1% CAR comes from "a fixed set of five sentences", read word by word, with onsets on that day "detected using the audio signal rather than neural activity", and a 3-gram trained on "the predefined set of sentences used in the experimental tasks" (Results; Methods). That is a closed, task-trained LM result on five sentences, not an accuracy "over 394 syllables". The review's own M07 SOTA line says the LM was trained on task sentences, so the Verdict and the M07 line disagree in emphasis. Separately, Feng et al. (concurrent; journal 2025) report a 71.00% median character accuracy for participant 1 on 100 randomly chosen daily-use sentences. Their decoder was trained only on 407 monosyllables, and the language model was trained on Common Crawl. That is the result that speaks to the review's main confound (whether accuracy survives sentences that are absent from the language model). The review never states it.
   Fix: "today no study scores the same closed set; the same group's later online decoder reaches 73.1% character accuracy on five fixed sentences with a task-trained 3-gram [2], and the concurrent sEEG decoder reaches 71% median character accuracy on 100 sentences outside its training material with a general-corpus language model in its best participant [17]." Mirror this in verdict.json `today`/`basis` and linkedin.txt. Cite [17] in the "claims outrun" bullet on the language model as the field's counterexample design, and in "What the field needs next" (M07).

3. **Minor. The headline average comes from the journal version, not the first public version.**
   Text: "five participants reached 14% to 25% word error rate (21% on average)" (Verdict, `standing.paper`, linkedin.txt).
   Evidence: v1 gives only per-participant WERs of 25, 21, 21, 14 and 18% (Results, "Overall decoding performance"), whose mean is 19.8%. The "average = 21%" appears only in the Cell Reports text (Results; Summary: "21% (chance: 95.3%)"). Standing at first public must use first-public numbers.
   Fix: "14% to 25% per participant (20% mean<!--calc-->; 21% as reported in the journal version)", or keep 21% and attribute it to the journal version.

4. **Minor. The 56% → 93% comparison mixes conditions.**
   Text: "it turns 56% tone decoding (chance 25%) into the headline 93%" (Verdict); "the tone decoder alone reaches 56% (chance 25%)" (linkedin.txt).
   Evidence: 56% ± 13% is the tone accuracy on speech-detector onsets (Fig. 3g). The paper's paired without/with-LM comparison is 58% ± 9% → 93% ± 3% (Fig. 4c; Results, "Tone decoding under natural contextual variances").
   Fix: Use "58% ... into 93% (Fig. 4c)", or state that 56% is on detected onsets.

5. **Minor. The whispering participant's numbers are assigned by inference.**
   Text: "listeners judged PA5's tones at 23% (chance 25%), the tone decoder alone reached 51%, the model 95% (Fig. 4e)"; linkedin.txt "still scores 95% with the model".
   Evidence: Both versions write "for both participant PA5 and other, normal-articulating participants ... 93% ± 3% and 95% ± 2% ... with a language model and 58% ± 9% and 51% ± 2% ... without". Read literally, that order assigns 93%/58% to PA5. The review's assignment (PA5 = 95%/51%) is plausible, because 93%/58% match the Fig. 4c values for the speaking participants, but the text does not state it.
   Fix: Confirm the assignment from Fig. 4e (Cell Reports Fig. 5E). If that isn't possible, write "51% and 95% in one group and 58% and 93% in the other; neither differs from the speaking participants (t(18) = 0.48 with the model)". The argument doesn't need the exact assignment: both groups reach 93-95% with the model, while PA5's listener score is at chance.

6. **Minor. The M06 state-of-the-art sentence overstates an absence.**
   Text: "no later study decodes tone from intracranial recordings of continuous sentences; the nearest, in 2025, reaches 69.1% four-tone accuracy ... during single-character reading".
   Evidence: Qian et al. 2025 do decode tone during sentences. Their dual-stream tone decoder is "fine-tuned using the sentence task and applied for real-time sentence decoding". They report tone accuracy only for single characters. Feng et al. [concurrent] also pass top-3 tones per syllable in sentences to the language model.
   Fix: "no later study reports tone accuracy in continuous sentences; the same group's 2025 decoder decodes tone in sentences but reports tone accuracy only for single-character reading (69.1%) [2]".

7. **Minor. An inference about the baseline is stated as fact.**
   Text: "Data and labels match, but only the new decoder had 500 hyperparameter settings searched per participant (Methods)."
   Evidence: Methods describe the 500-combination search for the new framework. They do not say how the Liu et al. baseline was configured; they say only "we adopted a baseline monosyllable decoder model previously used in Liu et al". The review's own question to the authors ("Was the Liu et al. baseline re-tuned?") shows this is unknown. The paper also gives two baseline figures (35% ± 3% and 32% ± 3%, Results), and the review quotes only 32%.
   Fix: "Data and labels match, but the paper reports a 500-setting search per participant only for the new decoder; nothing says the baseline was re-tuned." Mention that the baseline is reported at 32-35%.

8. **Minor. The authors' claim is paraphrased rather than quoted.**
   Text: "The hyperparameter-free claim is untested" (Verdict); "Hyperparameter-free." (claims bullet).
   Evidence: The paper's words are "hyperparameter-optimization-free framework" (Discussion) and "the framework's standardization of hyperparameters negates the need for extensive individual optimization". The medians come from searches run on the optimization blocks (Trials 1-12), separate from the evaluation trials 13-16. So the leak is at participant level, not test-trial level, which is what the review argues, but the reader should be told.
   Fix: Quote "hyperparameter-optimization-free", and add "searched on each participant's own optimization blocks" to the bullet.

9. **Minor. The body length is at the cap.**
   Evidence: From "## Verdict" to "## Appendix" the text is 7,063 characters (table included), over the 7,000 limit if the gate counts that span.
   Fix: Trim about 100 characters, e.g. the M07 sentence comparing with the English counterpart, or the second "Outside the collection" clause. Findings 1-2 add text, so trim more.

10. **Minor. The M06 Appendix tally reads as seven categories.**
    Text: "separate tone stream ... 2; tone-only classification 2; joint tonal units 1; tone implicit 1; intracranial 1."
    Evidence: The categories already sum to 6. "intracranial 1" is a cross-cut ([3]), not a seventh design.
    Fix: Write "...; of the six, intracranial 1 [3]."

11. **Minor. linkedin.txt carries findings 1-5.**
    Text: the "first" bullet; "21% on average"; "tone decoder alone reaches 56%"; "whispering participant ... still scores 95%"; "73.1% character accuracy over 394 syllables, on a different sentence set".
    Fix: Apply the fixes from findings 1-5. In particular, write "73.1% character accuracy on five fixed sentences with a language model trained on them" and name the concurrent sEEG preprint.

Count: 11 findings (2 major, 9 minor).
