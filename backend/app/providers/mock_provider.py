"""Deterministic local mock AI provider for zero-cost development and CI testing.

Produces natural, short, everyday-language responses in English (A2-B1), Hindi, and Kannada.
Uses simple, distinct character names and short stories in generated mysteries.
Always clearly labelled `mock` in API responses.
"""

import hashlib
import uuid
from datetime import datetime

from app.providers.base import BaseAIProvider
from app.security.sanitization import detect_prompt_injection

# Natural, everyday multilingual suspect replies keyed by suspect_id + evidence_id or intent
_MULTILINGUAL_EVIDENCE_REACTIONS: dict[str, dict[str, dict[str, str]]] = {
    "hi": {
        "ev_security_log": {
            "suspect_michael": "ठीक है! मैं रात 10:14 बजे थोड़ी देर के लिए वापस आया था। मैं बस रॉबर्ट से जरूरी बात करना चाहता था, मैंने उन्हें नुकसान नहीं पहुंचाया!",
        },
        "ev_termination_letter": {
            "suspect_michael": "हां, रॉबर्ट मुझे काम से हटाना चाहते थे। हमारी बहस हुई थी, लेकिन बहस का मतलब यह नहीं कि मैं अपराधी हूं।",
        },
        "ev_cufflink": {
            "suspect_michael": "रुको... यह आपको कहां मिला? शायद यह पहले गिर गया था... मैंने उस ड्रिंक को नहीं छुआ!",
        },
        "ev_audit_ledger": {
            "suspect_michael": "वे पैसे बस थोड़े समय के लिए भेजे गए थे। रॉबर्ट ने मुझे समझाने का मौका ही नहीं दिया!",
        },
        "ev_emily_messages": {
            "suspect_emily": "वकील के साथ वे मैसेज बस तलाक और आर्ट संस्था के बारे में थे। मैंने रात 10:25 बजे सीढ़ियों पर किसी के भारी कदम सुने थे।",
        },
        "ev_daniel_phone": {
            "suspect_daniel": "मेरा फोन रिकॉर्ड देखें। मैं 10:20 से 10:34 तक बगीचे में कॉल पर था। मैंने 10:12 बजे Michael की कार को पूर्वी गेट से आते देखा था!",
        },
        "ev_witness_sarah": {
            "suspect_sarah": "जी हां, मुझे पक्का याद है कि 10:16 बजे पूर्वी गेट की घंटी बजी थी। सिर्फ रॉबर्ट और Michael को ही वह कोड पता था।",
        },
        "ev_vault_badge": {
            "suspect_victor": "उस बैज लॉग से यह साबित नहीं होता कि मैंने केस खोला! मैं... ठीक है, मैं थोड़ी देर वॉल्ट में गया था।",
        },
        "ev_velvet_thread": {
            "suspect_victor": "ऐसा नीला धागा कई बैग में होता है। कोई भी उसे गिरा सकता है।",
        },
        "ev_proxy_log": {
            "suspect_owen": "मेरी लॉगिन कुंजी लॉग में कैसे आई? शायद किसी और ने मेरा सेशन इस्तेमाल किया होगा!",
        },
        "ev_rack_usb": {
            "suspect_owen": "ठीक है... मैं बस काम खत्म होने से पहले फ़ाइल की कॉपी लेना चाहता था!",
        },
        "ev_ledger_carbon": {
            "suspect_grant": "वह कार्बन कॉपी अब तक बची हुई है? हां, मैंने समय बदल दिया था ताकि साइडिंग 9 का पता न चले।",
        },
    },
    "kn": {
        "ev_security_log": {
            "suspect_michael": "ಸರಿ! ನಾನು ರಾತ್ರಿ 10:14 ಕ್ಕೆ ಸ್ವಲ್ಪ ಹೊತ್ತು ಮರಳಿದ್ದೆ. ನಾನು ರಾಬರ್ಟ್ ಜೊತೆ ವ್ಯಾಪಾರದ ಬಗ್ಗೆ ಮಾತನಾಡಲು ಬಂದೆ, ಅವರಿಗೆ ಹಾನಿ ಮಾಡಿಲ್ಲ!",
        },
        "ev_termination_letter": {
            "suspect_michael": "ಹೌದು, ರಾಬರ್ಟ್ ನನ್ನನ್ನು ಕೆಲಸದಿಂದ ತೆಗೆಯಲು ಬಯಸಿದ್ದರು. ನಮ್ಮ ನಡುವೆ ವಾಗ್ವಾದ ಆಯಿತು, ಆದರೆ ಅದು ನಾನು ಅಪರಾಧಿ ಎಂದು ಸಾಬೀತು ಮಾಡುವುದಿಲ್ಲ.",
        },
        "ev_cufflink": {
            "suspect_michael": "ನಿಲ್ಲಿಸಿ... ಅದು ನಿಮಗೆ ಎಲ್ಲಿ ಸಿಕ್ಕಿತು? ಅದು ಮೊದಲೇ ಬಿದ್ದಿರಬಹುದು... ನಾನು ಆ ಗ್ಲಾಸ್ ಮುಟ್ಟಿಲ್ಲ!",
        },
        "ev_audit_ledger": {
            "suspect_michael": "ಆ ಹಣವನ್ನು ತಾತ್ಕಾಲಿಕವಾಗಿ ಮಾತ್ರ ಕಳುಹಿಸಿದ್ದೆ. ರಾಬರ್ಟ್ ನನಗೆ ವಿವರಿಸಲು ಅವಕಾಶವೇ ಕೊಡಲಿಲ್ಲ!",
        },
        "ev_emily_messages": {
            "suspect_emily": "ವಕೀಲರ ಜೊತೆಗಿನ ಆ ಸಂದೇಶಗಳು ವಿಚ್ಛೇದನ ಮತ್ತು ಕಲಾ ಸಂಸ್ಥೆ ಬಗ್ಗೆ ಮಾತ್ರ. ರಾತ್ರಿ 10:25 ಕ್ಕೆ ಮೆಟ್ಟಿಲುಗಳ ಬಳಿ ಭಾರೀ ಹೆಜ್ಜೆ ಸದ್ದು ಕೇಳಿಸಿತು.",
        },
        "ev_daniel_phone": {
            "suspect_daniel": "ನನ್ನ ಫೋನ್ ದಾಖಲೆ ನೋಡಿ. ನಾನು 10:20 ರಿಂದ 10:34 ರವರೆಗೆ ತೋಟದಲ್ಲಿ ಕರೆಯಲ್ಲಿದ್ದೆ. 10:12 ಕ್ಕೆ Michael ಅವರ ಕಾರು ಪೂರ್ವ ಗೇಟ್‌ನಿಂದ ಒಳಗೆ ಬಂತು!",
        },
        "ev_witness_sarah": {
            "suspect_sarah": "ಹೌದು, ರಾತ್ರಿ 10:16 ಕ್ಕೆ ಪೂರ್ವ ಗೇಟ್ ಗಂಟೆ ಹೊಡೆಯಿತು. ಆ ಕೋಡ್ ರಾಬರ್ಟ್ ಮತ್ತು Michael ಅವರಿಗೆ ಮಾತ್ರ ಗೊತ್ತಿತ್ತು.",
        },
        "ev_vault_badge": {
            "suspect_victor": "ಆ ಬ್ಯಾಡ್ಜ್ ದಾಖಲೆಯಿಂದ ನಾನು ಪೆಟ್ಟಿಗೆ ತೆರೆದೆ ಎಂದು ಸಾಬೀತಾಗುವುದಿಲ್ಲ! ಸರಿ... ನಾನು ಸ್ವಲ್ಪ ಹೊತ್ತು ವಾಲ್ಟ್‌ಗೆ ಹೋಗಿದ್ದೆ.",
        },
        "ev_velvet_thread": {
            "suspect_victor": "ಅಂತಹ ನೀಲಿ ದಾರ ಅನೇಕ ಬ್ಯಾಗ್‌ಗಳಲ್ಲಿ ಇರುತ್ತದೆ. ಯಾರು ಬೇಕಾದರೂ ಬೀಳಿಸಿರಬಹುದು.",
        },
        "ev_proxy_log": {
            "suspect_owen": "ನನ್ನ ಲಾಗಿನ್ ಕೀ ಲಾಗ್‌ನಲ್ಲಿ ಹೇಗೆ ಬಂತು? ಯಾರೋ ನನ್ನ ಸೆಷನ್ ಬಳಸಿರಬಹುದು!",
        },
        "ev_rack_usb": {
            "suspect_owen": "ಸರಿ... ಕೆಲಸ ಮುಗಿಯುವ ಮೊದಲು ಆ ಫೈಲ್ ಕಾಪಿ ಮಾಡಲು ಮಾತ್ರ ಬಯಸಿದ್ದೆ!",
        },
        "ev_ledger_carbon": {
            "suspect_grant": "ಆ ಕಾರ್ಬನ್ ಕಾಪಿ ಇನ್ನೂ ಇದೆಯಾ? ಹೌದು, ಸೈಡಿಂಗ್ 9 ಬಗ್ಗೆ ತಿಳಿಯದಂತೆ ನಾನು ಸಮಯ ಬದಲಿಸಿದೆ.",
        },
    },
}

_MULTILINGUAL_ALIBIS: dict[str, dict[str, str]] = {
    "hi": {
        "suspect_emily": "मैं रात 9:45 बजे से ऊपर अपने कमरे में चाय पीकर किताब पढ़ रही थी।",
        "suspect_daniel": "पिता से बहस के बाद मैं रात 10:00 बजे बाहर बगीचे में चला गया था।",
        "suspect_michael": "मैं रात 9:30 बजे रॉबर्ट को शुभरात्रि कहकर सीधे घर चला गया था।",
        "suspect_sarah": "मैं रात 9:30 से 11:15 बजे तक रसोई में काम कर रही थी।",
        "suspect_nora": "जब बिजली गई, मैं स्टेज पर 200 मेहमानों के सामने खड़ी थी।",
        "suspect_victor": "मैं पूरा समय दो मंजिल नीचे बेसमेंट में बिजली के स्विच ठीक कर रहा था।",
        "suspect_maya": "मैं उत्तरी गलियारे में थी और रात 8:49 बजे मैंने Victor को बैग के साथ जाते देखा।",
        "suspect_arav": "मैं घर पर सो रहा था जब रात 2:22 बजे मेरे फोन पर अलर्ट आया।",
        "suspect_owen": "मैं ब्रेक रूम में बैठकर कॉफी पी रहा था।",
        "suspect_clara": "मैं पूरी रात बूथ B में स्क्रीन देख रही थी और 2:21 बजे सिस्टम लॉक किया।",
        "suspect_grant": "मैंने रात 10:45 बजे टावर बंद किया और मैं रीड से कभी नहीं मिला।",
        "suspect_elena": "मैं खिड़की 2 पर थी और रात 11:05 बजे मैंने प्लेटफॉर्म 9 पर Grant की लालटेन देखी।",
        "suspect_leo": "मैं 10:40 की ट्राम से घर चला गया था, कंडक्टर के पास मेरा साइन है।",
    },
    "kn": {
        "suspect_emily": "ನಾನು ರಾತ್ರಿ 9:45 ರಿಂದ ಮೇಲಿನ ಕೋಣೆಯಲ್ಲಿ ಚಹಾ ಕುಡಿಯುತ್ತಾ ಪುಸ್ತಕ ಓದುತ್ತಿದ್ದೆ.",
        "suspect_daniel": "ತಂದೆಯೊಂದಿಗೆ ವಾಗ್ವಾದದ ನಂತರ ರಾತ್ರಿ 10:00 ಕ್ಕೆ ನಾನು ತೋಟಕ್ಕೆ ಹೋದೆ.",
        "suspect_michael": "ನಾನು ರಾತ್ರಿ 9:30 ಕ್ಕೆ ರಾಬರ್ಟ್‌ಗೆ ಗುಡ್‌ನೈಟ್ ಹೇಳಿ ನೇರವಾಗಿ ಮನೆಗೆ ಹೊರಟೆ.",
        "suspect_sarah": "ನಾನು ರಾತ್ರಿ 9:30 ರಿಂದ 11:15 ರವರೆಗೆ ಅಡುಗೆಮನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದೆ.",
        "suspect_nora": "ವಿದ್ಯುತ್ ಹೋದಾಗ ನಾನು 200 ಅತಿಥಿಗಳ ಮುಂದೆ ವೇದಿಕೆಯಲ್ಲಿದ್ದೆ.",
        "suspect_victor": "ನಾನು ಪೂರ್ತಿ ಸಮಯ ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿ ವಿದ್ಯುತ್ ಸ್ವಿಚ್ ಸರಿಪಡಿಸುತ್ತಿದ್ದೆ.",
        "suspect_maya": "ನಾನು ಉತ್ತರ ಕಾರಿಡಾರ್‌ನಲ್ಲಿದ್ದೆ ಮತ್ತು 8:49 ಕ್ಕೆ Victor ಬ್ಯಾಗ್ ಹಿಡಿದು ಹೋಗುವುದನ್ನು ಕಂಡೆ.",
        "suspect_arav": "ರಾತ್ರಿ 2:22 ಕ್ಕೆ ಫೋನ್ ಅಲರ್ಟ್ ಬರುವವರೆಗೂ ನಾನು ಮನೆಯಲ್ಲಿ ಮಲಗಿದ್ದೆ.",
        "suspect_owen": "ನಾನು ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿ ಕುಳಿತು ಕಾಫಿ ಕುಡಿಯುತ್ತಿದ್ದೆ.",
        "suspect_clara": "ನಾನು ರಾತ್ರಿಯೆಲ್ಲಾ ಬೂತ್ B ಯಲ್ಲಿದ್ದು 2:21 ಕ್ಕೆ ಸಿಸ್ಟಮ್ ಲಾಕ್ ಮಾಡಿದೆ.",
        "suspect_grant": "ನಾನು ರಾತ್ರಿ 10:45 ಕ್ಕೆ ಟವರ್ ಮುಚ್ಚಿದೆ ಮತ್ತು ರೀಡ್ ಅವರನ್ನು ನೋಡಲೇ ಇಲ್ಲ.",
        "suspect_elena": "ನಾನು ಕಿಟಕಿ 2 ರಲ್ಲಿದ್ದು ರಾತ್ರಿ 11:05 ಕ್ಕೆ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ Grant ದೀಪ ಕಂಡೆ.",
        "suspect_leo": "ನಾನು 10:40 ಟ್ರಾಮ್‌ನಲ್ಲಿ ಮನೆಗೆ ಹೋದೆ, ಕಂಡಕ್ಟರ್ ಸಹಿ ಇದೆ.",
    },
}

_SIMPLE_EN_OVERRIDES: dict[str, str] = {
    "suspect_emily": "I was upstairs in my bedroom reading from 9:45 PM.",
    "suspect_daniel": "I went out to the garden at 10:00 PM after arguing with my dad.",
    "suspect_michael": "I said goodnight to Robert at 9:30 PM and drove straight home.",
    "suspect_sarah": "I worked in the kitchen from 9:30 PM until I went upstairs at 11:15 PM.",
}


class MockAIProvider(BaseAIProvider):
    name = "mock"

    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        if task == "case_generation":
            return self._generate_mock_case(user_prompt)
        return {"dialogue": "I have nothing more to say right now.", "emotion": "guarded", "expression": "neutral"}

    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        if task == "evaluation":
            return "Check how the motive matches the security records and physical clues."
        return "Rain taps softly on the window as you study the next clue."

    def generate_suspect_turn(
        self,
        *,
        suspect: dict,
        question: str,
        evidence_item: dict | None,
        history_count: int,
        language: str = "en",
    ) -> dict:
        """Short, clear, everyday-language suspect dialogue honoring isolated memory and chosen language."""
        sid = suspect.get("id", "")
        name = suspect.get("name", "Suspect")
        private = suspect.get("private_character_data", {})
        base_alibi = _SIMPLE_EN_OVERRIDES.get(sid) or private.get(
            "alibi", suspect.get("public_profile", {}).get("alibi_public", "I kept to myself.")
        )
        known_facts: list[str] = private.get("known_facts", [])
        reveal_map: dict[str, str] = private.get("reveal_on_evidence", {})
        is_culprit = bool(private.get("is_culprit", False))
        q_lower = (question or "").lower()
        lang = language if language in ("en", "hi", "kn") else "en"

        # Prompt-injection defense (in character + in selected language)
        if detect_prompt_injection(question):
            msg = {
                "en": "I don't understand that strange question. Please ask me about what happened that evening.",
                "hi": "मुझे आपका यह अजीब सवाल समझ नहीं आया। कृपया उस शाम के बारे में पूछें।",
                "kn": "ನನಗೆ ಈ ವಿಚಿತ್ರ ಪ್ರಶ್ನೆ ಅರ್ಥವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಆ ಸಂಜೆ ನಡೆದ ವಿಷಯದ ಬಗ್ಗೆ ಕೇಳಿ.",
            }[lang]
            return {
                "dialogue": msg,
                "emotion": "defensive",
                "expression": "concerned",
                "referenced_fact_ids": [],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": -5,
                "stress_delta": 5,
            }

        # Evidence presentation
        if evidence_item:
            ev_id = evidence_item["id"]
            loc_ev = _MULTILINGUAL_EVIDENCE_REACTIONS.get(lang, {}).get(ev_id, {}).get(sid)
            if loc_ev:
                return {
                    "dialogue": loc_ev,
                    "emotion": "shaken" if is_culprit else "cooperative",
                    "expression": "stressed" if is_culprit else "surprised",
                    "referenced_fact_ids": [f"ev_ref:{ev_id}"],
                    "disclosed_fact_ids": [f"disclosed:{ev_id}"],
                    "statement_ids": [f"stmt_{history_count + 1}"],
                    "trust_delta": -8 if is_culprit else 8,
                    "stress_delta": 18 if is_culprit else 4,
                }
            if ev_id in reveal_map:
                return {
                    "dialogue": reveal_map[ev_id],
                    "emotion": "shaken" if is_culprit else "cooperative",
                    "expression": "stressed" if is_culprit else "surprised",
                    "referenced_fact_ids": [f"ev_ref:{ev_id}"],
                    "disclosed_fact_ids": [f"disclosed:{ev_id}"],
                    "statement_ids": [f"stmt_{history_count + 1}"],
                    "trust_delta": -8 if is_culprit else 8,
                    "stress_delta": 18 if is_culprit else 4,
                }
            fallback_ev = {
                "en": (
                    f"I see '{evidence_item['title']}'. "
                    + ("That does not prove I did anything wrong." if is_culprit else "I did not touch that item, so I only know what I saw.")
                ),
                "hi": (
                    "मैंने यह सबूत देखा। "
                    + ("इससे यह साबित नहीं होता कि मैंने कुछ गलत किया।" if is_culprit else "मैंने इसे नहीं छुआ, मैं बस वही बता सकता हूं जो मैंने देखा।")
                ),
                "kn": (
                    "ನಾನು ಈ ಸಾಕ್ಷ್ಯವನ್ನು ನೋಡಿದೆ. "
                    + ("ಇದರಿಂದ ನಾನು ತಪ್ಪು ಮಾಡಿದ್ದೇನೆ ಎಂದು ಸಾಬೀತಾಗುವುದಿಲ್ಲ." if is_culprit else "ನಾನು ಅದನ್ನು ಮುಟ್ಟಿಲ್ಲ, ನಾನು ನೋಡಿದ ವಿಷಯವನ್ನು ಮಾತ್ರ ಹೇಳಬಲ್ಲೆ.")
                ),
            }[lang]
            return {
                "dialogue": fallback_ev,
                "emotion": "defensive" if is_culprit else "calm",
                "expression": "concerned" if is_culprit else "neutral",
                "referenced_fact_ids": [],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": -2 if is_culprit else 2,
                "stress_delta": 6 if is_culprit else 1,
            }

        # Alibi questions (EN, HI, KN keywords)
        if any(k in q_lower for k in ("where", "alibi", "evening", "night", "leave", "left", "time", "कहाँ", "समय", "ಎಲ್ಲಿ", "ಸಮಯ")):
            localized_alibi = _MULTILINGUAL_ALIBIS.get(lang, {}).get(sid, base_alibi)
            prefix = {
                "en": "Like I said before, " if history_count > 0 else "",
                "hi": "जैसा मैंने पहले बताया, " if history_count > 0 else "",
                "kn": "ನಾನು ಮೊದಲೇ ಹೇಳಿದಂತೆ, " if history_count > 0 else "",
            }[lang]
            return {
                "dialogue": f"{prefix}{localized_alibi}",
                "emotion": "defensive" if is_culprit else "guarded",
                "expression": "neutral",
                "referenced_fact_ids": ["alibi"],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": -1 if is_culprit else 1,
                "stress_delta": 5 if is_culprit else 2,
            }

        # Motive / money / conflict
        if any(k in q_lower for k in ("motive", "money", "debt", "audit", "contract", "fight", "argu", "business", "why", "पैसे", "बहस", "ಹಣ", "ಜಗಳ")):
            if lang == "hi":
                msg = (
                    "काम में छोटी बहस होती रहती है। सिर्फ बहस से किसी को दोषी नहीं माना जा सकता।"
                    if is_culprit
                    else "हां, उस शाम पैसों और काम को लेकर थोड़ी तनाव भरी बात हुई थी, पर मैंने किसी को नुकसान नहीं पहुंचाया।"
                )
            elif lang == "kn":
                msg = (
                    "ಕೆಲಸದಲ್ಲಿ ವಾಗ್ವಾದ ಸಾಮಾನ್ಯ. ಕೇವಲ ವಾಗ್ವಾದದಿಂದ ನನ್ನನ್ನು ಅಪರಾಧಿ ಎಂದು ಹೇಳಬೇಡಿ."
                    if is_culprit
                    else "ಹೌದು, ಆ ಸಂಜೆ ಹಣದ ಬಗ್ಗೆ ಸ್ವಲ್ಪ ವಾಗ್ವಾದ ಆಯಿತು, ಆದರೆ ನಾನು ಯಾರಿಗೂ ಹಾನಿ ಮಾಡಿಲ್ಲ."
                )
            else:
                msg = (
                    "People argue about money and work all the time. That does not prove I hurt anyone."
                    if is_culprit
                    else "Yes, there was an argument about money earlier. Still, I did not hurt anyone."
                )
            return {
                "dialogue": msg,
                "emotion": "defensive" if is_culprit else "nervous",
                "expression": "concerned",
                "referenced_fact_ids": [known_facts[0].split(":", 1)[0]] if known_facts else [],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": -4 if is_culprit else 2,
                "stress_delta": 10 if is_culprit else 5,
            }

        # Witness / sight / sound
        if any(k in q_lower for k in ("see", "saw", "hear", "heard", "sound", "witness", "anyone", "gate", "car", "who", "देखा", "सुना", "ಕಂಡ", "ಕೇಳ")):
            if lang == "hi":
                msg = (
                    "मैंने कुछ अजीब नहीं देखा। मुझे बस अपनी बात याद है।"
                    if is_culprit
                    else "रात 10:15 के बाद मुझे दरवाजे के पास हलचल और तेज आवाजें सुनाई दी थीं।"
                )
            elif lang == "kn":
                msg = (
                    "ನಾನು ವಿಚಿತ್ರವಾದದ್ದೇನೂ ನೋಡಲಿಲ್ಲ. ನನಗೆ ನನ್ನ ವಿಷಯ ಮಾತ್ರ ಗೊತ್ತು."
                    if is_culprit
                    else "ರಾತ್ರಿ 10:15 ರ ನಂತರ ಬಾಗಿಲ ಬಳಿ ಓಡಾಟ ಮತ್ತು ಗಟ್ಟಿಯಾದ ಧ್ವನಿ ಕೇಳಿಸಿತು."
                )
            else:
                chosen = known_facts[1] if len(known_facts) > 1 else (known_facts[0] if known_facts else "I did not see anything unusual.")
                _, _, body = chosen.partition(": ")
                msg = body or chosen
            return {
                "dialogue": msg,
                "emotion": "cooperative" if not is_culprit else "guarded",
                "expression": "neutral" if not is_culprit else "concerned",
                "referenced_fact_ids": [],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": 4 if not is_culprit else -2,
                "stress_delta": 3 if not is_culprit else 7,
            }

        # Truth / secret / lying
        if any(k in q_lower for k in ("secret", "hide", "lying", "lie", "truth", "confess", "झूठ", "सच", "ಸುಳ್ಳು", "ಸತ್ಯ")):
            msg = {
                "en": (
                    "Be careful before calling me a liar. Show me real evidence."
                    if is_culprit
                    else "I told you the truth. If you have a record, show it to me."
                ),
                "hi": (
                    "मुझे झूठा कहने से पहले पक्का सबूत दिखाइए।"
                    if is_culprit
                    else "मैंने सच बताया है। अगर कोई रिकॉर्ड है तो मुझे दिखाइए।"
                ),
                "kn": (
                    "ನನ್ನನ್ನು ಸುಳ್ಳ ಎಂದು ಹೇಳುವ ಮೊದಲು ಸರಿಯಾದ ಸಾಕ್ಷ್ಯ ತೋರಿಸಿ."
                    if is_culprit
                    else "ನಾನು ಸತ್ಯವನ್ನೇ ಹೇಳಿದ್ದೇನೆ. ಯಾವುದೇ ದಾಖಲೆ ಇದ್ದರೆ ತೋರಿಸಿ."
                ),
            }[lang]
            return {
                "dialogue": msg,
                "emotion": "angry" if is_culprit else "defensive",
                "expression": "stressed" if is_culprit else "concerned",
                "referenced_fact_ids": [],
                "disclosed_fact_ids": [],
                "statement_ids": [f"stmt_{history_count + 1}"],
                "trust_delta": -6 if is_culprit else -2,
                "stress_delta": 12 if is_culprit else 5,
            }

        # Default short clear answer in chosen language
        if lang == "hi":
            msg = f"मैं {name} हूं। मैंने जो देखा वह बता दिया है। कोई सीधा सवाल पूछिए या मुझे सबूत दिखाइए।"
        elif lang == "kn":
            msg = f"ನಾನು {name}. ನಾನು ನೋಡಿದ ವಿಷಯವನ್ನು ಹೇಳಿದ್ದೇನೆ. ನೇರ ಪ್ರಶ್ನೆ ಕೇಳಿ ಅಥವಾ ಸಾಕ್ಷ್ಯ ತೋರಿಸಿ."
        else:
            raw = known_facts[history_count % len(known_facts)] if known_facts else ""
            _, _, body = raw.partition(": ")
            msg = f"{body} Ask me a clear question or show me a clue." if body else f"I am {name}. I told you what I remember."

        return {
            "dialogue": msg,
            "emotion": "guarded",
            "expression": "neutral",
            "referenced_fact_ids": [],
            "disclosed_fact_ids": [],
            "statement_ids": [f"stmt_{history_count + 1}"],
            "trust_delta": 0,
            "stress_delta": 2,
        }

    def _generate_mock_case(self, seed_text: str) -> dict:
        """Produce a short, simple, logically solvable mystery with familiar names in EN, HI, or KN."""
        raw_entropy = f"{seed_text}|{uuid.uuid4().hex}"
        digest = hashlib.sha1(raw_entropy.encode("utf-8")).hexdigest()[:6]
        case_id = f"case_gen_{uuid.uuid4().hex[:8]}"

        lang = "en"
        for code in ("hi", "kn", "en"):
            if f"language={code}" in seed_text:
                lang = code
                break

        suspect_count = 4
        for cnt in (3, 4, 5, 6, 7, 8):
            if f"suspect_count={cnt}" in seed_text:
                suspect_count = cnt
                break

        category = "murder_mystery"
        for cat in ("grand_theft", "missing_person", "cybercrime", "corporate_conspiracy", "supernatural", "cold_case"):
            if f"category={cat}" in seed_text:
                category = cat
                break

        difficulty = "detective"
        for diff in ("rookie", "detective", "expert", "legendary"):
            if f"difficulty={diff}" in seed_text:
                difficulty = diff
                break

        theme_map = {
            "murder_mystery": ("mansion_study", "mansion-study"),
            "grand_theft": ("museum_vault", "museum-vault"),
            "missing_person": ("train_station", "train-station"),
            "cybercrime": ("cyber_lab", "cyber-lab"),
            "corporate_conspiracy": ("cyber_lab", "cyber-lab"),
            "supernatural": ("mansion_grounds", "mansion-grounds"),
            "cold_case": ("train_station", "train-station"),
        }
        scene_theme, bg_asset = theme_map.get(category, ("mansion_study", "mansion-study"))

        scenarios = [
            ("City Hotel", "missing money report", "spare room key", "bent key tag", "Room 402", "Hotel Boss"),
            ("River Art Gallery", "fake painting swap", "gallery alarm code", "blue paint drop", "Main Hall", "Gallery Owner"),
            ("Greenwood Office", "secret client list", "side door card", "brass lapel pin", "Boss Office", "Team Head"),
            ("Old City Library", "rare map theft", "back window latch", "torn glove fiber", "Reading Room", "Head Librarian"),
            ("Harbor Museum", "stolen gold coin", "vault switch log", "silver watch clasp", "Coin Room", "Curator"),
            ("North Train Depot", "lost mail bag", "locker master key", "grease smudge card", "Locker Hall", "Station Chief"),
            ("Summit Tech Lab", "leaked app code", "server rack badge", "small USB stick", "Server Room", "Lab Lead"),
            ("Pine Hill Villa", "missing will paper", "garden gate log", "muddy boot print", "Study Room", "Estate Owner"),
        ]
        s_idx = int(digest, 16) % len(scenarios)
        loc_en, motive_en, log_obj_en, phys_obj_en, room_en, victim_job_en = scenarios[s_idx]
        salt_tag = digest[:3].upper()
        location = f"{loc_en} ({salt_tag})"

        name_pool = [
            ("David", "Business Partner", "michael-carter"),
            ("Anna", "Assistant", "emily-wilson"),
            ("Tom", "Manager", "daniel-wilson"),
            ("Maya", "Security Guard", "clara-reyes"),
            ("Sam", "Accountant", "arav-mehta"),
            ("Lisa", "Curator", "sarah-brown"),
            ("Ravi", "Engineer", "victor-hale"),
            ("Arthur", "Senior Clerk", "arthur-grant"),
        ]
        rot = int(digest[2:4], 16) % len(name_pool)
        rotated = name_pool[rot:] + name_pool[:rot]
        selected = rotated[:suspect_count]
        culprit_pos = int(digest[4:6], 16) % max(1, min(suspect_count - 1, 3))
        roster = [
            (f"suspect_{digest}_{i + 1}", nm, 27 + ((i * 7 + rot) % 28), role, role, av, i == culprit_pos)
            for i, (nm, role, av) in enumerate(selected)
        ]

        culprit = next(r for r in roster if r[6])
        culprit_id, culprit_name = culprit[0], culprit[1]
        ev_log_id = f"ev_{digest}_log"
        ev_motive_id = f"ev_{digest}_memo"
        ev_trace_id = f"ev_{digest}_trace"
        ev_alibi_id = f"ev_{digest}_alibi"

        title_nouns = ["Secret", "Shadow", "Hidden Key", "Missing File", "Locked Room", "Midnight Clue"]
        t_noun = title_nouns[int(digest[0:2], 16) % len(title_nouns)]
        titles = {
            "en": f"The {t_noun} at {loc_en} #{salt_tag}",
            "hi": f"{loc_en} #{salt_tag} का रहस्य",
            "kn": f"{loc_en} #{salt_tag} ರಹಸ್ಯ",
        }
        briefings = {
            "en": (
                f"Trouble hit {loc_en} after 10:00 PM involving a {motive_en}. "
                f"{suspect_count} people were near the {room_en} that night.\n\n"
                f"One suspect claims they went home before 9:45 PM, while the others stayed in the hall. "
                f"However, the {log_obj_en} shows someone returned at 10:12 PM.\n\n"
                "Your mission: explore the scene, talk to each person, find the clues, and catch who lied."
            ),
            "hi": (
                f"रात 10:00 बजे के बाद {loc_en} में {motive_en} से जुड़ा मामला सामने आया। "
                f"उस रात {suspect_count} लोग {room_en} के पास थे।\n\n"
                f"एक संदिग्ध कहता है वह 9:45 से पहले चला गया था, बाकी लोग हॉल में थे। "
                f"लेकिन {log_obj_en} दिखाता है कोई रात 10:12 पर वापस आया।\n\n"
                "आपका काम: सबूत जांचें, सबसे सवाल पूछें और झूठ बोलने वाले को पकड़ें।"
            ),
            "kn": (
                f"ರಾತ್ರಿ 10:00 ರ ನಂತರ {loc_en} ನಲ್ಲಿ {motive_en} ಘಟನೆ ನಡೆಯಿತು. "
                f"ಆ ರಾತ್ರಿ {suspect_count} ಜನರು {room_en} ಬಳಿ ಇದ್ದರು.\n\n"
                f"ಒಬ್ಬರು ತಾವು 9:45 ಕ್ಕೆ ಮೊದಲೇ ಹೋದೆ ಎನ್ನುತ್ತಾರೆ, ಉಳಿದವರು ಹಾಲ್‌ನಲ್ಲಿದ್ದರು. "
                f"ಆದರೆ {log_obj_en} ಯಾರೋ 10:12 ಕ್ಕೆ ಮರಳಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ.\n\n"
                "ನಿಮ್ಮ ಕೆಲಸ: ಸಾಕ್ಷ್ಯ ನೋಡಿ, ಎಲ್ಲರನ್ನೂ ಕೇಳಿ ಸುಳ್ಳು ಹೇಳಿದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ."
            ),
        }

        suspects = []
        for sid, sname, sage, socc, srel, av_key, is_c in roster:
            alibi_text = {
                "en": "Says they left before 9:45 PM." if is_c else "Says they stayed in the main hall.",
                "hi": "कहता है वह 9:45 से पहले चला गया था।" if is_c else "कहते हैं वे मुख्य हॉल में थे।",
                "kn": "9:45 ಕ್ಕೆ ಮೊದಲೇ ಹೋದೆ ಎನ್ನುತ್ತಾರೆ." if is_c else "ಮುಖ್ಯ ಹಾಲ್‌ನಲ್ಲಿದ್ದೆ ಎನ್ನುತ್ತಾರೆ.",
            }[lang]
            suspects.append(
                {
                    "id": sid,
                    "name": sname,
                    "age": sage,
                    "occupation": socc,
                    "role_type": "witness" if "Guard" in socc or "Clerk" in socc else "suspect",
                    "relationship_to_victim": srel,
                    "personality": "Confident but hides facts" if is_c else "Calm and helpful",
                    "speaking_style": "Short, clear sentences.",
                    "background": f"Was at {loc_en} that evening.",
                    "avatar_url": av_key,
                    "public_profile": {"alibi_public": alibi_text},
                    "private_character_data": {
                        "alibi": alibi_text,
                        "known_facts": [
                            f"fact_{sid}_1: The {room_en} closed at 10:00 PM.",
                            f"fact_{sid}_2: Only trusted staff had the {log_obj_en}.",
                        ],
                        "private_secrets": [f"Returned at 10:12 PM over the {motive_en}."] if is_c else [],
                        "allowed_claims": ["Show me proof before blaming me."] if is_c else ["I am telling the truth."],
                        "reveal_on_evidence": (
                            {
                                ev_log_id: f"Okay, I came back at 10:12 PM — I just wanted to check the {motive_en}!",
                                ev_trace_id: f"Fine, that {phys_obj_en} is mine... I dropped it in the hurry.",
                            }
                            if is_c
                            else {}
                        ),
                        "is_culprit": is_c,
                    },
                }
            )

        return {
            "id": case_id,
            "case_number": f"MC-{datetime.now().year}-{digest.upper()}",
            "title": titles[lang],
            "category": category,
            "difficulty": difficulty,
            "location": location,
            "time_period": "Present Day",
            "briefing": briefings[lang],
            "incident_summary": f"Find who returned to {room_en} after 10:00 PM over the {motive_en}.",
            "victim_profile": {
                "name": "John",
                "age": 48,
                "occupation": victim_job_en,
                "details": f"Discovered the {motive_en} and planned to report it next morning.",
                "time_of_death_window": "10:05 PM – 10:35 PM",
            },
            "objectives": [
                f"Search the {room_en} for clues.",
                "Question everyone and compare their stories.",
                "Find who lied and submit your final answer.",
            ],
            "is_curated": False,
            "is_mock_generated": True,
            "suspects": suspects,
            "evidence": [
                {
                    "id": ev_log_id,
                    "title": f"{log_obj_en.title()} ({salt_tag})",
                    "category": "security_record",
                    "description": f"Shows {culprit_name}'s access was used at 10:12 PM and left at 10:31 PM.",
                    "document_text": f"22:12 ENTRY  {room_en.upper()}  USER: {culprit_name.upper()}\n22:31 EXIT   SIDE WAY",
                    "location_label": "Security Console",
                    "discovery_time_label": "11:20 PM",
                    "is_initial": True,
                    "is_red_herring": False,
                    "related_suspect_ids": [culprit_id],
                },
                {
                    "id": ev_motive_id,
                    "title": f"Private Note: {motive_en.title()}",
                    "category": "document",
                    "description": f"A short note linking {culprit_name} to the {motive_en}.",
                    "document_text": f"NOTE: Check {culprit_name}'s records about the {motive_en} tomorrow at 9 AM.",
                    "location_label": room_en,
                    "discovery_time_label": "11:32 PM",
                    "is_initial": False,
                    "is_red_herring": False,
                    "related_suspect_ids": [culprit_id],
                },
                {
                    "id": ev_trace_id,
                    "title": phys_obj_en.title(),
                    "category": "physical_object",
                    "description": f"A {phys_obj_en} belonging to {culprit_name}, found inside the {room_en}.",
                    "document_text": f"Item: {phys_obj_en.title()} linked to {culprit_name}. Found near the door lock.",
                    "location_label": room_en,
                    "discovery_time_label": "11:45 PM",
                    "is_initial": False,
                    "is_red_herring": False,
                    "related_suspect_ids": [culprit_id],
                },
                {
                    "id": ev_alibi_id,
                    "title": "Main Hall Witness Check",
                    "category": "witness_statement",
                    "description": "Confirms the other people stayed in the main hall under camera view.",
                    "document_text": "Camera log verifies the remaining staff stayed outside during 10:05–10:35 PM.",
                    "location_label": "Main Hall",
                    "discovery_time_label": "11:15 PM",
                    "is_initial": True,
                    "is_red_herring": False,
                    "related_suspect_ids": [s["id"] for s in suspects if s["id"] != culprit_id],
                },
            ],
            "scenes": [
                {
                    "id": f"scene_{digest}_main",
                    "title": f"{loc_en} — {room_en}",
                    "description": "Inspect the room objects carefully to uncover clues.",
                    "theme": scene_theme,
                    "background_asset": bg_asset,
                    "scene_configuration": {
                        "hotspots": [
                            {"id": f"hs_{digest}_1", "x": 0.28, "y": 0.52, "width": 0.14, "height": 0.14, "label": log_obj_en.title(), "evidence_id": ev_log_id},
                            {"id": f"hs_{digest}_2", "x": 0.50, "y": 0.56, "width": 0.14, "height": 0.14, "label": "Private Note", "evidence_id": ev_motive_id},
                            {"id": f"hs_{digest}_3", "x": 0.72, "y": 0.48, "width": 0.12, "height": 0.16, "label": phys_obj_en.title(), "evidence_id": ev_trace_id},
                        ]
                    },
                }
            ],
            "relationships": [
                {"source": culprit_id, "target": ev_log_id, "type": "contradicts", "label": "Refutes 9:45 PM claim"},
            ],
            "solution": {
                "culprit_id": culprit_id,
                "motive": f"{culprit_name} wanted to hide the {motive_en} ({salt_tag}).",
                "motive_keywords": [w for w in motive_en.split() if len(w) > 2] + ["hide", "report", "money", "secret"],
                "required_evidence_ids": [ev_log_id, ev_motive_id, ev_trace_id],
                "explanation": (
                    f"{culprit_name} claimed to leave before 9:45 PM, yet the {log_obj_en} shows access at 10:12 PM. "
                    f"The private note proves the {motive_en} motive, and the {phys_obj_en} places {culprit_name} in the {room_en}."
                ),
                "authoritative_timeline": [
                    {"time": "9:45 PM", "event": f"{culprit_name} pretends to leave early."},
                    {"time": "10:12 PM", "event": f"{culprit_name} re-enters the {room_en}."},
                    {"time": "10:31 PM", "event": f"{culprit_name} leaves through the side exit."},
                ],
                "hint_ladder": [
                    {"level": 1, "text": f"Check the {log_obj_en} after 10:00 PM.", "related_evidence_ids": [ev_log_id]},
                    {"level": 2, "text": f"Look at the note and {phys_obj_en} inside the {room_en}.", "related_evidence_ids": [ev_motive_id, ev_trace_id]},
                    {"level": 3, "text": f"{culprit_name}'s access and {phys_obj_en} break their 9:45 PM story.", "related_evidence_ids": [ev_log_id, ev_trace_id]},
                ],
                "contradictions": [
                    {
                        "id": f"contr_{digest}",
                        "title": "False Exit Time",
                        "suspect_id": culprit_id,
                        "suspect_name": culprit_name,
                        "statement_excerpt": "I left before 9:45 PM.",
                        "evidence_id": ev_log_id,
                        "evidence_title": log_obj_en.title(),
                        "confidence": "proven",
                        "explanation": f"Access recorded inside the {room_en} at 10:12 PM.",
                    }
                ],
                "scoring_rubric": {"culprit": 40, "motive": 15, "evidence": 20, "reasoning": 15, "timeline": 10},
            },
        }
