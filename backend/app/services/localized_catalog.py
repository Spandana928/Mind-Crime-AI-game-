"""Natural, everyday-language localizations (Simplified EN A2-B1, Hindi, Kannada) for curated cases, ranks, and achievements.

CRITICAL:
- Never alters IDs, culprits, motives, dates, times, numbers, negations, or contradictions.
- Existing character names are preserved consistently across languages for saved-investigation integrity.
"""

SUPPORTED_LANGUAGES = ("en", "hi", "kn")

RANK_TRANSLATIONS: dict[str, dict[str, str]] = {
    "Rookie": {"en": "Rookie", "hi": "नौसिखिया", "kn": "ಹೊಸಬ"},
    "Junior Investigator": {"en": "Junior Investigator", "hi": "जूनियर जांचकर्ता", "kn": "ಕಿರಿಯ ತನಿಖಾಧಿಕಾರಿ"},
    "Detective": {"en": "Detective", "hi": "डिटेक्टिव", "kn": "ಡಿಟೆಕ್ಟಿವ್"},
    "Senior Detective": {"en": "Senior Detective", "hi": "सीनियर डिटेक्टिव", "kn": "ಹಿರಿಯ ಡಿಟೆಕ್ಟಿವ್"},
    "Inspector": {"en": "Inspector", "hi": "इंस्पेक्टर", "kn": "ಇನ್‌ಸ್ಪೆಕ್ಟರ್"},
    "Chief Inspector": {"en": "Chief Inspector", "hi": "चीफ इंस्पेक्टर", "kn": "ಮುಖ್ಯ ಇನ್‌ಸ್ಪೆಕ್ಟರ್"},
    "Elite Investigator": {"en": "Elite Investigator", "hi": "प्रमुख जांचकर्ता", "kn": "ಶ್ರೇಷ್ಠ ತನಿಖಾಧಿಕಾರಿ"},
    "Master Detective": {"en": "Master Detective", "hi": "मास्टर डिटेक्टिव", "kn": "ಮಾಸ್ಟರ್ ಡಿಟೆಕ್ಟಿವ್"},
    "Legendary Detective": {"en": "Legendary Detective", "hi": "दिग्गज डिटेक्टिव", "kn": "ಪ್ರಸಿದ್ಧ ಡಿಟೆಕ್ಟಿವ್"},
}

ACHIEVEMENT_TRANSLATIONS: dict[str, dict[str, dict[str, str]]] = {
    "first_investigation": {
        "en": {"title": "First Investigation", "description": "Open your very first case file."},
        "hi": {"title": "पहली जांच", "description": "अपनी पहली केस फ़ाइल खोलें।"},
        "kn": {"title": "ಮೊದಲ ತನಿಖೆ", "description": "ನಿಮ್ಮ ಮೊದಲ ಪ್ರಕರಣದ ಫೈಲ್ ತೆರೆಯಿರಿ."},
    },
    "first_case_solved": {
        "en": {"title": "First Case Solved", "description": "Find the real culprit and close a case."},
        "hi": {"title": "पहला केस हल", "description": "असली दोषी को पकड़ें और केस बंद करें।"},
        "kn": {"title": "ಮೊದಲ ಪ್ರಕರಣ ಪರಿಹಾರ", "description": "ನಿಜವಾದ ಅಪರಾಧಿಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಪ್ರಕರಣ ಮುಚ್ಚಿ."},
    },
    "perfect_investigation": {
        "en": {"title": "Perfect Investigation", "description": "Score 95 or higher on any case."},
        "hi": {"title": "शानदार जांच", "description": "किसी भी केस में 95 या उससे अधिक अंक पाएं।"},
        "kn": {"title": "ಅತ್ಯುತ್ತಮ ತನಿಖೆ", "description": "ಯಾವುದೇ ಪ್ರಕರಣದಲ್ಲಿ 95 ಅಥವಾ ಹೆಚ್ಚು ಅಂಕ ಗಳಿಸಿ."},
    },
    "no_hints_used": {
        "en": {"title": "No Hints Used", "description": "Solve a case without asking for any hint."},
        "hi": {"title": "बिना हिंट के हल", "description": "बिना किसी संकेत के केस सुलझाएं।"},
        "kn": {"title": "ಸುಳಿವು ಇಲ್ಲದೆ ಪರಿಹಾರ", "description": "ಯಾವುದೇ ಸುಳಿವು ಕೇಳದೆ ಪ್ರಕರಣ ಬಗೆಹರಿಸಿ."},
    },
    "evidence_master": {
        "en": {"title": "Evidence Master", "description": "Find every single clue in a case."},
        "hi": {"title": "सबूत विशेषज्ञ", "description": "एक केस के सभी सबूत खोजें।"},
        "kn": {"title": "ಸಾಕ್ಷ್ಯ ತಜ್ಞ", "description": "ಒಂದು ಪ್ರಕರಣದ ಎಲ್ಲಾ ಸಾಕ್ಷ್ಯಗಳನ್ನು ಹುಡುಕಿ."},
    },
    "contradiction_hunter": {
        "en": {"title": "Contradiction Hunter", "description": "Catch a suspect lying using evidence."},
        "hi": {"title": "झूठ पकड़ने वाला", "description": "सबूत दिखाकर किसी संदिग्ध का झूठ पकड़ें।"},
        "kn": {"title": "ಸುಳ್ಳು ಪತ್ತೆಗಾರ", "description": "ಸಾಕ್ಷ್ಯ ತೋರಿಸಿ ಶಂಕಿತರ ಸುಳ್ಳನ್ನು ಹಿಡಿಯಿರಿ."},
    },
    "master_interrogator": {
        "en": {"title": "Master Interrogator", "description": "Ask at least 10 questions across your cases."},
        "hi": {"title": "सवालों के उस्ताद", "description": "सभी केस में मिलाकर कम से कम 10 सवाल पूछें।"},
        "kn": {"title": "ವಿಚಾರಣಾ ನಿಪುಣ", "description": "ಎಲ್ಲಾ ಪ್ರಕರಣಗಳಲ್ಲಿ ಒಟ್ಟು ಕನಿಷ್ಠ 10 ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ."},
    },
    "cold_case_specialist": {
        "en": {"title": "Cold Case Specialist", "description": "Solve an old archived cold case."},
        "hi": {"title": "पुराने केस के विशेषज्ञ", "description": "एक पुराना बंद केस सुलझाएं।"},
        "kn": {"title": "ಹಳೆಯ ಪ್ರಕರಣ ತಜ್ಞ", "description": "ಹಳೆಯ ಮುಚ್ಚಿದ ಪ್ರಕರಣವನ್ನು ಬಗೆಹರಿಸಿ."},
    },
    "cyber_detective": {
        "en": {"title": "Cyber Detective", "description": "Solve a fictional cybercrime case."},
        "hi": {"title": "साइबर डिटेक्टिव", "description": "एक काल्पनिक साइबर अपराध केस सुलझाएं।"},
        "kn": {"title": "ಸೈಬರ್ ಡಿಟೆಕ್ಟಿವ್", "description": "ಕಾಲ್ಪನಿಕ ಸೈಬರ್ ಅಪರಾಧ ಪ್ರಕರಣವನ್ನು ಬಗೆಹರಿಸಿ."},
    },
    "mystery_marathon": {
        "en": {"title": "Mystery Marathon", "description": "Solve 5 different cases."},
        "hi": {"title": "रहस्य मैराथन", "description": "5 अलग-अलग केस सुलझाएं।"},
        "kn": {"title": "ರಹಸ್ಯ ಮ್ಯಾರಥಾನ್", "description": "5 ವಿಭಿನ್ನ ಪ್ರಕರಣಗಳನ್ನು ಬಗೆಹರಿಸಿ."},
    },
    "legendary_investigator": {
        "en": {"title": "Legendary Investigator", "description": "Solve a case on Legendary difficulty."},
        "hi": {"title": "दिग्गज जांचकर्ता", "description": "लेजेंडरी स्तर पर एक केस सुलझाएं।"},
        "kn": {"title": "ಪ್ರಸಿದ್ಧ ತನಿಖಾಧಿಕಾರಿ", "description": "ಲೆಜೆಂಡರಿ ಮಟ್ಟದಲ್ಲಿ ಪ್ರಕರಣವನ್ನು ಬಗೆಹರಿಸಿ."},
    },
    "daily_challenge_champion": {
        "en": {"title": "Daily Challenge Champion", "description": "Solve a Daily Detective Challenge."},
        "hi": {"title": "दैनिक चुनौती विजेता", "description": "एक दैनिक डिटेक्टिव चुनौती पूरी करें।"},
        "kn": {"title": "ದೈನಂದಿನ ಸವಾಲು ವಿಜೇತ", "description": "ದೈನಂದಿನ ಡಿಟೆಕ್ಟಿವ್ ಸವಾಲನ್ನು ಬಗೆಹರಿಸಿ."},
    },
}

CASE_TRANSLATIONS: dict[str, dict[str, dict]] = {
    "case_midnight_mansion": {
        "en": {
            "title": "The Mansion Mystery",
            "location": "Wilson House, Blackwood Ridge",
            "time_period": "Rainy Night",
            "briefing": (
                "Robert Wilson, a rich businessman, was found dead in his study at 11:15 PM. "
                "Four people were at the house that evening.\n\n"
                "His wife Emily says she was reading in her bedroom. "
                "His son Daniel says he was outside in the garden. "
                "His business partner Michael says he left the house at 9:30 PM. "
                "Housekeeper Sarah was working in the kitchen.\n\n"
                "However, the security camera log does not match one person's story. "
                "Your mission: explore the rooms, question each person, collect clues, and find out who is responsible."
            ),
            "incident_summary": "Robert Wilson died between 10:15 PM and 10:45 PM in his study. Find who did it, why, and prove it with clues.",
            "victim_profile": {
                "name": "Robert Wilson",
                "occupation": "Business Owner",
                "details": "He owned a big company and planned to remove a partner the next morning.",
                "time_of_death_window": "10:15 PM – 10:45 PM",
            },
            "objectives": [
                "Search the study and garden to collect clues.",
                "Question Emily, Daniel, Michael, and Sarah about where they were.",
                "Show evidence to catch who lied about leaving early.",
                "Connect the clues and motive on your Evidence Board.",
                "Build the timeline and submit your final answer.",
            ],
            "suspects": {
                "suspect_emily": {
                    "occupation": "Art Collector",
                    "relationship_to_victim": "Wife",
                    "personality": "Calm and careful when asked questions",
                    "background": "Married to Robert for 18 years. They had problems, so she spoke to a lawyer this week.",
                    "alibi_public": "Says she was reading upstairs in her bedroom from 9:45 PM.",
                },
                "suspect_daniel": {
                    "occupation": "Junior Architect",
                    "relationship_to_victim": "Son",
                    "personality": "Nervous and easily upset",
                    "background": "He owes a lot of money and asked his dad for help. His dad said no.",
                    "alibi_public": "Says he walked in the garden from 10:00 PM to 11:00 PM.",
                },
                "suspect_michael": {
                    "occupation": "Business Partner",
                    "relationship_to_victim": "Business Partner",
                    "personality": "Confident and secretive",
                    "background": "Runs the company with Robert. Robert found out Michael moved money secretly.",
                    "alibi_public": "Says he left the house at 9:30 PM and drove home.",
                },
                "suspect_sarah": {
                    "occupation": "Housekeeper",
                    "relationship_to_victim": "Housekeeper",
                    "personality": "Quiet, honest, and notices small things",
                    "background": "Has worked at the house for 15 years and keeps neat records.",
                    "alibi_public": "Says she worked in the kitchen until 11:00 PM.",
                },
            },
            "evidence": {
                "ev_security_log": {
                    "title": "Security Camera & Gate Log",
                    "description": "The East Gate log shows Michael's spare code came back in at 10:14 PM and left at 10:43 PM.",
                    "location_label": "Gate Security Panel",
                },
                "ev_termination_letter": {
                    "title": "Job Removal Letter",
                    "description": "An unsigned letter where Robert planned to fire Michael at 9:00 AM the next morning.",
                    "location_label": "Study Desk",
                },
                "ev_cufflink": {
                    "title": "Silver Cufflink ('M.C.')",
                    "description": "A bent cufflink marked 'M.C.' found by the study door latch, with drops of the drugged drink.",
                    "location_label": "Study Side Door",
                },
                "ev_audit_ledger": {
                    "title": "Secret Money Record",
                    "description": "A hidden page showing $2.8M moved by Michael into a private account.",
                    "location_label": "Wall Safe",
                },
                "ev_whiskey_glass": {
                    "title": "Drugged Whiskey Glass",
                    "description": "Lab note: sleeping medicine was mixed into the study drink after 9:45 PM.",
                    "location_label": "Study Side Table",
                },
                "ev_daniel_phone": {
                    "title": "Daniel's Phone Record",
                    "description": "Shows Daniel was on a phone call from the garden between 10:20 PM and 10:34 PM.",
                    "location_label": "Garden Bench",
                },
                "ev_emily_messages": {
                    "title": "Emily's Private Messages",
                    "description": "Texts with her lawyer about a divorce and protecting her art charity, not about hurting Robert.",
                    "location_label": "Upstairs Tablet",
                },
                "ev_witness_sarah": {
                    "title": "Sarah's Written Statement",
                    "description": "Sarah says the drink was safe at 9:45 PM and the East Gate bell rang at 10:16 PM.",
                    "location_label": "Kitchen Logbook",
                },
            },
            "scenes": {
                "scene_mansion_study": {
                    "title": "The Study Room",
                    "description": "Rain hits the tall window. Robert's desk sits under a warm lamp.",
                    "hotspots": {
                        "hs_desk": {"label": "Study Desk", "description": "Papers left under the lamp."},
                        "hs_decanter": {"label": "Whiskey Glass", "description": "A glass and bottle on the side table."},
                        "hs_latch": {"label": "Side Door Latch", "description": "Something shiny is stuck near the lock."},
                        "hs_safe": {"label": "Hidden Wall Safe", "description": "A slightly open safe behind the painting."},
                    },
                },
                "scene_mansion_grounds": {
                    "title": "East Gate & Garden",
                    "description": "Wet glass walls and the iron East Gate sit in the fog outside.",
                    "hotspots": {
                        "hs_keypad": {"label": "Gate Keypad", "description": "Digital box that records who enters."},
                        "hs_bench": {"label": "Garden Bench", "description": "A phone record slip by the flower pot."},
                        "hs_pantry": {"label": "Kitchen Window", "description": "Sarah's neat notebook sits on the sill."},
                    },
                },
            },
            "hints": {
                1: "Check what each person said about leaving the house and compare it with the gate log.",
                2: "One person's story does not match the East Gate code at 10:14 PM. Check the side door and safe too.",
                3: "Compare Michael's 9:30 PM claim with Gate Code #02 at 10:14 PM, then check the 'M.C.' cufflink and firing letter.",
            },
            "contradictions": {
                "contr_michael_alibi": {
                    "title": "False Exit Time",
                    "statement_excerpt": "I already left the house at 9:30 PM and drove home.",
                    "explanation": "Gate Code #02 (Michael's spare code) entered at 10:14 PM and left at 10:43 PM.",
                    "evidence_title": "Security Camera & Gate Log",
                },
                "contr_michael_decanter": {
                    "title": "Cufflink Found by the Drink",
                    "statement_excerpt": "I did not touch the study drink or the side door.",
                    "explanation": "The 'M.C.' cufflink stuck at the door latch had drops of the drugged whiskey on it.",
                    "evidence_title": "Silver Cufflink ('M.C.')",
                },
            },
            "solution": {
                "motive": "Michael wanted to stop Robert from firing him and exposing $2.84M in missing money.",
                "explanation": (
                    "Michael drove out at 9:31 PM so it looked like he went home. At 10:14 PM, he came back "
                    "through the East Gate using his spare code (#02). Robert had found $2.84M missing and was "
                    "going to fire Michael at 9:00 AM the next day. They argued inside the study, and Michael "
                    "put a strong sleeping drug into Robert's drink. While leaving at 10:42 PM, his 'M.C.' "
                    "cufflink got stuck in the door latch with drops of the drink on it."
                ),
                "authoritative_timeline": [
                    {"time": "8:30 PM", "event": "Emily argues with Robert about family money plans."},
                    {"time": "9:15 PM", "event": "Daniel sends an angry message after his loan is refused."},
                    {"time": "9:31 PM", "event": "Michael leaves the Main Gate to fake his exit."},
                    {"time": "9:45 PM", "event": "Sarah brings a fresh, safe drink to Robert."},
                    {"time": "10:14 PM", "event": "Michael comes back through the East Gate with code #02."},
                    {"time": "10:16 PM", "event": "Sarah hears the East Gate bell in the kitchen."},
                    {"time": "10:20–10:34 PM", "event": "Daniel talks on his phone in the garden."},
                    {"time": "10:25 PM", "event": "Michael argues with Robert and drugs his drink."},
                    {"time": "10:42 PM", "event": "Michael loses his 'M.C.' cufflink at the side door and leaves."},
                    {"time": "11:15 PM", "event": "Sarah finds Robert in the study."},
                ],
            },
        },
        "hi": {
            "title": "हवेली का रहस्य",
            "location": "विल्सन हाउस, ब्लैक्वुड रिज",
            "time_period": "बारिश वाली रात",
            "briefing": (
                "अमीर कारोबारी रॉबर्ट विल्सन रात 11:15 बजे अपने स्टडी रूम में मृत मिले। "
                "उस शाम घर में चार लोग मौजूद थे।\n\n"
                "उनकी पत्नी Emily का कहना है कि वह अपने कमरे में किताब पढ़ रही थीं। "
                "उनके बेटे Daniel का कहना है कि वह बाहर बगीचे में था। "
                "उनके बिजनेस पार्टनर Michael का दावा है कि वह रात 9:30 बजे घर से जा चुके थे। "
                "हाउसकीपर Sarah रसोई में काम कर रही थीं।\n\n"
                "लेकिन सुरक्षा कैमरे का रिकॉर्ड एक व्यक्ति की बात से मेल नहीं खाता। "
                "आपका काम: कमरों की जांच करें, सबसे सवाल पूछें, सबूत इकट्ठा करें और असली दोषी का पता लगाएं।"
            ),
            "incident_summary": "रॉबर्ट विल्सन की मौत रात 10:15 से 10:45 के बीच उनके स्टडी रूम में हुई। पता लगाएं किसने, क्यों किया और सबूतों से साबित करें।",
            "victim_profile": {
                "name": "Robert Wilson",
                "occupation": "कंपनी मालिक",
                "details": "वह एक बड़ी कंपनी चलाते थे और अगली सुबह एक पार्टनर को हटाने वाले थे।",
                "time_of_death_window": "रात 10:15 – 10:45",
            },
            "objectives": [
                "स्टडी रूम और बगीचे में सबूत खोजें।",
                "Emily, Daniel, Michael और Sarah से पूछें कि वे कहाँ थे।",
                "सबूत दिखाकर पता लगाएं किसने जल्दी जाने का झूठ बोला।",
                "एविडेंस बोर्ड पर सबूतों और मकसद को जोड़ें।",
                "समयरेखा बनाएं और अपना अंतिम आरोप जमा करें।",
            ],
            "suspects": {
                "suspect_emily": {
                    "occupation": "आर्ट कलेक्टर",
                    "relationship_to_victim": "पत्नी",
                    "personality": "शांत लेकिन सवालों पर सावधान",
                    "background": "रॉबर्ट से 18 साल पहले शादी हुई। रिश्ता ठीक नहीं था, इसलिए इस हफ्ते वकील से बात की थी।",
                    "alibi_public": "कहती हैं कि रात 9:45 से ऊपर अपने कमरे में पढ़ रही थीं।",
                },
                "suspect_daniel": {
                    "occupation": "जूनियर आर्किटेक्ट",
                    "relationship_to_victim": "बेटा",
                    "personality": "घबराया हुआ और जल्दी गुस्सा होने वाला",
                    "background": "उस पर काफी कर्ज है। उसने पिता से पैसे मांगे थे पर उन्होंने मना कर दिया।",
                    "alibi_public": "कहता है कि रात 10:00 से 11:00 तक बगीचे में टहल रहा था।",
                },
                "suspect_michael": {
                    "occupation": "बिजनेस पार्टनर",
                    "relationship_to_victim": "बिजनेस पार्टनर",
                    "personality": "आत्मविश्वासी लेकिन बातें छिपाने वाला",
                    "background": "रॉबर्ट के साथ कंपनी चलाता था। रॉबर्ट को पता चला कि Michael चुपके से पैसे निकाल रहा था।",
                    "alibi_public": "कहता है कि वह रात 9:30 बजे घर से चला गया था।",
                },
                "suspect_sarah": {
                    "occupation": "हाउसकीपर",
                    "relationship_to_victim": "हाउसकीपर",
                    "personality": "शांत, ईमानदार और हर छोटी बात देखने वाली",
                    "background": "15 साल से इस घर में काम कर रही हैं और सब रिकॉर्ड साफ रखती हैं।",
                    "alibi_public": "कहती हैं कि रात 11:00 बजे तक रसोई में काम कर रही थीं।",
                },
            },
            "evidence": {
                "ev_security_log": {
                    "title": "सुरक्षा कैमरा और गेट लॉग",
                    "description": "पूर्वी गेट के लॉग में दिखा कि Michael का स्पेयर कोड रात 10:14 बजे अंदर आया और 10:43 बजे बाहर गया।",
                    "location_label": "गेट सुरक्षा पैनल",
                },
                "ev_termination_letter": {
                    "title": "नौकरी से हटाने का पत्र",
                    "description": "एक बिना साइन वाला पत्र, जिसमें रॉबर्ट अगली सुबह 9:00 बजे Michael को निकालने वाले थे।",
                    "location_label": "स्टडी डेस्क",
                },
                "ev_cufflink": {
                    "title": "चांदी का कफलिंक ('M.C.')",
                    "description": "स्टडी के दरवाजे के कुंडे में फंसा 'M.C.' वाला कफलिंक, जिस पर नशीली शराब की बूंदें थीं।",
                    "location_label": "स्टडी का साइड दरवाजा",
                },
                "ev_audit_ledger": {
                    "title": "गुप्त पैसों का रिकॉर्ड",
                    "description": "एक छिपा पन्ना दिखाता है कि Michael ने $2.8M किसी निजी खाते में भेजे।",
                    "location_label": "दीवार की तिजोरी",
                },
                "ev_whiskey_glass": {
                    "title": "नशीली व्हिस्की का गिलास",
                    "description": "लैब रिपोर्ट: रात 9:45 के बाद स्टडी के गिलास में तेज नींद की दवा मिलाई गई थी।",
                    "location_label": "स्टडी की छोटी मेज",
                },
                "ev_daniel_phone": {
                    "title": "Daniel का फोन रिकॉर्ड",
                    "description": "दिखाता है कि Daniel रात 10:20 से 10:34 तक बगीचे में फोन पर बात कर रहा था।",
                    "location_label": "बगीचे की बेंच",
                },
                "ev_emily_messages": {
                    "title": "Emily के निजी मैसेज",
                    "description": "अपनी वकील के साथ तलाक और आर्ट फाउंडेशन बचाने की बात, नुकसान पहुंचाने का कोई जिक्र नहीं।",
                    "location_label": "ऊपरी मंजिल का टैबलेट",
                },
                "ev_witness_sarah": {
                    "title": "Sarah का लिखित बयान",
                    "description": "Sarah कहती हैं कि रात 9:45 पर ड्रिंक सुरक्षित थी और 10:16 पर पूर्वी गेट की घंटी बजी थी।",
                    "location_label": "रसोई की डायरी",
                },
            },
            "scenes": {
                "scene_mansion_study": {
                    "title": "स्टडी रूम",
                    "description": "ऊंची खिड़की पर बारिश गिर रही है। लैंप की रोशनी में रॉबर्ट की मेज रखी है।",
                    "hotspots": {
                        "hs_desk": {"label": "स्टडी डेस्क", "description": "लैंप के नीचे बिखरे कागज।"},
                        "hs_decanter": {"label": "व्हिस्की गिलास", "description": "साइड टेबल पर बोतल और गिलास।"},
                        "hs_latch": {"label": "दरवाजे का कुंडा", "description": "ताले के पास कुछ चमक रहा है।"},
                        "hs_safe": {"label": "दीवार की तिजोरी", "description": "पेंटिंग के पीछे आधी खुली तिजोरी।"},
                    },
                },
                "scene_mansion_grounds": {
                    "title": "पूर्वी गेट और बगीचा",
                    "description": "बाहर कोहरे में लोहे का पूर्वी गेट और गीला कांचघर दिखता है।",
                    "hotspots": {
                        "hs_keypad": {"label": "गेट कीपैड", "description": "आने-जाने का समय दर्ज करने वाला पैनल।"},
                        "hs_bench": {"label": "बगीचे की बेंच", "description": "गमले के पास पड़ी फोन पर्ची।"},
                        "hs_pantry": {"label": "रसोई की खिड़की", "description": "खिड़की पर रखी Sarah की साफ डायरी।"},
                    },
                },
            },
            "hints": {
                1: "सबके घर से जाने के समय को गेट लॉग से मिलाकर देखें।",
                2: "एक व्यक्ति की बात रात 10:14 के पूर्वी गेट कोड से मेल नहीं खाती। साइड दरवाजा और तिजोरी भी देखें।",
                3: "Michael के 9:30 वाले दावे की तुलना 10:14 के गेट कोड #02 से करें, फिर 'M.C.' कफलिंक और हटाने का पत्र देखें।",
            },
            "contradictions": {
                "contr_michael_alibi": {
                    "title": "गलत जाने का समय",
                    "statement_excerpt": "मैं रात 9:30 बजे ही घर से निकल गया था।",
                    "explanation": "Michael का स्पेयर कोड #02 रात 10:14 पर अंदर आया और 10:43 पर बाहर गया।",
                    "evidence_title": "सुरक्षा कैमरा और गेट लॉग",
                },
                "contr_michael_decanter": {
                    "title": "ड्रिंक के पास मिला कफलिंक",
                    "statement_excerpt": "मैंने स्टडी के गिलास या दरवाजे को नहीं छुआ।",
                    "explanation": "दरवाजे पर फंसा 'M.C.' कफलिंक नशीली व्हिस्की की बूंदों से सना था।",
                    "evidence_title": "चांदी का कफलिंक ('M.C.')",
                },
            },
            "solution": {
                "motive": "Michael चाहता था कि रॉबर्ट उसे काम से न निकालें और $2.84M की गड़बड़ी सामने न आए।",
                "explanation": (
                    "Michael रात 9:31 बजे मेन गेट से बाहर निकला ताकि लगे वह घर चला गया। फिर 10:14 बजे "
                    "वह स्पेयर कोड (#02) से पूर्वी गेट के रास्ते वापस आया। रॉबर्ट ने $2.84M की हेराफेरी पकड़ ली थी "
                    "और सुबह 9:00 बजे उसे हटाने वाले थे। बहस के दौरान Michael ने ड्रिंक में तेज नींद की दवा मिला दी। "
                    "भागते समय 10:42 बजे उसका 'M.C.' कफलिंक दरवाजे के कुंडे में फंस गया, जिस पर उसी ड्रिंक के निशान थे।"
                ),
                "authoritative_timeline": [
                    {"time": "रात 8:30", "event": "Emily की रॉबर्ट से पैसों की योजना पर बहस हुई।"},
                    {"time": "रात 9:15", "event": "लोन मना होने पर Daniel ने गुस्से भरा संदेश भेजा।"},
                    {"time": "रात 9:31", "event": "Michael ने झूठा दिखावा करने के लिए मेन गेट से कार निकाली।"},
                    {"time": "रात 9:45", "event": "Sarah ने रॉबर्ट को साफ और सुरक्षित ड्रिंक दी।"},
                    {"time": "रात 10:14", "event": "Michael कोड #02 से पूर्वी गेट से वापस आया।"},
                    {"time": "रात 10:16", "event": "Sarah ने रसोई में पूर्वी गेट की घंटी सुनी।"},
                    {"time": "रात 10:20–10:34", "event": "Daniel बगीचे में फोन पर बात कर रहा था।"},
                    {"time": "रात 10:25", "event": "Michael ने रॉबर्ट से बहस की और ड्रिंक में दवा मिलाई।"},
                    {"time": "रात 10:42", "event": "Michael का 'M.C.' कफलिंक दरवाजे पर गिर गया और वह भाग गया।"},
                    {"time": "रात 11:15", "event": "Sarah ने रॉबर्ट को स्टडी रूम में बेसुध पाया।"},
                ],
            },
        },
        "kn": {
            "title": "ಮನೆಯ ರಹಸ್ಯ",
            "location": "ವಿಲ್ಸನ್ ಹೌಸ್, ಬ್ಲ್ಯಾಕ್‌ವುಡ್ ರಿಡ್ಜ್",
            "time_period": "ಮಳೆಯ ರಾತ್ರಿ",
            "briefing": (
                "ಶ್ರೀಮಂತ ಉದ್ಯಮಿ ರಾಬರ್ಟ್ ವಿಲ್ಸನ್ ರಾತ್ರಿ 11:15 ಕ್ಕೆ ತಮ್ಮ ಸ್ಟಡಿ ಕೋಣೆಯಲ್ಲಿ ಶವವಾಗಿ ಪತ್ತೆಯಾದರು. "
                "ಆ ಸಂಜೆ ಮನೆಯಲ್ಲಿ ನಾಲ್ಕು ಜನರು ಇದ್ದರು.\n\n"
                "ಅವರ ಪತ್ನಿ Emily ತಮ್ಮ ಕೋಣೆಯಲ್ಲಿ ಓದುತ್ತಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾರೆ. "
                "ಮಗ Daniel ಹೊರಗೆ ತೋಟದಲ್ಲಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾನೆ. "
                "ವ್ಯಾಪಾರ ಪಾಲುದಾರ Michael ರಾತ್ರಿ 9:30 ಕ್ಕೆ ಮನೆ ಬಿಟ್ಟು ಹೋದೆ ಎಂದು ಹೇಳುತ್ತಾನೆ. "
                "ಮನೆಕೆಲಸದಾಕೆ Sarah ಅಡುಗೆಮನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರು.\n\n"
                "ಆದರೆ ಭದ್ರತಾ ಕ್ಯಾಮೆರಾ ದಾಖಲೆ ಒಬ್ಬರ ಮಾತಿನೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತಿಲ್ಲ. "
                "ನಿಮ್ಮ ಕೆಲಸ: ಕೋಣೆಗಳನ್ನು ಹುಡುಕಿ, ಎಲ್ಲರನ್ನೂ ಪ್ರಶ್ನಿಸಿ, ಸಾಕ್ಷ್ಯ ಸಂಗ್ರಹಿಸಿ ನಿಜವಾದ ಅಪರಾಧಿಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ."
            ),
            "incident_summary": "ರಾಬರ್ಟ್ ವಿಲ್ಸನ್ ರಾತ್ರಿ 10:15 ರಿಂದ 10:45 ರ ನಡುವೆ ತಮ್ಮ ಸ್ಟಡಿ ಕೋಣೆಯಲ್ಲಿ ಮೃತಪಟ್ಟರು. ಯಾರು, ಏಕೆ ಮಾಡಿದರು ಎಂದು ಸಾಕ್ಷ್ಯದಿಂದ ಸಾಬೀತುಪಡಿಸಿ.",
            "victim_profile": {
                "name": "Robert Wilson",
                "occupation": "ಕಂಪನಿ ಮಾಲೀಕ",
                "details": "ಅವರು ದೊಡ್ಡ ಕಂಪನಿ ನಡೆಸುತ್ತಿದ್ದರು ಮತ್ತು ಮರುದಿನ ಬೆಳಿಗ್ಗೆ ಪಾಲುದಾರನನ್ನು ತೆಗೆದುಹಾಕಲು ಸಿದ್ಧರಾಗಿದ್ದರು.",
                "time_of_death_window": "ರಾತ್ರಿ 10:15 – 10:45",
            },
            "objectives": [
                "ಸ್ಟಡಿ ಕೋಣೆ ಮತ್ತು ತೋಟದಲ್ಲಿ ಸಾಕ್ಷ್ಯಗಳನ್ನು ಹುಡುಕಿ.",
                "Emily, Daniel, Michael ಮತ್ತು Sarah ಎಲ್ಲಿದ್ದರು ಎಂದು ಕೇಳಿ.",
                "ಸಾಕ್ಷ್ಯ ತೋರಿಸಿ ಬೇಗ ಹೋದ ಬಗ್ಗೆ ಸುಳ್ಳು ಹೇಳಿದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ.",
                "ಎವಿಡೆನ್ಸ್ ಬೋರ್ಡ್‌ನಲ್ಲಿ ಸಾಕ್ಷ್ಯಗಳು ಮತ್ತು ಕಾರಣವನ್ನು ಜೋಡಿಸಿ.",
                "ಕಾಲಾನುಕ್ರಮ ರಚಿಸಿ ನಿಮ್ಮ ಅಂತಿಮ ಆರೋಪ ಸಲ್ಲಿಸಿ.",
            ],
            "suspects": {
                "suspect_emily": {
                    "occupation": "ಕಲಾ ಸಂಗ್ರಾಹಕಿ",
                    "relationship_to_victim": "ಪತ್ನಿ",
                    "personality": "ಶಾಂತವಾದರೂ ಪ್ರಶ್ನೆಗಳಿಗೆ ಜಾಗರೂಕರು",
                    "background": "ರಾಬರ್ಟ್ ಅವರೊಂದಿಗೆ 18 ವರ್ಷಗಳಿಂದ ಮದುವೆಯಾಗಿದ್ದಾರೆ. ಈ ವಾರ ವಕೀಲರೊಂದಿಗೆ ಮಾತನಾಡಿದ್ದರು.",
                    "alibi_public": "ರಾತ್ರಿ 9:45 ರಿಂದ ತಮ್ಮ ಕೋಣೆಯಲ್ಲಿ ಓದುತ್ತಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾರೆ.",
                },
                "suspect_daniel": {
                    "occupation": "ಕಿರಿಯ ವಾಸ್ತುಶಿಲ್ಪಿ",
                    "relationship_to_victim": "ಮಗ",
                    "personality": "ಆತಂಕದಿಂದ ಮತ್ತು ಬೇಗ ಕೋಪಗೊಳ್ಳುವ ಸ್ವಭಾವ",
                    "background": "ಅವನಿಗೆ ತುಂಬಾ ಸಾಲವಿದೆ. ತಂದೆಯ ಬಳಿ ಹಣ ಕೇಳಿದಾಗ ಅವರು ನಿರಾಕರಿಸಿದರು.",
                    "alibi_public": "ರಾತ್ರಿ 10:00 ರಿಂದ 11:00 ರವರೆಗೆ ತೋಟದಲ್ಲಿ ನಡೆಯುತ್ತಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾನೆ.",
                },
                "suspect_michael": {
                    "occupation": "ವ್ಯಾಪಾರ ಪಾಲುದಾರ",
                    "relationship_to_victim": "ವ್ಯಾಪಾರ ಪಾಲುದಾರ",
                    "personality": "ಆತ್ಮವಿಶ್ವಾಸವಿದ್ದರೂ ರಹಸ್ಯ ಕಾಪಾಡುವ ಸ್ವಭಾವ",
                    "background": "ರಾಬರ್ಟ್ ಜೊತೆ ಕಂಪನಿ ನಡೆಸುತ್ತಿದ್ದನು. Michael ರಹಸ್ಯವಾಗಿ ಹಣ ವರ್ಗಾಯಿಸಿದ್ದು ರಾಬರ್ಟ್‌ಗೆ ತಿಳಿದಿತ್ತು.",
                    "alibi_public": "ರಾತ್ರಿ 9:30 ಕ್ಕೆ ಮನೆಯಿಂದ ಮನೆಗೆ ಹೊರಟೆ ಎಂದು ಹೇಳುತ್ತಾನೆ.",
                },
                "suspect_sarah": {
                    "occupation": "ಮನೆಕೆಲಸದಾಕೆ",
                    "relationship_to_victim": "ಮನೆಕೆಲಸದಾಕೆ",
                    "personality": "ಶಾಂತ, ಪ್ರಾಮಾಣಿಕ ಮತ್ತು ಸಣ್ಣ ವಿಷಯಗಳನ್ನು ಗಮನಿಸುವವರು",
                    "background": "15 ವರ್ಷಗಳಿಂದ ಮನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದು ಎಲ್ಲ ದಾಖಲೆಗಳನ್ನು ಚೆನ್ನಾಗಿ ಇಡುತ್ತಾರೆ.",
                    "alibi_public": "ರಾತ್ರಿ 11:00 ರವರೆಗೆ ಅಡುಗೆಮನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾರೆ.",
                },
            },
            "evidence": {
                "ev_security_log": {
                    "title": "ಭದ್ರತಾ ಕ್ಯಾಮೆರಾ ಮತ್ತು ಗೇಟ್ ದಾಖಲೆ",
                    "description": "ಪೂರ್ವ ಗೇಟ್ ದಾಖಲೆಯಲ್ಲಿ Michael ಅವರ ಹೆಚ್ಚುವರಿ ಕೋಡ್ ರಾತ್ರಿ 10:14 ಕ್ಕೆ ಒಳಗೆ ಬಂದು 10:43 ಕ್ಕೆ ಹೊರಗೆ ಹೋಗಿದೆ.",
                    "location_label": "ಗೇಟ್ ಭದ್ರತಾ ಪ್ಯಾನೆಲ್",
                },
                "ev_termination_letter": {
                    "title": "ಕೆಲಸದಿಂದ ತೆಗೆಯುವ ಪತ್ರ",
                    "description": "ಮರುದಿನ ಬೆಳಿಗ್ಗೆ 9:00 ಕ್ಕೆ Michael ಅವರನ್ನು ತೆಗೆದುಹಾಕಲು ರಾಬರ್ಟ್ ಸಿದ್ಧಪಡಿಸಿದ ಪತ್ರ.",
                    "location_label": "ಸ್ಟಡಿ ಮೇಜು",
                },
                "ev_cufflink": {
                    "title": "ಬೆಳ್ಳಿಯ ಕಫ್‌ಲಿಂಕ್ ('M.C.')",
                    "description": "ಬಾಗಿಲ ಚಿಲಕದಲ್ಲಿ ಸಿಕ್ಕಿಕೊಂಡ 'M.C.' ಕಫ್‌ಲಿಂಕ್. ಇದರ ಮೇಲೆ ನಿದ್ರೆ ಮದ್ದು ಬೆರೆಸಿದ ಪಾನೀಯದ ಹನಿಗಳಿದ್ದವು.",
                    "location_label": "ಸ್ಟಡಿ ಬದಿ ಬಾಗಿಲು",
                },
                "ev_audit_ledger": {
                    "title": "ರಹಸ್ಯ ಹಣದ ದಾಖಲೆ",
                    "description": "Michael ಅವರು $2.8M ಹಣವನ್ನು ಖಾಸಗಿ ಖಾತೆಗೆ ಕಳುಹಿಸಿದ್ದನ್ನು ತೋರಿಸುವ ಪುಟ.",
                    "location_label": "ಗೋಡೆಯ ಸೇಫ್",
                },
                "ev_whiskey_glass": {
                    "title": "ಮದ್ದು ಬೆರೆಸಿದ ವಿಸ್ಕಿ ಗ್ಲಾಸ್",
                    "description": "ಲ್ಯಾಬ್ ವರದಿ: ರಾತ್ರಿ 9:45 ರ ನಂತರ ಪಾನೀಯದಲ್ಲಿ ಬಲವಾದ ನಿದ್ರೆ ಮದ್ದು ಬೆರೆಸಲಾಗಿದೆ.",
                    "location_label": "ಸ್ಟಡಿ ಪಕ್ಕದ ಮೇಜು",
                },
                "ev_daniel_phone": {
                    "title": "Daniel ಅವರ ಫೋನ್ ದಾಖಲೆ",
                    "description": "ರಾತ್ರಿ 10:20 ರಿಂದ 10:34 ರವರೆಗೆ Daniel ತೋಟದಲ್ಲಿ ಫೋನ್ ಕರೆಯಲ್ಲಿ ಇದ್ದರು ಎಂದು ತೋರಿಸುತ್ತದೆ.",
                    "location_label": "ತೋಟದ ಬೆಂಚ್",
                },
                "ev_emily_messages": {
                    "title": "Emily ಅವರ ಖಾಸಗಿ ಸಂದೇಶಗಳು",
                    "description": "ವಕೀಲರೊಂದಿಗೆ ವಿಚ್ಛೇದನ ಮತ್ತು ಕಲಾ ಸಂಸ್ಥೆ ಉಳಿಸುವ ಬಗ್ಗೆ ಮಾತ್ರ ಮಾತು. ಯಾರಿಗೂ ಹಾನಿ ಮಾಡುವ ಮಾತಿಲ್ಲ.",
                    "location_label": "ಮೇಲಿನ ಮಹಡಿಯ ಟ್ಯಾಬ್ಲೆಟ್",
                },
                "ev_witness_sarah": {
                    "title": "Sarah ಅವರ ಲಿಖಿತ ಹೇಳಿಕೆ",
                    "description": "ರಾತ್ರಿ 9:45 ಕ್ಕೆ ಪಾನೀಯ ಸುರಕ್ಷಿತವಾಗಿತ್ತು ಮತ್ತು 10:16 ಕ್ಕೆ ಪೂರ್ವ ಗೇಟ್ ಗಂಟೆ ಹೊಡೆಯಿತು ಎಂದಿದ್ದಾರೆ.",
                    "location_label": "ಅಡುಗೆಮನೆ ಡೈರಿ",
                },
            },
            "scenes": {
                "scene_mansion_study": {
                    "title": "ಸ್ಟಡಿ ಕೋಣೆ",
                    "description": "ಎತ್ತರದ ಕಿಟಕಿಯ ಮೇಲೆ ಮಳೆ ಬೀಳುತ್ತಿದೆ. ದೀಪದ ಕೆಳಗೆ ರಾಬರ್ಟ್ ಅವರ ಮೇಜು ಇದೆ.",
                    "hotspots": {
                        "hs_desk": {"label": "ಸ್ಟಡಿ ಮೇಜು", "description": "ದೀಪದ ಕೆಳಗೆ ಇರುವ ಕಾಗದಗಳು."},
                        "hs_decanter": {"label": "ವಿಸ್ಕಿ ಗ್ಲಾಸ್", "description": "ಪಕ್ಕದ ಮೇಜಿನ ಮೇಲೆ ಬಾಟಲಿ ಮತ್ತು ಗ್ಲಾಸ್."},
                        "hs_latch": {"label": "ಬಾಗಿಲ ಚಿಲಕ", "description": "ಚಿಲಕದ ಬಳಿ ಏನೋ ಹೊಳೆಯುತ್ತಿದೆ."},
                        "hs_safe": {"label": "ಗೋಡೆಯ ಸೇಫ್", "description": "ಚಿತ್ರದ ಹಿಂದೆ ಸ್ವಲ್ಪ ತೆರೆದಿರುವ ಸೇಫ್."},
                    },
                },
                "scene_mansion_grounds": {
                    "title": "ಪೂರ್ವ ಗೇಟ್ ಮತ್ತು ತೋಟ",
                    "description": "ಹೊರಗೆ ಮಂಜಿನಲ್ಲಿ ಕಬ್ಬಿಣದ ಪೂರ್ವ ಗೇಟ್ ಮತ್ತು ತೋಟದ ಗಾಜಿನ ಮನೆ ಕಾಣಿಸುತ್ತದೆ.",
                    "hotspots": {
                        "hs_keypad": {"label": "ಗೇಟ್ ಕೀಪ್ಯಾಡ್", "description": "ಒಳಗೆ ಬರುವ ಸಮಯ ದಾಖಲಿಸುವ ಪೆಟ್ಟಿಗೆ."},
                        "hs_bench": {"label": "ತೋಟದ ಬೆಂಚ್", "description": "ಹೂವಿನ ಕುಂಡದ ಬಳಿ ಇರುವ ಫೋನ್ ಚೀಟಿ."},
                        "hs_pantry": {"label": "ಅಡುಗೆಮನೆ ಕಿಟಕಿ", "description": "ಕಿಟಕಿಯ ಮೇಲೆ ಇರುವ Sarah ಅವರ ಡೈರಿ."},
                    },
                },
            },
            "hints": {
                1: "ಎಲ್ಲರೂ ಮನೆ ಬಿಟ್ಟ ಸಮಯವನ್ನು ಗೇಟ್ ದಾಖಲೆಯೊಂದಿಗೆ ಹೋಲಿಸಿ ನೋಡಿ.",
                2: "ಒಬ್ಬರ ಮಾತು ರಾತ್ರಿ 10:14 ರ ಪೂರ್ವ ಗೇಟ್ ಕೋಡ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತಿಲ್ಲ. ಬದಿ ಬಾಗಿಲು ಮತ್ತು ಸೇಫ್ ಕೂಡ ನೋಡಿ.",
                3: "Michael ಅವರ 9:30 ರ ಮಾತನ್ನು 10:14 ರ ಕೋಡ್ #02 ಜೊತೆ ಹೋಲಿಸಿ, ನಂತರ 'M.C.' ಕಫ್‌ಲಿಂಕ್ ಮತ್ತು ಪತ್ರ ನೋಡಿ.",
            },
            "contradictions": {
                "contr_michael_alibi": {
                    "title": "ತಪ್ಪು ನಿರ್ಗಮನ ಸಮಯ",
                    "statement_excerpt": "ನಾನು ರಾತ್ರಿ 9:30 ಕ್ಕೇ ಮನೆ ಬಿಟ್ಟು ಹೊರಟಿದ್ದೆ.",
                    "explanation": "Michael ಅವರ ಕೋಡ್ #02 ರಾತ್ರಿ 10:14 ಕ್ಕೆ ಒಳಗೆ ಬಂದು 10:43 ಕ್ಕೆ ಹೊರಗೆ ಹೋಗಿದೆ.",
                    "evidence_title": "ಭದ್ರತಾ ಕ್ಯಾಮೆರಾ ಮತ್ತು ಗೇಟ್ ದಾಖಲೆ",
                },
                "contr_michael_decanter": {
                    "title": "ಪಾನೀಯದ ಬಳಿ ಸಿಕ್ಕ ಕಫ್‌ಲಿಂಕ್",
                    "statement_excerpt": "ನಾನು ಸ್ಟಡಿ ಗ್ಲಾಸ್ ಅಥವಾ ಬಾಗಿಲನ್ನು ಮುಟ್ಟಿಲ್ಲ.",
                    "explanation": "ಬಾಗಿಲ ಚಿಲಕದಲ್ಲಿ ಸಿಕ್ಕ 'M.C.' ಕಫ್‌ಲಿಂಕ್‌ನಲ್ಲಿ ಮದ್ದು ಬೆರೆಸಿದ ವಿಸ್ಕಿ ಹನಿಗಳಿದ್ದವು.",
                    "evidence_title": "ಬೆಳ್ಳಿಯ ಕಫ್‌ಲಿಂಕ್ ('M.C.')",
                },
            },
            "solution": {
                "motive": "ರಾಬರ್ಟ್ ತನ್ನನ್ನು ಕೆಲಸದಿಂದ ತೆಗೆದು $2.84M ಹಣದ ಗೋಲ್‌ಮಾಲ್ ಬಯಲು ಮಾಡುವುದನ್ನು ತಡೆಯಲು.",
                "explanation": (
                    "ಮನೆಗೆ ಹೋದಂತೆ ತೋರಿಸಲು Michael ರಾತ್ರಿ 9:31 ಕ್ಕೆ ಮುಖ್ಯ ಗೇಟ್‌ನಿಂದ ಹೊರಟನು. ಆದರೆ 10:14 ಕ್ಕೆ "
                    "ಹೆಚ್ಚುವರಿ ಕೋಡ್ (#02) ಬಳಸಿ ಪೂರ್ವ ಗೇಟ್‌ನಿಂದ ಮರಳಿದನು. ರಾಬರ್ಟ್ $2.84M ಹಣದ ಕೊರತೆಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ "
                    "ಮರುದಿನ ಬೆಳಿಗ್ಗೆ 9:00 ಕ್ಕೆ ಅವನನ್ನು ತೆಗೆದುಹಾಕಲಿದ್ದರು. ವಾಗ್ವಾದದ ಸಮಯದಲ್ಲಿ Michael ಪಾನೀಯದಲ್ಲಿ "
                    "ನಿದ್ರೆ ಮದ್ದು ಬೆರೆಸಿದನು. ಓಡುವಾಗ 10:42 ಕ್ಕೆ ಅವನ 'M.C.' ಕಫ್‌ಲಿಂಕ್ ಬಾಗಿಲ ಚಿಲಕದಲ್ಲಿ ಸಿಕ್ಕಿಹಾಕಿಕೊಂಡಿತು."
                ),
                "authoritative_timeline": [
                    {"time": "ರಾತ್ರಿ 8:30", "event": "Emily ಮತ್ತು ರಾಬರ್ಟ್ ನಡುವೆ ಹಣಕಾಸಿನ ವಿಷಯದಲ್ಲಿ ವಾಗ್ವಾದ."},
                    {"time": "ರಾತ್ರಿ 9:15", "event": "ಸಾಲ ಸಿಗದ ಕಾರಣ Daniel ಕೋಪದ ಸಂದೇಶ ಕಳುಹಿಸಿದನು."},
                    {"time": "ರಾತ್ರಿ 9:31", "event": "Michael ಮನೆ ಬಿಟ್ಟಂತೆ ನಟಿಸಿ ಮುಖ್ಯ ಗೇಟ್‌ನಿಂದ ಹೊರಟನು."},
                    {"time": "ರಾತ್ರಿ 9:45", "event": "Sarah ರಾಬರ್ಟ್‌ಗೆ ಸುರಕ್ಷಿತವಾದ ಹೊಸ ಪಾನೀಯ ನೀಡಿದರು."},
                    {"time": "ರಾತ್ರಿ 10:14", "event": "Michael ಕೋಡ್ #02 ಬಳಸಿ ಪೂರ್ವ ಗೇಟ್‌ನಿಂದ ಒಳಗೆ ಬಂದನು."},
                    {"time": "ರಾತ್ರಿ 10:16", "event": "Sarah ಅಡುಗೆಮನೆಯಲ್ಲಿ ಪೂರ್ವ ಗೇಟ್ ಗಂಟೆ ಕೇಳಿದರು."},
                    {"time": "ರಾತ್ರಿ 10:20–10:34", "event": "Daniel ತೋಟದಲ್ಲಿ ಫೋನ್ ಕರೆಯಲ್ಲಿದ್ದನು."},
                    {"time": "ರಾತ್ರಿ 10:25", "event": "Michael ವಾಗ್ವಾದ ಮಾಡಿ ಪಾನೀಯದಲ್ಲಿ ಮದ್ದು ಬೆರೆಸಿದನು."},
                    {"time": "ರಾತ್ರಿ 10:42", "event": "Michael ತನ್ನ 'M.C.' ಕಫ್‌ಲಿಂಕ್ ಕಳೆದುಕೊಂಡು ಹೊರಟನು."},
                    {"time": "ರಾತ್ರಿ 11:15", "event": "Sarah ಸ್ಟಡಿ ಕೋಣೆಯಲ್ಲಿ ರಾಬರ್ಟ್ ಅವರನ್ನು ಕಂಡರು."},
                ],
            },
        },
    },
    "case_crimson_diamond": {
        "en": {
            "title": "The Missing Red Diamond",
            "location": "Aurelia Museum, Vault Room",
            "time_period": "Party Night",
            "briefing": (
                "During a short 9-minute power cut at the museum party, the famous Crimson Star diamond vanished. "
                "Only three staff members could turn off the alarm.\n\n"
                "Curator Nora was giving a speech on stage. Engineer Victor says he was fixing power in the basement. "
                "Guard Maya watched the North hallway.\n\n"
                "Your mission: check the vault clues, question all three people, and catch the inside thief."
            ),
            "incident_summary": "The diamond disappeared between 8:42 PM and 8:51 PM. Find who took it and prove it.",
            "victim_profile": {
                "name": "Aurelia Museum",
                "occupation": "City Museum",
                "details": "The diamond is worth $42 million.",
                "time_of_death_window": "8:42 PM – 8:51 PM",
            },
            "objectives": [
                "Search the vault console and glass case for clues.",
                "Question Nora, Victor, and Maya.",
                "Find who turned off the alarm and submit your answer.",
            ],
            "suspects": {
                "suspect_nora": {
                    "occupation": "Head Curator",
                    "relationship_to_victim": "Show Lead",
                    "personality": "Warm and worried about the museum",
                    "background": "Set up the diamond show.",
                    "alibi_public": "Says she was on stage talking to 200 guests.",
                },
                "suspect_victor": {
                    "occupation": "Security Engineer",
                    "relationship_to_victim": "System Manager",
                    "personality": "Quiet and avoids badge questions",
                    "background": "Built the alarm loop. He is late on a $480,000 house loan.",
                    "alibi_public": "Says he was in the basement fixing power switches.",
                },
                "suspect_maya": {
                    "occupation": "Security Guard",
                    "relationship_to_victim": "On-Duty Guard",
                    "personality": "Alert and direct",
                    "background": "Guarded the North hallway during the power cut.",
                    "alibi_public": "Says she watched the exit doors and saw Victor leave fast at 8:49 PM.",
                },
            },
            "evidence": {
                "ev_vault_badge": {
                    "title": "Alarm Override Log",
                    "description": "Victor's badge VH-09 turned off the diamond case alarm at 8:44 PM.",
                    "location_label": "Vault Console",
                },
                "ev_velvet_thread": {
                    "title": "Blue Velvet Thread",
                    "description": "A blue thread from an engineer's tool pouch stuck in the glass case hinge.",
                    "location_label": "Glass Case Hinge",
                },
                "ev_foreclosure": {
                    "title": "House Loan Warning",
                    "description": "A final bill asking Victor Hale to pay $480,000 in 10 days.",
                    "location_label": "Engineer Locker",
                },
                "ev_rotunda_clip": {
                    "title": "Stage Speech Video",
                    "description": "Shows Nora stayed on stage the whole time from 8:38 PM to 8:53 PM.",
                    "location_label": "Media Desk",
                },
                "ev_guard_log": {
                    "title": "Maya's Radio Note",
                    "description": "Notes that Victor walked out of the Vault hall with a black tool bag at 8:49 PM.",
                    "location_label": "North Desk",
                },
            },
            "scenes": {
                "scene_museum_vault": {
                    "title": "The Vault Gallery",
                    "description": "Dim lights shine over the empty diamond glass case.",
                    "hotspots": {
                        "hs_plinth": {"label": "Empty Diamond Case", "description": "Look closely at the hinge."},
                        "hs_terminal": {"label": "Alarm Console", "description": "Shows which badge turned off the alarm."},
                        "hs_locker": {"label": "Engineer Locker", "description": "Check inside for personal papers."},
                        "hs_guard": {"label": "Guard Radio Log", "description": "Notes written during the power cut."},
                    },
                }
            },
            "hints": {
                1: "Check whose badge turned off the alarm during the power cut.",
                2: "Compare the badge log and blue thread with Victor's locker papers.",
                3: "Victor said he was in the basement, but his badge VH-09 opened the case upstairs.",
            },
            "contradictions": {
                "contr_victor_basement": {
                    "title": "Badge Used Upstairs",
                    "statement_excerpt": "I was in the basement fixing power the whole time.",
                    "explanation": "Badge VH-09 turned off the diamond case alarm upstairs at 8:44 PM.",
                    "evidence_title": "Alarm Override Log",
                }
            },
            "solution": {
                "motive": "Victor needed money fast to pay a $480,000 house loan.",
                "explanation": "Victor caused the 9-minute power drop and used badge VH-09 at 8:44 PM to open the case. Blue thread from his bag caught on the hinge, Maya saw him leave at 8:49 PM, and his locker held a $480,000 loan warning.",
                "authoritative_timeline": [
                    {"time": "8:42 PM", "event": "Victor triggers the power drop from his terminal."},
                    {"time": "8:44 PM", "event": "Badge VH-09 turns off the diamond case alarm."},
                    {"time": "8:49 PM", "event": "Maya sees Victor leave with a black tool bag."},
                ],
            },
        },
        "hi": {
            "title": "गायब लाल हीरा",
            "location": "ऑरेलिया म्यूजियम, वॉल्ट रूम",
            "time_period": "पार्टी की रात",
            "briefing": (
                "म्यूजियम की पार्टी में 9 मिनट के लिए बिजली चली गई और क्रिमसन स्टार हीरा गायब हो गया। "
                "सिर्फ तीन लोगों के पास अलार्म बंद करने का अधिकार था।\n\n"
                "क्यूरेटर Nora स्टेज पर भाषण दे रही थीं। इंजीनियर Victor कहता है कि वह बेसमेंट में बिजली ठीक कर रहा था। "
                "गार्ड Maya उत्तरी गलियारे पर नजर रख रही थी।\n\n"
                "आपका काम: सबूत जांचें, तीनों से सवाल करें और अंदर के चोर को पकड़ें।"
            ),
            "incident_summary": "हीरा रात 8:42 से 8:51 के बीच गायब हुआ। पता लगाएं यह किसने किया।",
            "victim_profile": {"name": "Aurelia Museum", "occupation": "म्यूजियम", "details": "हीरे की कीमत $42 मिलियन है।", "time_of_death_window": "रात 8:42 – 8:51"},
            "objectives": ["वॉल्ट कंसोल और खाली कांच के केस की जांच करें।", "Nora, Victor और Maya से सवाल करें।", "चोर की पहचान करके आरोप जमा करें।"],
            "suspects": {
                "suspect_nora": {"occupation": "मुख्य क्यूरेटर", "relationship_to_victim": "प्रदर्शनी प्रमुख", "personality": "विनम्र और म्यूजियम के लिए चिंतित", "background": "हीरे की प्रदर्शनी का जिम्मा संभाला।", "alibi_public": "स्टेज पर 200 मेहमानों को भाषण दे रही थीं।"},
                "suspect_victor": {"occupation": "सिक्योरिटी इंजीनियर", "relationship_to_victim": "सिस्टम मैनेजर", "personality": "शांत और सवालों से बचने वाला", "background": "अलार्म बनाया था। उस पर $480,000 का घर का कर्ज बकाया है।", "alibi_public": "कहता है वह बेसमेंट में स्विच ठीक कर रहा था।"},
                "suspect_maya": {"occupation": "सिक्योरिटी गार्ड", "relationship_to_victim": "ड्यूटी गार्ड", "personality": "सतर्क और सीधी बात करने वाली", "background": "बिजली जाने पर उत्तरी गलियारे की रखवाली की।", "alibi_public": "कहती है रात 8:49 पर Victor को बैग लेकर तेजी से निकलते देखा।"},
            },
            "evidence": {
                "ev_vault_badge": {"title": "अलार्म लॉग", "description": "Victor के बैज VH-09 से रात 8:44 पर केस का अलार्म बंद हुआ।", "location_label": "वॉल्ट कंसोल"},
                "ev_velvet_thread": {"title": "नीला मखमली धागा", "description": "कांच के केस में इंजीनियर के टूल बैग जैसा नीला धागा फंसा मिला।", "location_label": "कांच के केस का कब्जा"},
                "ev_foreclosure": {"title": "घर के कर्ज का नोटिस", "description": "Victor को 10 दिन में $480,000 चुकाने का अंतिम नोटिस।", "location_label": "इंजीनियर लॉकर"},
                "ev_rotunda_clip": {"title": "स्टेज भाषण का वीडियो", "description": "दिखाता है कि Nora 8:38 से 8:53 तक स्टेज पर थीं।", "location_label": "मीडिया डेस्क"},
                "ev_guard_log": {"title": "Maya का रेडियो नोट", "description": "लिखा है कि Victor 8:49 बजे काले बैग के साथ बाहर निकला।", "location_label": "उत्तरी डेस्क"},
            },
            "scenes": {
                "scene_museum_vault": {
                    "title": "वॉल्ट गैलरी",
                    "description": "खाली हीरे के केस पर हल्की रोशनी पड़ रही है।",
                    "hotspots": {
                        "hs_plinth": {"label": "खाली हीरे का केस", "description": "कब्जे को ध्यान से देखें।"},
                        "hs_terminal": {"label": "अलार्म कंसोल", "description": "किस बैज से अलार्म बंद हुआ, यहां दिखता है।"},
                        "hs_locker": {"label": "इंजीनियर लॉकर", "description": "अंदर रखे कागज जांचें।"},
                        "hs_guard": {"label": "गार्ड रेडियो लॉग", "description": "बिजली कट के समय के नोट्स।"},
                    },
                }
            },
            "hints": {
                1: "देखें बिजली कट के समय किसके बैज ने अलार्म बंद किया।",
                2: "बैज लॉग और नीले धागे को Victor के लॉकर के कागजों से मिलाएं।",
                3: "Victor ने कहा वह बेसमेंट में था, पर उसका बैज VH-09 ऊपर वॉल्ट में इस्तेमाल हुआ।",
            },
            "contradictions": {
                "contr_victor_basement": {"title": "ऊपर वॉल्ट में बैज का उपयोग", "statement_excerpt": "मैं पूरा समय बेसमेंट में बिजली ठीक कर रहा था।", "explanation": "बैज VH-09 ने रात 8:44 पर ऊपर वॉल्ट का अलार्म बंद किया।", "evidence_title": "अलार्म लॉग"}
            },
            "solution": {
                "motive": "Victor को $480,000 के घर के कर्ज को चुकाने के लिए तुरंत पैसे चाहिए थे।",
                "explanation": "Victor ने 9 मिनट का पावर कट कराया और 8:44 बजे बैज VH-09 से केस खोला। केस में उसके बैग का नीला धागा मिला, Maya ने 8:49 बजे उसे जाते देखा और लॉकर में कर्ज का नोटिस मिला।",
                "authoritative_timeline": [
                    {"time": "रात 8:42", "event": "Victor ने टर्मिनल से बिजली बंद की।"},
                    {"time": "रात 8:44", "event": "बैज VH-09 ने हीरे के केस का अलार्म बंद किया।"},
                    {"time": "रात 8:49", "event": "Maya ने Victor को काले टूल बैग के साथ जाते देखा।"},
                ],
            },
        },
        "kn": {
            "title": "ಕಾಣೆಯಾದ ಕೆಂಪು ವಜ್ರ",
            "location": "ಔರೇಲಿಯಾ ಮ್ಯೂಸಿಯಂ, ವಾಲ್ಟ್ ಕೊಠಡಿ",
            "time_period": "ಪಾರ್ಟಿ ರಾತ್ರಿ",
            "briefing": (
                "ಮ್ಯೂಸಿಯಂ ಪಾರ್ಟಿಯಲ್ಲಿ 9 ನಿಮಿಷ ವಿದ್ಯುತ್ ಹೋದಾಗ ಪ್ರಸಿದ್ಧ ಕ್ರಿಮ್ಸನ್ ಸ್ಟಾರ್ ವಜ್ರ ಕಾಣೆಯಾಯಿತು. "
                "ಕೇವಲ ಮೂವರಿಗೆ ಮಾತ್ರ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡುವ ಅಧಿಕಾರವಿತ್ತು.\n\n"
                "ಕ್ಯುರೇಟರ್ Nora ವೇದಿಕೆಯಲ್ಲಿ ಭಾಷಣ ಮಾಡುತ್ತಿದ್ದರು. ಎಂಜಿನಿಯರ್ Victor ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾನೆ. "
                "ಗಾರ್ಡ್ Maya ಉತ್ತರದ ಕಾರಿಡಾರ್ ಕಾಯುತ್ತಿದ್ದರು.\n\n"
                "ನಿಮ್ಮ ಕೆಲಸ: ಸಾಕ್ಷ್ಯಗಳನ್ನು ಹುಡುಕಿ, ಮೂವರನ್ನೂ ಕೇಳಿ ನಿಜವಾದ ಕಳ್ಳನನ್ನು ಪತ್ತೆಹಚ್ಚಿ."
            ),
            "incident_summary": "ವಜ್ರ ರಾತ್ರಿ 8:42 ರಿಂದ 8:51 ರ ನಡುವೆ ಕಳುವಾಯಿತು. ಯಾರು ಕದ್ದರು ಎಂದು ಸಾಬೀತುಪಡಿಸಿ.",
            "victim_profile": {"name": "Aurelia Museum", "occupation": "ಮ್ಯೂಸಿಯಂ", "details": "ವಜ್ರದ ಮೌಲ್ಯ $42 ಮಿಲಿಯನ್.", "time_of_death_window": "ರಾತ್ರಿ 8:42 – 8:51"},
            "objectives": ["ವಾಲ್ಟ್ ಕನ್ಸೋಲ್ ಮತ್ತು ಖಾಲಿ ಗಾಜಿನ ಪೆಟ್ಟಿಗೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ.", "Nora, Victor ಮತ್ತು Maya ಅವರನ್ನು ಪ್ರಶ್ನಿಸಿ.", "ಕಳ್ಳನನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಆರೋಪ ಸಲ್ಲಿಸಿ."],
            "suspects": {
                "suspect_nora": {"occupation": "ಮುಖ್ಯ ಕ್ಯುರೇಟರ್", "relationship_to_victim": "ಪ್ರದರ್ಶನ ಮುಖ್ಯಸ್ಥೆ", "personality": "ಸೌಮ್ಯ ಮತ್ತು ಮ್ಯೂಸಿಯಂ ಬಗ್ಗೆ ಚಿಂತಿತರು", "background": "ವಜ್ರದ ಪ್ರದರ್ಶನ ಆಯೋಜಿಸಿದ್ದರು.", "alibi_public": "ವೇದಿಕೆಯಲ್ಲಿ 200 ಅತಿಥಿಗಳಿಗೆ ಭಾಷಣ ಮಾಡುತ್ತಿದ್ದರು."},
                "suspect_victor": {"occupation": "ಭದ್ರತಾ ಎಂಜಿನಿಯರ್", "relationship_to_victim": "ಸಿಸ್ಟಮ್ ಮ್ಯಾನೇಜರ್", "personality": "ಮೌನಿ ಮತ್ತು ಬ್ಯಾಡ್ಜ್ ಪ್ರಶ್ನೆಗಳಿಂದ ತಪ್ಪಿಸಿಕೊಳ್ಳುತ್ತಾನೆ", "background": "ಅಲಾರ್ಮ್ ನಿರ್ಮಿಸಿದ್ದನು. ಅವನಿಗೆ $480,000 ಮನೆ ಸಾಲವಿದೆ.", "alibi_public": "ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿ ವಿದ್ಯುತ್ ಸ್ವಿಚ್ ಸರಿಪಡಿಸುತ್ತಿದ್ದೆ ಎನ್ನುತ್ತಾನೆ."},
                "suspect_maya": {"occupation": "ಭದ್ರತಾ ಗಾರ್ಡ್", "relationship_to_victim": "ಕರ್ತವ್ಯದ ಗಾರ್ಡ್", "personality": "ಜಾಗೃತ ಮತ್ತು ನೇರವಾಗಿ ಮಾತನಾಡುವವರು", "background": "ವಿದ್ಯುತ್ ಹೋದಾಗ ಉತ್ತರದ ದ್ವಾರ ಕಾಯುತ್ತಿದ್ದರು.", "alibi_public": "ರಾತ್ರಿ 8:49 ಕ್ಕೆ Victor ಬ್ಯಾಗ್ ಹಿಡಿದು ಹೊರಟದ್ದನ್ನು ಕಂಡರು."},
            },
            "evidence": {
                "ev_vault_badge": {"title": "ಅಲಾರ್ಮ್ ದಾಖಲೆ", "description": "Victor ಅವರ ಬ್ಯಾಡ್ಜ್ VH-09 ರಾತ್ರಿ 8:44 ಕ್ಕೆ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡಿದೆ.", "location_label": "ವಾಲ್ಟ್ ಕನ್ಸೋಲ್"},
                "ev_velvet_thread": {"title": "ನೀಲಿ ವೆಲ್ವೆಟ್ ದಾರ", "description": "ಗಾಜಿನ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಎಂಜಿನಿಯರ್ ಬ್ಯಾಗ್‌ನಂತಹ ನೀಲಿ ದಾರ ಸಿಕ್ಕಿದೆ.", "location_label": "ಗಾಜಿನ ಪೆಟ್ಟಿಗೆಯ ಕೀಲು"},
                "ev_foreclosure": {"title": "ಮನೆ ಸಾಲದ ನೋಟಿಸ್", "description": "10 ದಿನಗಳಲ್ಲಿ $480,000 ಕಟ್ಟುವಂತೆ Victor ಅವರಿಗೆ ಬಂದ ಅಂತಿಮ ನೋಟಿಸ್.", "location_label": "ಎಂಜಿನಿಯರ್ ಲಾಕರ್"},
                "ev_rotunda_clip": {"title": "ಭಾಷಣದ ವಿಡಿಯೋ", "description": "8:38 ರಿಂದ 8:53 ರವರೆಗೆ Nora ವೇದಿಕೆಯಲ್ಲೇ ಇದ್ದರು ಎಂದು ತೋರಿಸುತ್ತದೆ.", "location_label": "ಮೀಡಿಯಾ ಡೆಸ್ಕ್"},
                "ev_guard_log": {"title": "Maya ಅವರ ರೇಡಿಯೋ ನೋಟ್", "description": "ರಾತ್ರಿ 8:49 ಕ್ಕೆ Victor ಕಪ್ಪು ಬ್ಯಾಗ್‌ನೊಂದಿಗೆ ಹೊರಟರು ಎಂದು ಬರೆದಿದೆ.", "location_label": "ಉತ್ತರದ ಡೆಸ್ಕ್"},
            },
            "scenes": {
                "scene_museum_vault": {
                    "title": "ವಾಲ್ಟ್ ಗ್ಯಾಲರಿ",
                    "description": "ಖಾಲಿ ವಜ್ರದ ಪೆಟ್ಟಿಗೆಯ ಮೇಲೆ ಮಂದ ಬೆಳಕು ಬೀಳುತ್ತಿದೆ.",
                    "hotspots": {
                        "hs_plinth": {"label": "ಖಾಲಿ ವಜ್ರದ ಪೆಟ್ಟಿಗೆ", "description": "ಕೀಲನ್ನು ಹತ್ತಿರದಿಂದ ನೋಡಿ."},
                        "hs_terminal": {"label": "ಅಲಾರ್ಮ್ ಕನ್ಸೋಲ್", "description": "ಯಾವ ಬ್ಯಾಡ್ಜ್ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡಿತು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ."},
                        "hs_locker": {"label": "ಎಂಜಿನಿಯರ್ ಲಾಕರ್", "description": "ಒಳಗಿನ ಕಾಗದಗಳನ್ನು ಪರಿಶೀಲಿಸಿ."},
                        "hs_guard": {"label": "ಗಾರ್ಡ್ ರೇಡಿಯೋ ದಾಖಲೆ", "description": "ವಿದ್ಯುತ್ ಹೋದ ಸಮಯದ ಟಿಪ್ಪಣಿಗಳು."},
                    },
                }
            },
            "hints": {
                1: "ವಿದ್ಯುತ್ ಹೋದಾಗ ಯಾರ ಬ್ಯಾಡ್ಜ್ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡಿತು ಎಂದು ನೋಡಿ.",
                2: "ಬ್ಯಾಡ್ಜ್ ದಾಖಲೆ ಮತ್ತು ನೀಲಿ ದಾರವನ್ನು Victor ಲಾಕರ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ.",
                3: "Victor ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿದ್ದೆ ಎಂದನು, ಆದರೆ ಅವನ ಬ್ಯಾಡ್ಜ್ VH-09 ಮೇಲೆ ವಾಲ್ಟ್ ತೆರೆದಿದೆ.",
            },
            "contradictions": {
                "contr_victor_basement": {"title": "ಮೇಲೆ ವಾಲ್ಟ್‌ನಲ್ಲಿ ಬ್ಯಾಡ್ಜ್ ಬಳಕೆ", "statement_excerpt": "ನಾನು ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿ ವಿದ್ಯುತ್ ಸರಿಪಡಿಸುತ್ತಿದ್ದೆ.", "explanation": "ಬ್ಯಾಡ್ಜ್ VH-09 ರಾತ್ರಿ 8:44 ಕ್ಕೆ ವಾಲ್ಟ್ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡಿದೆ.", "evidence_title": "ಅಲಾರ್ಮ್ ದಾಖಲೆ"}
            },
            "solution": {
                "motive": "$480,000 ಮನೆ ಸಾಲ ಕಟ್ಟಲು Victor ಅವರಿಗೆ ತುರ್ತಾಗಿ ಹಣ ಬೇಕಿತ್ತು.",
                "explanation": "Victor ವಿದ್ಯುತ್ ಸ್ಥಗಿತಗೊಳಿಸಿ 8:44 ಕ್ಕೆ ಬ್ಯಾಡ್ಜ್ VH-09 ಬಳಸಿ ಪೆಟ್ಟಿಗೆ ತೆರೆದನು. ಅವನ ಬ್ಯಾಗ್‌ನ ನೀಲಿ ದಾರ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಸಿಕ್ಕಿತು, Maya ಅವನನ್ನು 8:49 ಕ್ಕೆ ಕಂಡರು ಮತ್ತು ಲಾಕರ್‌ನಲ್ಲಿ ಸಾಲದ ನೋಟಿಸ್ ಸಿಕ್ಕಿತು.",
                "authoritative_timeline": [
                    {"time": "ರಾತ್ರಿ 8:42", "event": "Victor ಟರ್ಮಿನಲ್‌ನಿಂದ ವಿದ್ಯುತ್ ಆಫ್ ಮಾಡಿದನು."},
                    {"time": "ರಾತ್ರಿ 8:44", "event": "ಬ್ಯಾಡ್ಜ್ VH-09 ವಜ್ರದ ಪೆಟ್ಟಿಗೆ ಅಲಾರ್ಮ್ ಆಫ್ ಮಾಡಿತು."},
                    {"time": "ರಾತ್ರಿ 8:49", "event": "Maya ಅವರು Victor ಕಪ್ಪು ಬ್ಯಾಗ್‌ನೊಂದಿಗೆ ಹೋಗುವುದನ್ನು ಕಂಡರು."},
                ],
            },
        },
    },
    "case_ghost_protocol": {
        "en": {
            "title": "The Stolen Server File",
            "location": "Helios Lab (Fictional)",
            "time_period": "Night Shift — Fictional Simulation",
            "briefing": (
                "At 2:14 AM, someone copied a secret company file from Server Rack C4 inside Helios Lab. "
                "This is a safe, fictional story.\n\n"
                "Engineer Arav was asleep at home. Analyst Clara watched the alert screen all night. "
                "Contractor Owen says he stayed in the break room drinking coffee.\n\n"
                "Your mission: check the server logs, find who entered Rack C4, and catch the insider."
            ),
            "incident_summary": "A secret file was copied between 2:12 AM and 2:21 AM. Find who did it using the logs.",
            "victim_profile": {"name": "Helios Lab (Fictional)", "occupation": "Tech Company", "details": "A private file was copied to a USB drive.", "time_of_death_window": "2:12 AM – 2:21 AM"},
            "objectives": ["Check the computer logs and Server Rack C4.", "Question Arav, Owen, and Clara.", "Submit your final accusation."],
            "suspects": {
                "suspect_arav": {"occupation": "System Engineer", "relationship_to_victim": "Staff Admin", "personality": "Calm and clear", "background": "Looks after server keys. He was home asleep.", "alibi_public": "Says he was home until the 2:22 AM phone alert."},
                "suspect_owen": {"occupation": "Audit Contractor", "relationship_to_victim": "Temporary Helper", "personality": "Smooth talker who blames others", "background": "His work contract ends Friday and will not be renewed.", "alibi_public": "Says he stayed in the break room all night."},
                "suspect_clara": {"occupation": "Night Analyst", "relationship_to_victim": "Watch Analyst", "personality": "Careful and honest", "background": "Stopped the leak and locked the system at 2:21 AM.", "alibi_public": "Says she stayed in Booth B and saw Contractor Pass #11 open Rack C4."},
            },
            "evidence": {
                "ev_proxy_log": {"title": "File Copy Log", "description": "Shows Owen's login key copied the secret file from Rack C4 at 2:18 AM.", "location_label": "Monitor Desk"},
                "ev_rack_usb": {"title": "Hidden USB & Door Badge", "description": "A small USB taped behind Rack C4. Contractor Pass #11 opened the door at 2:13 AM.", "location_label": "Server Rack C4"},
                "ev_nonrenewal": {"title": "Contract End Email", "description": "An email telling Owen his job ends Friday.", "location_label": "Break Room Desk"},
                "ev_arav_vpn": {"title": "Arav's Home Login Check", "description": "Shows Arav was offline from 7:04 PM until 2:22 AM.", "location_label": "Monitor Desk"},
            },
            "scenes": {
                "scene_cyber_soc": {
                    "title": "Helios Server Room",
                    "description": "Blue lights blink on tall server racks behind the glass room.",
                    "hotspots": {
                        "hs_rack": {"label": "Server Rack C4", "description": "Check behind the server door."},
                        "hs_soc": {"label": "Monitor Desk", "description": "Shows who copied the file."},
                        "hs_break": {"label": "Break Room Folder", "description": "A paper left on the desk."},
                    },
                }
            },
            "hints": {
                1: "Check whose login key moved the secret file.",
                2: "Compare Contractor Pass #11 with Owen's break-room claim.",
                3: "Owen's badge #11 and his contract-end email show both access and motive.",
            },
            "contradictions": {
                "contr_owen_rack": {"title": "Badge Used at Rack C4", "statement_excerpt": "I stayed in the break room drinking coffee.", "explanation": "Contractor Pass #11 opened Rack C4 at 2:13 AM right before the file copy.", "evidence_title": "Hidden USB & Door Badge"}
            },
            "solution": {
                "motive": "Owen was angry his contract was ending and wanted to steal the file.",
                "explanation": "Owen opened Rack C4 with Pass #11 at 2:13 AM, plugged in a USB drive, and copied the file using his own login key before Clara stopped it at 2:21 AM.",
                "authoritative_timeline": [
                    {"time": "2:13 AM", "event": "Contractor Pass #11 opens Server Rack C4."},
                    {"time": "2:14 AM", "event": "Owen's login starts copying the secret file."},
                    {"time": "2:21 AM", "event": "Clara blocks the system and calls Arav."},
                ],
            },
        },
        "hi": {
            "title": "चोरी हुई सर्वर फ़ाइल",
            "location": "हेलियोस लैब (काल्पनिक)",
            "time_period": "नाइट शिफ्ट — काल्पनिक अभ्यास",
            "briefing": (
                "रात 2:14 बजे किसी ने हेलियोस लैब के सर्वर रैक C4 से एक गुप्त फ़ाइल कॉपी कर ली। "
                "यह एक सुरक्षित, काल्पनिक कहानी है।\n\n"
                "इंजीनियर Arav घर पर सो रहे थे। एनालिस्ट Clara पूरी रात स्क्रीन देख रही थीं। "
                "कॉन्ट्रैक्टर Owen कहता है कि वह ब्रेक रूम में कॉफी पी रहा था।\n\n"
                "आपका काम: लॉग जांचें, देखें रैक C4 किसने खोला और अंदर के दोषी को पकड़ें।"
            ),
            "incident_summary": "एक गुप्त फ़ाइल रात 2:12 से 2:21 के बीच कॉपी हुई। लॉग देखकर दोषी का पता लगाएं।",
            "victim_profile": {"name": "Helios Lab (काल्पनिक)", "occupation": "टेक कंपनी", "details": "निजी फ़ाइल USB ड्राइव में कॉपी की गई।", "time_of_death_window": "रात 2:12 – 2:21"},
            "objectives": ["कंप्यूटर लॉग और सर्वर रैक C4 जांचें।", "Arav, Owen और Clara से सवाल पूछें।", "अपना अंतिम आरोप जमा करें।"],
            "suspects": {
                "suspect_arav": {"occupation": "सिस्टम इंजीनियर", "relationship_to_victim": "स्टाफ एडमिन", "personality": "शांत और स्पष्ट", "background": "सर्वर चाबियां संभालता है। वह घर पर सो रहा था।", "alibi_public": "कहता है 2:22 बजे अलर्ट आने तक घर पर था।"},
                "suspect_owen": {"occupation": "ऑडिट कॉन्ट्रैक्टर", "relationship_to_victim": "अस्थायी सहयोगी", "personality": "मीठी बातें करने वाला, दूसरों पर दोष डालने वाला", "background": "उसका कॉन्ट्रैक्ट शुक्रवार को खत्म हो रहा है।", "alibi_public": "कहता है वह पूरी रात ब्रेक रूम में था।"},
                "suspect_clara": {"occupation": "नाइट एनालिस्ट", "relationship_to_victim": "निगरानी एनालिस्ट", "personality": "सावधान और ईमानदार", "background": "रात 2:21 पर लीक रोककर सिस्टम लॉक किया।", "alibi_public": "कहती है कॉन्ट्रैक्टर पास #11 से रैक C4 खुला।"},
            },
            "evidence": {
                "ev_proxy_log": {"title": "फ़ाइल कॉपी लॉग", "description": "दिखाता है Owen की लॉगिन कुंजी से रात 2:18 पर फ़ाइल कॉपी हुई।", "location_label": "मॉनिटर डेस्क"},
                "ev_rack_usb": {"title": "छिपी USB और दरवाजा बैज", "description": "रैक C4 के पीछे छोटी USB मिली। कॉन्ट्रैक्टर पास #11 ने 2:13 पर दरवाजा खोला।", "location_label": "सर्वर रैक C4"},
                "ev_nonrenewal": {"title": "कॉन्ट्रैक्ट खत्म होने का ईमेल", "description": "Owen को शुक्रवार को काम खत्म होने की सूचना।", "location_label": "ब्रेक रूम डेस्क"},
                "ev_arav_vpn": {"title": "Arav का होम लॉगिन रिकॉर्ड", "description": "दिखाता है Arav 7:04 PM से 2:22 AM तक ऑफ़लाइन था।", "location_label": "मॉनिटर डेस्क"},
            },
            "scenes": {
                "scene_cyber_soc": {
                    "title": "हेलियोस सर्वर रूम",
                    "description": "कांच के कमरे के पीछे ऊंचे सर्वर रैक पर नीली बत्तियां चमक रही हैं।",
                    "hotspots": {
                        "hs_rack": {"label": "सर्वर रैक C4", "description": "सर्वर के पीछे जांचें।"},
                        "hs_soc": {"label": "मॉनिटर डेस्क", "description": "फ़ाइल किसने कॉपी की, यहां दिखता है।"},
                        "hs_break": {"label": "ब्रेक रूम फ़ोल्डर", "description": "मेज पर पड़ा कागज।"},
                    },
                }
            },
            "hints": {
                1: "देखें किसकी लॉगिन कुंजी से गुप्त फ़ाइल निकली।",
                2: "कॉन्ट्रैक्टर पास #11 की तुलना Owen की बात से करें।",
                3: "Owen का पास #11 और कॉन्ट्रैक्ट खत्म होने वाला ईमेल साफ सबूत हैं।",
            },
            "contradictions": {
                "contr_owen_rack": {"title": "रैक C4 पर बैज का उपयोग", "statement_excerpt": "मैं ब्रेक रूम में कॉफी पी रहा था।", "explanation": "कॉन्ट्रैक्टर पास #11 ने रात 2:13 पर रैक C4 खोला।", "evidence_title": "छिपी USB और दरवाजा बैज"}
            },
            "solution": {
                "motive": "कॉन्ट्रैक्ट खत्म होने पर Owen नाराज था और फ़ाइल चुराना चाहता था।",
                "explanation": "Owen ने 2:13 बजे पास #11 से रैक C4 खोला, USB लगाई और अपनी लॉगिन कुंजी से फ़ाइल कॉपी की।",
                "authoritative_timeline": [
                    {"time": "रात 2:13", "event": "कॉन्ट्रैक्टर पास #11 ने सर्वर रैक C4 खोला।"},
                    {"time": "रात 2:14", "event": "Owen की लॉगिन से फ़ाइल कॉपी शुरू हुई।"},
                    {"time": "रात 2:21", "event": "Clara ने सिस्टम ब्लॉक किया और Arav को कॉल किया।"},
                ],
            },
        },
        "kn": {
            "title": "ಕಳುವಾದ ಸರ್ವರ್ ಫೈಲ್",
            "location": "ಹೀಲಿಯೋಸ್ ಲ್ಯಾಬ್ (ಕಾಲ್ಪನಿಕ)",
            "time_period": "ರಾತ್ರಿ ಪಾಳಿ — ಕಾಲ್ಪನಿಕ ಕಥೆ",
            "briefing": (
                "ರಾತ್ರಿ 2:14 ಕ್ಕೆ ಯಾರೋ ಹೀಲಿಯೋಸ್ ಲ್ಯಾಬ್‌ನ ಸರ್ವರ್ ರ್ಯಾಕ್ C4 ನಿಂದ ರಹಸ್ಯ ಫೈಲ್ ಕಾಪಿ ಮಾಡಿದರು. "
                "ಇದು ಸುರಕ್ಷಿತ ಕಾಲ್ಪನಿಕ ಕಥೆ.\n\n"
                "ಎಂಜಿನಿಯರ್ Arav ಮನೆಯಲ್ಲಿ ಮಲಗಿದ್ದರು. ಅನಾಲಿಸ್ಟ್ Clara ರಾತ್ರಿಯೆಲ್ಲಾ ಪರದೆ ನೋಡುತ್ತಿದ್ದರು. "
                "ಕಾಂಟ್ರಾಕ್ಟರ್ Owen ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿ ಕಾಫಿ ಕುಡಿಯುತ್ತಿದ್ದೆ ಎಂದು ಹೇಳುತ್ತಾನೆ.\n\n"
                "ನಿಮ್ಮ ಕೆಲಸ: ಲಾಗ್ ನೋಡಿ, ರ್ಯಾಕ್ C4 ತೆರೆದವರು ಯಾರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ."
            ),
            "incident_summary": "ರಾತ್ರಿ 2:12 ರಿಂದ 2:21 ರ ನಡುವೆ ರಹಸ್ಯ ಫೈಲ್ ಕಾಪಿಯಾಗಿದೆ. ಯಾರು ಮಾಡಿದರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.",
            "victim_profile": {"name": "Helios Lab (ಕಾಲ್ಪನಿಕ)", "occupation": "ಟೆಕ್ ಕಂಪನಿ", "details": "ಖಾಸಗಿ ಫೈಲ್ USB ಡ್ರೈವ್‌ಗೆ ಕಾಪಿ ಮಾಡಲಾಗಿದೆ.", "time_of_death_window": "ರಾತ್ರಿ 2:12 – 2:21"},
            "objectives": ["ಕಂಪ್ಯೂಟರ್ ಲಾಗ್ ಮತ್ತು ಸರ್ವರ್ ರ್ಯಾಕ್ C4 ಪರೀಕ್ಷಿಸಿ.", "Arav, Owen ಮತ್ತು Clara ಅವರನ್ನು ಪ್ರಶ್ನಿಸಿ.", "ನಿಮ್ಮ ಅಂತಿಮ ಆರೋಪ ಸಲ್ಲಿಸಿ."],
            "suspects": {
                "suspect_arav": {"occupation": "ಸಿಸ್ಟಮ್ ಎಂಜಿನಿಯರ್", "relationship_to_victim": "ಸ್ಟಾಫ್ ಅಡ್ಮಿನ್", "personality": "ಶಾಂತ ಮತ್ತು ಸ್ಪಷ್ಟ", "background": "ಸರ್ವರ್ ಕೀ ನೋಡಿಕೊಳ್ಳುತ್ತಾರೆ. ಮನೆಯಲ್ಲಿ ಮಲಗಿದ್ದರು.", "alibi_public": "ರಾತ್ರಿ 2:22 ಕ್ಕೆ ಅಲರ್ಟ್ ಬರುವವರೆಗೂ ಮನೆಯಲ್ಲಿದ್ದರು."},
                "suspect_owen": {"occupation": "ಆಡಿಟ್ ಕಾಂಟ್ರಾಕ್ಟರ್", "relationship_to_victim": "ತಾತ್ಕಾಲಿಕ ಸಹಾಯಕ", "personality": "ನಯವಾಗಿ ಮಾತನಾಡಿ ಇತರರ ಮೇಲೆ ದೂರುವ ಸ್ವಭಾವ", "background": "ಅವನ ಕೆಲಸದ ಒಪ್ಪಂದ ಶುಕ್ರವಾರ ಮುಗಿಯುತ್ತದೆ.", "alibi_public": "ರಾತ್ರಿಯೆಲ್ಲಾ ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿದ್ದೆ ಎನ್ನುತ್ತಾನೆ."},
                "suspect_clara": {"occupation": "ರಾತ್ರಿ ಅನಾಲಿಸ್ಟ್", "relationship_to_victim": "ಭದ್ರತಾ ಅನಾಲಿಸ್ಟ್", "personality": "ಜಾಗರೂಕ ಮತ್ತು ಪ್ರಾಮಾಣಿಕ", "background": "2:21 ಕ್ಕೆ ಸೋರಿಕೆ ತಡೆದು ಸಿಸ್ಟಮ್ ಲಾಕ್ ಮಾಡಿದರು.", "alibi_public": "ಪಾಸ್ #11 ರ್ಯಾಕ್ C4 ತೆರೆದಿದ್ದನ್ನು ಕಂಡರು."},
            },
            "evidence": {
                "ev_proxy_log": {"title": "ಫೈಲ್ ಕಾಪಿ ಲಾಗ್", "description": "ರಾತ್ರಿ 2:18 ಕ್ಕೆ Owen ಲಾಗಿನ್ ಕೀ ಬಳಸಿ ಫೈಲ್ ಕಾಪಿ ಮಾಡಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ.", "location_label": "ಮಾನಿಟರ್ ಡೆಸ್ಕ್"},
                "ev_rack_usb": {"title": "ಅಡಗಿಸಿದ USB ಮತ್ತು ಬ್ಯಾಡ್ಜ್", "description": "ರ್ಯಾಕ್ C4 ಹಿಂದೆ USB ಸಿಕ್ಕಿದೆ. ಪಾಸ್ #11 ರಾತ್ರಿ 2:13 ಕ್ಕೆ ಬಾಗಿಲು ತೆರೆದಿದೆ.", "location_label": "ಸರ್ವರ್ ರ್ಯಾಕ್ C4"},
                "ev_nonrenewal": {"title": "ಒಪ್ಪಂದ ಮುಗಿಯುವ ಇಮೇಲ್", "description": "Owen ಕೆಲಸ ಶುಕ್ರವಾರ ಮುಗಿಯಲಿದೆ ಎಂಬ ಇಮೇಲ್.", "location_label": "ಬ್ರೇಕ್ ರೂಮ್ ಡೆಸ್ಕ್"},
                "ev_arav_vpn": {"title": "Arav ಹೋಮ್ ಲಾಗಿನ್ ಪರಿಶೀಲನೆ", "description": "ಸಂಜೆ 7:04 ರಿಂದ ರಾತ್ರಿ 2:22 ರವರೆಗೆ Arav ಆಫ್‌ಲೈನ್ ಇದ್ದರು.", "location_label": "ಮಾನಿಟರ್ ಡೆಸ್ಕ್"},
            },
            "scenes": {
                "scene_cyber_soc": {
                    "title": "ಹೀಲಿಯೋಸ್ ಸರ್ವರ್ ಕೊಠಡಿ",
                    "description": "ಗಾಜಿನ ಕೋಣೆಯ ಹಿಂದೆ ಸರ್ವರ್ ರ್ಯಾಕ್‌ಗಳಲ್ಲಿ ನೀಲಿ ದೀಪಗಳು ಹೊಳೆಯುತ್ತಿವೆ.",
                    "hotspots": {
                        "hs_rack": {"label": "ಸರ್ವರ್ ರ್ಯಾಕ್ C4", "description": "ರ್ಯಾಕ್ ಹಿಂದೆ ಪರಿಶೀಲಿಸಿ."},
                        "hs_soc": {"label": "ಮಾನಿಟರ್ ಡೆಸ್ಕ್", "description": "ಫೈಲ್ ಕಾಪಿ ಮಾಡಿದವರು ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತಾರೆ."},
                        "hs_break": {"label": "ಬ್ರೇಕ್ ರೂಮ್ ಫೋಲ್ಡರ್", "description": "ಮೇಜಿನ ಮೇಲಿರುವ ಕಾಗದ."},
                    },
                }
            },
            "hints": {
                1: "ಯಾರ ಲಾಗಿನ್ ಕೀ ಫೈಲ್ ಅನ್ನು ಕಾಪಿ ಮಾಡಿದೆ ಎಂದು ನೋಡಿ.",
                2: "ಪಾಸ್ #11 ಅನ್ನು Owen ಅವರ ಮಾತಿನೊಂದಿಗೆ ಹೋಲಿಸಿ.",
                3: "Owen ಪಾಸ್ #11 ಮತ್ತು ಒಪ್ಪಂದದ ಇಮೇಲ್ ನೇರ ಸಾಕ್ಷ್ಯಗಳಾಗಿವೆ.",
            },
            "contradictions": {
                "contr_owen_rack": {"title": "ರ್ಯಾಕ್ C4 ನಲ್ಲಿ ಬ್ಯಾಡ್ಜ್ ಬಳಕೆ", "statement_excerpt": "ನಾನು ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿ ಕಾಫಿ ಕುಡಿಯುತ್ತಿದ್ದೆ.", "explanation": "ಕಾಂಟ್ರಾಕ್ಟರ್ ಪಾಸ್ #11 ರಾತ್ರಿ 2:13 ಕ್ಕೆ ರ್ಯಾಕ್ C4 ತೆರೆದಿದೆ.", "evidence_title": "ಅಡಗಿಸಿದ USB ಮತ್ತು ಬ್ಯಾಡ್ಜ್"}
            },
            "solution": {
                "motive": "ಒಪ್ಪಂದ ಮುಗಿಯುವ ಕೋಪದಿಂದ Owen ಫೈಲ್ ಕದಿಯಲು ಯತ್ನಿಸಿದನು.",
                "explanation": "Owen ಪಾಸ್ #11 ಬಳಸಿ ರ್ಯಾಕ್ C4 ತೆರೆದು USB ಜೋಡಿಸಿ ಫೈಲ್ ಕಾಪಿ ಮಾಡಿದನು.",
                "authoritative_timeline": [
                    {"time": "ರಾತ್ರಿ 2:13", "event": "ಪಾಸ್ #11 ಸರ್ವರ್ ರ್ಯಾಕ್ C4 ತೆರೆಯಿತು."},
                    {"time": "ರಾತ್ರಿ 2:14", "event": "Owen ಲಾಗಿನ್ ಮೂಲಕ ಫೈಲ್ ಕಾಪಿ ಆರಂಭ."},
                    {"time": "ರಾತ್ರಿ 2:21", "event": "Clara ಸಿಸ್ಟಮ್ ಲಾಕ್ ಮಾಡಿ Arav ಅವರಿಗೆ ಕರೆ ಮಾಡಿದರು."},
                ],
            },
        },
    },
    "case_forgotten_station": {
        "en": {
            "title": "The 1998 Train Station File",
            "location": "Old Harbour Train Station",
            "time_period": "1998 Old Case",
            "briefing": (
                "In 1998, messenger Thomas Reid disappeared at Platform 9 while carrying secret papers. "
                "Old records and a locker key were just found.\n\n"
                "Stationmaster Grant says he locked up at 10:45 PM. Clerk Elena saw a bright lantern at 11:05 PM. "
                "Porter Leo took the 10:40 PM tram home.\n\n"
                "Your mission: read the old records, question the staff, and find who changed the 1998 book."
            ),
            "incident_summary": "Find who lied about leaving at 10:45 PM and hid the 1998 papers.",
            "victim_profile": {"name": "Thomas Reid", "occupation": "Messenger", "details": "Went missing carrying sealed papers.", "time_of_death_window": "Last seen: 11:02 PM, Oct 14, 1998"},
            "objectives": ["Check the old station box and Locker 14.", "Question Grant, Elena, and Leo.", "Expose who changed the 1998 book."],
            "suspects": {
                "suspect_grant": {"occupation": "Retired Stationmaster", "relationship_to_victim": "Station Chief", "personality": "Quiet and defensive about old books", "background": "Signed the final 1998 train book.", "alibi_public": "Says he locked the tower at 10:45 PM."},
                "suspect_elena": {"occupation": "Former Ticket Clerk", "relationship_to_victim": "Witness", "personality": "Clear and remembers times well", "background": "Worked at Window 2 until midnight.", "alibi_public": "Says she saw Grant's brass lantern at 11:05 PM."},
                "suspect_leo": {"occupation": "Former Porter", "relationship_to_victim": "Station Worker", "personality": "Honest and plain-spoken", "background": "Loaded mail bags on the 10:30 train.", "alibi_public": "Says he took the 10:40 PM tram home."},
            },
            "evidence": {
                "ev_ledger_carbon": {"title": "1998 Carbon Copy Sheet", "description": "Shows Grant opened Siding 9 at 11:04 PM, after he said he left.", "location_label": "Archive Box #14"},
                "ev_telegram": {"title": "1998 Bank Telegram", "description": "Shows £50,000 was paid to Arthur Grant one week later.", "location_label": "Locker 14"},
                "ev_lantern_note": {"title": "Elena's Lantern Note", "description": "Elena saw Grant's brass lantern on Platform 9 at 11:05 PM.", "location_label": "Ticket Window"},
            },
            "scenes": {
                "scene_old_station": {
                    "title": "Platform 9 Signal Room",
                    "description": "Old books, rusted lockers, and a dusty lantern rest inside.",
                    "hotspots": {
                        "hs_archive": {"label": "Archive Box #14", "description": "Yellowed 1998 copy sheets."},
                        "hs_locker14": {"label": "Locker 14", "description": "An old bank telegram inside."},
                        "hs_window": {"label": "Ticket Window File", "description": "Elena's saved notes."},
                    },
                }
            },
            "hints": {
                1: "Look carefully at the 1998 carbon copy sheet.",
                2: "Match the lantern note with the £50,000 bank telegram.",
                3: "Arthur Grant changed the book after taking a £50,000 bribe.",
            },
            "contradictions": {
                "contr_grant_ledger": {"title": "Changed 1998 Exit Time", "statement_excerpt": "I locked the tower at 10:45 PM.", "explanation": "The copy sheet has A. Grant's mark at 11:04 PM.", "evidence_title": "1998 Carbon Copy Sheet"}
            },
            "solution": {
                "motive": "Arthur Grant took a £50,000 bribe to divert the messenger and hide the papers.",
                "explanation": "Grant lied about leaving at 10:45 PM. The carbon copy sheet at 11:04 PM, Elena's lantern note at 11:05 PM, and the £50,000 bank telegram prove he opened Siding 9.",
                "authoritative_timeline": [
                    {"time": "10:40 PM", "event": "Leo takes the mail tram home."},
                    {"time": "11:04 PM", "event": "Arthur Grant opens Siding 9."},
                    {"time": "11:05 PM", "event": "Elena sees Grant's brass lantern on Platform 9."},
                ],
            },
        },
        "hi": {
            "title": "1998 रेलवे स्टेशन का केस",
            "location": "ओल्ड हार्बर ट्रेन स्टेशन",
            "time_period": "1998 पुराना केस",
            "briefing": (
                "1998 में संदेशवाहक थॉमस रीड गुप्त कागजों के साथ प्लेटफॉर्म 9 पर गायब हो गया था। "
                "अब पुराने रिकॉर्ड और एक लॉकर की चाबी मिली है।\n\n"
                "स्टेशनमास्टर Grant कहते हैं कि वे 10:45 बजे चले गए थे। क्लर्क Elena ने 11:05 बजे लालटेन देखी। "
                "पोर्टर Leo 10:40 की ट्राम से घर चला गया था।\n\n"
                "आपका काम: पुराने रिकॉर्ड पढ़ें, सवाल पूछें और पता लगाएं 1998 की किताब किसने बदली।"
            ),
            "incident_summary": "पता लगाएं किसने 10:45 बजे जाने का झूठ बोला और 1998 के कागज छिपाए।",
            "victim_profile": {"name": "Thomas Reid", "occupation": "संदेशवाहक", "details": "गुप्त कागज ले जाते समय गायब हो गए।", "time_of_death_window": "आखिरी बार: 11:02 PM, 14 अक्टू 1998"},
            "objectives": ["पुराने बॉक्स और लॉकर 14 की जांच करें।", "Grant, Elena और Leo से पूछें।", "1998 का रिकॉर्ड बदलने वाले को पकड़ें।"],
            "suspects": {
                "suspect_grant": {"occupation": "रिटायर्ड स्टेशनमास्टर", "relationship_to_victim": "स्टेशन प्रमुख", "personality": "शांत लेकिन पुरानी किताबों पर घबराने वाला", "background": "1998 की आखिरी रजिस्टर कॉपी पर साइन किए थे।", "alibi_public": "कहता है रात 10:45 पर ताला लगाकर चला गया।"},
                "suspect_elena": {"occupation": "पूर्व टिकट क्लर्क", "relationship_to_victim": "गवाह", "personality": "स्पष्ट और समय की पक्की", "background": "रात 12 बजे तक खिड़की 2 पर काम किया।", "alibi_public": "कहती है रात 11:05 पर Grant की लालटेन देखी।"},
                "suspect_leo": {"occupation": "पूर्व पोर्टर", "relationship_to_victim": "स्टेशन कर्मचारी", "personality": "ईमानदार और सीधी बात करने वाला", "background": "10:30 की ट्रेन में डाक रखी।", "alibi_public": "कहता है 10:40 की ट्राम से घर चला गया।"},
            },
            "evidence": {
                "ev_ledger_carbon": {"title": "1998 कार्बन कॉपी पन्ना", "description": "दिखाता है Grant ने 11:04 बजे साइडिंग 9 खोली।", "location_label": "आर्काइव बॉक्स #14"},
                "ev_telegram": {"title": "1998 बैंक टेलीग्राम", "description": "एक हफ्ते बाद Grant को £50,000 मिलने का प्रमाण।", "location_label": "लॉकर 14"},
                "ev_lantern_note": {"title": "Elena का लालटेन नोट", "description": "11:05 बजे प्लेटफॉर्म 9 पर Grant की लालटेन देखी गई।", "location_label": "टिकट खिड़की"},
            },
            "scenes": {
                "scene_old_station": {
                    "title": "प्लेटफॉर्म 9 सिग्नल रूम",
                    "description": "पुरानी किताबें, जंग लगे लॉकर और धूल भरी लालटेन रखी है।",
                    "hotspots": {
                        "hs_archive": {"label": "आर्काइव बॉक्स #14", "description": "1998 की पीली कॉपी शीट।"},
                        "hs_locker14": {"label": "लॉकर 14", "description": "अंदर पुराना बैंक टेलीग्राम।"},
                        "hs_window": {"label": "टिकट खिड़की फ़ाइल", "description": "Elena के सहेजे हुए नोट्स।"},
                    },
                }
            },
            "hints": {
                1: "1998 की कार्बन कॉपी शीट ध्यान से देखें।",
                2: "लालटेन के नोट को £50,000 बैंक टेलीग्राम से मिलाएं।",
                3: "Arthur Grant ने £50,000 की रिश्वत लेकर किताब बदली थी।",
            },
            "contradictions": {
                "contr_grant_ledger": {"title": "1998 का बदला हुआ समय", "statement_excerpt": "मैंने 10:45 पर टावर बंद कर दिया था।", "explanation": "कॉपी शीट पर 11:04 बजे A. Grant के साइन हैं।", "evidence_title": "1998 कार्बन कॉपी पन्ना"}
            },
            "solution": {
                "motive": "Grant ने कागज छिपाने के लिए £50,000 की रिश्वत ली थी।",
                "explanation": "Grant ने 10:45 पर जाने का झूठ बोला। 11:04 की कार्बन कॉपी, 11:05 का लालटेन नोट और £50,000 का टेलीग्राम सच साबित करते हैं।",
                "authoritative_timeline": [
                    {"time": "रात 10:40", "event": "Leo डाक ट्राम से घर चला गया।"},
                    {"time": "रात 11:04", "event": "Arthur Grant ने साइडिंग 9 खोली।"},
                    {"time": "रात 11:05", "event": "Elena ने प्लेटफॉर्म 9 पर Grant की लालटेन देखी।"},
                ],
            },
        },
        "kn": {
            "title": "1998 ರೈಲು ನಿಲ್ದಾಣದ ರಹಸ್ಯ",
            "location": "ಓಲ್ಡ್ ಹಾರ್ಬರ್ ರೈಲು ನಿಲ್ದಾಣ",
            "time_period": "1998 ಹಳೆಯ ಪ್ರಕರಣ",
            "briefing": (
                "1998 ರಲ್ಲಿ ಸಂದೇಶವಾಹಕ ಥಾಮಸ್ ರೀಡ್ ರಹಸ್ಯ ಕಾಗದಗಳೊಂದಿಗೆ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ ಕಾಣೆಯಾದರು. "
                "ಈಗ ಹಳೆಯ ದಾಖಲೆಗಳು ಮತ್ತು ಲಾಕರ್ ಕೀ ಸಿಕ್ಕಿವೆ.\n\n"
                "ಸ್ಟೇಷನ್ ಮಾಸ್ಟರ್ Grant 10:45 ಕ್ಕೆ ಬಾಗಿಲು ಮುಚ್ಚಿದೆ ಎನ್ನುತ್ತಾರೆ. Elena 11:05 ಕ್ಕೆ ದೀಪ ಕಂಡರು. "
                "Leo 10:40 ರ ಟ್ರಾಮ್‌ನಲ್ಲಿ ಮನೆಗೆ ಹೋದನು.\n\n"
                "ನಿಮ್ಮ ಕೆಲಸ: ಹಳೆಯ ದಾಖಲೆಗಳನ್ನು ಓದಿ 1998 ರ ಪುಸ್ತಕ ಬದಲಿಸಿದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ."
            ),
            "incident_summary": "10:45 ಕ್ಕೆ ಹೋದೆ ಎಂದು ಸುಳ್ಳು ಹೇಳಿ ಕಾಗದ ಅಡಗಿಸಿದವರು ಯಾರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.",
            "victim_profile": {"name": "Thomas Reid", "occupation": "ಸಂದೇಶವಾಹಕ", "details": "ರಹಸ್ಯ ಕಾಗದಗಳೊಂದಿಗೆ ಕಾಣೆಯಾದರು.", "time_of_death_window": "ಕೊನೆಯ ಬಾರಿ: 11:02 PM, ಅಕ್ಟೋ 14, 1998"},
            "objectives": ["ಹಳೆಯ ಪೆಟ್ಟಿಗೆ ಮತ್ತು ಲಾಕರ್ 14 ಪರೀಕ್ಷಿಸಿ.", "Grant, Elena ಮತ್ತು Leo ಅವರನ್ನು ಪ್ರಶ್ನಿಸಿ.", "ದಾಖಲೆ ಬದಲಿಸಿದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ."],
            "suspects": {
                "suspect_grant": {"occupation": "ನಿವೃತ್ತ ಸ್ಟೇಷನ್ ಮಾಸ್ಟರ್", "relationship_to_victim": "ನಿಲ್ದಾಣ ಮುಖ್ಯಸ್ಥ", "personality": "ಶಾಂತವಾದರೂ ಹಳೆಯ ಪುಸ್ತಕಗಳ ಬಗ್ಗೆ ಜಾಗರೂಕ", "background": "1998 ರ ಕೊನೆಯ ದಾಖಲೆಗೆ ಸಹಿ ಹಾಕಿದ್ದರು.", "alibi_public": "ರಾತ್ರಿ 10:45 ಕ್ಕೆ ಬಾಗಿಲು ಮುಚ್ಚಿದೆ ಎನ್ನುತ್ತಾರೆ."},
                "suspect_elena": {"occupation": "ಮಾಜಿ ಟಿಕೆಟ್ ಕ್ಲರ್ಕ್", "relationship_to_victim": "ಸಾಕ್ಷಿ", "personality": "ಸ್ಪಷ್ಟ ಮತ್ತು ಸಮಯದ ಬಗ್ಗೆ ನಿಖರ", "background": "ಮಧ್ಯರಾತ್ರಿಯವರೆಗೂ ಕಿಟಕಿ 2 ರಲ್ಲಿ ಕೆಲಸ ಮಾಡಿದರು.", "alibi_public": "ರಾತ್ರಿ 11:05 ಕ್ಕೆ Grant ದೀಪ ಕಂಡರು."},
                "suspect_leo": {"occupation": "ಮಾಜಿ ಪೋರ್ಟರ್", "relationship_to_victim": "ನಿಲ್ದಾಣ ಸಿಬ್ಬಂದಿ", "personality": "ಪ್ರಾಮಾಣಿಕ ಮತ್ತು ಸರಳ", "background": "10:30 ರೈಲಿಗೆ ಅಂಚೆ ತುಂಬಿಸಿದನು.", "alibi_public": "10:40 ಟ್ರಾಮ್‌ನಲ್ಲಿ ಮನೆಗೆ ಹೋದನು."},
            },
            "evidence": {
                "ev_ledger_carbon": {"title": "1998 ಕಾರ್ಬನ್ ಕಾಪಿ ಹಾಳೆ", "description": "ರಾತ್ರಿ 11:04 ಕ್ಕೆ Grant ಸೈಡಿಂಗ್ 9 ತೆರೆದಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ.", "location_label": "ಆರ್ಕೈವ್ ಪೆಟ್ಟಿಗೆ #14"},
                "ev_telegram": {"title": "1998 ಬ್ಯಾಂಕ್ ಟೆಲಿಗ್ರಾಂ", "description": "ಒಂದು ವಾರದ ನಂತರ Grant ಗೆ £50,000 ಬಂದಿರುವ ಸಾಕ್ಷ್ಯ.", "location_label": "ಲಾಕರ್ 14"},
                "ev_lantern_note": {"title": "Elena ಅವರ ದೀಪದ ಟಿಪ್ಪಣಿ", "description": "11:05 ಕ್ಕೆ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ Grant ದೀಪ ಕಂಡಿದ್ದಾರೆ.", "location_label": "ಟಿಕೆಟ್ ಕಿಟಕಿ"},
            },
            "scenes": {
                "scene_old_station": {
                    "title": "ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ಸಿಗ್ನಲ್ ಕೊಠಡಿ",
                    "description": "ಹಳೆಯ ಪುಸ್ತಕಗಳು, ತುಕ್ಕು ಹಿಡಿದ ಲಾಕರ್ ಮತ್ತು ದೀಪ ಇಲ್ಲಿವೆ.",
                    "hotspots": {
                        "hs_archive": {"label": "ಆರ್ಕೈವ್ ಪೆಟ್ಟಿಗೆ #14", "description": "1998 ರ ಹಳೆಯ ಕಾರ್ಬನ್ ಹಾಳೆ."},
                        "hs_locker14": {"label": "ಲಾಕರ್ 14", "description": "ಒಳಗೆ ಹಳೆಯ ಬ್ಯಾಂಕ್ ಟೆಲಿಗ್ರಾಂ."},
                        "hs_window": {"label": "ಟಿಕೆಟ್ ಕಿಟಕಿ ಫೈಲ್", "description": "Elena ಉಳಿಸಿಟ್ಟ ಟಿಪ್ಪಣಿಗಳು."},
                    },
                }
            },
            "hints": {
                1: "1998 ರ ಕಾರ್ಬನ್ ಕಾಪಿ ಹಾಳೆಯನ್ನು ಗಮನಿಸಿ ನೋಡಿ.",
                2: "ದೀಪದ ಟಿಪ್ಪಣಿಯನ್ನು £50,000 ಟೆಲಿಗ್ರಾಂ ಜೊತೆ ಹೋಲಿಸಿ.",
                3: "£50,000 ಲಂಚ ಪಡೆದು Arthur Grant ದಾಖಲೆ ಬದಲಿಸಿದ್ದಾರೆ.",
            },
            "contradictions": {
                "contr_grant_ledger": {"title": "ಬದಲಿಸಿದ 1998 ಸಮಯ", "statement_excerpt": "ನಾನು ರಾತ್ರಿ 10:45 ಕ್ಕೆ ಟವರ್ ಮುಚ್ಚಿದೆ.", "explanation": "ಕಾರ್ಬನ್ ಹಾಳೆಯಲ್ಲಿ ರಾತ್ರಿ 11:04 ಕ್ಕೆ A. Grant ಸಹಿ ಇದೆ.", "evidence_title": "1998 ಕಾರ್ಬನ್ ಕಾಪಿ ಹಾಳೆ"}
            },
            "solution": {
                "motive": "ಕಾಗದಗಳನ್ನು ಮರೆಮಾಡಲು Grant £50,000 ಲಂಚ ಪಡೆದರು.",
                "explanation": "10:45 ಕ್ಕೆ ಹೋದೆ ಎಂದು ಸುಳ್ಳು ಹೇಳಿದರು. 11:04 ರ ಕಾರ್ಬನ್ ಹಾಳೆ, 11:05 ರ ದೀಪದ ಟಿಪ್ಪಣಿ ಮತ್ತು £50,000 ಟೆಲಿಗ್ರಾಂ ಸತ್ಯವನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ.",
                "authoritative_timeline": [
                    {"time": "ರಾತ್ರಿ 10:40", "event": "Leo ಟ್ರಾಮ್‌ನಲ್ಲಿ ಮನೆಗೆ ಹೋದನು."},
                    {"time": "ರಾತ್ರಿ 11:04", "event": "Arthur Grant ಸೈಡಿಂಗ್ 9 ತೆರೆದರು."},
                    {"time": "ರಾತ್ರಿ 11:05", "event": "Elena ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ Grant ದೀಪ ಕಂಡರು."},
                ],
            },
        },
    },
}
