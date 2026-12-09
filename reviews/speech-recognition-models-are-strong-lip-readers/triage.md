# Triage of the evaluation

Counts: 15 accepted, 3 partly accepted, 0 rejected (18 findings).

| # | Severity | Decision | Reason and change |
|---|---|---|---|
| 1 | high | accept | OpenSR (ACL 2023, arXiv 2306.06410) Sec. 3.3 freezes "the parameters of the encoder and the decoder" and tunes cluster prompts with cross-entropy (Sec. 3.2); its decoder, trained on audio, decodes video zero-shot. LiteVSR fine-tunes end to end with CTC (Sec. 3), Kim et al. fine-tune the whole model on video-text pairs (Sec. 4.2), and LipSound2 fine-tunes acoustic models on generated speech (Sec. IV.C), so "audio-derived targets" was wrong. Verdict sentence 2 now names only the combination (text loss, frozen off-the-shelf encoder-decoder) as new; M06 paragraph cites OpenSR as an uncited prior; OpenSR and u-HuBERT added as prior designs outside the keyword matches (6 in all) in the M06 audit, Appendix, slots, verdict.json and row. OpenSR added to the references (DOI checked). |
| 2 | high | accept | RAVEn Sec. 3.2 pseudo-labels the unlabelled data with its fine-tuned audio model and trains "using both the labels and pseudo-labels". "Fails like-for-like" replaced by "fails at equal hours", naming the audio-model pseudo-labels and Whisper's 680k weakly labelled hours (Sec. 1); M12 now says "its own audio model"; verdict short reworded. |
| 3 | medium | partly | VALLR (arXiv 2503.21408, [concurrent]) reports 18.7% at 30 h with an LLM on predicted phonemes and no unlabelled pre-training (Table 2). It reuses no pretrained speech model, so the M06 state-of-the-art line keeps UASR-LLM but now states its setting ("among decoders built on a frozen speech model"); VALLR is recorded in the Appendix and audit as outside that setting rather than added to the body. |
| 4 | medium | accept | Scope of the M12 line now excludes LLM decoders explicitly and adds UASR-LLM's 21.4% at 433 h in parentheses; the 24.4% is cited to RAVEn and the 23.7% to USR 2.0. |
| 5 | medium | partly | Kept "behind", with the yardstick stated in the body ("against the best comparable work, not field practice") and in the M12 audit and Appendix (three or more comparable earlier works with training-run spread, the best one read); u-HuBERT's comparability (same LRS3 visual-only test) is stated. Not downgraded: the paper's 433 h claim rests on a 0.1-point lead, so run spread decides it. |
| 6 | medium | accept | Counts cover the main text only (reference list and later appendices removed). "(main text)" added to the M12 usual approach; Appendix, audit cutoffs and inclusion rule now say appendix-only spreads are missed. |
| 7 | medium | accept | M03 line now says Lip2Vec and OpenSR (few-shot) train only an interface to frozen models, LiteVSR only in pre-training, and VSP-LLM QLoRA-tunes its LLM; audit and Appendix match. |
| 8 | low | accept | Appendix lists the same-group priors Deep AVSR (2018, target ref. 9; CTC and seq2seq decoders), ASR-teacher distillation (2020, ref. 24) and VTP (2021, ref. 36; encoder-decoder), each checked in its source. |
| 9 | low | accept | LipSound2 and Kim et al. named with their arXiv ids in the Appendix. |
| 10 | low | accept | No arXiv version was found by author search up to 2026-12; M06 now says the deferred version "has not appeared (Appendix)", and the last question also asks for the code promised in Sec. 1 (project page: "[Code] (TBD)"). |
| 11 | low | accept | The Ma et al. spread is now described as that of another LRS3 lip reader, under the inference label. |
| 12 | low | accept | VSP-LLM omission sentence deleted; VSP-LLM stays in M06 and M03. |
| 13 | low | accept | u-HuBERT (fine-tuned on audio only, decodes visual input zero-shot; Abstract) included among the M06 prior designs as zero-shot transfer through a shared audio-visual encoder, the same class as OpenSR. |
| 14 | low | accept | Quote lower-cased and introduced as "The claim of ..."; "web audio" replaced by "weakly labelled audio". |
| 15 | low | accept | Bullet now credits Sec. 6 for stating that the splits were not released and for arguing that the shorter clips make the test harder ("which makes it harder due to shorter segments"). |
| 16 | low | accept | "published table" replaced by "topic table" in the Appendix and audits; "Published rule" replaced by "Topic rule" in the audits and plan; "reused" removed from verdict.json and the audit text; "evaluator" (an ASR role) now "scorer". |
| 17 | low | accept | claim_table line removed from verification_status; the quotes line no longer mentions the project page; open items are empty because findings 1 and 3 are resolved. |
| 18 | low | partly | M01 set to standard with the note "Voiced TED/YouTube speech, as in the field", matching M04; M04 left unchanged. |

Body length after the fixes: 6,987 characters (cuts: VSP-LLM omission sentence, the training-time sentence in M03, one question, shorter M12 and claims wording).
