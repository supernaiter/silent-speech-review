Evaluator: a language model separate from the writer

Evaluation of the DiffMV-ETS review (Scheck et al., Interspeech 2025), 2026-12-11.
Sources checked: the target (wiki isca-scheck25_interspeech, source text), the Scheck 2026 dissertation (doi-10.26092-elib.5498), Gowda & Miller arXiv 2502.05762, the M02/M06/M08 audits and their shared population, notes.json, slots.json, verdict.json, extra.json, claims.md, Crossref and the arXiv API.

Bibliographic check: the DOI 10.21437/Interspeech.2025-1914 is printed on the paper (p. 5573) and Crossref resolves it to this title, pp. 5573-5577. The wiki manifest's 2025-1632 is wrong (Crossref: "A Multimodal Chinese Dataset for Cross-lingual Sarcasm Detection"). The review uses the right DOI. No arXiv version exists (arXiv search), so first public 2025-08 is right. The DOIs of [2], [4], [5], [6], [7], [8], [10], [12] match their titles in Crossref. The arXiv ids 2405.08021, 2412.13387, 2502.05762 and 2510.23969 match their titles.

Counterexample hunt for the M02 "first demonstration" (wearer-free text-to-speech targets for EMG synthesis): I searched the whole collection for EMG texts that mention synthetic, TTS-generated or text-to-speech training targets, or training "without audio". I also did one web search. Hits: Gaddy 2020/2021 (the wearer's own vocalized audio, moved to silent EMG by alignment, so this is not a counterexample); Diff-E (imagined-speech EEG); Shah et al. 2025 NAM-to-speech (synthetic targets, but the input is a stethoscopic non-audible-murmur microphone, not EMG); Gowda & Miller 2502.05762 (EMG-to-text with no audio, no synthesis); emg2speech 2510.23969 ([concurrent]). The population's own 16 include Scheck 2024 EMBC (cross-speaker), which uses each speaker's own audio. SU-E2S also uses own audio (target §1: "the EMG model was only trained with speech of the same speaker"). I found no earlier EMG synthesis system trained on TTS or voice-converted targets. The first-demonstration claim survives, with the qualifications in finding 3.

## Findings

1. **Major. Standing is labelled "new best" against a re-run the authors made themselves, on a corpus they introduced.**
   - Text at fault: verdict.json `"at_publication": "new best"`, `"prior_best": "SU-E2S re-run on the same split: .809, 2.9, 46.4% CER"`; Verdict sentence 1, "against .809 and 2.9 for the best earlier system, SU-E2S [2], re-run on the same split and targets".
   - Evidence: EMG-VCTK is introduced in this paper (§3.1, Table 1). CS-O and sMOS on it have no earlier published value. The .809 and 2.9 are the authors' own run of SU-E2S (Table 2, Table 3, row C). That run used a re-trained BigVGAN with 64 ms / 10 ms frames (§3.3) and a voice-conversion decoder whose training corpus is not stated (the review itself asks this). No published SU-E2S number exists for this task. In-paper baselines are a matched comparison, but they are not "the best prior comparable result" in the sense of the standing rule.
   - Fix: set `at_publication` to "first of its kind" (or "no shared measure"). Keep the SU-E2S re-run as the in-paper matched baseline, worded "beats the authors' re-run of SU-E2S (.809, 2.9)". In sentence 1 write "against the authors' own re-run of SU-E2S [2]" instead of "the best earlier system ... re-run". Add one clause saying that intelligibility (45.8% CER from an English ASR on a new corpus) cannot be placed against the established open-vocabulary silent-EMG benchmark of Gaddy & Klein [6].

2. **Major. The "today" comparator, MyoVoicer, is a cross-corpus comparison presented as if it were on the same corpus.**
   - Text at fault: Verdict, "no later study reports on this corpus, and the group's streaming successor only comes 'close to' it [3]"; M06 State of the art, "a [concurrent] streaming model comes close [3]"; verdict.json `today`.
   - Evidence: the dissertation's MyoVoicer chapter builds on the MyoSound corpus (Scheck et al. 2025b, "8 bipolar EMG" channels). "close to our large-scale, diffusion-based EMG-to-Speech model (Scheck et al. 2025a)" (dissertation §4.3 summary) compares similarity values across corpora and setups. In the dissertation text, EMG-VCTK appears only in the reprint of the target and in the dataset overview.
   - Fix: drop "only comes close to it" as a standing statement. Write "no later result on EMG-VCTK". If MyoVoicer stays, say that its similarity values are reported on a different corpus (MyoSound) with bipolar EMG and are not comparable. Set `today` to null or "no later result on the corpus".

3. **Major. M06 is `ahead`, and the credit goes to the diffusion decoder, which the review itself says is not isolated.**
   - Text at fault: Verdict, "a diffusion voice-conversion decoder that beats SU-E2S on similarity and naturalness at p < 0.05, though no ablation isolates diffusion"; M06 heading "Decoding: diffusion voice conversion on EMG-predicted soft units"; "Verdict: ahead on result for similarity and naturalness."
   - Evidence, first part: rule (b) needs a matched condition and a lead larger than the known run spread. Both systems share the encoder and the targets. The p-values, however, come from t-tests over test utterances or conversion pairs (§3.4: "pairwise, two-sided t-tests") and from a Mann-Whitney test over 10 raters × 10 utterances. Each system was trained once, and no run spread exists for this new benchmark.
   - Evidence, second part: D differs from C in four ways at once: the DiT prior encoder and diffusion decoder; mel framing of 80/20 ms against 64/10 ms; a speaker-conditional BigVGAN fine-tuned 500K steps on diffusion outputs (§2.2, §3.2); and possibly the voice-conversion training corpus. The similarity gain plausibly comes partly from vocoder speaker conditioning, which is an M08 mechanism. The paper's headline being the best of its time is already covered by M02 `ahead` (first demonstration). M06 `ahead` is therefore not required by the "standard is not a default" rule.
   - Fix (a): rename the slot entry "voice-conversion decoder stack (DiT prior and diffusion decoder, speaker-conditional vocoder)". Keep `ahead` (b) and state explicitly that the significance is across test items from one trained model each, against the authors' re-run baseline.
   - Fix (b), the alternative: set M06 to `standard`, with the note "gain over SU-E2S not attributable to diffusion; no ablation". Either way, remove "diffusion" as the credited cause from the Verdict.

4. **Major. The "claims outrun" bullet on "can outperform" leaves out the evidence that supports the authors.**
   - Text at fault: "'ETS systems trained with synthetic targets can out[perform]' same-speaker ones (§1): for system D the CER gap is 0.2 points (46.0 against 45.8, Table 2), untested and from one run each, while the naturalness score and wearer-voice similarity fall".
   - Evidence: the claim is worded "can", and it is about ETS systems in general. Table 2 shows Direct-ETS (A) at 50.3 with same-speaker targets against 46.5 with synthetic targets, a 3.8-point CER gain<!--calc-->. Table 3 shows D's nMOS at 3.0 with synthetic targets against 2.5 with same-speaker targets, marked p < 0.05. Only the SBS and CS-S drops go the other way, and the authors explain those themselves (§4.2: "This can be expected, as audio of the EMG-VCTK speaker is used for their calculation").
   - Fix: either drop the bullet or rewrite it as follows: "supported for Direct-ETS (50.3 to 46.5 CER) and for D's naturalness MOS (2.5 to 3.0), not for SU-E2S (46.1 to 46.4) or D's CER (0.2 points, untested)". Credit the authors' own §4.2 explanation of the SBS and CS-S drops.

5. **Minor. The deciding prior for the M02 first demonstration, Li et al. 2023 [7], was characterised without its own text.** The open-vocabulary boundary (the qualifier that makes the claim "first") comes from the target §1 and from the same author's dissertation.
   - Text at fault: "the exception used auxiliary human speakers on a closed vocabulary [7]"; "none of the 16 earlier EMG systems (Appendix) trained open-vocabulary synthesis without voice recordings tied to the EMG".
   - Evidence: notes p3 quotes the dissertation ("closed-vocabulary EMG (H. Li et al. 2023a)"). There is no read_fulltext entry for [7].
   - Fix: read the Li 2023 TIM vocabulary and alignment passage (corpus size, sentence or word set), cite its location, or attribute "closed vocabulary" to the target's and the dissertation's description of it.

6. **Minor. The authors' own novelty claim is not credited.** The abstract says: "To the best of our knowledge, this is the first work to train multi-voice EMG-to-speech systems with speaker-independent targets."
   - Fix: in the M02 section, quote this sentence and say that the review's population check supports it. Also note that the authors' claim is "multi-voice + speaker-independent", which is narrower than the review's "no voice recording tied to the EMG".

7. **Minor. SU-E2S facts are cited to a [concurrent] 2026 dissertation instead of the prior paper or the target.**
   - Text at fault: "SU-E2S used the same speaker's audible speech [3]"; Appendix M02 "Read in full: [3] ...".
   - Evidence: the target §1 says this directly ("the EMG model was only trained with speech of the same speaker").
   - Fix: cite the target §1 and [2]. In the Appendix, state that [3] serves as the reprint of SU-E2S [2], so that a [concurrent] work does not appear as a deciding prior.

8. **Minor. The CER gap range is wrong.**
   - Text at fault: "the intelligibility claims rest on CER gaps of 0.2 to 0.6 points<!--calc-->".
   - Evidence: D against C with same-speaker targets is 46.0 against 46.1, a 0.1-point gap (Table 2). The range is 0.1 to 0.6<!--calc-->.
   - Fix: change "0.2 to 0.6" to "0.1 to 0.6".

9. **Minor. Banned word in published JSON.**
   - Text at fault: slots.json notes for M01 ("Inherited from EMG-Vox protocol."), M03 and M04 ("Inherited.").
   - Evidence: rules.txt and the writer lessons list "inherited" as banned wording in any published text or JSON. The <slug>.json and extra.json also carry the key `reused_published_table`; "reused" is on the avoid list.
   - Fix: change the notes to "From the EMG-Vox protocol." / "As in SU-E2S and EMG-Vox." Rename or drop the `reused_published_table` flag before publishing.

10. **Minor. The M07 cell is filed in the wrong slot.**
    - Text at fault: the M07 row "Lexicon and LM | Reference audio of target voice | Reference audio (SU-E2S)".
    - Evidence: M07 is lexicon and language model. The voice reference is M08. The target is open-vocabulary synthesis with no LM, and CER is scored by Distil-Whisper (§3.4).
    - Fix: change the M07 choice to "Open vocabulary, no lexicon or LM (VCTK sentences)" and the usual approach to "Open-vocabulary synthesis, no LM".

11. **Minor. The [concurrent] label on Gowda & Miller [13] is borderline.**
    - Evidence: arXiv v1 is dated 2025-02-09. The target appeared at Interspeech on 17-21 August 2025, more than six months later by day, while the population cutoff "before 2025-02" excludes it by month.
    - Fix: either label it prior and state that it is EMG-to-text, so it is excluded from the synthesis population (no change to any count), or state the month-level window rule in the Appendix.

12. **Minor. The prior population is thin, and one member was classified from its title.**
    - Evidence: the 16 prior systems include Scheck 2024 EMBC (cross-speaker), classified "from its title and the target description" (verification_status). Real-time EMG-to-speech work by Diener and co-authors between 2015 and 2020 is only partly represented (Interspeech 2015, 2018 and 2020b only). The TTS-target count of 0 would not change, but "15 of 16" is a count over an incomplete population.
    - Fix: add "16 synthesis systems in the collection" wording in the body ("15 of 16 earlier surface-EMG synthesis systems in the collection" or similar), or extend the population.

13. **Minor. Truncated author lists without "et al.", and duplicate links.**
    - Evidence: [4] Metzger et al. lists 5 of 15 authors and [8] Wairagkar et al. lists 3 authors, both without "et al.". [10] carries six wiki links to what are versions of one paper.
    - Fix: add "et al." to [4] and [8]. Merge the [10] links to one canonical entry.

14. **Minor. Body length.** It is 6,922 characters before the Appendix (links counted as [n]), which is at the cap. Findings 1-4 add text, so trim elsewhere. Candidates are the M08 section, which can be a single sentence because M08 is incidental and `standard`, and the repeated similarity numbers in M06.

Checked and correct: every Table 2 and Table 3 value quoted (.842/.809, 3.5/2.9, 3.0/2.3, 46.0/51.7/45.8, 46.4, .772→.741, .817→.784, 3.0/3.5 against 2.5/3.2); the Table 4 values 46.7 and 50.3; mel framing 80/20 ms against 64/10 ms; "over 20 seconds" of voice prompt; 476 silent test utterances; the §4.1 "not statistically significant (p > 0.1)"; the §5 "is comparably low"; the LibriTTS-R speaker 27 and train-clean voice-conversion data; the [later] label of [10] (2026-09) and the [concurrent] label of [9] (2025-10); the 187-character `short` with no slot codes; no pipeline words before the Appendix.

Count: 14 findings (4 major, 10 minor).
