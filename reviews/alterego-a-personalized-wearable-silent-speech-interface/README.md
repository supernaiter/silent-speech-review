# AlterEgo: A Personalized Wearable Silent Speech Interface

Arnav Kapur, Shreyas Kapur, Pattie Maes  
Proceedings of the 23rd International Conference on Intelligent User Interfaces (IUI '18), pp. 43-53 · [DOI](https://doi.org/10.1145/3172944.3172977)

**Section:** [Surface EMG](../../README.md#surface-emg) · **Format:** itemized summary (earlier format; see the [component reviews](../../README.md#component-reviews))

A structured review of *AlterEgo: A Personalized Wearable Silent Speech Interface* (Arnav Kapur et al., Proceedings of the 23rd International Conference on Intelligent User Interfaces (IUI '18), pp. 43-53) for the silent speech interface field: sensor, task, evaluation conditions, results and limitations.

Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.

## Evaluation conditions

| | |
| --- | --- |
| Sensor | Head-worn surface EMG electrodes on face and jaw, with bone-conduction headphones |
| Task | Closed-vocabulary silent word/command recognition |
| Vocabulary | Small task vocabularies (about 20 words per application, per MIT News) |
| Speaker | Speaker-dependent |
| Session | Not stated |
| Online / offline | Not stated |
| Key result | 92% median word accuracy in user studies (abstract) |

**Limitations.** Small closed vocabularies and per-user customization; full protocol (splits, sessions, architecture) not verified because only the abstract and press coverage were available.

## Full review

### In short

Landmark wearable EMG SSI framed as a closed-loop assistant; headline accuracy rests on tiny task vocabularies.

### Review

AlterEgo is one of the most visible SSI papers because it packages surface neuromuscular sensing, a personalized recognizer and bone-conduction audio feedback into a single head-worn loop for talking to a computer without audible speech or visible movement. The abstract reports a 92% median word accuracy in user studies, and the MIT press release describes a 10-subject arithmetic study with about 15 minutes of per-user customization and task vocabularies of about 20 words. That makes the result a closed-vocabulary, per-user command/word recognition claim rather than evidence for open-vocabulary silent dictation. The full PDF could not be accessed for this review, so electrode-level details, model architecture, split design and cross-session behavior are taken from secondary sources or left unverified.

### Why it matters

Its lasting value is the interaction framing: a discreet, bidirectional silent-speech loop (silent input, bone-conduction output) built around personalization, not a new recognition benchmark.

### Prior state of the art

EMG silent speech recognition was mostly laboratory work with taped electrode arrays and offline evaluation, rarely framed as an always-available personal interface with private audio feedback.

### What changed

Integrates face/jaw neuromuscular sensing, a per-user recognizer and bone-conduction output into a wearable closed loop for querying computing services, and evaluates it with users on task-specific vocabularies.

### Position in the field

Highly cited HCI landmark for wearable EMG silent speech; frequently used as the reference point for 'intelligence augmentation' framing of SSI.

### Practical value

Useful as a design reference for discreet bidirectional SSI interaction; weak as a quantitative baseline because vocabularies are small and full protocol details are hard to compare.

### Advanced

interaction_design; wearable_form_factor; personalization

### Unresolved

Open vocabulary; cross-session and re-wear robustness; speaker independence; truly 'internal' versus articulated speech

### Evaluation details

| Item | Details |
| --- | --- |
| Task | command-recognition; speech-recognition |
| Input | surface neuromuscular (EMG) signals from face and jaw |
| Sensor | head-worn electrode headset with bone-conduction headphones |
| Body site | face; jaw |
| Output | text; commands |
| Vocabulary type | closed task-specific vocabulary |
| Vocabulary size | about 20 words per application (MIT News; not verified in full text) |
| Metrics and results | 92% median word accuracy in user studies (abstract); about 92% average transcription accuracy in a 10-subject arithmetic study (MIT News) |
| Evaluation protocol | user studies with per-user customization on task-specific vocabularies (details unverified) |

### Limits

- **Technical:** Recognition is personalized and reported on small task vocabularies (about 20 words per application according to MIT News); the abstract describes signals during 'internal' speech, but how much articulation is required is not verifiable from the sources seen.
- **Evaluation:** Only the 92% median word accuracy is verifiable from the abstract; split design, session separation and per-task breakdown could not be checked in the full text.
- **Deployment:** Requires a custom head-worn electrode headset in contact with the face and jaw and per-user customization.
- **Scope of this review:** Closed-vocabulary silent word/command recognition for human-computer interaction; not speech synthesis or open dictation.

### Evidence

- The abstract describes a wearable interface that captures neuromuscular signals from internal speech articulators, feeds reconstructed words to a computing system, and returns output via bone-conduction audio, enabling discreet bidirectional communication. (Abstract (MIT Media Lab publication page))
- The abstract reports a 92% median word accuracy in user studies. (Abstract (MIT Media Lab publication page))
- MIT News describes a 10-subject usability study in which each subject spent about 15 minutes customizing the arithmetic application and about 90 minutes using it, with about 92% average transcription accuracy and task vocabularies of about 20 words. (MIT News, 4 April 2018 (secondary source))
- MIT News states that an electrode-placement study started with 16 facial sites and the prototype uses seven contact points on either side of the mouth and along the jaws, with personalization by retraining the last two network layers. (MIT News, 4 April 2018 (secondary source))
- The full paper PDF could not be retrieved for this review, so architecture, split and cross-session details remain unverified. (Reviewer note)

## More reviews in Surface EMG

- [Development of sEMG sensors and algorithms for silent speech recognition](../development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/) (2018). Sensors, HMM decoder and class grammar are standard; the 8.9% WER is five of six subjects of the authors' uncited 2014 table (six-subject mean 11.2%).
- [Domain-Adversarial Training for Session Independent EMG-based Speech Recognition](../domain-adversarial-training-for-session-independent-emg-based-speech-recognition/) (2018). Best label-free result on unseen EMG-UKA sessions at matched training size in 2018 (28.5% WER held out); the gain comes from the neural frontend, adversarial training adds 4.7% relative.
- [Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study](../decoding-covert-speech-for-intuitive-control-of-brain-computer-interfaces-based-on-single-trial-eeg-/) (2019). Covert-word EEG decoder (67% over three words and idle) with no shared benchmark; blocked recording scored by random folds leaves its above-chance result unexplained by speech.
- [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/) (2017). Only new mapping work is a BLSTM and a 4-way ranking, standard; direct route unchanged; no silent test or listener transcription, behind; identity/mood retention unmeasured.
- [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/) (2017). Tests seven laryngectomees where 0 of 35 earlier laryngectomy-motivated decoders did (evaluation, ahead); subset search standard; 10.3% WER rests on a test-sentence grammar (language model, behind).
- [Can we decode phonetic features in inner speech using surface electromyography?](../can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography/) (2020). Still-face inner speech with overt and listening pairs is standard; its null rests on one model's prior-sensitive Bayes factors; one pooled forest is behind per-speaker sEMG evaluation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
