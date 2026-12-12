# M04 Use-time act

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## articulatory-measurement-driven-singing-synthesis

- Table: [`articulatory-measurement-driven-singing-synthesis.csv`](articulatory-measurement-driven-singing-synthesis.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Systems that synthesize singing, or decode sung output, from a model of articulation or from measured physiological signals; prior = first public before 2016-03, [concurrent] 2016-03 to 2017-03 (target 2016-09). Design compared: whether the singing is driven by measured articulation (images or sensors recorded during singing) or by a symbolic score. Boundary: perception of music or song, singing analysis without synthesis, audio separation, lip reading and speech-only systems excluded; versions counted once.
- Used in: [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../../reviews/an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/)

| Paper | Year | Evidence |
| --- | --- | --- |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Articulatory Synthesis of Singing | 2007 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Reconstruction of Imagined Melody with Relative Pitch Decoding in Electrocorticography | 2026 |  |
| Creating Song From Lip and Tongue Videos With a Convolutional Vocoder | 2021 |  |

## audible-and-murmur-mode-integration

- Table: [`audible-and-murmur-mode-integration.csv`](audible-and-murmur-mode-integration.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor (NAM, throat, earplug or bone-conduction microphone) in any speaking mode, or an acoustic recording of unvoiced speech (whisper, murmur); merged by real title, plus every recognizer the target cites. Candidates: records whose title or component text names murmur, NAM, whisper, throat, bone-, body- or tissue-conducted speech, and the target reference list. Boundary: enhancement, conversion, speaker recognition, mode classification without a recognizer, one-page abstracts, theses that compile counted papers, and non-acoustic silent-speech recognizers (EMG, ultrasound, video) are excluded; works with no record in the collection are decided on the citing paper's description. Classified by whether one system accepts both audible speech and an unvoiced mode at test and decides between them (mode selection, parallel decoding or one shared model). Boundary: recognizing each mode in separate experiments does not count.
- Used in: [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../../reviews/audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/), [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../../reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic analysis and recognition of whispered speech (Itoh, Takeda, Itakura, ASRU 2001) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Combining standard and throat microphones for robust speech recognition (IEEE SPL 2003) |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin / Non-audible murmur recognition |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| On the feasibility of ASR in extreme noise using the PARAT earplug communication terminal (ASRU 2003) |  |  |
| Non-audible murmur recognition (IEICE D-II 2004; English version 2006) |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Combination of standard and throat microphones for robust speech recognition in highly noisy environments |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication (Interspeech 2005); same experiments reported in sOc-EUSAI 2005 (A tissue-conductive acoustic sensor applied in speech recognition for privacy) and SPECOM 2005 (Tissue-conductive unvoiced speech recognition in clean and noisy environments) |  |  |
| Development of soft silicone conduction type NAM microphones (IEICE D J89-D(8)) |  |  |
| Development of an optimized feature extraction algorithm for throat signal analysis |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| An analytic modeling approach to enhancing throat microphone speech commands for keyword spotting |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Knowledge distillation for throat microphone speech recognition |  |  |
| Effects of microphone mounting location and gender on accuracy in speech recognition using a throat microphone |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Whisphone: whispering input earbuds |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface |  |  |

## covert-speech-and-motor-imagery-combined-class-set

- Table: [`covert-speech-and-motor-imagery-combined-class-set.csv`](covert-speech-and-motor-imagery-combined-class-set.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that classify imagined, covert or inner speech units (vowels, syllables, words or commands) from scalp EEG, alone or with another signal, first public before 2018-12 (prior); 2018-12 to 2019-12 is [concurrent], later is [later] (target first public 2019-06); versions of one study count once. Boundary: intracranial and fNIRS-only or MEG-only decoders, reviews, analyses without a decoder, biometric identification and motor-imagery-only systems are excluded; works the target cites are given a decision. Design compared: whether one decoder scores speech-imagery classes together with motor-imagery classes. Works cited by other papers but absent from the collection are named separately and not counted. Known earlier decoders named by Nguyen et al. 2018 and 2019 without source text in the collection are counted as having no source text. Conceptual imagery with instructions not to rehearse the word is excluded.
- Used in: [Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study](../../reviews/decoding-covert-speech-for-intuitive-control-of-brain-computer-interfaces-based-on-single-trial-eeg-/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| doi-10.1088-1741-2552-aa8235 |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages | 2018 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |

## covert-speech-decoding-with-paired-overt-condition

- Table: [`covert-speech-decoding-with-paired-overt-condition.csv`](covert-speech-decoding-with-paired-overt-condition.csv) (5595 slot-filled, 777 pattern match, usual design in 10, 6 read in full)
- Inclusion rule: Studies whose ledger text names decoding, classification or recognition together with imagined, covert, inner or unspoken speech (any signal: EEG, MEG, ECoG, sEEG, intracortical, EMG, video). The design of interest is a decoder trained and tested on imagined-speech trials, with an overt condition on the same items in the same participants, from intracranial recordings. Boundary: attempted speech by paralysed users is a different action and is not counted as imagined speech; the ledger pattern also admits lip-reading and perception studies that mention covert speech, so counts are upper bounds; versions of one study count once; usual approach judged on studies first public before 2011.
- Used in: [Can we decode phonetic features in inner speech using surface electromyography?](../../reviews/can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography/), [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../../reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/)

## covert-speech-paired-perception-condition

- Table: [`covert-speech-paired-perception-condition.csv`](covert-speech-paired-perception-condition.csv) (5595 slot-filled, 202 pattern match, usual design in 23, 6 read in full)
- Inclusion rule: Ledger pattern: imagined, covert, inner or silent speech within 120 characters of EEG or MEG in the ledger text (202 unique studies, all years). Population: the 30 non-invasive covert-speech studies first public before 2020-03 (setting in prior_tally). Design of interest: a listening condition recorded and analysed against covert speech in the same participants, and whether the heard items are the items produced covertly. Boundary: listening that only serves as a cue and is not analysed does not count; versions count once.
- Used in: [A comparison of oscillatory characteristics in covert speech and speech perception](../../reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/)

## cued-speech-recognition-language

- Table: [`cued-speech-recognition-language.csv`](cued-speech-recognition-language.csv) (5595 slot-filled, 44 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Recognisers classified by the cued language of their test data: French; British English; Mandarin Chinese; other. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2022-06; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2022-12 is concurrent, later ones are later.
- Used in: [Cross-Modal Mutual Learning for Cued Speech Recognition](../../reviews/cross-modal-mutual-learning-for-cued-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |

## eeg-handwritten-letter-paradigm

- Table: [`eeg-handwritten-letter-paradigm.csv`](eeg-handwritten-letter-paradigm.csv) (5595 slot-filled, 38 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Decoders that classify letters or characters from scalp EEG recorded while a person writes them (on a tablet, on paper or in the air) or imagines them, first public before 2024-07 (target first public 2025-01 as arXiv 2501.17489 v1: prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07). Design compared: the letter set and how the classes are ordered during recording. Boundary: intracortical and ECoG handwriting decoders, speech imagery of letters, perception of displayed letters, fMRI, datasets without a decoder and reviews are excluded; versions count once; decoders cited by the target or found by citation search are added with a cite: id.
- Used in: [Neural Spelling: A Spell-Based BCI System for Language Neural Decoding](../../reviews/neural-spelling-a-spell-based-bci-system-for-language-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Handwriting Imagery EEG Classification based on Convolutional Neural Networks |  |  |
| Low-Latency Neural Inference on an Edge Device for Real-Time Handwriting Recognition from EEG Signals | 2025 |  |
| An EEG dataset for handwriting imagery decoding of Chinese character strokes and Pinyin | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Online recognition of handwritten characters from scalp-recorded brain activities during handwriting | 2021 |  |
| NeuroAiR: Deep Learning Framework for Airwriting Recognition From Scalp-Recorded Neural Signals | 2023 |  |
| Handwritten character classification from EEG through continuous kinematic decoding | 2024 |  |
| Decoding Imagined Handwriting from EEG | 2025 |  |
| Imagined character recognition through EEG signals using deep convolutional neural network | 2021 |  |

## eeg-imagined-handwriting-letter-decoder

- Table: [`eeg-imagined-handwriting-letter-decoder.csv`](eeg-imagined-handwriting-letter-decoder.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that classify letters or characters from scalp EEG recorded while a person writes them (stylus, finger or in the air), imagines writing them, or visually imagines them. Target first public 2025-09 (arXiv 2509.03111 v1, 2025-09-03): prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03. Design compared: the use-time action, motor imagery of writing a set of letters versus executed writing or visual imagery. Boundary: imagined writing of one character used as a binary motor-imagery command (Tong et al. 2023; Qiu et al. 2017 through Tong et al.; a hybrid system named in a review) is not a character decoder; intracortical and ECoG handwriting decoders, speech imagery of letters, perception of displayed letters, fMRI, datasets without a decoder and reviews are excluded; versions count once; decoders cited by the target or found by citation search are added with a cite: id.
- Used in: [Handwriting Imagery EEG Classification based on Convolutional Neural Networks](../../reviews/handwriting-imagery-eeg-classification-based-on-convolutional-neural-networks/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Low-Latency Neural Inference on an Edge Device for Real-Time Handwriting Recognition from EEG Signals | 2025 |  |
| Neural Spelling: A Spell-Based BCI System for Language Neural Decoding | 2026 |  |
| An EEG dataset for handwriting imagery decoding of Chinese character strokes and Pinyin | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Online recognition of handwritten characters from scalp-recorded brain activities during handwriting | 2021 |  |
| Imagined character recognition through EEG signals using deep convolutional neural network | 2021 |  |
| NeuroAiR: Deep Learning Framework for Airwriting Recognition from Scalp-recorded Neural Signals | 2023 |  |
| Handwritten character classification from EEG through continuous kinematic decoding | 2024 |  |
| Decoding Imagined Handwriting from EEG | 2025 |  |
| Mind-pinyin speller | 2025 |  |
| Towards Scalable Handwriting Communication via EEG Decoding and Latent Embedding Integration | 2024 |  |

## erp-selection-covert-speech-task

- Table: [`erp-selection-covert-speech-task.csv`](erp-selection-covert-speech-task.csv) (5595 slot-filled, 88 pattern match, usual design in 6, 4 read in full)
- Inclusion rule: Primary studies of event-related-potential selection BCIs (EEG or MEG; visual, auditory or audiovisual oddball, spellers and environment or smart-home control) in which the user selects one of several presented items and a classifier detects the response to the attended item, plus every ERP selection system the target cites, whether or not its source text is in the collection. Design compared: the covert task the user performs at each target event: attend to or count the target (the standard instruction) against covert speech of a word or of the item's name at each target event. Boundary: reviews, surveys, focus groups and keynote abstracts excluded; passive oddball, mismatch-negativity and other perception studies excluded; SSVEP and motor-imagery selection excluded; imagined-speech decoders without an oddball stimulus excluded; versions of one study merged by title. Chronology from the target's first public date 2020-02: prior before 2019-08, [concurrent] 2019-08 to 2020-08, [later] after 2020-08.
- Used in: [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../../reviews/a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2026 |  |
| Comparing P300 flashing paradigms in online typing with language models | 2025 |  |
| Toward zero-calibration MEG brain-computer interfaces based on event-related fields | 2025 |  |
| Visual ERP-based brain-computer interface use with severe physical, speech | 2025 |  |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2025 |  |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2025 |  |
| A novel 3D region-based speller paradigm for BCI systems | 2026 |  |
| Near-optimal P300 speller performance using large language models: A multi-model analysis with performance bounds | 2026 |  |
| The WIN-speller: a new intuitive auditory brain-computer interface spelling application | 2015 |  |
| Operation of a P300-based brain-computer interface in patients with Duchenne muscular dystrophy | 2018 |  |
| Operation of a P300-based brain-computer interface by patients with spinocerebellar ataxia | 2018 |  |
| EEG Waveform Analysis of P300 ERP with Applications to Brain Computer Interfaces. | 2018 |  |
| How Does the Degree of Valence Influence Affective Auditory P300-Based BCIs? | 2019 |  |
| Decoding P300 Variability Using Convolutional Neural Networks | 2019 |  |
| A Novel Audiovisual P300-Speller Paradigm Based on Cross-Modal Spatial and Semantic Congruence | 2019 |  |
| A Single-Trial P300 Detector Based on Symbolized EEG and Autoencoded-(1D)CNN to Improve ITR Performance in BCIs | 2021 |  |
| ChatBCI, a P300 speller BCI with context-driven word prediction leveraging large language models, from concept to evaluation | 2026 |  |
| An intelligent EEG-based ensemble framework for communication assistance in Locked-In Syndrome patients | 2026 |  |
| An Efficient ERP-Based Brain-Computer Interface Using Random Set Presentation and Face Familiarity | 2014 |  |
| Brain-computer interfaces for goal orientated control of a virtual smart home environment | 2009 |  |
| Light on! Real world evaluation of a P300-based brain-computer interface (BCI) for environment control in a smart home | 2012 |  |
| A BCI-Based Environmental Control System for Patients With Severe Spinal Cord Injuries | 2017 |  |
| Spelling With a Small Mobile Brain-Computer Interface in a Moving Wheelchair | 2017 |  |
| Motion-Based Rapid Serial Visual Presentation for Gaze-Independent Brain-Computer Interfaces | 2017 |  |
| A High Performance Spelling System based on EEG-EOG Signals With Visual Feedback | 2018 |  |
| EEG dataset and OpenBMI toolbox for three BCI paradigms: an investigation into BCI illiteracy | 2019 |  |
| A high-security EEG-based login system with RSVP stimuli and dry electrodes | 2016 |  |
| High performance P300 speller for brain-computer interface | 2004 |  |
| Is Neural Activity Detected by ERP-Based Brain-Computer Interfaces Task Specific? | 2016 |  |
| Robust detection of event-related potentials in a user-voluntary short-term imagery task | 2019 |  |

## fnirs-speech-item-class-set

- Table: [`fnirs-speech-item-class-set.csv`](fnirs-speech-item-class-set.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Setting (one definition for M04 and M12): decoders that classify speech-production items or speaking conditions (overt, silent, covert or imagined words, syllables, phonemes, sentences, or covertly answered yes/no) from fNIRS, alone or with EEG. Target first public 2018-09 (Sensors, published 2018-09-07); prior = first public before 2018-03; [concurrent] 2018-03 to 2019-03; [later] after 2019-03. Versions of one study count once (a thesis that reproduces journal studies counts with them). Boundary: perception or listening decoders, haemodynamic mapping without a decoder, motor imagery, mental arithmetic or workload BCIs, MEG, ECoG or EEG-only decoders, reviews and datasets without a speech decoder are excluded; fNIRS speech decoders the target or a read paper cites are included even without source text in the collection. Design compared: number and kind of speech classes (speaking condition vs rest, binary yes/no answers, three or more speech items).
- Used in: [Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface](../../reviews/classification-of-overt-and-covert-speech-for-near-infrared-spectroscopy-based-brain-computer-interf/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| MindGPT: Advancing Human-AI Interaction with Non-Invasive fNIRS-Based Imagined Speech Decoding |  |  |
| MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction |  |  |
| Simultaneous EEG and fNIRS recordings for semantic decoding of imagined animals and tools | 2025 |  |
| doi-10.1109-tbme.2021.3132861 |  |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Simultaneous EEG and fNIRS recordings for semantic decoding of imagined animals and tools | 2025 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| Two (seconds): decreasing encoding time for two-choice functional near-infrared spectroscopy brain-computer interface communication | 2023 |  |
| Speaking mode recognition from functional Near Infrared Spectroscopy | 2012 |  |
| A Communication Means for Totally Locked-in ALS Patients Based on Changes in Cerebral Blood Volume Measured with Near-Infrared Light | 2007 |  |
| Brain communication in a completely locked-in patient using bedside near-infrared spectroscopy | 2014 |  |
| Toward more intuitive brain-computer interfacing: classification of binary covert intentions using functional near-infrared spectroscopy | 2016 |  |

## heard-speech-reconstruction-stimulus-presentation

- Table: [`heard-speech-reconstruction-stimulus-presentation.csv`](heard-speech-reconstruction-stimulus-presentation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Human studies that reconstruct an acoustic representation of heard speech or sound (spectrogram, modulation, acoustic features, vocoder parameters, or a pretrained latent decoded to audio) from neural recordings of any modality, classified by how the sound was presented at recording time: audio-only presentation (words, sentences, stories, phones, songs, sounds) versus a film or other audiovisual programme with its soundtrack. Boundary: production, attempted, mimed or imagined speech, envelope-only tracking and attention decoding, classification or identification without an acoustic reconstruction, semantic or text decoding, encoding-only studies, reviews, datasets and non-human recordings are excluded; versions merged by title; every work the target cites is decided. Window: prior before 2022-01-11; [concurrent] to 2023-01-11; [later] after.
- Used in: [Towards Naturalistic Speech Decoding from Intracranial Brain Data](../../reviews/towards-naturalistic-speech-decoding-from-intracranial-brain-data/)

## imagined-speech-eeg-sessions-and-paired-overt-condition

- Table: [`imagined-speech-eeg-sessions-and-paired-overt-condition.csv`](imagined-speech-eeg-sessions-and-paired-overt-condition.csv) (5595 slot-filled, 167 pattern match, usual design in 100, 5 read in full)
- Inclusion rule: Scalp-EEG imagined, covert or inner-speech classifiers and corpora with a decoder (ledger pattern of the M06 imagined-speech-eeg-word-classification table), first public before 2026-06. Design compared: whether the recording pairs the imagined condition with an overt (articulated, pronounced) condition on the same items, and whether one participant is recorded over several sessions or days. Boundary: pattern counts are upper bounds (an overt-speech or session term in related work counts); reviews, surveys and intracranial studies excluded; versions once.
- Used in: [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../../reviews/darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/), [Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals](../../reviews/towards-unified-neural-decoding-of-perceived-spoken-and-imagined-speech-from-eeg-signals/)

## imagined-speech-test-trial-averaging

- Table: [`imagined-speech-test-trial-averaging.csv`](imagined-speech-test-trial-averaging.csv) (5595 slot-filled, 68 pattern match, usual design in 9, 1 read in full)
- Inclusion rule: Studies that classify or decode imagined, covert or inner speech from EEG or MEG and state whether each test decision uses one trial or an average over repeated trials of the same item. Boundary: averaging over subjects, folds or seeds is not test-trial averaging; ERP figures averaged for display only are excluded; perceived or overt speech alone is excluded; versions of one study count once.
- Used in: [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../../reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/), [Physiological Noise Augmentation Improves Non-Invasive Brain-to-Speech](../../reviews/physiological-noise-augmentation-improves-non-invasive-brain-to-speech/)

## imagined-subword-eeg-class-set-and-pair-selection

- Table: [`imagined-subword-eeg-class-set-and-pair-selection.csv`](imagined-subword-eeg-class-set-and-pair-selection.csv) (5595 slot-filled, 75 pattern match, usual design in 25, 3 read in full)
- Inclusion rule: Decoders that classify imagined, covert or inner speech at the sub-word level (phonemes, vowels, consonants, syllables or phonological categories) from scalp EEG, first public before 2025-04 (prior); 2025-04 to 2026-04 is [concurrent], later is [later]; versions of one study count once; reviews, neural analyses without such a decoder, intracranial recordings, word- or sentence-level class sets and datasets without a sub-word decoder are excluded; decoders the target cites are included. Design compared: whether the class set is fixed for all participants or chosen per participant, whether pairs of classes are ranked per participant, and whether the headline accuracy is a per-participant maximum over class pairs.
- Used in: [EEG-based Neural Representation and Decoding of Imagined Phonemes](../../reviews/eeg-based-neural-representation-and-decoding-of-imagined-phonemes/), [Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography](../../reviews/evaluation-of-an-english-language-phoneme-based-imagined-speech-brain-computer-interface-with-low-co/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2023 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features | 2018 |  |
| EEG classification of imagined syllable rhythm using Hilbert spectrum methods | 2010 |  |
| Adaptive LDA classifier enhances real-time control of an EEG Brain-computer interface for imagined-speech decoding | 2023 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Analysis of Machine Learning Models Using Proposed EEG Vowel Dataset | 2024 |  |
| Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models | 2024 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| EEG-based imagined speech analysis using functional connectivity | 2026 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| EEG-based Speech Decoding Based on Multi-mode Joint Modeling | 2025 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2025 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech | 2026 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |
| CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition | 2022 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2025 |  |

## inner-speech-decoder-tested-on-self-generated-content

- Table: [`inner-speech-decoder-tested-on-self-generated-content.csv`](inner-speech-decoder-tested-on-self-generated-content.csv) (5595 slot-filled, 18 pattern match, usual design in 32, 10 read in full)
- Inclusion rule: Decoders of inner, imagined or covert speech content from any recording (scalp EEG, MEG, fMRI, fNIRS, EMG, ECoG, sEEG, intracortical): (1) all earlier decoders whose title names imagined, covert, inner, silent or subvocal speech, speech imagery or yes/no thoughts, screened study by study; (2) keyword matches for self-generated, spontaneous, freely chosen, uncued or uninstructed inner speech and covert generation in the main text of the whole collection; (3) the inner-speech decoders the target cites; (4) a counterexample search for cross-task transfer and for yes/no answer decoders. Design compared: where the test items come from and what the decoder was trained on (A: items chosen by the participant under identical cues and reported, decoder trained only on cued trials; B: decoder trained on another cued task such as overt, mimed or whispered speech and applied to cued inner speech; C: cued inner speech trained and tested on the same task, including yes/no answers fixed by the question; D: self-chosen content trained and tested on that same task; E: trained on known-answer questions and applied to open questions without verified labels). Boundary: reviews, activation or phenomenology studies without a decoder, overt-only and perception-only decoders are excluded; versions of one study count once. Prior = first public before 2020-11; [concurrent] 2020-11 to 2021-11 (target first public 2021-05); [later] after 2021-11.
- Used in: [A note on decoding elicited and self-generated inner speech](../../reviews/a-note-on-decoding-elicited-and-self-generated-inner-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| MindAlign: Decoding Inner Speech from fMRI Signals via Multimodal Embedding Alignment under Limited Data | 2026 |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding |  |  |
| Neural representations of the content and production of human vocalization | 2022 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Can we decode phonetic features in inner speech using surface electromyography? | 2020 |  |
| Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces | 2026 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Detecting Silent Vocalizations in a Locked-In Subject | 2015 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech | 2016 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding | 2017-05 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Online classification of imagined speech using functional near-infrared spectroscopy signals | 2018-09 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG | 2019-04 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning | 2019-04 |  |
| Decoding Imagined Speech and Computer Control using Brain Waves | 2019-11 |  |
| A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task | 2020 |  |
| Continuous Silent Speech Recognition using EEG | 2020-02 |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG | 2020-03 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks | 2020-03 |  |
| Classification of Imagined Speech Using Siamese Neural Network | 2020-08 |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques | 2020-10 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals | 2020-10 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset | 2020-10 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |

## inner-speech-sentence-decoding

- Table: [`inner-speech-sentence-decoding.csv`](inner-speech-sentence-decoding.csv) (5595 slot-filled, 1053 pattern match, usual design in 69, 6 read in full)
- Inclusion rule: Decoders of any signal whose ledger names imagined, inner, covert, internal or unspoken speech (or speech imagery) as a condition; the design compared is the use-time output from inner speech: closed-set classification of words, syllables or vowels, audio synthesis, offline sentence or language decoding, or online sentence decoding to text with a vocabulary and language model. Boundary: attempted or mouthed speech by paralysed users is not inner speech; full-text mentions in related work and reviews enter the pattern counts (upper bounds); versions once; usual approach judged on studies first public before 2024-04.
- Used in: [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../../reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/), [Inner speech in motor cortex and implications for speech neuroprostheses](../../reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses/)

## intracranial-covert-isolated-vowel-task

- Table: [`intracranial-covert-isolated-vowel-task.csv`](intracranial-covert-isolated-vowel-task.csv) (5595 slot-filled, 618 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Ledger pattern: intracranial signal term and speech term in the ledger text (618 unique studies, all years). Population: the 7 intracranial speech decoders first public before 2013-09 (setting above). Design of interest: the use-time action decoded (overt, attempted or covert production; isolated vowels or phonemes versus words) and the control conditions recorded with it (rest, overt condition on the same items). Boundary: attempted speech by paralysed participants counts as attempted, not covert; perception-only studies and mapping without a decoder are off-population; versions count once.
- Used in: [Neural decoding of single vowels during covert articulation using electrocorticography](../../reviews/neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/)

## intracranial-imagined-speech-online-word-decoding

- Table: [`intracranial-imagined-speech-online-word-decoding.csv`](intracranial-imagined-speech-online-word-decoding.csv) (5595 slot-filled, 89 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Setting (same for M04, M05, M12): human intracranial (surface ECoG, sEEG or depth, intracortical) decoders of imagined, covert, inner or internal speech. Term search of the study records: an intracranial signal term and an imagined-speech term (127 folders, 89 unique studies, all years). Every candidate has a decision: reviews, ethics papers, theses, scalp EEG, MEG and fNIRS, listening-only reconstruction, overt-only studies and analyses without a decoder excluded; attempted speech by paralysed users is not imagined speech; versions merged by title. Target first public 2022-11 (medRxiv preprint, participant 1); prior = first public before 2022-05; [concurrent] = 2022-05 to 2023-05; later after 2023-05; date-unresolved records none. Design compared: use-time operation and output (offline decoding of recorded trials; online closed-loop decoding; output as closed-set item identity, reconstruction or synthesis, or imagined-versus-rest control). Boundary: counterexamples from other signals are read as deciding priors but not counted.
- Used in: [Representation of internal speech by single neurons in human supramarginal gyrus](../../reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |

## intracranial-self-paced-speech-command-control

- Table: [`intracranial-self-paced-speech-command-control.csv`](intracranial-self-paced-speech-command-control.csv) (5595 slot-filled, 223 pattern match, usual design in 7, 2 read in full)
- Inclusion rule: Setting above; classified by the use-time action: every attempt cued by a prompt or go signal; self-initiated start with cued items; or self-paced, uncued attempts; and by what the output drives (text or audio vs navigation or device control). Boundary: training-data collection is not the use-time action; cued items inside a self-started sequence count as cued.
- Used in: [Self-paced silent speech brain-computer interface for device control](../../reviews/self-paced-silent-speech-brain-computer-interface-for-device-control/), [Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months](../../reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als/)

## intracranial-word-meaning-decoding-task

- Table: [`intracranial-word-meaning-decoding-task.csv`](intracranial-word-meaning-decoding-task.csv) (5595 slot-filled, 213 pattern match, usual design in 6, 7 read in full)
- Inclusion rule: Decoders that classify or regress the meaning of individual words (semantic category, semantic domain, or a word-embedding target) from intracranial recordings (ECoG, sEEG, depth or cortical microelectrodes) under any task; versions merged. Excluded: encoding-only analyses (embedding to neural activity), reviews, decoders of word identity, phonemes or acoustics without a semantic label, sentence-level text generation, perception of non-linguistic objects or images. Design compared: the task during which word meaning is decoded: listening or reading (comprehension), covert judgment of presented words, cued overt production (naming, reading aloud), or spontaneous production in unscripted conversation.
- Used in: [Decoding semantics from natural speech using human intracranial EEG](../../reviews/decoding-semantics-from-natural-speech-using-human-intracranial-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study | 2026 |  |
| Semantic encoding during language comprehension at single-cell resolution | 2024 |  |
| Decoding semantic information from human electrocorticographic (ECoG) signals | 2011 |  |
| Decoding semantics from natural speech using human intracranial EEG | 2025 |  |
| Representational similarity learning reveals a graded multidimensional semantic space in the human brain | 2024 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior temporal lobe | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study | 2026 |  |
| Spatiotemporal Dynamics in Prespeech Semantic Category Decoding | 2025 |  |
| Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex | 2021 |  |
| Shared computational principles for language processing in humans and deep language models | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract concepts | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |

## lipreading-word-segmentation-at-test

- Table: [`lipreading-word-segmentation-at-test.csv`](lipreading-word-segmentation-at-test.csv) (5595 slot-filled, 975 pattern match, usual design in 65, 2 read in full)
- Inclusion rule: Same lip-reading population as M06, classified by whether the full text names isolated or pre-segmented word input at recognition, or continuous / connected / sentence-level decoding. Boundary: corpus-derived boundaries at test count as pre-segmented; a study counts under both designs if its text names both (upper bound); versions count once; dated against 2016-01.
- Used in: [Lipreading with Long Short-Term Memory](../../reviews/lipreading-with-long-short-term-memory/)

## locked-in-bci-stimulus-and-feedback-sense

- Table: [`locked-in-bci-stimulus-and-feedback-sense.csv`](locked-in-bci-stimulus-and-feedback-sense.csv) (None slot-filled, 101 pattern match, usual design in 14, 8 read in full)
- Inclusion rule: Primary studies in which at least one person with ALS or locked-in syndrome (LIS or CLIS) communicates online through a brain signal (any recording: EEG, fNIRS, ECoG, intracortical), giving yes/no answers, commands, speech sounds or text. Boundary: reviews, perspectives, ethics papers and offline decoding studies are excluded; eye-tracking and EOG systems are excluded; studies whose participants have other conditions only (spinal cord injury) are excluded; versions and further reports of one study are merged by title; every decoder the target cites is screened by the same rule, also without source text in the collection; candidates come from a keyword screen of the index (ALS, locked-in or CLIS with BCI, communication or speller terms) and a main-text keyword search for completely locked-in or CLIS over all source texts. Design compared: the sense through which the participant receives the options, cues or feedback acted on (visual, auditory, tactile); a study counts under every sense it uses.
- Used in: [Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training](../../reviews/spelling-interface-using-intracortical-signals-in-a-completely-locked-in-patient-enabled-via-auditor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome | 2014 |  |
| Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS. | 2016 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |
| High performance communication by people with paralysis using an intracortical brain-computer interface | 2017 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Longevity of a Brain-Computer Interface for Amyotrophic Lateral Sclerosis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Visual ERP-based brain–computer interface use with severe physical, speech and eye movement impairments: case studies | 2025 |  |
| Stable speech BCI performance during slow progression of ALS | 2025 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Implanted brain-computer interface functionality during nighttime in late-stage amyotrophic lateral sclerosis | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| The challenge of controlling an auditory BCI in the case of severe motor disability | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience | 2021 |  |
| High performance communication by people with paralysis using an intra | 2015 |  |
| nosrc-guger2017 |  |  |
| nosrc-okahara2018 |  |  |
| nosrc-jarosiewicz2015 |  |  |
| nosrc-milekovic2018 |  |  |
| nosrc-kennedy1998 |  |  |
| nosrc-birbaumer1999 |  |  |
| nosrc-kubler2005 |  |  |
| nosrc-sellers2006 |  |  |
| nosrc-sellers2010 |  |  |
| nosrc-wolpaw2018 |  |  |
| nosrc-nijboer2008 |  |  |
| nosrc-mccane2014 |  |  |
| nosrc-murguialday2011 |  |  |
| nosrc-demassari2013 |  |  |
| nosrc-hill2006 |  |  |
| nosrc-kubler2009 |  |  |
| nosrc-liu2025 |  |  |
| nosrc-gallegosayala2014 |  |  |

## lombard-speech-in-visual-speech-recognition

- Table: [`lombard-speech-in-visual-speech-recognition.csv`](lombard-speech-in-visual-speech-recognition.csv) (5595 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)
- Inclusion rule: Automatic lip-reading or audio-visual speech recognizers (camera input, a recognizer scored on speech) among the 1,075 unique studies whose record names lip reading, visual or audio-visual speech recognition, dated against 2010-09 (prior before 2010-03; [concurrent] 2010-03 to 2011-03). Design of interest: the recognizer is tested on visual speech produced while the talker hears noise (Lombard speech), separated from speech recorded in quiet. Boundary: perception, articulation-measurement, synthesis, tracking-only and corpus-only studies are excluded; speech recorded in real noise (in-car corpora) counts as noise-produced speech but not as an isolated Lombard test; versions count once; works the target or later Lombard studies cite that the collection lacks are named, not counted.
- Used in: [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../../reviews/investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/), [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../../reviews/investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/)

## mandarin-intracranial-non-overt-speech-production

- Table: [`mandarin-intracranial-non-overt-speech-production.csv`](mandarin-intracranial-non-overt-speech-production.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders run on neural recordings (scalp EEG, MEG, ECoG, sEEG or intracortical) made while people produce Mandarin speech units overtly, silently (mouthed or attempted) or in imagery, labelled by recording type and production conditions; a dataset paper counts when it reports a decoding check. Boundary: perception, listening or silent-reading studies, reviews, handwriting decoders, analyses without a decoder and decoders run only on another group's public data are excluded; versions count once. Prior = first public before 2024-10-19 (target published 2025-04-19, no preprint); [concurrent] 2024-10-19 to 2025-10-19; [later] after. Across languages, intracranial studies recording mimed and imagined speech are checked in the non-overt acoustic-synthesis population of the M11 topic and in the works the target cites.
- Used in: [VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language](../../reviews/vocalmind-a-stereotactic-eeg-dataset-for-vocalized-mimed-and-imagined-speech-in-tonal-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals | 2024 |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| Towards unified brain-to-text decoding across speech production and perception |  |  |
| Towards unified brain-to-text decoding across speech production and perception | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Shared and distinct temporal representations of Chinese words across imagined, silent, and overt speech | 2026 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| doi-10.1007-s40846-023-00798-9 | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| doi-10.1038-s41597-024-04114-1 |  |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| Investigation of contributions from cortical and subcortical brain structures for speech decoding |  |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Speech decoding using cortical and subcortical electrophysiological signals | 2024 |  |
| Synthesizing intelligible utterances from EEG of imagined speech |  |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain–Computer Interfaces | 2026 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals | 2020 |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals |  |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| CerebroVoice: Bilingual sEEG Speech Dataset | 2026 |  |
| Chisco |  |  |
| 3M-CPSEED: An EEG-based Dataset for Chinese Pinyin Production in Overt, Silent-intended, and Imagined Speech |  |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023 |  |
| Chisco: An EEG-based BCI dataset for decoding of imagined speech | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt | 2025 |  |
| Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain-Computer Interfaces | 2026 |  |
| Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain-Computer Interfaces | 2026 |  |
| Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain-Computer Interfaces | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| Study on speech imagery electroencephalography decoding of Chinese words based on the CAM-Net model | 2025 |  |
| Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization | 2026 |  |
| arxiv-2506.12817 |  |  |
| doi-10.1101-2023.11.05.562313 |  |  |
| pmc-12038182-logo |  |  |
| pmc-12236229-camnet |  |  |
| pmc-12686446-opends2 |  |  |
| Towards Homogeneous Lexical Tone Decoding from Heterogeneous Intracranial Recordings (H2DiLR) |  |  |
| Effects of EEG Analysis Window Location on Classifying Spoken Mandarin Monosyllables |  |  |

## mandarin-neural-speech-production-conditions

- Table: [`mandarin-neural-speech-production-conditions.csv`](mandarin-neural-speech-production-conditions.csv) (5595 slot-filled, 183 pattern match, usual design in 14, 8 read in full)
- Inclusion rule: Studies that record neural activity (scalp EEG, MEG, ECoG, sEEG or intracortical) while people produce Mandarin speech units (tones, vowels, syllables, characters, words or sentences) overtly, silently (mouthed or attempted) or in imagery, and run a decoder on it (a dataset paper counts when it reports a decoding check). Labelled by which production conditions were recorded and whether auditory feedback was masked during overt speech. Boundary: perception, listening or silent-reading studies, reviews, handwriting decoders, analyses with no decoder, and decoders run only on another group's public data are excluded; versions and re-analyses of one recording count once. Prior = first public before 2026-01; [concurrent] = 2026-01 to 2027-01. Masked-feedback precedents in any language and signal are searched separately in the main text of every paper.
- Used in: [Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization](../../reviews/decoding-chinese-speech-across-multiple-neural-conditions-via-eeg/)

## neural-articulator-movement-classification

- Table: [`neural-articulator-movement-classification.csv`](neural-articulator-movement-classification.csv) (5595 slot-filled, 79 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Human studies that decode (classify or regress) movements of the vocal-tract articulators or the face (lips, jaw, tongue, larynx; non-speech movements, facial expressions, or articulatory gestures and kinematics during speech) from neural recordings (fMRI, EEG, MEG, ECoG, sEEG, intracortical). Design compared: the movement set decoded (non-speech movements of different articulators, directions of one articulator, articulatory gestures or kinematics during speech, facial expressions). Boundary: decoders of phonemes, words or sentences without an articulator-movement target, encoding or mapping studies without a decoder, perception of seen articulation, non-neural sensors (EMG, video, ultrasound, MRI of the vocal tract), non-human recordings, reviews; versions merged by title. Limb motor-imagery paradigms with a single tongue class are outside the setting.
- Used in: [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../../reviews/classification-of-articulator-movements-and-movement-direction-from-se/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Differential Representation of Articulatory Gestures and Phonemes in Precentral and Inferior Frontal Gyri | 2018 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production | 2019 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| Towards Ultrasound Tongue Image Prediction from EEG during Speech Production |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| Electroencephalography-Based Brain–Computer Interface System Using Tongue Movement Imagery for Wheelchair Control | 2026 |  |
| A mosaic of whole-body representations on the human precentral gyrus | 2026 |  |
| Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production | 2018 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production. | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Se | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Phonatory and articulatory representations of speech production in cortical motor areas | 2020 |  |
| Classification of Facial Expressions for Intended Display of Emotions Using Brain-Computer Interfaces | 2020 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |
| Across-speaker articulatory reconstruction from sensorimotor cortex for generalizable brain-computer interface | 2026 |  |

## neural-speech-decoding-without-auditory-feedback

- Table: [`neural-speech-decoding-without-auditory-feedback.csv`](neural-speech-decoding-without-auditory-feedback.csv) (5595 slot-filled, 196 pattern match, usual design in 7, 7 read in full)
- Inclusion rule: Neural decoders (EEG, MEG, ECoG, sEEG, intracortical) of produced or attempted speech content or speech activity that report decoding, within the same participants, both for speech the speaker hears and for a condition in which the speaker does not hear their own voice while articulating (mimed, mouthed or silently attempted speech, or overt speech with auditory feedback masked or altered). Boundary: contrasts of overt with imagined or inner speech only, whispered speech (still audible), perception-only decoding, classification of the speech mode itself, reviews, datasets without a decoding check, non-neural sensors (EMG, video, ultrasound) and fMRI are excluded, because non-neural sensors record articulator output, not the cortical feedback loop; versions count once.
- Used in: [The effect of perceived auditory feedback on speech Brain-Computer Interface decoding performance](../../reviews/the-effect-of-perceived-auditory-feedback-on-speech-brain-computer-interface-decoding-performance/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards Dynamic Neural Communication and Speech Neuroprosthesis Based on Viseme Decoding |  |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech |  |  |
| Investigating Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| doi-10.1038-s41597-025-04741-2 |  |  |
| doi-10.1038-s41597-025-06346-1 |  |  |
| Word classification across speech modes from low-density electrocorticography signals | 2026 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Don't put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| doi-10.3389-fpsyg.2026.1833448 |  |  |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 |  |
| VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| Don't put words in my mouth: Speech perception can generate False Positive activations in speech motor cortex | 2024 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech | 2025 |  |
| Don2019t put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Don’t put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Dont put words in my mouth: speech perception can falsely activate | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt | 2025 |  |
| pmc-13453738-chineeg |  |  |
| pmc-13453738-chinese-eeg |  |  |
| pmc-13453738-chineseds |  |  |
| pmc-13453738-cneeg |  |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |
| VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language | 2025 |  |
| pmcid-PMC13453738 |  |  |

## neural-text-entry-action

- Table: [`neural-text-entry-action.csv`](neural-text-entry-action.csv) (5595 slot-filled, 154 pattern match, usual design in 68, 4 read in full)
- Inclusion rule: Neural BCI studies (intracortical, ECoG, sEEG, EEG, MEG) whose ledger names the recording modality together with a text output, a text error rate or a text-entry rate (characters or words per minute); the design compared is the user action that drives text at use time (attempted handwriting, attempted or overt speech, imagined or inner speech, cursor or keyboard selection, evoked-potential spelling, speech perception). Boundary: a study counts under every action its full text names (upper bound, related-work mentions included); reviews count as pattern matches; versions counted once.
- Used in: [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/), [High performance communication by people with paralysis using an intracortical brain-computer interface](../../reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/)

## noninvasive-text-production-action

- Table: [`noninvasive-text-production-action.csv`](noninvasive-text-production-action.csv) (5595 slot-filled, 1458 pattern match, usual design in 784, 3 read in full)
- Inclusion rule: Language or text decoding studies whose ledger names scalp EEG or MEG. The design compared is the use-time action that produces the decoded signal: perception (listening or reading), imagined or covert speech, evoked-potential spelling (P300/SSVEP speller), or executed motor text production (typing, handwriting). Boundary: keypresses used only as behavioural responses are not typing decoding; reviews are counted as pattern matches but cannot be deciding priors; versions of one study count once.
- Used in: [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../../reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/), [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../../reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing/), [Continuous Silent Speech Recognition using EEG](../../reviews/continuous-silent-speech-recognition-using-eeg/)

## overt-to-silent-transfer

- Table: [`overt-to-silent-transfer.csv`](overt-to-silent-transfer.csv) (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- Inclusion rule: Include studies that apply a decoder trained only on overt (or attempted overt) speech to silent speech (mouthed, silently articulated, inner or imagined speech) without retraining and report the results. Any signal qualifies (neural, EMG, ultrasound, video, etc.). Boundary: those that also train on silent data (such as methods that transfer audible-side targets) are included if they separately report an audible-training-only baseline condition. Exclude those that use an audible model only for time alignment or initialization of silent data. Exclude transfer between whispered and normal voice in acoustic speech. Exclude transfer from listening (perception) to inner speech. Exclude those that only analyse similarity of neural activity without applying a decoder. Exclude matches in reviews or citations only. Count different versions of the same study as one item.
- Used in: [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../../reviews/affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/), [Decoding spectrotemporal features of overt and covert speech from the human cortex](../../reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/), [Digital Voicing of Silent Speech](../../reviews/digital-voicing-of-silent-speech/), [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../../reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/), [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../../reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes](../../reviews/mechanistic-interpretability-of-brain-to-speech-models-across-speech-modes/), [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../../reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/), [Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech](../../reviews/relating-the-neural-representations-of-vocalized-mimed-and-imagined-speech/), [Session-Independent EMG-Based Speech Recognition](../../reviews/session-independent-emg-based-speech-recognition/), [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../../reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography/), [Silent versus modal multi-speaker speech recognition from ultrasound and video](../../reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video/), [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../../reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/), [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../../reviews/sottovoce/), [Speech synthesis from neural decoding of spoken sentences](../../reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences/), [Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM](../../reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm/), [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../../reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/), [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../../reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques/), [Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging](../../reviews/towards-a-practical-silent-speech-interface-based-on-vocal-tract-imaging/), [Towards Neural Decoding of Imagined Speech based on Spoken Speech](../../reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech/), [Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure](../../reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-/), [Visual-Only Recognition of Normal, Whispered and Silent Speech](../../reviews/visual-only-recognition-of-normal-whispered-and-silent-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Visual-Only Recognition of Normal, Whispered and Silent Speech |  | Introduction, experimental grid |
| Digital Voicing of Silent Speech |  | Ledger (baseline condition), §Abstract |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  | Abstract |
| Transfer learning for covert speech classification using EEG Hilbert envelope and temporal fine structure | 2025 | Ledger (study aim) |
| Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure |  | Ledger (study aim) |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 | Results (matched passage) |
| Affect Decoding in Phonated and Silent Speech Production from Surface EMG |  | Table caption (matched passage) |
| Shared and distinct temporal representations of Chinese words across imagined, silent, and overt speech | 2026 | Ledger |
| doi-10.1038-s41586-019-1119-1 |  | Results「Synthesizing mimed speech」 |
| doi-10.1038-s41586-025-09127-3 |  | Results (matched passage) |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 | Abstract (matched passage) |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 | Ledger |
| Word classification across speech modes from low-density electrocorticography signals | 2026 | Ledger |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 | Ledger |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 | Abstract (matched passage) |
| Evidence for common spike-based temporal coding of overt and covert speech in pars triangularis of human Broca's area | 2024 | Ledger |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 | Figure caption (matched passage) |
| Visual-Only Recognition of Normal, Whispered and Silent Speech | 2018 | Introduction, experimental grid |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 | §6.3 Mapping on EMG Data |
| Digital Voicing of Silent Speech |  | Ledger (baseline condition), §Abstract |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 | Abstract (matched passage) |
| Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework | 2026 | Ledger |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  | Main text (matched passage) |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods (Dynamic time warping) |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech | 2010 | Abstract |
| Session-Independent EMG-Based Speech Recognition | 2011 | § (Cross-Modal Testing section) |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video | 2023 | Main text (matched passage) |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  | Main text (matched passage) |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 | Abstract |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 | Abstract |
| Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech | 2026 | Results (matched passage) |
| Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech | 2024 | Abstract (matched passage) |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 | Ledger |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 | Ledger |
| From pronounced to imagined: improving speech decoding with multi-condition EEG data | 2025 | Methods |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods (Dynamic time warping) |
| Silent versus modal multi-speaker speech recognition from ultrasound and video | 2021 | Sec. 3.3 |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning | 2023 | Sec. 4.4 |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning | 2023 | Sec. 4.4 |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning | 2023 | Sec. 4.4 |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods (Dynamic time warping) |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction, Methods (Dynamic time warping) |
| doi-10.1038-s41586-019-1119-1 |  | Results"Synthesizing mimed speech" |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction; Methods (Dynamic time warping) |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 | Introduction; Methods (Dynamic time warping) |
| doi-10.1038-s41586-019-1119-1 |  | Results, "Synthesizing mimed speech" |
| doi-10.1038-s41586-019-1119-1 |  | Results, "Synthesizing mimed speech" |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography | 2005 |  |

## quiet-speech-recognition-production-mode

- Table: [`quiet-speech-recognition-production-mode.csv`](quiet-speech-recognition-production-mode.csv) (5595 slot-filled, 177 pattern match, usual design in 17, 3 read in full)
- Inclusion rule: Speech recognizers with text output whose test input is an acoustic recording of unvoiced or quiet speech: whisper at any loudness, soft or faint whisper, non-audible murmur, ingressive or subvocal speech, from an air, throat, in-ear or body-conducted microphone; versions and reports of one experiment merged by real title; every recognizer the target cites decided. Candidates: records whose title or component text names whisper, murmur, NAM, low volume, soft whisper or ingressive speech, plus the target reference list. Boundary: conversion, enhancement or synthesis without a recognizer, speaker recognition, mode detection, analysis and perception studies, corpora without a recognizer, reviews, neural recordings and non-acoustic silent-speech decoders (EMG, ultrasound, video, capacitive, active acoustic sensing) are excluded; works with no record in the collection are decided on the citing papers' description. Classified by the speaking mode and loudness at test (murmur through a body-conducted microphone, whisper at ordinary loudness, soft or faint whisper, other quiet modes) and whether the loudness is set to a measured target.
- Used in: [SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition](../../reviews/silentwhisper-enabling-user-independent-ultra-low-volume-whispered-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis and recognition of whispered speech (Ito, Takeda, Itakura, Speech Communication 2005; ASRU 2001 version) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur recognition (IEICE 2004; English version 2006) |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication / A tissue-conductive acoustic sensor applied in speech recognition for privacy / Tissue-conductive unvoiced speech recognition in clean and noisy environments |  |  |
| Development of soft silicone conduction type NAM microphones |  |  |
| Unvoiced speech recognition using tissue-conductive acoustic sensor |  |  |
| Mandarin connected digits recognition for whispered speech |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Techniques for supporting users to learn how to utter in non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Noise-robust whispered speech recognition using a non-audible-murmur microphone with VTS compensation |  |  |
| Model and feature based compensation for whispered speech recognition |  |  |
| A whispered Mandarin corpus for speech technology applications |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Transfer learning with bottleneck feature networks for whispered speech recognition |  |  |
| Recognizing whispered speech produced by an individual with surgically reconstructed larynx using articulatory movement data |  |  |
| Subvocal speech recognition via close-talk microphone and surface electromyogram using deep learning |  |  |
| Whispered speech recognition using deep denoising autoencoder and inverse filtering (IEEE/ACM TASLP 2017) |  |  |
| SilentVoice: unnoticeable voice input by ingressive speech (UIST 2018) |  |  |
| End-to-end whispered speech recognition with frequency-weighted approaches and pseudo whisper pre-training |  |  |
| Whisper augmented end-to-end/hybrid speech recognition system: CycleGAN approach |  |  |
| Whisper speech enhancement using joint variational autoencoder for improved speech recognition |  |  |
| DualVoice: speech interaction that discriminates between normal and whispered voice input |  |  |
| Improving whispered speech recognition performance using pseudo-whispered based data augmentation |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Leveraging self-supervised models for automatic whispered speech recognition |  |  |
| Whisphone: whispering input earbuds |  |  |
| State-space models in efficient whispered and multi-dialect speech recognition |  |  |
| AISHELL6-Whisper: a Chinese Mandarin audio-visual whisper speech dataset with speech recognition baselines |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface for always-available speech interaction |  |  |
| Whisper-Aware LLM: self-supervised uncertainty learning for robust whispered speech recognition |  |  |

## recalled-visual-content-to-text

- Table: [`recalled-visual-content-to-text.csv`](recalled-visual-content-to-text.csv) (119 slot-filled, 688 pattern match, usual design in 31, 3 read in full)
- Inclusion rule: Same 35-study population and window as the M07 topic. One label per study for the use-time task whose brain activity is decoded into text. Boundary: imagined speech (imagining telling a story) is language production, not visual recall; a cross-task test of a language-trained decoder on silent-film viewing counts as viewing silent video; visual imagery decoded only into object categories is outside the population (no multi-word output).
- Used in: [Mind captioning: Evolving descriptive text of mental content from human brain activity](../../reviews/mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity/)

## silent-articulation-feedback-aids

- Table: [`silent-articulation-feedback-aids.csv`](silent-articulation-feedback-aids.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include speech recognizers from non-acoustic articulatory signals (surface EMG, ultrasound, video, articulography, magnetic or other articulator sensors) that record silently articulated (mouthed, non-audible, subvocal) speech and report a recognition measure on it; classify each by the sensory condition imposed on the speaker while articulating silently: (A) no added feedback, (B) added visual feedback of the own articulators (mirror or video), (C) added auditory guide such as playback of the speaker's own earlier audio, (D) masking noise or Lombard condition, (E) feedback from the recognizer or a synthesizer in a closed loop. Boundary: imagined or inner speech and neural recordings, acoustic whisper or murmur recognizers, synthesis without a recognition measure, mode classifiers, reviews and pure articulation analyses are excluded; versions merged by title; every decoder the target cites is decided.
- Used in: [Impact of Different Feedback Mechanisms in EMG-based Speech Recognition](../../reviews/impact-of-different-feedback-mechanisms-in-emg-based-speech-recognition/)

## speech-or-motor-spelling-action

- Table: [`speech-or-motor-spelling-action.csv`](speech-or-motor-spelling-action.csv) (5595 slot-filled, 0 pattern match, usual design in 8, 7 read in full)
- Inclusion rule: Setting (one definition for all four topics): text entry by spelling, in any signal type in the wiki (neural, EMG, EOG, EPG, video, ultrasound and others): studies whose full text, reference list removed, names a speller, letter-by-letter entry, or spelling out words, letters or sentences. Boundary: acoustic-only systems are out of scope; mentions in related work, reviews and unrelated uses of 'spelling' enter, so every count is an upper bound (pattern match); versions are counted once; the target's three versions are excluded; the usual approach is counted at the target's time (ledger year 2022 or earlier, target first public 2022-11). Design compared: the user action that selects each letter: evoked-potential speller (P300, SSVEP, RSVP), motor or cursor selection (point-and-click, virtual keyboard, motor imagery), attempted handwriting, NATO or radio-alphabet code words, other speech production of letters. A study counts under every action its text names.
- Used in: [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../../reviews/force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/), [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../../reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/)

## speech-task-closed-loop-bci-control

- Table: [`speech-task-closed-loop-bci-control.csv`](speech-task-closed-loop-bci-control.csv) (5595 slot-filled, 171 pattern match, usual design in 1, 4 read in full)
- Inclusion rule: Setting (one definition for all three topics): human studies, any signal type in the wiki, that close a loop from recorded activity to a device or display with feedback (online, real-time or closed-loop BCI/BMI/neuroprosthesis) in a speech-related context. Design of interest: the user's control action is a speech task (overt, attempted, mimed or imagined phonemes, vowels, words) rather than limb movement or imagery, a non-speech cognitive task or an evoked-potential selection. Boundary: reviews, offline-only decoders and perception studies are excluded from the prior population; reports of the same experiment are counted once; ledger and full-text pattern counts are upper bounds; earlier BCIs missing from the wiki are taken from the target's own citations and labelled so.
- Used in: [Online classification of imagined speech using functional near-infrared spectroscopy signals](../../reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/), [Using the electrocorticographic speech network to control a brain-computer interface in humans](../../reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/)

## thinking-out-loud-four-class-trial-pool

- Table: [`thinking-out-loud-four-class-trial-pool.csv`](thinking-out-loud-four-class-trial-pool.csv) (5595 slot-filled, 78 pattern match, usual design in 4, 8 read in full)
- Inclusion rule: Decoders that report four-class (up, down, right, left) accuracy on the Thinking Out Loud recordings, labelled by which trials enter the task (inner-speech trials only, or pooled with pronounced and visualized trials) and by the split; dataset papers without a decoder, other datasets, reviews and theses excluded. Boundary: binary or per-session-only results count when four classes are decoded; versions count once. Dated against 2025-10.
- Used in: [STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition](../../reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Inner speech recognition through electroencephalographic signals | 2022 |  |
| Exploring inter-trial coherence for inner speech classification | 2024 |  |
| Ensemble Machine Learning Model for Inner Speech Recognition | 2024 |  |
| Stochasticity as a solution for overfitting | 2025 |  |
| Inner speech classification based on EEG signals and SVM (Wei et al.) | 2022 |  |
| van den Berg et al. 2021, EEGNet on Thinking Out Loud (29.67%), cited by Gasparini et al. and Lopez-Bernal et al. | 2021 |  |
| STCCA (target) | 2025 |  |
| The limits of imagined-speech decoding from EEG | 2026 |  |
| Inner Speech Classification Using Deep Learning Techniques (Nayeemulla Khan et al.) | 2026 |  |
| Decoding Brain Signals for Inner Speech: sub-band decomposition | 2026 |  |

## uncued-self-initiated-speech-production-decoding

- Table: [`uncued-self-initiated-speech-production-decoding.csv`](uncued-self-initiated-speech-production-decoding.csv) (3232 slot-filled, 64 pattern match, usual design in 24, 5 read in full)
- Inclusion rule: Decoders of speech content or speech activity from scalp EEG or MEG recorded while the participant articulates (overt, read-aloud or mouthed speech), first public before 2024-01, plus the same laboratory's earlier MEG decoders in the target's reference list; design compared: how each production is elicited (a per-trial cue such as a displayed word, picture, sound or question, versus self-paced productions with no per-trial cue) and whether the content is self-chosen and decoded. Boundary: intracranial recordings, fNIRS and fMRI are outside the setting but every keyword match from them is decided and the closest is named; imagined-only, perception-only, reviews and analyses without a decoder are excluded; versions of one study count once; [concurrent] 2024-02 to 2025-02, [later] after 2025-02.
- Used in: [Neural Decoding of Spontaneous Overt and Intended Speech](../../reviews/neural-decoding-of-spontaneous-overt-and-intended-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Continuous Speech Recognition using EEG and Video | 2019-12 |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection | 2020-10 |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition | 2020-11 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021-07 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021-07 |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech | 2021-12 |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech | 2022-12 |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023-01 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech | 2023-01 |  |
| Towards Ultrasound Tongue Image prediction from EEG during speech production | 2023-06 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Neural representations of the content and production of human vocalization | 2022 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.1109-tbme.2021.3132861 | 2022 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-related movements | 2015 |  |
| Towards Ultrasound Tongue Image prediction from EEG during speech production | 2023 |  |
| Towards Ultrasound Tongue Image Prediction from EEG during Speech Production | 2023 |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation | 2019 |  |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis | 2020 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Neural representations of the content and production of human vocalization | 2023 |  |
| Semantic categorization of naming responses based on pre-articulatory EEG | 2023 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| The Time Course of Language Production as Revealed by Pattern Classification | 2020 |  |
| Overt speech retrieval from neuromagnetic signals using wavelets and artificial neural networks | 2018 |  |
| Decoding speech evoked jaw motion from non-invasive neuromagnetic oscillations | 2020 |  |
| Role of brainwaves in neural speech decoding | 2020 |  |
| Imagined, intended, and spoken speech envelope synthesis from neuromagnetic signals | 2021 |  |
| Magnetometers vs gradiometers for neural speech decoding | 2021 |  |

## unvoiced-speech-recognition

- Table: [`unvoiced-speech-recognition.csv`](unvoiced-speech-recognition.csv) (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Recognizers that decode text from speech produced without vocal-fold vibration (whisper, non-audible murmur, mimed or silently articulated speech), from any signal (air or body-conducted microphone, EMG, ultrasound, video, articulography); design compared is the speaking mode and the scale of the recognition task (isolated units versus large-vocabulary continuous dictation). Boundary: imagined or inner speech, voiced-speech recognizers that only mention whisper, whisper-versus-normal classifiers, conversion without a recognizer and reviews are excluded; multiple reports of one experiment count once.
- Used in: [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/), [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../../reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/), [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/), [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../../reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/), [Speech Recognition Using EMG; Mime Speech Recognition](../../reviews/speech-recognition-using-emg-mime-speech-recognition/)
