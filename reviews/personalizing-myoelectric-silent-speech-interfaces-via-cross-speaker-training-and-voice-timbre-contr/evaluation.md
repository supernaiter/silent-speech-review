Evaluator: a language model separate from the writer

# Evaluation: Personalizing Myoelectric Silent Speech Interfaces (Scheck 2026 dissertation), wiki doi-10.26092-elib.5498

Sources checked: the review .md, verdict.json, slots.json, plan.json, the three topic audits, notes.json and claims.md; the target text in papers/doi-10.26092-elib.5498/source/sc_text.txt (the included manuscript "Streamable Cross-Speaker Electromyography-to-Speech Conversion with Voice Timbre Control", dissertation pp. 161-175, and Ch. 4); emg2speech (arxiv-2510.23969), MyoCodec (arxiv-2609.36687-myocodec), Diener and Schultz 2018 (isca-diener18_interspeech); the published DiffMV-ETS review (origin/main); Crossref/DataCite/arXiv records for every DOI and arXiv id.

Gates rerun: check_review 0 FAIL / 0 WARN (body 6,809 characters); verify_quotes 62 found, 0 missing.

Verified correct: 32 ms = 20 ms frame + about 12 ms (Sec. II-B, p. 162); Table II values .837, .840, .843, .848, .804/.834, CER 49.9/59.3 (non-causal) and 60.1/68.6 (causal, silent); Table III 81.0 -> 38.9; 25:05 h total training data and 00:16 h minimum (SPK-017, Table I); 40.06% -> 29.4% with six look-ahead frames and 6 x 20 ms = 120 ms; the 22.8/22.6/23.7 spread (1.1 points); the 0.6-0.8-point channel-drop differences for causal models (Table IV); "single-forward pass inference, i.e., non-streaming" (Sec. V-E); "not applicable to silent speech" (Sec. II-B); "increased amount of training data" (Ch. 4.2.3); the in-domain wearer prompt (longest audible validation utterance of the same session) and "up to 15 minutes" of MyoSound audio in VC training; the missing fine-tuned baseline (the 2024 study found adaptation better than training from scratch, p < 0.01). Audit tallies match the text: training pool 10 per-speaker + 12 single-speaker = 22, pooled 4, unclassified 2; synthesis causal 6 / offline 19 / unclassified 3; voice 22 one + 1 auxiliary = 23, selectable 2 (both offline); causal with selectable voice 0. Labels: emg2speech (arXiv v1 2025-10-28) concurrent, MyoCodec (2026-09-29) later, DiffMV-ETS (Interspeech, 2025-08-17, no arXiv version) concurrent, Littlejohn (online 2025-03-31) prior: all right against a target issued 2026-01-30 (DataCite; available 2026-02-18). All 15 DOIs/arXiv ids match their titles, venues and years (10.30420/456164039 resolves to the VDE/TIB record of Stream-ETS, and the dissertation cites that DOI itself).

"First of its kind" standing: no counterexample found. A keyword sweep of the whole collection for EMG + streaming/real-time/causal + voice-conversion/multi-voice/speaker-embedding terms returned 100 texts; none besides the target is an EMG synthesizer that pairs causal synthesis with a selectable voice. The hits are reviews, other signals (ultrasound, magnetic, intracranial), speech enhancement, recognition, EMG systems already in the population, or later offline work such as the laryngectomy pilot (pmc-13537912, text-to-speech with a speaker embedding). Diener and Schultz 2018 (real-time, about 79 ms measured, one voice, audible training) and the other Diener real-time systems are one-voice; emg2speech is causal in one voice and concurrent. The M13 `ahead` as a first demonstration of the combination holds. The findings below concern how it is framed and sourced.

## Findings

1. **major — scope of the review against the dissertation and the published DiffMV-ETS review.**
   Text at fault: the title line "Scheck, K. · University of Bremen (dissertation) · 2026" and Verdict "The dissertation [[1]] contains the first streaming ..." together with table rows such as "M02 ... Wearer's audio, DTW-aligned to silent EMG | ... | standard" and "M06 ... CNN-Transformer to soft units ... | standard".
   Evidence: the review judges only the unpublished manuscript included at pp. 161-175 ("This manuscript is currently in preparation. This version was included in the dissertation submitted on Dec 11th, 2025", p. 161), but nowhere says so. The dissertation also reprints SU-E2S, Stream-ETS, the EMBC 2024 study and DiffMV-ETS, each with its own "Table II" and "Sec. II-B", so locations such as "Table II", "Table III", "Sec. VI-C", "Sec. V-E" cannot be found reliably in a 246-page document. Read as verdicts on the dissertation, M02 and M06 `standard` contradict the published DiffMV-ETS review (same dissertation, reprinted), which gives M02 `ahead` (text-to-speech targets, first demonstration) and M06 `ahead`. The slot note "Text-to-speech targets appear only in the reprinted DiffMV-ETS study" shows the writer meant to exclude it, but the reader is not told. Otherwise there is no overlap: M08 `standard`, voice selection dated to SU-E2S 2023, and per-speaker M03 agree with the DiffMV-ETS review.
   Fix: add one sentence to the Verdict (or right after the bibliographic line, if the format gate allows it only in the Verdict): "This review covers the manuscript on MyoSound and MyoVoicer included in the dissertation (pp. 161-175); the reprinted DiffMV-ETS study is reviewed separately [[14]] ([review] link)." Change the locations to "Table II, p. 167", "Table III, p. 168", "Sec. VI-C, pp. 168-169", "Sec. V-E, p. 166", "Sec. II-B, p. 162". Use "the manuscript" instead of "the dissertation" where the claim is about MyoVoicer.

2. **major — the 90 ms Littlejohn prior in the headline is sourced only from citing texts, and the figure belongs to the ECoG system.**
   Text at fault: Verdict "where the nearest priors run ... at 90 ms in one voice [[3]]"; verdict.json `prior_best` "90 ms in one voice [@littlejohn2025]"; M13 "the 90 ms transducer used a speaker-specific vocoder and scored 74% WER on the Gaddy corpus [[8]]".
   Evidence: Littlejohn et al. 2025 is not in the collection and was not read (M13 audit: "cited by the dissertation and by emg2speech; outside the collection"). The 80 ms chunks, about 10 ms processing and 90 ms latency are the target's description of the streaming brain-to-voice decoder (Sec. II-B); nothing read establishes that the surface-EMG transfer ran at that latency or how its voice was set. The 74% WER is emg2speech's report ("Littlejohn et al. (2025) report a WER of 74% on the Gaddy and Klein (2020) dataset"), cited to [8] as if it were a fact about [3]. The rules forbid resting a standing line on an unread paper.
   Fix: either read the Littlejohn EMG experiment (Methods/Extended Data) and state its EMG latency and voice, or reword: "the streaming brain-to-voice decoder of [[3]], 90 ms with 80 ms chunks on intracranial signals and also applied to the Gaddy EMG corpus (74% WER, as reported by [[8]])". In verdict.json, give `prior_best` as Stream-ETS only, or give Littlejohn with the same qualifier.

3. **minor — "streaming" stronger than the evidence, and the M13 state-of-the-art cell implies the lowest latency.**
   Text at fault: "the first streaming silent-EMG synthesizer with a selectable voice"; `short` "First streaming silent-EMG voice synthesis"; table M13 state of the art "This paper, 32 ms (2026)"; "**State of the art:** this system (2026), 32 ms."
   Evidence: the review itself notes that speed was measured in non-streaming single forward passes and that 12 ms comes from unstated hardware; 32 ms is algorithmic latency of a causal model, not a measured streaming run. On latency alone Stream-ETS is lower (under 20 ms, audible EMG, 2023).
   Fix: "the first causal (streamable) silent-EMG synthesizer with a selectable voice"; state-of-the-art cell: "This paper: causal with a selectable voice, 32 ms algorithmic; lowest latency under 20 ms on audible EMG, one voice, Stream-ETS [[2]] (2023)".

4. **minor — the authors' own priority claim is not credited.**
   Text at fault: Verdict and M13 "Verdict: ahead, a first demonstration ..." present the priority as the review's finding.
   Evidence: the manuscript says "The causal variant of MyoVoicer requires approx. 12ms to generate speech from 20ms sEMG frames, making it the first multi-voice, low-latency sEMG-to-Speech model" (Sec. I, p. 162) and "While recently, multi-voice sEMG models were proposed [22]-[24], none can operate in low-latency settings" (Sec. I, p. 161).
   Fix: in M13, "The authors claim 'the first multi-voice, low-latency sEMG-to-Speech model' (Sec. I); none of the 28 earlier systems contradicts it (Appendix)."

5. **minor — "train per speaker" mislabels 12 of the 22.**
   Text at fault: M03 "22 of the 28 earlier systems train per speaker".
   Evidence: the audit splits the 22 into 10 per-speaker and 12 single-speaker (one-speaker corpora such as Gaddy, which cannot pool).
   Fix: "22 of the 28 earlier systems train on one speaker's data (10 per-speaker models on multi-speaker corpora, 12 on one-speaker corpora)".

6. **minor — "confirmed" tier for labels taken from citing text.**
   Text at fault: slots.json M03/M08/M13 `matched_tier` "confirmed (unique studies)"; Appendix "(confirmed)".
   Evidence: 8 of the 28 (Lam 2005, Diener 2016, Li 2023, Ullah and Kim 2024, Del Blanco 2024, Sualiheen and Kim 2025, Littlejohn 2025, Zeng 2025) are labelled "from the citing text", not from their own text.
   Fix: give the split in the Appendix ("20 labelled from their own text, 8 from the citing text").

7. **minor — M08 state-of-the-art cell cites the wrong source.**
   Text at fault: table M08 ".848 to unseen voices, DiffMV-ETS decoder [[14]]".
   Evidence: .848 is the dissertation's retrained baseline on MyoSound (Table II, p. 167), not a result in [14] (which reports .842 on EMG-VCTK).
   Fix: ".848 to unseen voices, DiffMV-ETS decoder retrained on MyoSound, non-causal (Table II [[1]])".

8. **minor — ambiguous similarity comparison for the cost of streaming.**
   Text at fault: "Streaming costs little similarity (.837 against .843 for the retrained diffusion decoder, Table II)".
   Evidence: .843 occurs twice (non-causal DiffMV-ETS CS-S; causal-encoder DiffMV-ETS CS-O). The direct cost of causality for MyoVoicer is .840 -> .837 CS-O.
   Fix: "Streaming costs little similarity (.840 non-causal against .837 causal to unseen voices, Table II)".

9. **minor — the augmentation critique overreaches.**
   Text at fault: "the claim that for causal models 'both augmentations improved sEMG model performance' rests on 0.6 to 0.8-point channel-drop differences<!--calc-->, inside it."
   Evidence: for causal models the time-mask differences are 3.9, 1.7, 1.8 and 2.1 points (Table IV), all larger than the 1.1-point spread; only the channel-drop half falls inside it. The causal model also varies across tables (silent high-resource CER 60.1, 60.3, 60.4; Tables II-IV).
   Fix: "... the channel-drop half of that claim rests on 0.6 to 0.8-point differences<!--calc-->, inside it; time masking (1.7 to 3.9 points<!--calc-->) clears it."

10. **minor — the similarity to unseen voices is also in-domain, and the DiffMV-ETS review says so for the same decoder family.**
    Text at fault: claims section, which flags only wearer similarity ("Wearer similarity is in-domain").
    Evidence: the VC decoder and voice encoder train on LibriTTS-R train-clean/train-other (Sec. V-C), and the "unseen voices" are 10 LibriTTS-R test-clean speakers (Sec. V-E). The headline .837 is therefore in-corpus. The published DiffMV-ETS review names this confound ("target voice, voice-conversion training data and test voices all come from LibriTTS or LibriTTS-R").
    Fix: add "and the unseen voices are LibriTTS-R test speakers of the corpus the decoder trained on (Secs. V-C, V-E)".

11. **minor — denominators differ from the DiffMV-ETS review without explanation.**
    Text at fault: "23 of the 28 earlier systems speak in one voice" (M08) and the Appendix population.
    Evidence: the DiffMV-ETS review gives "15 of the 16 earlier EMG systems" at a cutoff only a few months earlier. The difference comes from adding studies the dissertation cites (Lam 2005, Diener 2016, Ullah, Del Blanco, Zeng, Littlejohn and others), not from new work, so the two reviews show different field sizes for nearly the same date.
    Fix: one Appendix clause: "broader than the DiffMV-ETS review's 16 because studies cited by the dissertation are added".

12. **minor — a question the review already answers.**
    Text at fault: "Was the FiLM-only decoder paired with the MyoVoicer encoder?"
    Evidence: Table II lists 58.5M encoder parameters for the FiLM-only row (the baseline encoder) against 23.4M for MyoVoicer, which is how the review concludes in its claims section that the rows have different encoders.
    Fix: replace it with "What does the conditioned decoder give over FiLM-only when both use the MyoVoicer encoder?"

13. **minor — slot name inconsistency.**
    Text at fault: heading "### M13 Device and latency" against the table row "M13 Device and cost".
    Fix: use one name (the table's).

14. **minor — the authors' unmet "subjective metrics" statement is not used.**
    Text at fault: "Intelligibility is ASR CER alone, with no listening test [[1]]."
    Evidence: Sec. V-E says "We evaluated sEMG-to-Speech models based on overall model size and processing speed, as well as objective and subjective metrics", but no subjective result appears in the manuscript.
    Fix: "Intelligibility is ASR CER alone: Sec. V-E announces 'objective and subjective metrics', but no listening test is reported."

Count: 14 findings (2 major, 12 minor).
