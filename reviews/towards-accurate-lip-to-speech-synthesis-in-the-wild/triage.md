# Triage: towards-accurate-lip-to-speech-synthesis-in-the-wild

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The rule cited is right: a paper whose result was the best of its time should have an `ahead` component. But both topic tables that hold this paper's changed components (M07 lip-reader-text guidance, M06 text-and-video decoder) list AlignDiT (arXiv 2504.20629) as a deciding prior read for an earlier review. The `ahead` check requires every listed prior to be cited, and AlignDiT has no page in the collection, so it cannot be cited here. M06 has the same problem. Both verdicts stay `standard`. The prose now says the advance comes from combining lip-reader text with the video-conditioned aligner (finding 2). | Verdict; M07 section |
| 2 | accept | Hegde et al. 2022 Table 3 runs "Lip-to-text [26] + TTS [24]"; [26] is Sub-word level lip reading with visual attention (VTP). The target's own Table 1 cascade gives ESTOI 0.02 (LRS2) and 0.01 (LRS3). | M07 usual approach (105 of 109; Hegde 2022 included); Verdict "gain needs both parts"; audit decision and usual_approach; slots |
| 3 | accept | SVTS Table 2: "LRS3 + unseen 1556 1.26 0.530 0.313". | Verdict; verdict.json prior_best and short |
| 4 | accept | Target Table 2 content clarity: 2.87 for the cascade against 3.52. | M12 section narrowed; Appendix states that FDSD/KDSD are distances in DeepSpeech recognizer features; M12 audit basis |
| 5 | accept | Hueber and Bailly 2016 abstract: "for two French speakers (one male, one female)". | M07 usual approach; Appendix |
| 6 | accept | The 2012 study had no reference entry. | Reference added (Interspeech 2012-225, verified DOI); notes p16; M07 audit read entry |
| 7 | accept | Crossref titles and pages. | refs.json (ReVISE CVPR title; LipAdapter pp. 3548-3552) |
| 8 | accept in part | SLD-L2S applies AUTO-AVSR to every row (20.62% LipVoicer). LipAdapter was not used here, because an earlier review of it found 7 of its 8 LRS3 rows copied from other papers. | M12 State of the art; slots M12 cell; M12 audit key; extra.json |
| 9 | accept | Process notes removed from verification_status.open_items. | extra.json; <slug>.json |

Counts: 7 accepted, 2 accepted in part, 0 rejected. Standing unchanged: new best at publication, about 2 word-error points behind today.
