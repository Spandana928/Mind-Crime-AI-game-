"""Curated, logically solvable mystery definitions.

CRITICAL: Each case separates public fields from the private `solution` block.
The Midnight Mansion Mystery is the flagship playable case.
"""

CURATED_CASES: list[dict] = [
    {
        "id": "case_midnight_mansion",
        "case_number": "MC-2026-001",
        "title": "The Midnight Mansion Mystery",
        "category": "murder_mystery",
        "difficulty": "detective",
        "location": "Wilson Mansion, Blackwood Ridge",
        "time_period": "Present Day — November Rain",
        "briefing": (
            "At 11:15 PM during a fierce autumn storm, housekeeper Sarah Brown discovered "
            "wealthy industrialist Robert Wilson collapsed beside his mahogany desk inside "
            "the locked-wing study of Wilson Mansion. Four individuals were inside or "
            "recently exited the estate that evening. Preliminary inspection indicates a "
            "deliberately staged confrontation involving a sedative-laced whiskey glass. "
            "Every suspect claims an alibi — but the mansion's records tell a different story."
        ),
        "incident_summary": (
            "Robert Wilson died between 10:15 PM and 10:45 PM inside the first-floor study. "
            "Determine who killed him, establish the motive, dismantle false alibis, and "
            "back your accusation with independently corroborating evidence."
        ),
        "victim_profile": {
            "name": "Robert Wilson",
            "age": 58,
            "occupation": "Founder & CEO, Wilson Logistics Group",
            "details": "Known for ruthless boardroom decisions. Was preparing to restructure partnership stakes the morning after his death.",
            "time_of_death_window": "10:15 PM – 10:45 PM",
        },
        "objectives": [
            "Explore Wilson Mansion scenes and collect key physical and digital evidence.",
            "Interrogate Emily, Daniel, Michael, and Sarah to record their alibis and statements.",
            "Present contradicting evidence to expose who lied about leaving the estate.",
            "Connect motive, opportunity, and corroborating physical evidence on the Evidence Board.",
            "Reconstruct the evening's timeline and submit your final accusation.",
        ],
        "is_curated": True,
        "is_daily": False,
        "is_mock_generated": False,
        "suspects": [
            {
                "id": "suspect_emily",
                "name": "Emily Wilson",
                "age": 49,
                "occupation": "Art Collector & Philanthropist",
                "role_type": "suspect",
                "relationship_to_victim": "Wife",
                "personality": "Calm, poised, and defensively formal under pressure",
                "speaking_style": "Measured, articulate sentences; deflects personal questions with elegance.",
                "background": "Married to Robert for 18 years. Their marriage had grown cold, though she publicly defended his reputation.",
                "avatar_url": "emily-wilson",
                "public_profile": {"alibi_public": "Reading upstairs in the master bedroom from 9:45 PM until midnight."},
                "private_character_data": {
                    "alibi": "I was upstairs in the master bedroom reading with chamomile tea from 9:45 PM onward.",
                    "known_facts": [
                        "fact_emily_1: I argued with Robert earlier at 8:30 PM about his estate plans, not at 10 PM.",
                        "fact_emily_2: I heard heavy footsteps pass the balcony stairs around 10:25 PM, coming from the East Gate wing.",
                        "fact_emily_3: My messages to my lawyer were strictly about preserving my gallery endowment, nothing violent.",
                    ],
                    "private_secrets": [
                        "I consulted an attorney about a divorce settlement earlier this week, which could look suspicious.",
                    ],
                    "allowed_claims": [
                        "I never stepped foot into the study after dinner.",
                    ],
                    "reveal_on_evidence": {
                        "ev_emily_messages": "Those texts to Claire were about a separation agreement, not harming Robert! I was terrified he'd cut funding to the foundation. And I did hear Michael's distinctive dress shoes on the stairs near 10:25 PM.",
                    },
                    "is_culprit": False,
                },
            },
            {
                "id": "suspect_daniel",
                "name": "Daniel Wilson",
                "age": 26,
                "occupation": "Junior Architect",
                "role_type": "suspect",
                "relationship_to_victim": "Son",
                "personality": "Nervous, impatient, and quick to jump to conclusions",
                "speaking_style": "Restless phrasing, defensive interruptions, occasional hesitation.",
                "background": "Deep in private trading debt. Recently begged his father for a bridge loan and was sharply refused.",
                "avatar_url": "daniel-wilson",
                "public_profile": {"alibi_public": "Taking a walk in the glasshouse garden between 10:00 PM and 11:00 PM."},
                "private_character_data": {
                    "alibi": "I went out to the garden conservatory around 10:00 PM to clear my head after arguing with Dad.",
                    "known_facts": [
                        "fact_daniel_1: I had severe debts and sent Dad an angry voice note at 9:15 PM.",
                        "fact_daniel_2: At 10:20 PM, while under the conservatory overhang, I saw the study desk lamp flicker on and saw a dark sedan parked beyond the East Gate.",
                        "fact_daniel_3: I called my broker from the garden at 10:28 PM — my phone records prove I stayed outside.",
                    ],
                    "private_secrets": [
                        "I owe $140,000 in margin losses and hid the notices from Emily.",
                    ],
                    "allowed_claims": [
                        "Okay, I needed money — that doesn't make me a killer!",
                    ],
                    "reveal_on_evidence": {
                        "ev_daniel_phone": "Look at the cell-tower and call duration — I was on the phone begging my broker for 14 minutes straight from 10:20 to 10:34 PM! I even saw Michael's gray sedan creeping back through the East Gate at 10:12 PM.",
                    },
                    "is_culprit": False,
                },
            },
            {
                "id": "suspect_michael",
                "name": "Michael Carter",
                "age": 44,
                "occupation": "Managing Partner, Wilson Logistics Group",
                "role_type": "suspect",
                "relationship_to_victim": "Business Partner",
                "personality": "Confident, charming, calculated, and secretive when cornered",
                "speaking_style": "Crisp executive tone; pivots to doubt and deflects with authority.",
                "background": "Co-built Wilson Logistics alongside Robert. Recently accused internally of routing offshore vendor payments without board approval.",
                "avatar_url": "michael-carter",
                "public_profile": {"alibi_public": "Claims he left the mansion at 9:30 PM and drove straight home."},
                "private_character_data": {
                    "alibi": "I said goodnight to Robert at 9:30 PM and drove straight home. Check the main gate if you like.",
                    "known_facts": [
                        "fact_michael_1: I did meet Robert earlier that evening to talk quarterly forecasts.",
                        "fact_michael_2: Robert drafted a termination notice severing my partnership, effective the following morning.",
                        "fact_michael_3: I keep cufflinks with the monogram 'M.C.' and always wear calfskin dress shoes.",
                    ],
                    "private_secrets": [
                        "I re-entered via the East Gate at 10:14 PM using my spare code to confront Robert before he could file the termination notice and audit report.",
                        "I slipped a concentrated sedative from my travel vial into Robert's decanter while he read the draft audit.",
                        "I tore my monogrammed cufflink thread while forcing the side latch shut at 10:42 PM.",
                    ],
                    "allowed_claims": [
                        "I had already left the mansion by 9:30 PM. I don't understand why you're questioning me.",
                        "Our partnership had normal friction — nothing worth ruining my career over.",
                    ],
                    "reveal_on_evidence": {
                        "ev_security_log": "Fine! I returned briefly at 10:14 PM — I only wanted to speak to Robert about a business matter before morning. That doesn't prove I harmed him!",
                        "ev_termination_letter": "Yes, Robert was trying to push me out unjustly! We argued loudly, I admit that. Still, an argument isn't a murder conviction, Detective.",
                        "ev_cufflink": "Wait... where did you find that? That must have fallen off during our earlier meeting... no, wait — I didn't touch the study decanter!",
                        "ev_audit_ledger": "Those offshore transfers were temporary liquidity bridges... Robert never gave me time to explain before locking the audit binder. Damn him!",
                    },
                    "is_culprit": True,
                },
            },
            {
                "id": "suspect_sarah",
                "name": "Sarah Brown",
                "age": 52,
                "occupation": "Head Housekeeper",
                "role_type": "witness",
                "relationship_to_victim": "Housekeeper",
                "personality": "Quiet, respectful, intensely observant",
                "speaking_style": "Polite, factual, attentive to small household details.",
                "background": "Has managed Wilson Mansion for 15 years. Keeps immaculate records of deliveries, keys, and evening routines.",
                "avatar_url": "sarah-brown",
                "public_profile": {"alibi_public": "Working in the ground-floor kitchen and pantry until 11:00 PM."},
                "private_character_data": {
                    "alibi": "I was closing down the kitchen and polishing silverware from 9:30 PM until I brought fresh water upstairs at 11:15 PM.",
                    "known_facts": [
                        "fact_sarah_1: I served Robert a fresh sealed glass of whiskey at 9:45 PM — no unusual smell or residue.",
                        "fact_sarah_2: At 10:16 PM the kitchen chime flashed for the East Gate keypad — the spare partner code was used.",
                        "fact_sarah_3: When I discovered Robert at 11:15 PM, the decanter cap was crooked and a faint metallic glitter sat beside the study latch.",
                    ],
                    "private_secrets": [
                        "I overheard Michael shouting about 'burying the audit' through the pantry vent around 10:25 PM, though I was too frightened to intervene.",
                    ],
                    "allowed_claims": [
                        "I only want the truth for Mr. Wilson.",
                    ],
                    "reveal_on_evidence": {
                        "ev_witness_sarah": "Yes, Detective — I'm certain the second chime was 10:16 PM. Only Robert and Mr. Carter knew the East Gate spare code.",
                    },
                    "is_culprit": False,
                },
            },
        ],
        "evidence": [
            {
                "id": "ev_security_log",
                "title": "East Gate Security Camera & Keypad Log",
                "category": "security_record",
                "description": "Digital access log showing Michael Carter's spare keypad code re-entering the East Gate at 10:14 PM and exiting at 10:43 PM.",
                "document_text": (
                    "WILSON ESTATE SECURITY — LOG #448\n"
                    "21:31:04  MAIN_GATE    EXIT   Vehicle: Gray Sedan (M. Carter)\n"
                    "22:14:22  EAST_GATE    ENTRY  Keypad Code #02 (Partner Spare - M. Carter)\n"
                    "22:14:49  STUDY_HALL   MOTION Triggered (East Wing Corridor)\n"
                    "22:43:08  EAST_GATE    EXIT   Keypad Code #02 (Partner Spare - M. Carter)\n"
                    "22:44:01  EAST_DRIVE   CAMERA Unlit gray sedan departs ridge road"
                ),
                "location_label": "Mansion Security Panel",
                "discovery_time_label": "11:40 PM",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_michael", "suspect_sarah"],
            },
            {
                "id": "ev_termination_letter",
                "title": "Unsigned Business Termination Letter",
                "category": "document",
                "description": "Draft letter prepared by Robert Wilson terminating Michael Carter's partnership effective 9:00 AM the next morning.",
                "document_text": (
                    "CONFIDENTIAL — WILSON LOGISTICS GROUP\n"
                    "TO: Michael Carter, Managing Partner\n"
                    "DATE: Effective Immediately (Next Business Day, 09:00 AM)\n"
                    "RE: Immediate Removal & Forensic Referral\n\n"
                    "Following discovery of unauthorized wire transfers totaling $2.8M, "
                    "your partnership stake is hereby suspended pending criminal referral."
                ),
                "location_label": "Study Mahogany Desk",
                "discovery_time_label": "11:48 PM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_michael"],
            },
            {
                "id": "ev_cufflink",
                "title": "Bent Silver Cufflink ('M.C.')",
                "category": "physical_object",
                "description": "A monogrammed silver cufflink wedged beneath the study side-latch, carrying trace amber glass residue matching the spilled whiskey decanter.",
                "document_text": (
                    "PHYSICAL EXHIBIT #03\n"
                    "Item: Brushed silver oval cufflink, engraved initials 'M.C.'\n"
                    "Recovery: Wedged behind the interior brass bolt of the study side door.\n"
                    "Lab Note: Trace droplets on clasp match both the sedative compound and "
                    "single-malt residue from Robert Wilson's desk decanter."
                ),
                "location_label": "Study Side Door Latch",
                "discovery_time_label": "12:05 AM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_michael"],
            },
            {
                "id": "ev_audit_ledger",
                "title": "Confidential Offshore Audit Ledger",
                "category": "financial_record",
                "description": "Binder page documenting $2.8M routed to shell accounts tied to Michael Carter's sole signature.",
                "document_text": (
                    "FORENSIC AUDIT EXTRACT — CONFIDENTIAL\n"
                    "Account: Vesta Maritime Holdings (Shell Entity)\n"
                    "Authorized Signatory: M. Carter (Sole Override)\n"
                    "Total Discrepancy: $2,840,000 over 14 months\n"
                    "Annotation in R. Wilson's hand: 'Hand to prosecutor — 9 AM sharp.'"
                ),
                "location_label": "Study Hidden Safe",
                "discovery_time_label": "12:12 AM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_michael"],
            },
            {
                "id": "ev_whiskey_glass",
                "title": "Tampered Whiskey Decanter & Sedative Trace",
                "category": "forensic_report",
                "description": "Preliminary toxicology note confirming concentrated chloral-based sedative added after 9:45 PM, plus partial gloved smear on the stopper.",
                "document_text": (
                    "PRELIMINARY TOXICOLOGY NOTE\n"
                    "Sample: Study decanter & crystal tumbler.\n"
                    "Finding: Lethal concentration of fast-acting sedative dissolved in alcohol.\n"
                    "Comparison: Untouched bottle in pantry tested negative — contamination occurred inside the study."
                ),
                "location_label": "Study Side Table",
                "discovery_time_label": "12:18 AM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_michael", "suspect_sarah"],
            },
            {
                "id": "ev_daniel_phone",
                "title": "Daniel's Phone & Cell-Tower Record",
                "category": "message",
                "description": "Carrier log proving Daniel stayed on an outgoing call from the garden conservatory between 10:20 PM and 10:34 PM.",
                "document_text": (
                    "CARRIER CALL RECORD — DANIEL WILSON\n"
                    "21:15  OUT  R. Wilson (Voice Note, 00:42 — heated tone)\n"
                    "22:20  OUT  Horizon Brokerage (Duration: 14m 12s)\n"
                    "Tower Sector: South Conservatory / Garden Perimeter."
                ),
                "location_label": "Garden Conservatory Bench",
                "discovery_time_label": "11:55 PM",
                "is_initial": False,
                "is_red_herring": True,
                "related_suspect_ids": ["suspect_daniel"],
            },
            {
                "id": "ev_emily_messages",
                "title": "Emily's Encrypted Attorney Messages",
                "category": "message",
                "description": "Text thread with divorce counsel discussing separation rights and museum endowment — no mention of harm or late meetings.",
                "document_text": (
                    "MESSAGE EXPORT — EMILY WILSON\n"
                    "20:42  To Claire (Counsel): 'I will file for separation Monday. I only want the gallery protected.'\n"
                    "21:58  To Claire: 'Reading upstairs tonight. Not going back down to argue.'"
                ),
                "location_label": "Master Hallway Tablet",
                "discovery_time_label": "12:02 AM",
                "is_initial": True,
                "is_red_herring": True,
                "related_suspect_ids": ["suspect_emily"],
            },
            {
                "id": "ev_witness_sarah",
                "title": "Sarah Brown's Signed Witness Statement",
                "category": "witness_statement",
                "description": "Detailed log confirming the study whiskey was uncontaminated at 9:45 PM and the East Gate chime sounded at 10:16 PM.",
                "document_text": (
                    "WITNESS STATEMENT — SARAH BROWN\n"
                    "At 9:45 PM I placed the fresh decanter on Mr. Wilson's tray. It smelled normal and the stopper was seated squarely.\n"
                    "At 10:16 PM the kitchen panel chimed for the East Gate. Minutes later I heard raised voices about an 'audit' through the pantry vent."
                ),
                "location_label": "Kitchen Pantry Logbook",
                "discovery_time_label": "11:50 PM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_sarah", "suspect_michael"],
            },
        ],
        "scenes": [
            {
                "id": "scene_mansion_study",
                "title": "The Locked-Wing Study",
                "description": "Rain hammers the tall arched windows. Robert Wilson's mahogany desk dominates the room beneath a flickering brass lamp.",
                "theme": "mansion_study",
                "background_asset": "mansion-study",
                "scene_configuration": {
                    "hotspots": [
                        {
                            "id": "hs_desk",
                            "x": 0.44,
                            "y": 0.56,
                            "width": 0.14,
                            "height": 0.14,
                            "label": "Mahogany Desk",
                            "description": "Draft documents scattered beneath a warm banker's lamp.",
                            "evidence_id": "ev_termination_letter",
                        },
                        {
                            "id": "hs_decanter",
                            "x": 0.24,
                            "y": 0.62,
                            "width": 0.12,
                            "height": 0.14,
                            "label": "Whiskey Decanter",
                            "description": "A crystal decanter and half-empty tumbler on the side table.",
                            "evidence_id": "ev_whiskey_glass",
                        },
                        {
                            "id": "hs_latch",
                            "x": 0.78,
                            "y": 0.52,
                            "width": 0.11,
                            "height": 0.15,
                            "label": "Side Door Latch",
                            "description": "Something metallic glints near the brass bolt.",
                            "evidence_id": "ev_cufflink",
                        },
                        {
                            "id": "hs_safe",
                            "x": 0.63,
                            "y": 0.36,
                            "width": 0.11,
                            "height": 0.14,
                            "label": "Wall Safe Behind Portrait",
                            "description": "A slightly ajar steel safe concealed behind an oil painting.",
                            "evidence_id": "ev_audit_ledger",
                        },
                    ]
                },
            },
            {
                "id": "scene_mansion_grounds",
                "title": "East Gate & Garden Conservatory",
                "description": "Fog coils around the iron East Gate and wet glasshouse panels overlooking the estate ridge road.",
                "theme": "mansion_grounds",
                "background_asset": "mansion-grounds",
                "scene_configuration": {
                    "hotspots": [
                        {
                            "id": "hs_keypad",
                            "x": 0.28,
                            "y": 0.48,
                            "width": 0.12,
                            "height": 0.14,
                            "label": "East Gate Keypad",
                            "description": "Digital security panel recording late-night entry codes.",
                            "evidence_id": "ev_security_log",
                        },
                        {
                            "id": "hs_bench",
                            "x": 0.66,
                            "y": 0.64,
                            "width": 0.13,
                            "height": 0.14,
                            "label": "Conservatory Bench",
                            "description": "A rain-flecked phone receipt slipped beside a flower pot.",
                            "evidence_id": "ev_daniel_phone",
                        },
                        {
                            "id": "hs_pantry",
                            "x": 0.50,
                            "y": 0.40,
                            "width": 0.12,
                            "height": 0.13,
                            "label": "Pantry Log Window",
                            "description": "Sarah's neatly kept kitchen logbook rests inside the sill.",
                            "evidence_id": "ev_witness_sarah",
                        },
                    ]
                },
            },
        ],
        "relationships": [
            {"source": "suspect_michael", "target": "ev_security_log", "type": "contradicts", "label": "Refutes 9:30 PM departure claim"},
            {"source": "suspect_michael", "target": "ev_termination_letter", "type": "possible_motive", "label": "Threatened removal"},
            {"source": "suspect_michael", "target": "ev_cufflink", "type": "related_to", "label": "Monogrammed physical match"},
            {"source": "suspect_daniel", "target": "ev_daniel_phone", "type": "confirms_alibi", "label": "Call placed from garden"},
        ],
        "solution": {
            "culprit_id": "suspect_michael",
            "motive": "Preventing Robert Wilson from terminating his partnership and exposing $2.84M in unauthorized offshore transfers.",
            "motive_keywords": ["embezzlement", "offshore", "audit", "termination", "partnership", "fraud", "business", "money", "2.8", "conflict"],
            "required_evidence_ids": [
                "ev_security_log",
                "ev_termination_letter",
                "ev_cufflink",
                "ev_audit_ledger",
                "ev_whiskey_glass",
            ],
            "explanation": (
                "Michael Carter left the main gate at 9:31 PM to create the appearance of departing, "
                "then doubled back via the East Gate at 10:14 PM using his spare partner code (#02). "
                "Robert had uncovered $2.84M routed by Michael into a shell company and drafted an immediate "
                "termination and criminal referral for 9:00 AM the next morning. During their heated confrontation "
                "inside the study (overheard by Sarah Brown through the pantry vent), Michael laced the whiskey "
                "decanter with a concentrated sedative. While pulling the side latch shut at 10:42 PM, his "
                "monogrammed silver cufflink ('M.C.') snagged behind the brass bolt, carrying trace droplets of "
                "both the sedative and single-malt whiskey. Daniel's phone record and Emily's attorney messages "
                "serve as plausible red herrings, but independently corroborated physical, digital, and witness "
                "evidence squarely prove Michael Carter's guilt."
            ),
            "authoritative_timeline": [
                {"time": "8:30 PM", "event": "Emily argues with Robert about estate and gallery plans."},
                {"time": "9:15 PM", "event": "Daniel sends an angry voice note over his denied loan."},
                {"time": "9:31 PM", "event": "Michael drives out the Main Gate to stage his alibi."},
                {"time": "9:45 PM", "event": "Sarah serves Robert an untouched, sealed whiskey decanter."},
                {"time": "10:14 PM", "event": "Michael re-enters through the East Gate using spare code #02."},
                {"time": "10:16 PM", "event": "Sarah notes the East Gate panel chime in the kitchen."},
                {"time": "10:20–10:34 PM", "event": "Daniel speaks to his broker from the garden conservatory."},
                {"time": "10:25 PM", "event": "Michael argues with Robert over the audit and doses the decanter."},
                {"time": "10:42 PM", "event": "Michael snags his 'M.C.' cufflink on the study latch and flees."},
                {"time": "11:15 PM", "event": "Sarah discovers Robert collapsed inside the study."},
            ],
            "hint_ladder": [
                {
                    "level": 1,
                    "text": "Compare every suspect's departure time against the estate's digital entry records and kitchen logs.",
                    "related_evidence_ids": ["ev_security_log"],
                },
                {
                    "level": 2,
                    "text": "One suspect's alibi is directly broken by the East Gate keypad log — examine the study's locked side latch and hidden safe for corroborating physical proof.",
                    "related_evidence_ids": ["ev_security_log", "ev_cufflink", "ev_audit_ledger"],
                },
                {
                    "level": 3,
                    "text": "Review the conflict between Michael Carter's 9:30 PM exit claim and Keypad Code #02 at 10:14 PM, then inspect the monogrammed cufflink and the unsigned termination letter.",
                    "related_evidence_ids": ["ev_security_log", "ev_cufflink", "ev_termination_letter"],
                },
            ],
            "contradictions": [
                {
                    "id": "contr_michael_alibi",
                    "title": "False Departure Alibi",
                    "suspect_id": "suspect_michael",
                    "suspect_name": "Michael Carter",
                    "statement_excerpt": "I had already left the mansion at 9:30 PM and drove straight home.",
                    "evidence_id": "ev_security_log",
                    "evidence_title": "East Gate Security Camera & Keypad Log",
                    "confidence": "proven",
                    "explanation": "East Gate Keypad Code #02 (assigned solely to partner M. Carter) re-entered at 10:14 PM and exited at 10:43 PM.",
                },
                {
                    "id": "contr_michael_decanter",
                    "title": "Physical Link to Tampered Study Latch",
                    "suspect_id": "suspect_michael",
                    "suspect_name": "Michael Carter",
                    "statement_excerpt": "I didn't touch the study decanter or linger by the door.",
                    "evidence_id": "ev_cufflink",
                    "evidence_title": "Bent Silver Cufflink ('M.C.')",
                    "confidence": "proven",
                    "explanation": "The engraved 'M.C.' cufflink behind the study bolt carried residue matching the drugged whiskey decanter.",
                },
            ],
            "scoring_rubric": {"culprit": 40, "motive": 15, "evidence": 20, "reasoning": 15, "timeline": 10},
        },
    },
    {
        "id": "case_crimson_diamond",
        "case_number": "MC-2026-002",
        "title": "The Vanishing Crimson Star",
        "category": "grand_theft",
        "difficulty": "rookie",
        "location": "Aurelia National Museum, Vault Gallery",
        "time_period": "Present Day — Gala Night",
        "briefing": (
            "During a 9-minute power flicker at the Aurelia National Museum gala, the famed "
            "Crimson Star diamond disappeared from its laser-guarded glass plinth. Only three "
            "staff members retained override privileges inside the gallery wing."
        ),
        "incident_summary": "Identify who lifted the Crimson Star diamond during the staged blackout and recover the proof.",
        "victim_profile": {
            "name": "Aurelia National Museum",
            "age": 0,
            "occupation": "Cultural Institution",
            "details": "The Crimson Star is insured for $42 million and was loaned exclusively for the autumn exhibition.",
            "time_of_death_window": "Blackout: 8:42 PM – 8:51 PM",
        },
        "objectives": [
            "Inspect the Vault Gallery and Security Booth for override traces.",
            "Question the curator, chief engineer, and gala guard.",
            "Identify the inside thief and submit your accusation.",
        ],
        "is_curated": True,
        "is_daily": False,
        "is_mock_generated": False,
        "suspects": [
            {
                "id": "suspect_nora",
                "name": "Nora Vance",
                "age": 38,
                "occupation": "Chief Curator",
                "role_type": "suspect",
                "relationship_to_victim": "Exhibition Lead",
                "personality": "Warm, anxious, protective of museum reputation",
                "speaking_style": "Quick, passionate, slightly breathless.",
                "background": "Oversaw installation of the Crimson Star.",
                "avatar_url": "emily-wilson",
                "public_profile": {"alibi_public": "Giving a keynote toast in the Rotunda at 8:40 PM."},
                "private_character_data": {
                    "alibi": "I was standing on the Rotunda stage in front of 200 guests when the lights dipped.",
                    "known_facts": ["fact_nora_1: 200 guests filmed my toast on their phones during the blackout."],
                    "private_secrets": ["I forgot to lock the backup catalog drawer earlier that afternoon."],
                    "allowed_claims": ["Everyone saw me on stage!"],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
            {
                "id": "suspect_victor",
                "name": "Victor Hale",
                "age": 41,
                "occupation": "Lead Security Engineer",
                "role_type": "suspect",
                "relationship_to_victim": "Systems Administrator",
                "personality": "Stoic, overly technical, evasive about badge logs",
                "speaking_style": "Clipped jargon, dismissive of 'software glitches'.",
                "background": "Designed the vault relay loop. Recently defaulted on a waterfront property mortgage.",
                "avatar_url": "michael-carter",
                "public_profile": {"alibi_public": "Claims he was resetting breakers in the basement sub-panel."},
                "private_character_data": {
                    "alibi": "I was two floors down restarting the basement breaker relay the entire time.",
                    "known_facts": [
                        "fact_victor_1: I have master diagnostic clearance for the gallery sensor loop.",
                        "fact_victor_2: My maintenance bag holds anti-static velvet pouches.",
                    ],
                    "private_secrets": [
                        "I scheduled the 9-minute voltage drop remotely and swapped the diamond for a cubic replica while on the gallery floor.",
                    ],
                    "allowed_claims": ["The badge log must have suffered a clock-drift glitch."],
                    "reveal_on_evidence": {
                        "ev_vault_badge": "That diagnostic badge read doesn't prove I opened the plinth! I... okay, I checked the vault briefly.",
                        "ev_velvet_thread": "Blue anti-static fiber is standard issue across maintenance — surely anyone could drop it.",
                    },
                    "is_culprit": True,
                },
            },
            {
                "id": "suspect_maya",
                "name": "Maya Lin",
                "age": 29,
                "occupation": "Floor Security Guard",
                "role_type": "witness",
                "relationship_to_victim": "On-Duty Officer",
                "personality": "Alert, dutiful, blunt",
                "speaking_style": "Direct, radio-log precision.",
                "background": "Patrolled the North Corridor during the gala.",
                "avatar_url": "sarah-brown",
                "public_profile": {"alibi_public": "Holding the North Corridor fire doors during the blackout."},
                "private_character_data": {
                    "alibi": "I locked the North Corridor exits per blackout protocol and saw Victor jog past holding a black toolkit at 8:49 PM.",
                    "known_facts": ["fact_maya_1: Victor exited the Vault corridor carrying a heavy black tool bag at 8:49 PM."],
                    "private_secrets": [],
                    "allowed_claims": ["I followed every emergency rule by the book."],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
        ],
        "evidence": [
            {
                "id": "ev_vault_badge",
                "title": "Vault Diagnostic Override Log",
                "category": "security_record",
                "description": "Engineering badge VH-09 disabled the laser plinth from inside the gallery at 8:44 PM.",
                "document_text": "8:42:10 REMOTE POWER DROP — IP: ENG-TERMINAL-2\n8:44:05 LASER PLINTH BYPASS — BADGE: VH-09 (V. Hale)\n8:47:50 PLINTH RELOCKED",
                "location_label": "Vault Sensor Terminal",
                "discovery_time_label": "9:15 PM",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_victor"],
            },
            {
                "id": "ev_velvet_thread",
                "title": "Anti-Static Velvet Fiber & Gloved Print",
                "category": "physical_object",
                "description": "Blue anti-static fiber from an engineer's pouch snagged inside the plinth hinge.",
                "document_text": "Lab Match: Identical weave to the lined pouches assigned to Lead Security Engineer Victor Hale.",
                "location_label": "Glass Plinth Hinge",
                "discovery_time_label": "9:22 PM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_victor"],
            },
            {
                "id": "ev_foreclosure",
                "title": "Property Default Notice",
                "category": "financial_record",
                "description": "Final notice demanding $480,000 within 10 days, addressed to Victor Hale.",
                "document_text": "FINAL FORECLOSURE NOTICE — Debtor: Victor Hale. Balance Due: $480,000.",
                "location_label": "Engineering Locker",
                "discovery_time_label": "9:30 PM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_victor"],
            },
            {
                "id": "ev_rotunda_clip",
                "title": "Gala Toast Timestamp Video",
                "category": "photograph",
                "description": "Guest footage confirming Nora Vance stayed on stage continuously from 8:38 PM to 8:53 PM.",
                "document_text": "Metadata: 20:38–20:53 continuous stream. Nora Vance clearly visible holding microphone.",
                "location_label": "Rotunda Media Desk",
                "discovery_time_label": "9:10 PM",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_nora"],
            },
            {
                "id": "ev_guard_log",
                "title": "Maya's Radio Blackout Log",
                "category": "witness_statement",
                "description": "Confirms Victor jogged out of the Vault wing carrying a black toolkit at 8:49 PM.",
                "document_text": "20:49 RADIO NOTE: Observed Eng. Hale exiting Vault corridor heading east with padded black tool case.",
                "location_label": "North Security Desk",
                "discovery_time_label": "9:28 PM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_maya", "suspect_victor"],
            },
        ],
        "scenes": [
            {
                "id": "scene_museum_vault",
                "title": "The Vault Gallery",
                "description": "Spotlights glow dimly over the empty plinth where the Crimson Star rested.",
                "theme": "museum_vault",
                "background_asset": "museum-vault",
                "scene_configuration": {
                    "hotspots": [
                        {"id": "hs_plinth", "x": 0.48, "y": 0.55, "width": 0.14, "height": 0.16, "label": "Empty Diamond Plinth", "evidence_id": "ev_velvet_thread"},
                        {"id": "hs_terminal", "x": 0.22, "y": 0.48, "width": 0.13, "height": 0.14, "label": "Sensor Override Console", "evidence_id": "ev_vault_badge"},
                        {"id": "hs_locker", "x": 0.78, "y": 0.52, "width": 0.12, "height": 0.16, "label": "Engineer Locker", "evidence_id": "ev_foreclosure"},
                        {"id": "hs_guard", "x": 0.62, "y": 0.70, "width": 0.12, "height": 0.12, "label": "North Desk Radio Log", "evidence_id": "ev_guard_log"},
                    ]
                },
            }
        ],
        "relationships": [
            {"source": "suspect_victor", "target": "ev_vault_badge", "type": "contradicts", "label": "Disproves basement alibi"},
        ],
        "solution": {
            "culprit_id": "suspect_victor",
            "motive": "Clearing a looming $480,000 property foreclosure by stealing and fencing the Crimson Star diamond.",
            "motive_keywords": ["debt", "foreclosure", "money", "mortgage", "480", "steal", "financial"],
            "required_evidence_ids": ["ev_vault_badge", "ev_velvet_thread", "ev_foreclosure"],
            "explanation": (
                "Lead Security Engineer Victor Hale triggered a remote voltage drop from Engineering Terminal 2, "
                "then personally used badge VH-09 to bypass the laser plinth at 8:44 PM. Fibers from his assigned "
                "anti-static velvet pouch snagged inside the hinge, Maya witnessed him rushing from the wing at "
                "8:49 PM, and his locker held an urgent $480,000 foreclosure notice."
            ),
            "authoritative_timeline": [
                {"time": "8:42 PM", "event": "Victor triggers remote power drop from Engineering Terminal 2."},
                {"time": "8:44 PM", "event": "Badge VH-09 bypasses the Vault Gallery plinth lasers."},
                {"time": "8:49 PM", "event": "Maya sees Victor exiting the Vault corridor with a black tool case."},
            ],
            "hint_ladder": [
                {"level": 1, "text": "Check who had direct override privileges during the 9-minute blackout.", "related_evidence_ids": ["ev_vault_badge"]},
                {"level": 2, "text": "Compare the badge log and velvet fiber against the engineering locker.", "related_evidence_ids": ["ev_velvet_thread", "ev_foreclosure"]},
                {"level": 3, "text": "Victor Hale claimed to be in the basement, yet Badge VH-09 bypassed the plinth upstairs.", "related_evidence_ids": ["ev_vault_badge"]},
            ],
            "contradictions": [
                {
                    "id": "contr_victor_basement",
                    "title": "Badge Used Inside Vault Gallery",
                    "suspect_id": "suspect_victor",
                    "suspect_name": "Victor Hale",
                    "statement_excerpt": "I was two floors down restarting the basement breaker relay the entire time.",
                    "evidence_id": "ev_vault_badge",
                    "evidence_title": "Vault Diagnostic Override Log",
                    "confidence": "proven",
                    "explanation": "Badge VH-09 disabled the laser plinth inside the Vault Gallery at 8:44 PM.",
                }
            ],
            "scoring_rubric": {"culprit": 40, "motive": 15, "evidence": 20, "reasoning": 15, "timeline": 10},
        },
    },
    {
        "id": "case_ghost_protocol",
        "case_number": "MC-2026-003",
        "title": "Ghost Packet: Operation Mirror",
        "category": "cybercrime",
        "difficulty": "detective",
        "location": "Helios FinTech Sandbox Lab (Fictional)",
        "time_period": "Present Day — Simulated Cyber Incident",
        "briefing": (
            "Inside the fictional Helios FinTech server wing, an encrypted ledger backup was "
            "exfiltrated through a maintenance proxy at 02:18 AM. All evidence is isolated "
            "inside this fictional incident simulation. Uncover the insider who leaked the keys."
        ),
        "incident_summary": "Trace fictional access logs, signed commit timestamps, and badge entries to identify the insider.",
        "victim_profile": {
            "name": "Helios FinTech (Fictional)",
            "age": 0,
            "occupation": "Simulated Financial Lab",
            "details": "Proprietary risk-modeling archive copied onto an external drive.",
            "time_of_death_window": "Exfiltration: 02:12 AM – 02:21 AM",
        },
        "objectives": [
            "Inspect the simulated SOC Console and Server Rack room.",
            "Interview Dev Lead Arav, Analyst Clara, and Contractor Owen.",
            "Pinpoint the insider who authorized the ghost proxy.",
        ],
        "is_curated": True,
        "is_daily": False,
        "is_mock_generated": False,
        "suspects": [
            {
                "id": "suspect_arav",
                "name": "Arav Mehta",
                "age": 34,
                "occupation": "Principal Infrastructure Engineer",
                "role_type": "suspect",
                "relationship_to_victim": "Core Admin",
                "personality": "Composed, analytical, slightly sarcastic",
                "speaking_style": "Precise technical clarity.",
                "background": "Manages encrypted key rotations. Was asleep across town during the alert.",
                "avatar_url": "daniel-wilson",
                "public_profile": {"alibi_public": "At home; on-call phone received the automated alert at 02:22 AM."},
                "private_character_data": {
                    "alibi": "I was home asleep until PagerDuty woke me at 02:22 AM.",
                    "known_facts": ["fact_arav_1: The maintenance proxy script requires hardware token #3."],
                    "private_secrets": [],
                    "allowed_claims": ["I didn't commit anything after 19:00."],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
            {
                "id": "suspect_owen",
                "name": "Owen Mercer",
                "age": 31,
                "occupation": "Security Audit Contractor",
                "role_type": "suspect",
                "relationship_to_victim": "External Contractor",
                "personality": "Charming, defensive, blames automated scripts",
                "speaking_style": "Smooth excuses, shifts suspicion to Arav.",
                "background": "Contract was not renewed. Was physically on site for 'overnight patching'.",
                "avatar_url": "michael-carter",
                "public_profile": {"alibi_public": "Claims he stayed strictly in the break room running passive scans."},
                "private_character_data": {
                    "alibi": "I sat in the break room drinking coffee while my laptop ran passive diagnostics.",
                    "known_facts": ["fact_owen_1: My engagement ends Friday and Helios declined to renew."],
                    "private_secrets": ["I plugged an unauthorized USB bridge into Rack C4 at 02:14 AM using a cloned token."],
                    "allowed_claims": ["Check Arav's team — contractors don't touch Rack C4."],
                    "reveal_on_evidence": {
                        "ev_proxy_log": "Okay, my SSH key appeared on the proxy jump box, maybe someone spoofed my laptop session!",
                        "ev_rack_usb": "Damn... I only meant to copy the risk model before they cut my contract without credit!",
                    },
                    "is_culprit": True,
                },
            },
            {
                "id": "suspect_clara",
                "name": "Clara Reyes",
                "age": 28,
                "occupation": "SOC Night Analyst",
                "role_type": "witness",
                "relationship_to_victim": "On-Shift Observer",
                "personality": "Methodical, vigilant, straightforward",
                "speaking_style": "Short factual bullet-style answers.",
                "background": "Flagged the spike and locked down the subnet at 02:21 AM.",
                "avatar_url": "sarah-brown",
                "public_profile": {"alibi_public": "Monitoring SOC alerts from Glass Booth B all night."},
                "private_character_data": {
                    "alibi": "I stayed in Booth B watching traffic spikes and locked the subnet at 02:21 AM.",
                    "known_facts": ["fact_clara_1: Rack C4 door badge swiped once at 02:13 AM — Contractor Pass #11."],
                    "private_secrets": [],
                    "allowed_claims": ["The timeline logs don't lie."],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
        ],
        "evidence": [
            {
                "id": "ev_proxy_log",
                "title": "Fictional Proxy Jump-Box Log",
                "category": "security_record",
                "description": "Simulated session record showing SSH key `omercer-audit` tunneling archive.enc from Rack C4.",
                "document_text": "02:14:11 AUTH  KEY=omercer-audit  SRC=RACK-C4-LOCAL\n02:18:02 XFER  FILE=risk_archive.enc  SIZE=4.2GB\n02:21:00 BLOCK SOC-LOCKDOWN (C. Reyes)",
                "location_label": "SOC Console",
                "discovery_time_label": "03:00 AM",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_owen"],
            },
            {
                "id": "ev_rack_usb",
                "title": "Hidden USB Bridge & Contractor Badge Print",
                "category": "physical_object",
                "description": "Micro USB bridge taped behind Rack C4 carrying a latent smudge matching Contractor Pass #11.",
                "document_text": "Hardware Exhibit: Encrypted USB bridge plugged into Port 04. Door access: Contractor Pass #11 (Owen Mercer) at 02:13:09.",
                "location_label": "Server Rack C4",
                "discovery_time_label": "03:18 AM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_owen"],
            },
            {
                "id": "ev_nonrenewal",
                "title": "Contract Non-Renewal Notice",
                "category": "document",
                "description": "Email terminating Owen Mercer's retainer with Helios effective Friday.",
                "document_text": "SUBJECT: Audit Engagement Conclusion\nNotice: Your consulting agreement ends Friday without renewal.",
                "location_label": "Break Room Desk",
                "discovery_time_label": "03:24 AM",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_owen"],
            },
            {
                "id": "ev_arav_vpn",
                "title": "Arav's Home ISP Verification",
                "category": "security_record",
                "description": "Confirms zero VPN traffic from Arav's credentials until 02:22 AM alert acknowledgment.",
                "document_text": "VPN STATUS: ametha — Offline 19:04 to 02:22 AM.",
                "location_label": "SOC Console",
                "discovery_time_label": "03:05 AM",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_arav"],
            },
        ],
        "scenes": [
            {
                "id": "scene_cyber_soc",
                "title": "Helios Server Wing & SOC",
                "description": "Blue status LEDs pulse down rows of cold server racks behind the glass analyst booth.",
                "theme": "cyber_lab",
                "background_asset": "cyber-lab",
                "scene_configuration": {
                    "hotspots": [
                        {"id": "hs_rack", "x": 0.68, "y": 0.48, "width": 0.14, "height": 0.18, "label": "Server Rack C4", "evidence_id": "ev_rack_usb"},
                        {"id": "hs_soc", "x": 0.30, "y": 0.56, "width": 0.14, "height": 0.14, "label": "SOC Terminal", "evidence_id": "ev_proxy_log"},
                        {"id": "hs_break", "x": 0.50, "y": 0.72, "width": 0.12, "height": 0.12, "label": "Contractor Folder", "evidence_id": "ev_nonrenewal"},
                    ]
                },
            }
        ],
        "relationships": [
            {"source": "suspect_owen", "target": "ev_proxy_log", "type": "contradicts", "label": "Key used during break-room alibi"},
        ],
        "solution": {
            "culprit_id": "suspect_owen",
            "motive": "Retaliation and theft of proprietary risk models after his consulting contract was not renewed.",
            "motive_keywords": ["contract", "retaliation", "non-renewal", "revenge", "model", "steal", "terminated", "fired"],
            "required_evidence_ids": ["ev_proxy_log", "ev_rack_usb", "ev_nonrenewal"],
            "explanation": (
                "Owen Mercer swiped Contractor Pass #11 into Server Rack C4 at 02:13 AM, planted a micro USB "
                "bridge, and used his own audit SSH key to exfiltrate risk_archive.enc before Clara locked down "
                "the subnet at 02:21 AM."
            ),
            "authoritative_timeline": [
                {"time": "02:13 AM", "event": "Contractor Pass #11 opens Server Rack C4."},
                {"time": "02:14 AM", "event": "SSH key omercer-audit initiates local archive transfer."},
                {"time": "02:21 AM", "event": "Clara triggers subnet lockdown and pages Arav."},
            ],
            "hint_ladder": [
                {"level": 1, "text": "Examine which SSH key actually moved the archive file.", "related_evidence_ids": ["ev_proxy_log"]},
                {"level": 2, "text": "Check the physical badge entry at Rack C4 against the contractor's break-room claim.", "related_evidence_ids": ["ev_rack_usb"]},
                {"level": 3, "text": "Owen Mercer's pass #11 and contract non-renewal point directly to motive and access.", "related_evidence_ids": ["ev_nonrenewal"]},
            ],
            "contradictions": [
                {
                    "id": "contr_owen_rack",
                    "title": "Physical Access to Rack C4",
                    "suspect_id": "suspect_owen",
                    "suspect_name": "Owen Mercer",
                    "statement_excerpt": "I sat in the break room drinking coffee while my laptop ran passive diagnostics.",
                    "evidence_id": "ev_rack_usb",
                    "evidence_title": "Hidden USB Bridge & Contractor Badge Print",
                    "confidence": "proven",
                    "explanation": "Contractor Pass #11 entered Rack C4 at 02:13 AM right before the 02:14 AM exfiltration.",
                }
            ],
            "scoring_rubric": {"culprit": 40, "motive": 15, "evidence": 20, "reasoning": 15, "timeline": 10},
        },
    },
    {
        "id": "case_forgotten_station",
        "case_number": "MC-2026-004",
        "title": "Platform 9: The 1998 Cold File",
        "category": "cold_case",
        "difficulty": "detective",
        "location": "Old Harbour Train Station (Archived)",
        "time_period": "1998 Archive Reopened",
        "briefing": (
            "Twenty-eight years ago, archival courier Thomas Reid vanished after entering Platform 9 "
            "with a sealed diplomatic pouch. Newly digitized telegram records and a recovered locker "
            "key reopen the cold file. Can you solve what detectives missed in 1998?"
        ),
        "incident_summary": "Cross-reference archived witness statements and telegram logs to uncover who intercepted the courier.",
        "victim_profile": {
            "name": "Thomas Reid",
            "age": 36,
            "occupation": "Diplomatic Courier",
            "details": "Disappeared carrying sealed treaty memoranda.",
            "time_of_death_window": "Last seen: 11:02 PM, Oct 14, 1998",
        },
        "objectives": [
            "Search the archived station office and locker room clues.",
            "Interrogate Stationmaster Grant, Clerk Elena, and Porter Leo.",
            "Expose the altered 1998 dispatch ledger.",
        ],
        "is_curated": True,
        "is_daily": False,
        "is_mock_generated": False,
        "suspects": [
            {
                "id": "suspect_grant",
                "name": "Arthur Grant",
                "age": 61,
                "occupation": "Retired Stationmaster",
                "role_type": "suspect",
                "relationship_to_victim": "Station Chief",
                "personality": "Gruff, nostalgic, oddly defensive about faded ink logs",
                "speaking_style": "Old-world brevity, guarded pauses.",
                "background": "Signed off on the final departure ledger in 1998.",
                "avatar_url": "michael-carter",
                "public_profile": {"alibi_public": "Closed the signal tower at 10:45 PM before the courier arrived."},
                "private_character_data": {
                    "alibi": "I locked the tower at 10:45 PM sharp and never saw Reid.",
                    "known_facts": ["fact_grant_1: The original dispatch sheet had to be rewritten after water damage — or so I told inspectors."],
                    "private_secrets": ["I took a bribe to divert Reid into the freight siding and hide the treaty pouch."],
                    "allowed_claims": ["The fog was thick in '98; memories fade."],
                    "reveal_on_evidence": {
                        "ev_ledger_carbon": "That carbon copy shouldn't still exist... Yes, I changed the departure line to hide the siding transfer.",
                    },
                    "is_culprit": True,
                },
            },
            {
                "id": "suspect_elena",
                "name": "Elena Novak",
                "age": 54,
                "occupation": "Former Ticket Clerk",
                "role_type": "witness",
                "relationship_to_victim": "Witness",
                "personality": "Thoughtful, precise, remembers exact timetables",
                "speaking_style": "Calm, reflective.",
                "background": "Worked Window 2 until midnight.",
                "avatar_url": "emily-wilson",
                "public_profile": {"alibi_public": "On duty at Window 2 all evening."},
                "private_character_data": {
                    "alibi": "I stamped the late freight pass from Window 2 and saw the stationmaster's lantern swing on Platform 9 at 11:05 PM.",
                    "known_facts": ["fact_elena_1: Grant's brass lantern appeared on Platform 9 at 11:05 PM."],
                    "private_secrets": [],
                    "allowed_claims": ["I kept my carbon ticket slips for decades."],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
            {
                "id": "suspect_leo",
                "name": "Leo Brooks",
                "age": 57,
                "occupation": "Former Luggage Porter",
                "role_type": "suspect",
                "relationship_to_victim": "Station Staff",
                "personality": "Blunt, weary, loyal",
                "speaking_style": "Plainspoken working-class cadence.",
                "background": "Loaded the 10:30 mail car.",
                "avatar_url": "daniel-wilson",
                "public_profile": {"alibi_public": "Riding the mail tram back to the depot by 10:40 PM."},
                "private_character_data": {
                    "alibi": "I hopped the 10:40 mail tram — conductor signed my punch card.",
                    "known_facts": ["fact_leo_1: I left Locker 14 empty before boarding."],
                    "private_secrets": [],
                    "allowed_claims": ["I had nothing to do with diplomatic cases."],
                    "reveal_on_evidence": {},
                    "is_culprit": False,
                },
            },
        ],
        "evidence": [
            {
                "id": "ev_ledger_carbon",
                "title": "1998 Carbon-Copy Dispatch Sheet",
                "category": "document",
                "description": "Original carbon sheet proving Arthur Grant diverted Freight Car 9 at 11:04 PM despite claiming he left at 10:45 PM.",
                "document_text": "CARBON ORIGINAL — OCT 14, 1998\n23:04  SIDING 9 OPENED — AUTH: A. GRANT (Initialed)",
                "location_label": "Archive Box #14",
                "discovery_time_label": "Archive Dig",
                "is_initial": True,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_grant"],
            },
            {
                "id": "ev_telegram",
                "title": "Sealed Bank Telegram (1998)",
                "category": "financial_record",
                "description": "Coded telegram confirming a £50,000 bearer deposit credited to A. Grant one week after the disappearance.",
                "document_text": "TELEGRAM OCT 21 1998: BEARER DRAFT £50,000 CLEARED — RECIPIENT: A. GRANT.",
                "location_label": "Station Locker 14",
                "discovery_time_label": "Archive Dig",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_grant"],
            },
            {
                "id": "ev_lantern_note",
                "title": "Elena's Lantern Sighting Statement",
                "category": "witness_statement",
                "description": "Archived note placing Grant's engraved brass lantern on Platform 9 at 11:05 PM.",
                "document_text": "Observed distinctive brass stationmaster lantern swinging twice at Platform 9, 23:05 sharp.",
                "location_label": "Ticket Window File",
                "discovery_time_label": "Archive Dig",
                "is_initial": False,
                "is_red_herring": False,
                "related_suspect_ids": ["suspect_elena", "suspect_grant"],
            },
        ],
        "scenes": [
            {
                "id": "scene_old_station",
                "title": "Platform 9 — Archived Signal Room",
                "description": "Dust motes drift over yellowed ledgers, rusted lanterns, and brass lockers.",
                "theme": "train_station",
                "background_asset": "train-station",
                "scene_configuration": {
                    "hotspots": [
                        {"id": "hs_archive", "x": 0.34, "y": 0.56, "width": 0.14, "height": 0.14, "label": "Archive Box #14", "evidence_id": "ev_ledger_carbon"},
                        {"id": "hs_locker14", "x": 0.72, "y": 0.48, "width": 0.13, "height": 0.18, "label": "Rusted Locker 14", "evidence_id": "ev_telegram"},
                        {"id": "hs_window", "x": 0.52, "y": 0.38, "width": 0.12, "height": 0.14, "label": "Ticket Window File", "evidence_id": "ev_lantern_note"},
                    ]
                },
            }
        ],
        "relationships": [
            {"source": "suspect_grant", "target": "ev_ledger_carbon", "type": "contradicts", "label": "Refutes 10:45 PM departure"},
        ],
        "solution": {
            "culprit_id": "suspect_grant",
            "motive": "A £50,000 bearer bribe to divert the diplomatic courier into Freight Siding 9 and conceal the dispatch record.",
            "motive_keywords": ["bribe", "money", "50,000", "telegram", "pouch", "siding", "divert"],
            "required_evidence_ids": ["ev_ledger_carbon", "ev_telegram", "ev_lantern_note"],
            "explanation": (
                "Arthur Grant falsified the final 1998 ledger to claim he left at 10:45 PM. The surviving carbon "
                "sheet, Elena's lantern sighting at 11:05 PM, and the coded £50,000 telegram prove he opened "
                "Siding 9 for a bribe and intercepted courier Thomas Reid."
            ),
            "authoritative_timeline": [
                {"time": "10:40 PM", "event": "Leo boards the mail tram with conductor verification."},
                {"time": "11:04 PM", "event": "Arthur Grant opens Freight Siding 9 per carbon sheet."},
                {"time": "11:05 PM", "event": "Elena observes Grant's brass lantern on Platform 9."},
            ],
            "hint_ladder": [
                {"level": 1, "text": "Look closely at the surviving 1998 carbon-copy sheet.", "related_evidence_ids": ["ev_ledger_carbon"]},
                {"level": 2, "text": "Compare the lantern sighting with the delayed bearer deposit telegram.", "related_evidence_ids": ["ev_lantern_note", "ev_telegram"]},
                {"level": 3, "text": "Stationmaster Arthur Grant altered the dispatch ledger after accepting a £50,000 bribe.", "related_evidence_ids": ["ev_ledger_carbon", "ev_telegram"]},
            ],
            "contradictions": [
                {
                    "id": "contr_grant_ledger",
                    "title": "Falsified 1998 Departure Time",
                    "suspect_id": "suspect_grant",
                    "suspect_name": "Arthur Grant",
                    "statement_excerpt": "I locked the tower at 10:45 PM sharp and never saw Reid.",
                    "evidence_id": "ev_ledger_carbon",
                    "evidence_title": "1998 Carbon-Copy Dispatch Sheet",
                    "confidence": "proven",
                    "explanation": "The carbon original carries A. Grant's authorization at 11:04 PM.",
                }
            ],
            "scoring_rubric": {"culprit": 40, "motive": 15, "evidence": 20, "reasoning": 15, "timeline": 10},
        },
    },
]
