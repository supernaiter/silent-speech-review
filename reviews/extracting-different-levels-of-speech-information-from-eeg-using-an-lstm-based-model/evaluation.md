Evaluator: a language model separate from the writer

# Evaluation: Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model (isca-monesi21-eeglstm / isca-monesi21_interspeech; arXiv 2106.09622)

Sources checked: wiki text of both pids (text.txt and sc_text.txt skip pages 527-528, which are scanned images in the ISCA PDF); the ISCA PDF pages 527-528 rendered and read as images; arXiv 2106.09622 v1 (the only arXiv version, 2021-06-17); arXiv 2002.10988 v1 (Monesi 2020); Soman et al. 2023 (wiki text); Puffay et al. 2023 review (arxiv-2302.01736, wiki text, Table 2 and Sec. 2.4.2); Accou et al. arXiv 2105.06844 v1; Krishna et al. arXiv 1908.05743 and 2006.01261 (wiki texts); Crossref records for refs 5, 7, 9 and Motomura et al. 2020.

## Checks requested by the caller

- (1) M06 "ahead by design". Di Liberto 2015 and the other phonetic-feature studies the target cites are linear forward models; the topic rule excludes forward models, and the review scopes the claim to networks ("among networks the ladder is new"), so these do not break the claim. The claim does hinge on "network", and as worded it fails on two earlier network designs the review's own inclusion rule admits (finding 1).
- (2) Standing. 74% is correct: SI scenario at 5 s, one-envelope task, and the authors do write "our one envelope setup is more challenging" (arXiv 2002.10988, Sec. 2.2, Sec. 3.3). 76.12% (Table 1) and 93.97% (Sec. 3.3, Table 2) are correct and correctly labelled [later] (Interspeech 2023, August 2023). Framing problems are findings 4-6.
- (3) Pages 527-528. The rendered proceedings pages match arXiv v1 word for word at every value used: 75%/82% (§3.1), z = −6.48, z = −5.37, z = −8.01, "around only 70% median accuracy", 10%/10%/80% middle split, 5 s windows with 90% overlap, mismatch "one second after the end of the matched mel", per-feature layer changes and max-pooling for word embeddings (§2.3). No discrepancy.
- (4) linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/extracting-different-levels-of-speech-information-from-eeg-using-an-lstm-based-model and its numbers and claims match the review. It repeats the M06 sentence ("none of 27 earlier listening-EEG decoders, 6 of them networks, fed a network phonetic or word-level streams"), so the fix to finding 1 must be carried into it.

## Findings

1. **major — the M06 count leaves out earlier networks that relate linguistic-level speech to listening EEG.**
   Text: "none of 27 earlier listening-EEG decoders, 6 of them networks, gave a network a phonetic or word-level stream (Appendix)" (Verdict, verdict.json, `position`, `short`, linkedin.txt); "The 6 earlier networks are all acoustic: ... a spectrogram LSTM and an MFCC GRU listed in a [later] review of the field (Table 2)"; Appendix "plus ... the earlier networks listed in Table 2 of the 2023 review".
   Evidence: Table 2 of the 2023 review [6], which the review says it read, lists among the pre-2021 networks "Motomura et al. (2020) bi-GRU+Att Se O ... 19 − 200 sentences", and Sec. 2.4.2 calls it a higher-level speech feature "at the level of the sentence". That paper (EMBC 2020, July 2020, doi:10.1109/EMBC44109.2020.9175338, Crossref title "Sequential Attention-based Detection of Semantic Incongruities from EEG While Listening to Speech") is a prior network that decodes a semantic, sentence-level property of listened speech. Only Sakthi 2019 and Krishna 2020 were taken from that table. Also in the collection and prior: Krishna et al., arXiv 1908.05743 (Aug 2019; index year 2020) and arXiv 2006.01261 (June 2020) train CTC/RNN-T networks that map EEG "recorded in parallel with listening" to text for continuous sentences. The inclusion rule excludes only text recognizers trained on EEG recorded during speaking, so the listening-condition recognizers fall inside the population. Under the review's own labelling (the speech representation related to EEG, with EEG-only reconstruction networks counted), at least these designs are prior networks with a linguistic level. What stays new is narrower: the first network that takes a phonetic or word-level speech stream as an input next to EEG (match-mismatch), and the first nested feature ladder in a network.
   Fix: screen and add Motomura 2020 and the two Krishna listening-ASR papers, then restate the counts (for example "of N earlier networks, M decode sentence or text labels from listening EEG; none takes a phonetic or word-level speech stream as input next to EEG"). Narrow the Verdict, `short`, `position`, the M06 usual-approach paragraph and linkedin.txt in the same way. The `ahead (design)` verdict can survive on the narrower claim, but the sentence as published is contradicted.

2. **minor — the [concurrent] count is wrong.**
   Text: "[Concurrent] networks 5, none with a linguistic-level stream" (Appendix; JSON `concurrent_network_with_linguistic_stream: 0`).
   Evidence: Table 2 of [6] lists "Sakthi et al. (2021) LSTM/GRU Se/P O ... F1 16 − 600 sentences", which is Sakthi, Desai, Hamilton, Tewfik, "Keyword-spotting and speech onset detection in EEG-based brain computer interfaces", NER 2021 (May 2021, doi:10.1109/NER49283.2021.9441118). That falls inside the 2020-12 to 2021-12 window and is a network using phoneme and sentence-level features of listened speech.
   Fix: add it as [concurrent] and change the count to "1 with a linguistic-level stream" (after checking its design), or name it.

3. **minor — the usual-approach count is inflated by a boundary choice.**
   Text: "Of 27 earlier decoders ... 25 relate acoustic representations only ..., and the 2 that add phonetic or linguistic features are linear".
   Evidence: the rule excludes forward encoding models, which removes the linear phonetic and linguistic studies the target cites in §1 (refs 1, 4, 5, 7, 8, 9, 10, 11). The target's match-mismatch model is neither a forward nor a backward model, so dropping forward models makes "acoustic only" look more dominant than it was in the work the paper positioned itself against. The network-scoped claim survives, but "25 of 27" misdescribes the usual approach to relating speech representations to EEG.
   Fix: say in the M06 paragraph that the 27 are backward and CCA decoders and networks, and that the forward-model studies the paper cites (eight in §1) already used phonetic and linguistic features. Or give the count with forward models included.

4. **minor — a concurrent comparator on the same task is missing from the standing.**
   Text: "At publication the headline ... had no shared yardstick" (Verdict; verdict.json `at_publication: "no shared measure"`).
   Evidence: Accou et al., arXiv 2105.06844 v1 (14 May 2021, same group; listed by the review as a [concurrent] envelope network) uses the same two-candidate task ("The imposter was extracted as in [27], i.e. 1 second after the matched stimulus envelope segment"), the same middle-10% test split, subject-independent training, and windows that include 5 s (Fig. 3), on the group's Fairytales recordings. The 2023 review's Table 2 gives it 90.6% at 10 s. This is the closest matched result, a month before the target, and its dilated network on envelope input likely beats the target's 82% envelope figure at 5 s. Separately, "no later result exists on the original corpus and condition" is absolute: these recordings are part of the group's later public data, which later group papers use.
   Fix: name Accou 2021 as the [concurrent] matched comparator, with its 10 s value (and the 5 s value read from Fig. 3 if one is quoted, said to be read from the figure). Soften the "no later result" clause to "no later result on the same two-candidate 5 s condition that we found".

5. **minor — an inference about task definition is stated as fact.**
   Text: "against 74% to 82% for the envelope across the one-candidate and two-candidate tasks of the same group [2]: the task definition moves accuracy more than the representation does<!--calc-->".
   Evidence: between the 2020 and 2021 envelope figures several other things change. The EEG path's first layer goes from 2D to 1D convolution (§2.3). The listener set goes from 90 to 86. The 2020 mismatch falls randomly before or after the matched segment, while the 2021 mismatch always comes after. And the 2020 SI figure is reported as an average, while the 2021 figures are medians. The 8 points cannot be credited to the task definition alone.
   Fix: "the 8-point gap between the group's two envelope results, which differ in task definition and in model and data details, is four times the mel-over-envelope step".

6. **minor — the 93.97% framing omits the matched baseline.**
   Text: "pooling over word boundaries lifts whole-sentence accuracy to 93.97% [3]" (Verdict; State of the art line).
   Evidence: in Soman et al. the target's recipe scores 65.23% on the same sentence-level task (Table 2). That task uses a random sentence as the mismatch, not a segment 1 s later. So 93.97% is a jump from 65.23% on a different task, not from 76.12%. Soman's Table 1 also attributes the baseline to their ref. [9] (Monesi 2020), while §2.3/§2.5.1 say mel input following the target. "Same mel recipe" is fair, but worth stating as theirs.
   Fix: "... and on whole sentences with a random-sentence mismatch, word-boundary pooling lifts accuracy from 65.23% for the same recipe to 93.97%".

7. **minor — the voice-activity feature is described as a silence code.**
   Text: "voice activity alone reaches 75% ..., so silence tracking carries most of the task"; "the binary silence code"; question "if both mark silences".
   Evidence: §2.1 defines VAD as one "when the energy after pre-emphasis in a 15 ms frame is above the 75% percentile of values observed in the story". It marks the loudest quarter of frames, so it carries intensity peaks as well as pauses. The silence reading is the authors' own (§3.1, "a substantial share of the accuracy comes from extracting silences"). Presented as "the strongest finding", it adopts their interpretation without testing it.
   Fix: credit the inference to the authors, and note that the feature marks top-quartile energy frames, so 75% shows energy-timing tracking rather than silence tracking alone. Adjust the question.

8. **minor — the mismatch timing in `standing.task` is imprecise.**
   Text: "matched segment against one segment 1 s later".
   Evidence: §2.2 says the mismatch "starts one second after the end of the matched mel", so the onsets are 6 s apart for 5 s windows.
   Fix: "against the segment starting 1 s after the end of the matched one".

9. **minor — reference 10's labels contradict each other.**
   Text: "Concurrent; same group; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [later]".
   Evidence: 2022-09 is more than 6 months after 2021-06.
   Fix: delete "Concurrent;".

10. **minor — a table cell is garbled.**
    Text: "Acoustic only (of 27) (25)" (M06 row).
    Evidence: `field` already contains "(of 27)" and the renderer appends "(25)".
    Fix: set `field` to "Acoustic only" so that the cell reads "Acoustic only (25 of 27)" or similar.

11. **minor — process notes and a wrong role remain in JSON and the audit.**
    Text: `verification_status.sources` "pages 527-528 of the proceedings PDF are images, and their content is taken from arXiv 2106.09622 v1"; `open_items` "Accuracies other than those stated in the text (Fig. 3-5 violins) are not used."; audit `read_fulltext` lists arxiv-2302.01736 with role "prior".
    Evidence: these describe the writer's process (writer lessons ban process notes in JSON). The 2023 review is [later].
    Fix: reword to a plain version statement ("proceedings pp. 526-530; content identical to arXiv v1") and drop `open_items`. Set the audit role to "later".

Side note (not counted, wiki data): the manifest of isca-monesi21-eeglstm lists the authors as Monesi, Montoya-Martinez, Francart, Van-thornhout. The review correctly uses Jalilpour Monesi, Accou, Francart, Van hamme.

Format checks passed: English only. No banned words before the Appendix. Body about 6,830 characters. `short` has no slot codes. No M12 section. State-of-the-art cells are "–". DOIs and arXiv ids for refs 1-11 match their titles (refs 5, 7 and 9 confirmed in Crossref).

Count: 11 findings (1 major, 10 minor).
