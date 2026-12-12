# Triage: A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Bocquelet 2016 Methods: settings tuned "to obtain a delay inferior to 30ms"; Discussion: "a very short time delay (less than 30 ms)"; no measured values | Verdict sentence 2; M13 State of the art ("stated delay"); M13 body: both delay bounds are stated, the gap is the listener-scored live output; slots M13 sota cell |
| 2 | accept | Own counts: real-time playback 3 of 20, phone synthesis 0 of 20; the reason given (claimed, no data) is a not-reported finding | M13 verdict changed to not reported in Verdict, M13 section, slots, extra.json, short |
| 3 | accept | Target: "always less than 50 ms" and "Timings ... indicate" | Verdict now says "only an upper bound of 50 ms, with no per-step timings, device or listener score" |
| 4 | accept | Target section Speech generation procedure: features include "fundamental frequency (F0) and unvoiced/voiced decision", resynthesised by STRAIGHT; TASLP voiced RNN 67.69% / 87.53% | Verdict sentence 3; M08 usual approach and body; slots M08 note |
| 5 | accept in part | Values are TASLP's (DOI record 2017-11-23). The standing label is a fixed vocabulary (new best / level with the best / below the best / first of its kind / no shared measure) checked by the gate, so "level with the best" stays | First Verdict sentence now says "is no new result ... restates the best prior magnet-sensor result"; standing basis and short reworded |
| 6 | accept | Target names "recurrent neural networks (RNNs)" only; no fixed-lag or look-ahead wording | Verdict says "an RNN"; slots M06 choice "RNN (fixed-lag in the 2017 papers)"; notes t30 |
| 7 | accept | Bocquelet 2016: Pitch_27, offline, pulse train from the original pitch | M08 usual approach: "An EMA test with the original pitch, offline, reached 96%" |
| 8 | accept | TASLP Sec. III-C: sentences filtered "to avoid those containing proper names, unusual words or unusual constructions"; target abstract: "on a phonetically-rich corpus" | New sentence in the second claims-outrun bullet |
| 9 | accept | No count supported "excitation stated"; the topic table's labels at the same cut-off give excitation designs | M08 field now "Excitation copied from the recording (9 of 20 earlier studies)", counts 9 / 3 / 6 / 2 of 20 added to the M06 audit and Appendix |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
