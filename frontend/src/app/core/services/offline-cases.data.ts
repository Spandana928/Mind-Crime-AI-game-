export type OfflineLang = 'en' | 'hi' | 'kn';

export interface OfflineSuspectDef {
  id: string;
  name: string;
  age: number;
  occupation: string;
  role_type: 'suspect' | 'witness';
  relationship_to_victim: string;
  personality: string;
  background: string;
  avatar_url: string;
  alibi_public: Record<OfflineLang, string>;
  known_facts: string[];
  reveal_on_evidence: Record<string, Record<OfflineLang, string>>;
  is_culprit: boolean;
}

export interface OfflineEvidenceDef {
  id: string;
  title: Record<OfflineLang, string>;
  category: string;
  description: Record<OfflineLang, string>;
  document_text: string;
  location_label: string;
  discovery_time_label: string;
  is_initial: boolean;
  related_suspect_ids: string[];
}

export interface OfflineSceneDef {
  id: string;
  title: Record<OfflineLang, string>;
  description: Record<OfflineLang, string>;
  theme: string;
  background_asset: string;
  hotspots: {
    id: string;
    x: number;
    y: number;
    width: number;
    height: number;
    label: Record<OfflineLang, string>;
    description: Record<OfflineLang, string>;
    evidence_id: string;
  }[];
}

export interface OfflineCaseDef {
  id: string;
  case_number: string;
  title: Record<OfflineLang, string>;
  category: string;
  difficulty: string;
  location: Record<OfflineLang, string>;
  time_period: string;
  briefing: Record<OfflineLang, string>;
  incident_summary: Record<OfflineLang, string>;
  victim_profile: { name: string; age: number; occupation: string; details: string; time_of_death_window: string };
  objectives: Record<OfflineLang, string[]>;
  is_curated: boolean;
  is_daily: boolean;
  is_mock_generated: boolean;
  suspects: OfflineSuspectDef[];
  evidence: OfflineEvidenceDef[];
  scenes: OfflineSceneDef[];
  solution: {
    culprit_id: string;
    motive: Record<OfflineLang, string>;
    motive_keywords: string[];
    explanation: Record<OfflineLang, string>;
    required_evidence_ids: string[];
    authoritative_timeline: { time: string; event: string }[];
    hint_ladder: { level: number; text: Record<OfflineLang, string>; related_evidence_ids: string[] }[];
    contradictions: {
      id: string;
      title: string;
      suspect_id: string;
      evidence_id: string;
      statement_excerpt: string;
      explanation: Record<OfflineLang, string>;
    }[];
  };
}

export const OFFLINE_CURATED_CASES: OfflineCaseDef[] = [
  {
    id: 'offline_midnight_mansion',
    case_number: 'MC-OFF-001',
    title: {
      en: 'The Midnight Mansion Mystery',
      hi: 'मिडनाइट मेंशन का रहस्य',
      kn: 'ಮಿಡ್‌ನೈಟ್ ಮ್ಯಾನ್ಶನ್ ರಹಸ್ಯ',
    },
    category: 'murder_mystery',
    difficulty: 'detective',
    location: {
      en: 'Wilson Mansion, Blackwood Ridge',
      hi: 'विल्सन मेंशन, ब्लैकवुड रिज',
      kn: 'ವಿಲ್ಸನ್ ಮ್ಯಾನ್ಶನ್, ಬ್ಲ್ಯಾಕ್‌ವುಡ್ ರಿಡ್ಜ್',
    },
    time_period: 'Present Day — Rainy Night',
    briefing: {
      en: 'John, a wealthy business owner, was found dead in his study at 11:15 PM during a rainstorm. Four people were connected to the house that night.\n\nHis wife Anna says she read upstairs. His son Alex says he walked in the garden. His partner David claims he left at 9:30 PM. Housekeeper Sara was in the kitchen.\n\nA security gate log does not match one story. Question everyone, collect clues, and find who lied.',
      hi: 'रात 11:15 बजे बारिश के दौरान अमीर व्यवसायी John अपने स्टडी रूम में मृत मिले। उस रात चार लोग घर से जुड़े थे।\n\nपत्नी Anna कहती हैं वे ऊपर पढ़ रही थीं। बेटा Alex बगीचे में था। साझेदार David कहता है वह 9:30 बजे चला गया था। Sara रसोई में थी।\n\nएक सुरक्षा गेट लॉग किसी की कहानी से मेल नहीं खाता। सबसे सवाल पूछें, सबूत खोजें और झूठ पकड़ें।',
      kn: 'ಮಳೆಯ ರಾತ್ರಿ 11:15 ಕ್ಕೆ ಉದ್ಯಮಿ John ತಮ್ಮ ಸ್ಟಡಿ ರೂಮ್‌ನಲ್ಲಿ ಶವವಾಗಿ ಪತ್ತೆಯಾದರು. ಆ ರಾತ್ರಿ ನಾಲ್ಕು ಜನರು ಮನೆಯಲ್ಲಿದ್ದರು.\n\nಪತ್ನಿ Anna ಮೇಲಿನ ಕೋಣೆಯಲ್ಲಿ ಓದುತ್ತಿದ್ದೆ ಎನ್ನುತ್ತಾರೆ. ಮಗ Alex ತೋಟದಲ್ಲಿದ್ದ. ಪಾಲುದಾರ David 9:30 ಕ್ಕೆ ಹೊರಟೆ ಎನ್ನುತ್ತಾನೆ. Sara ಅಡುಗೆಮನೆಯಲ್ಲಿದ್ದಳು.\n\nಭದ್ರತಾ ಗೇಟ್ ದಾಖಲೆ ಒಬ್ಬರ ಮಾತಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತಿಲ್ಲ. ಎಲ್ಲರನ್ನೂ ಕೇಳಿ, ಸಾಕ್ಷ್ಯ ಹುಡುಕಿ ಸುಳ್ಳು ಹೇಳಿದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ.',
    },
    incident_summary: {
      en: 'Find out who entered the study between 10:15 PM and 10:45 PM and lied about leaving early.',
      hi: 'पता लगाएं कि रात 10:15 से 10:45 के बीच स्टडी रूम में कौन आया और किसने झूठ बोला।',
      kn: 'ರಾತ್ರಿ 10:15 ರಿಂದ 10:45 ರ ನಡುವೆ ಸ್ಟಡಿ ರೂಮ್‌ಗೆ ಯಾರು ಬಂದರು ಮತ್ತು ಯಾರು ಸುಳ್ಳು ಹೇಳಿದರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.',
    },
    victim_profile: {
      name: 'John Wilson',
      age: 58,
      occupation: 'Business Owner',
      details: 'Planned to end a partnership and report missing money the next morning.',
      time_of_death_window: '10:15 PM – 10:45 PM',
    },
    objectives: {
      en: ['Search the Study Room and East Gate for clues.', 'Talk to Anna, Alex, David, and Sara.', 'Compare statements against the gate log.', 'Submit your accusation with supporting clues.'],
      hi: ['स्टडी रूम और पूर्वी गेट में सबूत खोजें।', 'Anna, Alex, David और Sara से बात करें।', 'बयानों की तुलना गेट लॉग से करें।', 'सही सबूत के साथ अंतिम आरोप लगाएं।'],
      kn: ['ಸ್ಟಡಿ ರೂಮ್ ಮತ್ತು ಪೂರ್ವ ಗೇಟ್‌ನಲ್ಲಿ ಸಾಕ್ಷ್ಯ ಹುಡುಕಿ.', 'Anna, Alex, David ಮತ್ತು Sara ಜೊತೆ ಮಾತನಾಡಿ.', 'ಗೇಟ್ ದಾಖಲೆಯೊಂದಿಗೆ ಹೇಳಿಕೆಗಳನ್ನು ಹೋಲಿಸಿ.', 'ಸಾಕ್ಷ್ಯಗಳೊಂದಿಗೆ ಅಂತಿಮ ಆರೋಪ ಸಲ್ಲಿಸಿ.'],
    },
    is_curated: true,
    is_daily: true,
    is_mock_generated: false,
    suspects: [
      {
        id: 'suspect_emily',
        name: 'Anna',
        age: 49,
        occupation: 'Wife',
        role_type: 'suspect',
        relationship_to_victim: 'Wife of the victim',
        personality: 'Calm and careful',
        background: 'Stayed upstairs after dinner reading a book.',
        avatar_url: 'emily-wilson',
        alibi_public: {
          en: 'I was upstairs reading from 9:45 PM.',
          hi: 'मैं रात 9:45 बजे से ऊपर पढ़ रही थी।',
          kn: 'ನಾನು ರಾತ್ರಿ 9:45 ರಿಂದ ಮೇಲಿನ ಕೋಣೆಯಲ್ಲಿ ಓದುತ್ತಿದ್ದೆ.',
        },
        known_facts: ['I heard heavy footsteps near the stairs around 10:25 PM.', 'I stayed in the bedroom all night.'],
        reveal_on_evidence: {
          ev_security_log: {
            en: 'I knew it! I heard David’s footsteps on the stairs near 10:25 PM.',
            hi: 'मुझे लगा ही था! मैंने 10:25 बजे सीढ़ियों पर David के कदमों की आवाज सुनी थी।',
            kn: 'ನಾನು 10:25 ಕ್ಕೆ ಮೆಟ್ಟಿಲುಗಳ ಬಳಿ David ಹೆಜ್ಜೆ ಸದ್ದು ಕೇಳಿಸಿಕೊಂಡಿದ್ದೆ!',
          },
        },
        is_culprit: false,
      },
      {
        id: 'suspect_daniel',
        name: 'Alex',
        age: 26,
        occupation: 'Son',
        role_type: 'suspect',
        relationship_to_victim: 'Victim’s son',
        personality: 'Nervous but honest',
        background: 'Went to the garden after arguing about money.',
        avatar_url: 'daniel-wilson',
        alibi_public: {
          en: 'I walked in the garden from 10:00 PM to 11:00 PM.',
          hi: 'मैं रात 10:00 से 11:00 बजे तक बगीचे में था।',
          kn: 'ನಾನು ರಾತ್ರಿ 10:00 ರಿಂದ 11:00 ರವರೆಗೆ ತೋಟದಲ್ಲಿದ್ದೆ.',
        },
        known_facts: ['I saw a dark car return through the East Gate at 10:12 PM.', 'My phone call log proves I was outside.'],
        reveal_on_evidence: {
          ev_termination_letter: {
            en: 'Yes, Dad was angry about money — but he wanted to remove David from the company, not me.',
            hi: 'हां, पापा पैसों से नाराज थे — पर वे David को कंपनी से हटाना चाहते थे।',
            kn: 'ಹೌದು, ತಂದೆ ಹಣದ ಬಗ್ಗೆ ಕೋಪಗೊಂಡಿದ್ದರು — ಆದರೆ ಅವರು David ಅವರನ್ನು ತೆಗೆದುಹಾಕಲು ಬಯಸಿದ್ದರು.',
          },
        },
        is_culprit: false,
      },
      {
        id: 'suspect_michael',
        name: 'David',
        age: 42,
        occupation: 'Business Partner',
        role_type: 'suspect',
        relationship_to_victim: 'Business partner',
        personality: 'Confident and secretive',
        background: 'Was about to be removed from the company over missing money.',
        avatar_url: 'michael-carter',
        alibi_public: {
          en: 'I left the house at 9:30 PM and drove straight home.',
          hi: 'मैं रात 9:30 बजे घर से निकलकर सीधे अपने घर चला गया था।',
          kn: 'ನಾನು ರಾತ್ರಿ 9:30 ಕ್ಕೆ ಮನೆಯಿಂದ ಹೊರಟು ನೇರವಾಗಿ ಮನೆಗೆ ಹೋದೆ.',
        },
        known_facts: ['I argued with John earlier about business records.', 'Only John and I knew the East Gate code.'],
        reveal_on_evidence: {
          ev_security_log: {
            en: 'Okay! I came back at 10:14 PM! I only wanted to talk to John about the money report.',
            hi: 'ठीक है! मैं रात 10:14 बजे वापस आया था! मैं बस पैसे की रिपोर्ट पर बात करना चाहता था।',
            kn: 'ಸರಿ! ನಾನು ರಾತ್ರಿ 10:14 ಕ್ಕೆ ಮರಳಿದ್ದೆ! ನಾನು ಹಣದ ವರದಿ ಬಗ್ಗೆ ಮಾತನಾಡಲು ಮಾತ್ರ ಬಂದೆ.',
          },
          ev_cufflink: {
            en: 'Where did you find that pin? It must have fallen earlier… I did not touch his glass!',
            hi: 'यह आपको कहां मिला? शायद पहले गिर गया था… मैंने उस ग्लास को नहीं छुआ!',
            kn: 'ಅದು ನಿಮಗೆ ಎಲ್ಲಿ ಸಿಕ್ಕಿತು? ಅದು ಮೊದಲೇ ಬಿದ್ದಿರಬಹುದು… ನಾನು ಆ ಗ್ಲಾಸ್ ಮುಟ್ಟಿಲ್ಲ!',
          },
        },
        is_culprit: true,
      },
      {
        id: 'suspect_sarah',
        name: 'Sara',
        age: 38,
        occupation: 'Housekeeper',
        role_type: 'witness',
        relationship_to_victim: 'Housekeeper',
        personality: 'Observant and helpful',
        background: 'Worked in the kitchen and found John at 11:15 PM.',
        avatar_url: 'sarah-brown',
        alibi_public: {
          en: 'I worked in the kitchen until I brought tea upstairs at 11:15 PM.',
          hi: 'मैं रात 11:15 बजे तक रसोई में काम कर रही थी।',
          kn: 'ನಾನು ರಾತ್ರಿ 11:15 ರವರೆಗೆ ಅಡುಗೆಮನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದೆ.',
        },
        known_facts: ['The East Gate bell rang around 10:16 PM.', 'Only John and David knew that gate code.'],
        reveal_on_evidence: {
          ev_security_log: {
            en: 'That matches the gate chime I heard at 10:16 PM. David definitely came back.',
            hi: 'यह उस गेट घंटी से मेल खाता है जो मैंने 10:16 पर सुनी। David वापस आया था।',
            kn: 'ಇದು 10:16 ಕ್ಕೆ ನಾನು ಕೇಳಿದ ಗೇಟ್ ಶಬ್ದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ. David ಮರಳಿದ್ದರು.',
          },
        },
        is_culprit: false,
      },
    ],
    evidence: [
      {
        id: 'ev_security_log',
        title: { en: 'East Gate Security Log', hi: 'पूर्वी गेट सुरक्षा लॉग', kn: 'ಪೂರ್ವ ಗೇಟ್ ಭದ್ರತಾ ದಾಖಲೆ' },
        category: 'security_record',
        description: {
          en: 'Shows David’s personal code opened the East Gate at 10:14 PM and exited at 10:39 PM.',
          hi: 'दिखाता है David का कोड रात 10:14 बजे खुला और 10:39 बजे बाहर गया।',
          kn: 'David ಅವರ ಕೋಡ್ ರಾತ್ರಿ 10:14 ಕ್ಕೆ ತೆರೆಯಲ್ಪಟ್ಟಿದೆ ಮತ್ತು 10:39 ಕ್ಕೆ ಹೊರಹೋಗಿದೆ ಎಂದು ತೋರಿಸುತ್ತದೆ.',
        },
        document_text: '22:14 ENTRY  EAST GATE  CODE: DAVID\n22:39 EXIT   EAST GATE  CODE: DAVID',
        location_label: 'Security Desk',
        discovery_time_label: '11:20 PM',
        is_initial: true,
        related_suspect_ids: ['suspect_michael'],
      },
      {
        id: 'ev_termination_letter',
        title: { en: 'Private Business Letter', hi: 'निजी व्यापार पत्र', kn: 'ಖಾಸಗಿ ವ್ಯವಹಾರ ಪತ್ರ' },
        category: 'document',
        description: {
          en: 'John planned to end David’s partnership and report missing company money.',
          hi: 'John, David की साझेदारी खत्म कर पैसों की शिकायत करने वाले थे।',
          kn: 'John, David ಪಾಲುದಾರಿಕೆಯನ್ನು ಕೊನೆಗೊಳಿಸಿ ಹಣದ ದೂರು ನೀಡಲು ಯೋಜಿಸಿದ್ದರು.',
        },
        document_text: 'NOTICE: Effective tomorrow 9:00 AM, David is removed as partner due to missing funds.',
        location_label: 'Study Desk',
        discovery_time_label: '11:30 PM',
        is_initial: false,
        related_suspect_ids: ['suspect_michael'],
      },
      {
        id: 'ev_cufflink',
        title: { en: 'Silver Cufflink', hi: 'चांदी का कफलिंक', kn: 'ಬೆಳ್ಳಿಯ ಕಫ್‌ಲಿಂಕ್' },
        category: 'physical_object',
        description: {
          en: 'A silver cufflink marked "D" found right beside the spilled glass in the study.',
          hi: 'स्टडी रूम में गिरे ग्लास के पास "D" निशान वाला चांदी का कफलिंक मिला।',
          kn: 'ಸ್ಟಡಿ ರೂಮ್ ಗ್ಲಾಸ್ ಪಕ್ಕದಲ್ಲಿ "D" ಗುರುತು ಇರುವ ಬೆಳ್ಳಿಯ ಕಫ್‌ಲಿಂಕ್ ಪತ್ತೆಯಾಗಿದೆ.',
        },
        document_text: 'Initial "D" engraved on back. Found beside the study chair.',
        location_label: 'Study Floor',
        discovery_time_label: '11:42 PM',
        is_initial: false,
        related_suspect_ids: ['suspect_michael'],
      },
      {
        id: 'ev_glass_note',
        title: { en: 'Warm Coffee & Glass Clue', hi: 'कप और ग्लास का सुराग', kn: 'ಕಾಫಿ ಮತ್ತು ಗ್ಲಾಸ್ ಸುराग' },
        category: 'physical_object',
        description: {
          en: 'Two glasses on the desk — John sat across from a visitor around 10:20 PM.',
          hi: 'मेज पर दो ग्लास मिले — रात 10:20 बजे कोई मेहमान उनके सामने बैठा था।',
          kn: 'ಮೇಜಿನ ಮೇಲೆ ಎರಡು ಗ್ಲಾಸ್‌ಗಳಿದ್ದವು — 10:20 ರ ಸುಮಾರಿಗೆ ಯಾರೋ ಅಲ್ಲಿದ್ದರು.',
        },
        document_text: 'Study table had two used glasses and an open financial folder.',
        location_label: 'Study Desk',
        discovery_time_label: '11:18 PM',
        is_initial: true,
        related_suspect_ids: ['suspect_michael', 'suspect_daniel'],
      },
    ],
    scenes: [
      {
        id: 'scene_mansion_study',
        title: { en: 'Mansion Study Room', hi: 'मेंशन स्टडी रूम', kn: 'ಮ್ಯಾನ್ಶನ್ ಸ್ಟಡಿ ರೂಮ್' },
        description: { en: 'Inspect the desk, glass, and floor for hidden clues.', hi: 'सुराग खोजने के लिए मेज और फर्श की जांच करें।', kn: 'ಸುಳಿವು ಹುಡುಕಲು ಮೇಜು ಮತ್ತು ನೆಲವನ್ನು ಪರಿಶೀಲಿಸಿ.' },
        theme: 'mansion_study',
        background_asset: 'mansion-study',
        hotspots: [
          {
            id: 'hs_letter',
            x: 0.45,
            y: 0.56,
            width: 0.14,
            height: 0.14,
            label: { en: 'Study Desk Papers', hi: 'मेज के कागज', kn: 'ಮೇಜಿನ ದಾಖಲೆಗಳು' },
            description: { en: 'A printed partnership notice sits on the desk.', hi: 'मेज पर साझेदारी खत्म करने का नोटिस रखा है।', kn: 'ಮೇಜಿನ ಮೇಲೆ ಪಾಲುದಾರಿಕೆ ರದ್ದತಿ ಪತ್ರ ಇದೆ.' },
            evidence_id: 'ev_termination_letter',
          },
          {
            id: 'hs_cufflink',
            x: 0.68,
            y: 0.68,
            width: 0.12,
            height: 0.14,
            label: { en: 'Shiny Object by Chair', hi: 'कुर्सी के पास चमकती चीज', kn: 'ಕುರ್ಚಿ ಬಳಿ ಹೊಳೆಯುವ ವಸ್ತು' },
            description: { en: 'Something metallic gleams beside the study chair.', hi: 'कुर्सी के पास एक धातु की चीज चमक रही है।', kn: 'ಕುರ್ಚಿ ಪಕ್ಕದಲ್ಲಿ ಲೋಹದ ವಸ್ತು ಹೊಳೆಯುತ್ತಿದೆ.' },
            evidence_id: 'ev_cufflink',
          },
        ],
      },
      {
        id: 'scene_mansion_grounds',
        title: { en: 'East Gate & Garden', hi: 'पूर्वी गेट और बगीचा', kn: 'ಪೂರ್ವ ಗೇಟ್ ಮತ್ತು ತೋಟ' },
        description: { en: 'Check the security gate keypad and wet driveway.', hi: 'सिक्योरिटी गेट और गीले रास्ते की जांच करें।', kn: 'ಭದ್ರತಾ ಗೇಟ್ ಮತ್ತು ತೋಟವನ್ನು ಪರಿಶೀಲಿಸಿ.' },
        theme: 'mansion_grounds',
        background_asset: 'mansion-grounds',
        hotspots: [
          {
            id: 'hs_gate_log',
            x: 0.34,
            y: 0.50,
            width: 0.15,
            height: 0.15,
            label: { en: 'Gate Access Panel', hi: 'गेट एक्सेस पैनल', kn: 'ಗೇಟ್ ಪ್ರವೇಶ ಫಲಕ' },
            description: { en: 'Records every code entered at the East Gate.', hi: 'पूर्वी गेट में दर्ज हर कोड का रिकॉर्ड।', kn: 'ಪೂರ್ವ ಗೇಟ್ ಪ್ರವೇಶದ ಸಂಪೂರ್ಣ ದಾಖಲೆ.' },
            evidence_id: 'ev_security_log',
          },
        ],
      },
    ],
    solution: {
      culprit_id: 'suspect_michael',
      motive: {
        en: 'David feared losing his partnership and facing exposure for missing company money.',
        hi: 'David को साझेदारी खोने और गायब पैसों का सच सामने आने का डर था।',
        kn: 'David ಪಾಲುದಾರಿಕೆ ಕಳೆದುಕೊಳ್ಳುವ ಮತ್ತು ಹಣದ ರಹಸ್ಯ ಬಯಲಾಗುವ ಭಯದಲ್ಲಿದ್ದರು.',
      },
      motive_keywords: ['money', 'partner', 'remove', 'company', 'business', 'letter', 'funds', 'debt'],
      explanation: {
        en: 'David claimed he left at 9:30 PM, but the East Gate log proves his code entered at 10:14 PM and exited at 10:39 PM. The private letter shows John was about to remove him over missing money, and David’s silver cufflink was found beside the spilled glass.',
        hi: 'David ने दावा किया कि वह 9:30 बजे चला गया, पर पूर्वी गेट लॉग दिखाता है वह 10:14 पर लौटा और 10:39 पर निकला। निजी पत्र से मकसद साफ होता है और उसका कफलिंक स्टडी रूम में मिला।',
        kn: 'David 9:30 ಕ್ಕೆ ಹೋದೆ ಎಂದರು, ಆದರೆ ಗೇಟ್ ದಾಖಲೆ ಅವರು 10:14 ಕ್ಕೆ ಮರಳಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪತ್ರವು ಉದ್ದೇಶವನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ ಮತ್ತು ಅವರ ಕಫ್‌ಲಿಂಕ್ ಸ್ಟಡಿ ರೂಮ್‌ನಲ್ಲಿ ಸಿಕ್ಕಿದೆ.',
      },
      required_evidence_ids: ['ev_security_log', 'ev_termination_letter', 'ev_cufflink'],
      authoritative_timeline: [
        { time: '9:30 PM', event: 'David pretends to leave the mansion for the night.' },
        { time: '10:14 PM', event: 'David re-enters through the East Gate using his personal code.' },
        { time: '10:25 PM', event: 'Anna hears footsteps on the stairs near the study.' },
        { time: '10:39 PM', event: 'David exits through the East Gate.' },
      ],
      hint_ladder: [
        {
          level: 1,
          text: { en: 'Check the East Gate log and compare it with who claimed to leave early.', hi: 'पूर्वी गेट लॉग देखें और जांचें किसने जल्दी जाने का दावा किया।', kn: 'ಪೂರ್ವ ಗೇಟ್ ದಾಖಲೆಯನ್ನು ನೋಡಿ ಯಾರು ಬೇಗ ಹೋದೆ ಎಂದಿದ್ದಾರೆ ಎಂದು ಹೋಲಿಸಿ.' },
          related_evidence_ids: ['ev_security_log'],
        },
        {
          level: 2,
          text: { en: 'Inspect the study desk papers and the shiny object beside the chair.', hi: 'स्टडी डेस्क के कागज और कुर्सी के पास मिली चीज जांचें।', kn: 'ಸ್ಟಡಿ ಮೇಜಿನ ಪತ್ರ ಮತ್ತು ಕುರ್ಚಿ ಪಕ್ಕದ ವಸ್ತುವನ್ನು ಪರೀಕ್ಷಿಸಿ.' },
          related_evidence_ids: ['ev_termination_letter', 'ev_cufflink'],
        },
        {
          level: 3,
          text: { en: 'David’s gate code, removal letter, and cufflink all link him to the study.', hi: 'David का कोड, पत्र और कफलिंक सभी उसी की ओर इशारा करते हैं।', kn: 'David ಅವರ ಕೋಡ್, ಪತ್ರ ಮತ್ತು ಕಫ್‌ಲಿಂಕ್ ಎಲ್ಲವೂ ಅವರನ್ನು ಸೂಚಿಸುತ್ತವೆ.' },
          related_evidence_ids: ['ev_security_log', 'ev_termination_letter', 'ev_cufflink'],
        },
      ],
      contradictions: [
        {
          id: 'c_david_gate',
          title: 'Broken Early-Exit Alibi',
          suspect_id: 'suspect_michael',
          evidence_id: 'ev_security_log',
          statement_excerpt: 'I left at 9:30 PM and drove straight home.',
          explanation: {
            en: 'The East Gate log recorded David’s code entering at 10:14 PM — 44 minutes after he claimed to leave.',
            hi: 'पूर्वी गेट लॉग में 10:14 PM पर David का कोड दर्ज है।',
            kn: 'ಪೂರ್ವ ಗೇಟ್ ದಾಖಲೆ 10:14 ಕ್ಕೆ David ಕೋಡ್ ಬಳಕೆಯಾಗಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ.',
          },
        },
      ],
    },
  },
  {
    id: 'offline_sapphire_vault',
    case_number: 'MC-OFF-002',
    title: {
      en: 'The Sapphire Vault Heist',
      hi: 'नीलम तिजोरी की चोरी',
      kn: 'ನೀಲಮಣಿ ವಾಲ್ಟ್ ಕಳ್ಳತನ',
    },
    category: 'grand_theft',
    difficulty: 'rookie',
    location: { en: 'City Art Museum', hi: 'सिटी आर्ट म्यूजियम', kn: 'ಸಿಟಿ ಆರ್ಟ್ ಮ್ಯೂಸಿಯಂ' },
    time_period: 'Present Day — Gala Night',
    briefing: {
      en: 'The famous Blue Sapphire vanished from the museum vault during a 9-minute power cut at 8:45 PM.\n\nGuard Victor says he stayed in the basement. Curator Maya watched the north hall. Manager Sam was on stage.\n\nA vault badge log and a blue velvet thread reveal the truth.',
      hi: 'रात 8:45 बजे 9 मिनट की बिजली कटौती में म्यूजियम से नीला हीरा चोरी हो गया।\n\nगार्ड Victor कहता है वह बेसमेंट में था। Maya उत्तरी हॉल में थी। मैनेजर Sam स्टेज पर था।\n\nतिजोरी बैज लॉग और नीला धागा सच बताते हैं।',
      kn: 'ರಾತ್ರಿ 8:45 ರ 9 ನಿಮಿಷದ ವಿದ್ಯುತ್ ಕಡಿತದಲ್ಲಿ ನೀಲಮಣಿ ಕಳ್ಳತನವಾಗಿದೆ.\n\nಗಾರ್ಡ್ Victor ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿದ್ದೆ ಎನ್ನುತ್ತಾರೆ. Maya ಉತ್ತರ ಹಾಲ್‌ನಲ್ಲಿದ್ದರು. Sam ವೇದಿಕೆಯಲ್ಲಿದ್ದರು.\n\nಬ್ಯಾಡ್ಜ್ ದಾಖಲೆ ಮತ್ತು ನೀಲಿ ದಾರ ಸತ್ಯವನ್ನು ತೋರಿಸುತ್ತವೆ.',
    },
    incident_summary: {
      en: 'Discover who opened the sapphire vault during the blackout.',
      hi: 'पता लगाएं कि बिजली कटौती के दौरान तिजोरी किसने खोली।',
      kn: 'ವಿದ್ಯುತ್ ಕಡಿತದ ಸಮಯದಲ್ಲಿ ವಾಲ್ಟ್ ತೆರೆದವರು ಯಾರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.',
    },
    victim_profile: { name: 'City Museum', age: 0, occupation: 'Exhibition Hall', details: 'Priceless Blue Sapphire stolen from glass case.', time_of_death_window: '8:45 PM – 8:54 PM' },
    objectives: {
      en: ['Inspect the empty museum vault.', 'Question Victor, Maya, and Sam.', 'Confront the suspect with the badge log.'],
      hi: ['खाली तिजोरी की जांच करें।', 'Victor, Maya और Sam से सवाल पूछें।', 'बैज लॉग दिखाकर सच उगलवाएं।'],
      kn: ['ಖಾಲಿ ವಾಲ್ಟ್ ಪರಿಶೀಲಿಸಿ.', 'Victor, Maya ಮತ್ತು Sam ಅವರನ್ನು ಕೇಳಿ.', 'ಬ್ಯಾಡ್ಜ್ ದಾಖಲೆ ತೋರಿಸಿ.'],
    },
    is_curated: true,
    is_daily: false,
    is_mock_generated: false,
    suspects: [
      {
        id: 'suspect_victor',
        name: 'Victor',
        age: 44,
        occupation: 'Security Guard',
        role_type: 'suspect',
        relationship_to_victim: 'Night security lead',
        personality: 'Sharp and guarded',
        background: 'Has the backup keycard for the vault wing.',
        avatar_url: 'victor-hale',
        alibi_public: { en: 'I stayed in the basement checking fuses.', hi: 'मैं बेसमेंट में फ्यूज जांच रहा था।', kn: 'ನಾನು ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿ ಫ್ಯೂಸ್ ನೋಡುತ್ತಿದ್ದೆ.' },
        known_facts: ['Only backup cards work during a power cut.'],
        reveal_on_evidence: {
          ev_vault_badge: { en: 'Fine! I entered the vault for a second — but I swear I did not switch the power off!', hi: 'ठीक है! मैं थोड़ी देर अंदर गया था — पर मैंने बिजली नहीं बंद की!', kn: 'ಸರಿ! ನಾನು ಸ್ವಲ್ಪ ಹೊತ್ತು ಒಳಗೆ ಹೋಗಿದ್ದೆ!' },
        },
        is_culprit: true,
      },
      {
        id: 'suspect_clara',
        name: 'Maya',
        age: 33,
        occupation: 'Curator',
        role_type: 'witness',
        relationship_to_victim: 'Museum curator',
        personality: 'Calm and observant',
        background: 'Guided guests in the north corridor.',
        avatar_url: 'clara-reyes',
        alibi_public: { en: 'I stayed in the north hall with guests.', hi: 'मैं उत्तरी हॉल में मेहमानों के साथ थी।', kn: 'ನಾನು ಉತ್ತರ ಹಾಲ್‌ನಲ್ಲಿ ಅತಿಥಿಗಳ ಜೊತೆಗಿದ್ದೆ.' },
        known_facts: ['I saw Victor walking past with a dark bag at 8:49 PM.'],
        reveal_on_evidence: {},
        is_culprit: false,
      },
      {
        id: 'suspect_arav',
        name: 'Sam',
        age: 39,
        occupation: 'Manager',
        role_type: 'suspect',
        relationship_to_victim: 'Event manager',
        personality: 'Polite and open',
        background: 'Spoke on stage before 200 guests.',
        avatar_url: 'arav-mehta',
        alibi_public: { en: 'I stood on stage in front of 200 guests.', hi: 'मैं स्टेज पर 200 मेहमानों के सामने था।', kn: 'ನಾನು 200 ಅತಿಥಿಗಳ ಮುಂದೆ ವೇದಿಕೆಯಲ್ಲಿದ್ದೆ.' },
        known_facts: ['Every guest heard me talking during the blackout.'],
        reveal_on_evidence: {},
        is_culprit: false,
      },
    ],
    evidence: [
      {
        id: 'ev_vault_badge',
        title: { en: 'Vault Badge Log', hi: 'तिजोरी बैज लॉग', kn: 'ವಾಲ್ಟ್ ಬ್ಯಾಡ್ಜ್ ದಾಖಲೆ' },
        category: 'security_record',
        description: { en: 'Victor’s backup card opened the vault at 8:47 PM.', hi: 'Victor का बैकअप कार्ड रात 8:47 बजे तिजोरी पर इस्तेमाल हुआ।', kn: 'Victor ಅವರ ಕಾರ್ಡ್ ರಾತ್ರಿ 8:47 ಕ್ಕೆ ವಾಲ್ಟ್ ತೆರೆಯಿತು.' },
        document_text: '20:47 BACKUP CARD: VICTOR_02  VAULT DOOR OPEN',
        location_label: 'Vault Door',
        discovery_time_label: '9:05 PM',
        is_initial: true,
        related_suspect_ids: ['suspect_victor'],
      },
      {
        id: 'ev_velvet_thread',
        title: { en: 'Blue Bag Thread', hi: 'नीले बैग का धागा', kn: 'ನೀಲಿ ಬ್ಯಾಗ್ ದಾರ' },
        category: 'physical_object',
        description: { en: 'A blue cloth thread caught on the display latch, matching Victor’s tool bag.', hi: 'डिस्प्ले केस पर नीला धागा मिला, जो Victor के बैग जैसा है।', kn: 'ಡಿಸ್‌ಪ್ಲೇ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ Victor ಬ್ಯಾಗ್‌ಗೆ ಹೊಂದುವ ನೀಲಿ ದಾರ ಸಿಕ್ಕಿದೆ.' },
        document_text: 'Blue nylon thread matches security kit pouch #2.',
        location_label: 'Glass Case',
        discovery_time_label: '9:12 PM',
        is_initial: false,
        related_suspect_ids: ['suspect_victor'],
      },
    ],
    scenes: [
      {
        id: 'scene_museum_vault',
        title: { en: 'Museum Sapphire Vault', hi: 'म्यूजियम नीलम तिजोरी', kn: 'ಮ್ಯೂಸಿಯಂ ನೀಲಮಣಿ ವಾಲ್ಟ್' },
        description: { en: 'Inspect the empty glass case and keypad.', hi: 'खाली कांच के केस और कीपैड की जांच करें।', kn: 'ಖಾಲಿ ಗಾಜಿನ ಪೆಟ್ಟಿಗೆ ಮತ್ತು ಕೀಪ್ಯಾಡ್ ಪರಿಶೀಲಿಸಿ.' },
        theme: 'museum_vault',
        background_asset: 'museum-vault',
        hotspots: [
          {
            id: 'hs_case',
            x: 0.50,
            y: 0.55,
            width: 0.16,
            height: 0.16,
            label: { en: 'Empty Display Case', hi: 'खाली डिस्प्ले केस', kn: 'ಖಾಲಿ ಡಿಸ್‌ಪ್ಲೇ ಪೆಟ್ಟಿಗೆ' },
            description: { en: 'A tiny blue thread hangs on the latch.', hi: 'कुंडी पर एक छोटा नीला धागा फंसा है।', kn: 'ಕೊಂಡಿಯಲ್ಲಿ ಸಣ್ಣ ನೀಲಿ ದಾರ ಸಿಲುಕಿದೆ.' },
            evidence_id: 'ev_velvet_thread',
          },
        ],
      },
    ],
    solution: {
      culprit_id: 'suspect_victor',
      motive: { en: 'Victor used the blackout to steal the sapphire using his backup card.', hi: 'Victor ने बिजली कटौती का फायदा उठाकर अपने कार्ड से हीरा चुराया।', kn: 'Victor ವಿದ್ಯುತ್ ಕಡಿತವನ್ನು ಬಳಸಿಕೊಂಡು ನೀಲಮಣಿ ಕದ್ದಿದ್ದಾರೆ.' },
      motive_keywords: ['steal', 'sapphire', 'money', 'sell', 'blackout', 'card', 'backup'],
      explanation: { en: 'Victor claimed he stayed in the basement, yet his backup card opened the vault at 8:47 PM and a blue thread from his pouch stuck to the display latch.', hi: 'Victor ने बेसमेंट में होने का दावा किया, लेकिन 8:47 बजे उसी का कार्ड इस्तेमाल हुआ और बैग का धागा भी मिला।', kn: 'Victor ಬೇಸ್‌ಮೆಂಟ್‌ನಲ್ಲಿದ್ದೆ ಎಂದರು, ಆದರೆ ಅವರ ಕಾರ್ಡ್ 8:47 ಕ್ಕೆ ವಾಲ್ಟ್ ತೆರೆಯಿತು ಮತ್ತು ಬ್ಯಾಗ್ ದಾರ ಸಿಕ್ಕಿದೆ.' },
      required_evidence_ids: ['ev_vault_badge', 'ev_velvet_thread'],
      authoritative_timeline: [
        { time: '8:45 PM', event: 'Power cuts across the exhibition hall.' },
        { time: '8:47 PM', event: 'Victor opens the vault with his backup card.' },
      ],
      hint_ladder: [
        { level: 1, text: { en: 'Check the Vault Badge Log time.', hi: 'तिजोरी बैज लॉग का समय जांचें।', kn: 'ವಾಲ್ಟ್ ಬ್ಯಾಡ್ಜ್ ದಾಖಲೆ ಸಮಯ ನೋಡಿ.' }, related_evidence_ids: ['ev_vault_badge'] },
        { level: 2, text: { en: 'Inspect the empty glass display case for cloth threads.', hi: 'खाली कांच के केस पर धागे खोजें।', kn: 'ಖಾಲಿ ಗಾಜಿನ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ದಾರ ಹುಡುಕಿ.' }, related_evidence_ids: ['ev_velvet_thread'] },
        { level: 3, text: { en: 'Both the card log and thread point to Victor.', hi: 'कार्ड लॉग और धागा दोनों Victor की ओर इशारा करते हैं।', kn: 'ಕಾರ್ಡ್ ಮತ್ತು ದಾರ ಎರಡೂ Victor ಅವರನ್ನು ಸೂಚಿಸುತ್ತವೆ.' }, related_evidence_ids: ['ev_vault_badge', 'ev_velvet_thread'] },
      ],
      contradictions: [
        {
          id: 'c_victor_badge',
          title: 'Vault Entry During Blackout',
          suspect_id: 'suspect_victor',
          evidence_id: 'ev_vault_badge',
          statement_excerpt: 'I stayed in the basement checking fuses.',
          explanation: { en: 'His card unlocked the vault upstairs at 8:47 PM.', hi: 'उसका कार्ड 8:47 बजे तिजोरी पर इस्तेमाल हुआ।', kn: 'ಅವರ ಕಾರ್ಡ್ 8:47 ಕ್ಕೆ ವಾಲ್ಟ್ ತೆರೆಯಿತು.' },
        },
      ],
    },
  },
  {
    id: 'offline_cyber_leak',
    case_number: 'MC-OFF-003',
    title: {
      en: 'The FinTech Data Leak',
      hi: 'फिनटेक डेटा लीक',
      kn: 'ಫಿನ್‌ಟೆಕ್ ಡೇಟಾ ಲೀಕ್',
    },
    category: 'cybercrime',
    difficulty: 'detective',
    location: { en: 'Summit Tech Server Wing', hi: 'समिट टेक सर्वर विंग', kn: 'ಸಮ್ಮಿಟ್ ಟೆಕ್ ಸರ್ವರ್ ವಿಂಗ್' },
    time_period: 'Present Day — 2:20 AM',
    briefing: {
      en: 'Private client files were copied from the server room at 2:14 AM.\n\nEngineer Arav says he slept at home. Analyst Clara stayed at Desk B. Contractor Tom says he waited in the break room.\n\nCheck the server log and USB clue to find who leaked the files.',
      hi: 'रात 2:14 बजे सर्वर रूम से निजी ग्राहक फाइलें कॉपी की गईं।\n\nArav घर पर सो रहा था। Clara डेस्क B पर थी। Tom ब्रेक रूम में था।\n\nसर्वर लॉग और USB सुराग की जांच करें।',
      kn: 'ರಾತ್ರಿ 2:14 ಕ್ಕೆ ಸರ್ವರ್ ರೂಮ್‌ನಿಂದ ಖಾಸಗಿ ಫೈಲ್‌ಗಳು ಕದ್ದಿವೆ.\n\nArav ಮನೆಯಲ್ಲಿ ಮಲಗಿದ್ದ. Clara ಡೆಸ್ಕ್ B ಯಲ್ಲಿದ್ದರು. Tom ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿದ್ದ.\n\nಸರ್ವರ್ ದಾಖಲೆ ಮತ್ತು USB ಸುಳಿವು ಪರಿಶೀಲಿಸಿ.',
    },
    incident_summary: { en: 'Trace which team member entered the server room at 2:14 AM.', hi: 'पता लगाएं कि रात 2:14 बजे सर्वर रूम में कौन गया।', kn: 'ರಾತ್ರಿ 2:14 ಕ್ಕೆ ಸರ್ವರ್ ರೂಮ್‌ಗೆ ಯಾರು ಹೋದರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.' },
    victim_profile: { name: 'Summit Tech', age: 0, occupation: 'Tech Company', details: 'Confidential client database copied.', time_of_death_window: '2:10 AM – 2:22 AM' },
    objectives: {
      en: ['Search the server rack area.', 'Check the proxy login log.', 'Confront the suspect with the USB stick.'],
      hi: ['सर्वर रैक क्षेत्र की जांच करें।', 'प्रॉक्सी लॉगिन लॉग देखें।', 'USB स्टिक से सच उगलवाएं।'],
      kn: ['ಸರ್ವರ್ ರ್ಯಾಕ್ ಪರಿಶೀಲಿಸಿ.', 'ಪ್ರಾಕ್ಸಿ ಲಾಗಿನ್ ದಾಖಲೆ ನೋಡಿ.', 'USB ಸ್ಟಿಕ್ ತೋರಿಸಿ.'],
    },
    is_curated: true,
    is_daily: false,
    is_mock_generated: false,
    suspects: [
      {
        id: 'suspect_owen',
        name: 'Tom',
        age: 31,
        occupation: 'Contractor',
        role_type: 'suspect',
        relationship_to_victim: 'External contractor',
        personality: 'Quick and defensive',
        background: 'Contract ended the next morning.',
        avatar_url: 'daniel-wilson',
        alibi_public: { en: 'I drank coffee in the break room.', hi: 'मैं ब्रेक रूम में कॉफी पी रहा था।', kn: 'ನಾನು ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿ ಕಾಫಿ ಕುಡಿಯುತ್ತಿದ್ದೆ.' },
        known_facts: ['My access expired tomorrow morning.'],
        reveal_on_evidence: {
          ev_rack_usb: { en: 'Okay… I copied the files onto that USB stick before my contract ended!', hi: 'ठीक है… मैंने काम खत्म होने से पहले फाइलें कॉपी की थीं!', kn: 'ಸರಿ… ಕೆಲಸ ಮುಗಿಯುವ ಮೊದಲು ಫೈಲ್ ಕಾಪಿ ಮಾಡಿದ್ದೆ!' },
        },
        is_culprit: true,
      },
      {
        id: 'suspect_arav',
        name: 'Arav',
        age: 29,
        occupation: 'Engineer',
        role_type: 'suspect',
        relationship_to_victim: 'Systems engineer',
        personality: 'Calm and logical',
        background: 'Received the alert at home at 2:22 AM.',
        avatar_url: 'arav-mehta',
        alibi_public: { en: 'I slept at home until the 2:22 AM alert.', hi: 'मैं 2:22 बजे अलर्ट आने तक घर पर सो रहा था।', kn: '2:22 ರ ಅಲರ್ಟ್ ಬರುವವರೆಗೂ ನಾನು ಮನೆಯಲ್ಲಿದ್ದೆ.' },
        known_facts: ['My home router shows no login at 2:14 AM.'],
        reveal_on_evidence: {},
        is_culprit: false,
      },
      {
        id: 'suspect_clara',
        name: 'Clara',
        age: 34,
        occupation: 'Security Analyst',
        role_type: 'witness',
        relationship_to_victim: 'Security lead',
        personality: 'Careful and direct',
        background: 'Locked the system down at 2:21 AM.',
        avatar_url: 'clara-reyes',
        alibi_public: { en: 'I stayed at Desk B watching alerts.', hi: 'मैं डेस्क B पर अलर्ट देख रही थी।', kn: 'ನಾನು ಡೆಸ್ಕ್ B ಯಲ್ಲಿ ಅಲರ್ಟ್ ನೋಡುತ್ತಿದ್ದೆ.' },
        known_facts: ['I saw Tom leave the server corridor right before 2:20 AM.'],
        reveal_on_evidence: {},
        is_culprit: false,
      },
    ],
    evidence: [
      {
        id: 'ev_proxy_log',
        title: { en: 'Server Login Log', hi: 'सर्वर लॉगिन लॉग', kn: 'ಸರ್ವರ್ ಲಾಗಿನ್ ದಾಖಲೆ' },
        category: 'security_record',
        description: { en: 'Tom’s contractor key logged into Server Rack #3 at 2:14 AM.', hi: 'रात 2:14 बजे Tom की कुंजी से सर्वर रैक #3 में लॉगिन हुआ।', kn: 'ರಾತ್ರಿ 2:14 ಕ್ಕೆ Tom ಅವರ ಕೀ ಸರ್ವರ್ ರ್ಯಾಕ್ #3 ಗೆ ಲಾಗಿನ್ ಆಗಿದೆ.' },
        document_text: '02:14 LOGIN  RACK-03  KEY: TOM_TEMP',
        location_label: 'Console',
        discovery_time_label: '2:30 AM',
        is_initial: true,
        related_suspect_ids: ['suspect_owen'],
      },
      {
        id: 'ev_rack_usb',
        title: { en: 'Hidden USB Stick', hi: 'छिपी हुई USB स्टिक', kn: 'ಅಡಗಿಸಿದ USB ಸ್ಟಿಕ್' },
        category: 'physical_object',
        description: { en: 'Small USB stick labelled "T.B." dropped behind Server Rack #3.', hi: 'सर्वर रैक #3 के पीछे "T.B." नाम की USB स्टिक मिली।', kn: 'ಸರ್ವರ್ ರ್ಯಾಕ್ #3 ಹಿಂದೆ "T.B." ಬರೆದ USB ಸ್ಟಿಕ್ ಸಿಕ್ಕಿದೆ.' },
        document_text: 'Encrypted client archive copied 02:15 AM.',
        location_label: 'Server Rack',
        discovery_time_label: '2:45 AM',
        is_initial: false,
        related_suspect_ids: ['suspect_owen'],
      },
    ],
    scenes: [
      {
        id: 'scene_cyber_lab',
        title: { en: 'Server Lab', hi: 'सर्वर लैब', kn: 'ಸರ್ವರ್ ಲ್ಯಾಬ್' },
        description: { en: 'Inspect the blinking server racks and desk.', hi: 'सर्वर रैक और डेस्क की जांच करें।', kn: 'ಸರ್ವರ್ ರ್ಯಾಕ್ ಮತ್ತು ಡೆಸ್ಕ್ ಪರಿಶೀಲಿಸಿ.' },
        theme: 'cyber_lab',
        background_asset: 'cyber-lab',
        hotspots: [
          {
            id: 'hs_usb',
            x: 0.62,
            y: 0.58,
            width: 0.14,
            height: 0.14,
            label: { en: 'Behind Server Rack', hi: 'सर्वर रैक के पीछे', kn: 'ಸರ್ವರ್ ರ್ಯಾಕ್ ಹಿಂದೆ' },
            description: { en: 'A small metallic drive glints near the cables.', hi: 'केबल के पास एक छोटी ड्राइव चमक रही है।', kn: 'ಕೇಬಲ್ ಬಳಿ ಸಣ್ಣ ಡ್ರೈವ್ ಹೊಳೆಯುತ್ತಿದೆ.' },
            evidence_id: 'ev_rack_usb',
          },
        ],
      },
    ],
    solution: {
      culprit_id: 'suspect_owen',
      motive: { en: 'Tom copied private files before his contract ended to sell them.', hi: 'Tom ने अनुबंध खत्म होने से पहले फाइलें बेचने के लिए कॉपी कीं।', kn: 'Tom ಗುತ್ತಿಗೆ ಮುಗಿಯುವ ಮೊದಲು ಫೈಲ್ ಮಾರಲು ಕಾಪಿ ಮಾಡಿದ್ದಾರೆ.' },
      motive_keywords: ['sell', 'copy', 'contract', 'files', 'data', 'money'],
      explanation: { en: 'Tom claimed he stayed in the break room, but the login log shows his key at 2:14 AM and his USB stick was left behind Rack #3.', hi: 'Tom ब्रेक रूम में नहीं था — 2:14 पर उसकी कुंजी से लॉगिन हुआ और USB स्टिक वहीं मिली।', kn: 'Tom ಬ್ರೇಕ್ ರೂಮ್‌ನಲ್ಲಿ ಇರಲಿಲ್ಲ — ಅವರ ಕೀ ಲಾಗಿನ್ ಆಗಿದೆ ಮತ್ತು USB ಸ್ಟಿಕ್ ಅಲ್ಲಿಯೇ ಸಿಕ್ಕಿದೆ.' },
      required_evidence_ids: ['ev_proxy_log', 'ev_rack_usb'],
      authoritative_timeline: [{ time: '2:14 AM', event: 'Tom logs into Rack #3 and copies client data.' }],
      hint_ladder: [
        { level: 1, text: { en: 'Read the Server Login Log.', hi: 'सर्वर लॉगिन लॉग पढ़ें।', kn: 'ಸರ್ವರ್ ಲಾಗಿನ್ ದಾಖಲೆ ಓದಿ.' }, related_evidence_ids: ['ev_proxy_log'] },
        { level: 2, text: { en: 'Search behind Server Rack #3.', hi: 'सर्वर रैक #3 के पीछे खोजें।', kn: 'ಸರ್ವರ್ ರ್ಯಾಕ್ #3 ಹಿಂದೆ ಹುಡುಕಿ.' }, related_evidence_ids: ['ev_rack_usb'] },
        { level: 3, text: { en: 'Tom’s key and USB stick confirm the leak.', hi: 'Tom की कुंजी और USB स्टिक सच साबित करते हैं।', kn: 'Tom ಕೀ ಮತ್ತು USB ಸ್ಟಿಕ್ ಸಾಬೀತುಪಡಿಸುತ್ತವೆ.' }, related_evidence_ids: ['ev_proxy_log', 'ev_rack_usb'] },
      ],
      contradictions: [
        {
          id: 'c_tom_log',
          title: 'Server Room Login Mismatch',
          suspect_id: 'suspect_owen',
          evidence_id: 'ev_proxy_log',
          statement_excerpt: 'I drank coffee in the break room.',
          explanation: { en: 'His login key accessed Rack #3 at 2:14 AM.', hi: 'रात 2:14 पर उनकी कुंजी से सर्वर खुला।', kn: 'ರಾತ್ರಿ 2:14 ಕ್ಕೆ ಅವರ ಕೀ ಲಾಗಿನ್ ಆಗಿದೆ.' },
        },
      ],
    },
  },
  {
    id: 'offline_express_missing',
    case_number: 'MC-OFF-004',
    title: {
      en: 'Missing at Platform 9',
      hi: 'प्लेटफॉर्म 9 से लापता',
      kn: 'ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ ನಾಪತ್ತೆ',
    },
    category: 'missing_person',
    difficulty: 'detective',
    location: { en: 'Old Railway Station', hi: 'पुराना रेलवे स्टेशन', kn: 'ಹಳೆಯ ರೈಲ್ವೇ ನಿಲ್ದಾಣ' },
    time_period: 'Present Day — Foggy Night',
    briefing: {
      en: 'A reporter named Ravi went missing near Platform 9 after 10:50 PM.\n\nStation Master Arthur says he locked up at 10:45 PM. Ticket Clerk Lisa stayed at Window 2.\n\nA station lantern and changed timetable tell what really happened.',
      hi: 'रात 10:50 बजे के बाद पत्रकार Ravi प्लेटफॉर्म 9 से लापता हो गए।\n\nस्टेशन मास्टर Arthur कहते हैं उन्होंने 10:45 पर बंद किया। Lisa खिड़की 2 पर थीं।\n\nलालटेन और बदला हुआ टाइमटेबल सच दिखाते हैं।',
      kn: 'ರಾತ್ರಿ 10:50 ರ ನಂತರ ಪತ್ರಕರ್ತ Ravi ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ರಲ್ಲಿ ನಾಪತ್ತೆಯಾಗಿದ್ದಾರೆ.\n\nಸ್ಟೇಷನ್ ಮಾಸ್ಟರ್ Arthur 10:45 ಕ್ಕೆ ಮುಚ್ಚಿದೆ ಎನ್ನುತ್ತಾರೆ. Lisa ಕಿಟಕಿ 2 ರಲ್ಲಿದ್ದರು.\n\nದೀಪ ಮತ್ತು ಬದಲಾದ ವೇಳಾಪಟ್ಟಿ ಸತ್ಯ ತೋರಿಸುತ್ತವೆ.',
    },
    incident_summary: { en: 'Find who altered the timetable and met Ravi at Platform 9.', hi: 'पता लगाएं कि किसने समय बदला और Platform 9 पर Ravi से मिला।', kn: 'ವೇಳಾಪಟ್ಟಿ ಬದಲಾಯಿಸಿ Platform 9 ರಲ್ಲಿ Ravi ಅವರನ್ನು ಭೇಟಿಯಾದವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ.' },
    victim_profile: { name: 'Ravi', age: 32, occupation: 'Journalist', details: 'Disappeared while checking old station records.', time_of_death_window: '10:50 PM – 11:15 PM' },
    objectives: {
      en: ['Inspect Platform 9 clues.', 'Compare Arthur’s and Lisa’s statements.', 'Confront the suspect with the carbon sheet.'],
      hi: ['प्लेटफॉर्म 9 के सुराग जांचें।', 'Arthur और Lisa के बयानों की तुलना करें।', 'कार्बन शीट से सच पूछें।'],
      kn: ['ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ಸುಳಿವು ಪರಿಶೀಲಿಸಿ.', 'Arthur ಮತ್ತು Lisa ಹೇಳಿಕೆ ಹೋಲಿಸಿ.', 'ಕಾರ್ಬನ್ ಶೀಟ್ ತೋರಿಸಿ.'],
    },
    is_curated: true,
    is_daily: false,
    is_mock_generated: false,
    suspects: [
      {
        id: 'suspect_grant',
        name: 'Arthur',
        age: 57,
        occupation: 'Station Master',
        role_type: 'suspect',
        relationship_to_victim: 'Station chief',
        personality: 'Strict and secretive',
        background: 'Has the only master ledger key.',
        avatar_url: 'arthur-grant',
        alibi_public: { en: 'I locked the tower at 10:45 PM and never met Ravi.', hi: 'मैंने 10:45 पर बंद किया और Ravi से कभी नहीं मिला।', kn: '10:45 ಕ್ಕೆ ಮುಚ್ಚಿದೆ, Ravi ಅವರನ್ನು ನೋಡಲೇ ಇಲ್ಲ.' },
        known_facts: ['Only I can edit the freight timetable.'],
        reveal_on_evidence: {
          ev_ledger_carbon: { en: 'You found that carbon sheet? Fine — I changed the time to hide Platform 9 records!', hi: 'आपको वह कार्बन शीट मिल गई? हां, मैंने रिकॉर्ड छिपाने के लिए समय बदला था!', kn: 'ಆ ಕಾರ್ಬನ್ ಶೀಟ್ ಸಿಕ್ಕಿತಾ? ಹೌದು, ನಾನೇ ಸಮಯ ಬದಲಾಯಿಸಿದೆ!' },
        },
        is_culprit: true,
      },
      {
        id: 'suspect_elena',
        name: 'Lisa',
        age: 28,
        occupation: 'Ticket Clerk',
        role_type: 'witness',
        relationship_to_victim: 'Station clerk',
        personality: 'Honest and attentive',
        background: 'Saw Arthur’s lantern near Platform 9 at 11:05 PM.',
        avatar_url: 'sarah-brown',
        alibi_public: { en: 'I stayed at Ticket Window 2 until 11:30 PM.', hi: 'मैं रात 11:30 बजे तक खिड़की 2 पर थी।', kn: 'ನಾನು ರಾತ್ರಿ 11:30 ರವರೆಗೆ ಕಿಟಕಿ 2 ರಲ್ಲಿದ್ದೆ.' },
        known_facts: ['At 11:05 PM I saw Arthur’s lantern walking toward Platform 9.'],
        reveal_on_evidence: {},
        is_culprit: false,
      },
    ],
    evidence: [
      {
        id: 'ev_ledger_carbon',
        title: { en: 'Carbon Copy Timetable', hi: 'कार्बन कॉपी टाइमटेबल', kn: 'ಕಾರ್ಬನ್ ಕಾಪಿ ವೇಳಾಪಟ್ಟಿ' },
        category: 'document',
        description: { en: 'Shows Arthur changed the 10:55 PM train record to hide Ravi’s arrival.', hi: 'दिखाता है Arthur ने Ravi का रिकॉर्ड छिपाने के लिए समय बदला।', kn: 'Arthur ದಾಖಲೆ ಮರೆಮಾಚಲು ಸಮಯ ಬದಲಾಯಿಸಿದ್ದಾರೆ ಎಂದು ತೋರಿಸುತ್ತದೆ.' },
        document_text: 'Original entry: 22:55 PLATFORM 9 — OVERWRITTEN by A. Grant',
        location_label: 'Ticket Counter',
        discovery_time_label: '11:40 PM',
        is_initial: true,
        related_suspect_ids: ['suspect_grant'],
      },
      {
        id: 'ev_lantern',
        title: { en: 'Warm Signal Lantern', hi: 'गर्म सिग्नल लालटेन', kn: 'ಬಿಸಿ ಸಿಗ್ನಲ್ ದೀಪ' },
        category: 'physical_object',
        description: { en: 'Still warm at 11:25 PM, labelled "Tower Master".', hi: 'रात 11:25 बजे भी गर्म मिली, जिस पर "टावर मास्टर" लिखा था।', kn: 'ರಾತ್ರಿ 11:25 ಕ್ಕೂ ಬಿಸಿಯಾಗಿದ್ದ "ಟವರ್ ಮಾಸ್ಟರ್" ದೀಪ.' },
        document_text: 'Oil lamp assigned exclusively to Station Master Arthur.',
        location_label: 'Platform 9 Bench',
        discovery_time_label: '11:25 PM',
        is_initial: false,
        related_suspect_ids: ['suspect_grant'],
      },
    ],
    scenes: [
      {
        id: 'scene_train_station',
        title: { en: 'Platform 9', hi: 'प्लेटफॉर्म 9', kn: 'ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9' },
        description: { en: 'Search the foggy bench and ticket area.', hi: 'धुंधली बेंच और टिकट एरिया की जांच करें।', kn: 'ಮಂಜು ತುಂಬಿದ ಬೆಂಚ್ ಮತ್ತು ಟಿಕೆಟ್ ಸ್ಥಳ ಪರಿಶೀಲಿಸಿ.' },
        theme: 'train_station',
        background_asset: 'train-station',
        hotspots: [
          {
            id: 'hs_lantern',
            x: 0.48,
            y: 0.62,
            width: 0.14,
            height: 0.15,
            label: { en: 'Signal Lantern', hi: 'सिग्नल लालटेन', kn: 'ಸಿಗ್ನಲ್ ದೀಪ' },
            description: { en: 'A station lamp still warm from recent use.', hi: 'थोड़ी देर पहले इस्तेमाल की गई गर्म लालटेन।', kn: 'ಇತ್ತೀಚೆಗೆ ಬಳಸಿದ ಬಿಸಿ ದೀಪ.' },
            evidence_id: 'ev_lantern',
          },
        ],
      },
    ],
    solution: {
      culprit_id: 'suspect_grant',
      motive: { en: 'Arthur hid the station ledger change to stop Ravi from publishing it.', hi: 'Arthur ने रिकॉर्ड छिपाने के लिए Ravi को रोका।', kn: 'Arthur ದಾಖಲೆ ಬಹಿರಂಗವಾಗದಂತೆ ತಡೆಯಲು ಸಮಯ ಬದಲಿಸಿದ್ದಾರೆ.' },
      motive_keywords: ['hide', 'record', 'ledger', 'timetable', 'report', 'station'],
      explanation: { en: 'Arthur claimed he locked up at 10:45 PM, yet his warm lantern was on Platform 9 and the carbon sheet proves he changed the timetable.', hi: 'Arthur ने 10:45 पर बंद करने का दावा किया, पर उसकी लालटेन और बदली हुई कार्बन शीट सच दिखाती है।', kn: 'Arthur 10:45 ಕ್ಕೆ ಮುಚ್ಚಿದೆ ಎಂದರು, ಆದರೆ ಬಿಸಿ ದೀಪ ಮತ್ತು ಕಾರ್ಬನ್ ಶೀಟ್ ಸತ್ಯ ತೋರಿಸುತ್ತವೆ.' },
      required_evidence_ids: ['ev_ledger_carbon', 'ev_lantern'],
      authoritative_timeline: [{ time: '11:05 PM', event: 'Lisa sees Arthur’s lantern near Platform 9.' }],
      hint_ladder: [
        { level: 1, text: { en: 'Compare the carbon timetable with Arthur’s claim.', hi: 'कार्बन टाइमटेबल की तुलना Arthur की बात से करें।', kn: 'ಕಾರ್ಬನ್ ವೇಳಾಪಟ್ಟಿಯನ್ನು Arthur ಹೇಳಿಕೆಯೊಂದಿಗೆ ಹೋಲಿಸಿ.' }, related_evidence_ids: ['ev_ledger_carbon'] },
        { level: 2, text: { en: 'Check the lantern left on Platform 9.', hi: 'प्लेटफॉर्म 9 पर मिली लालटेन जांचें।', kn: 'ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ 9 ದೀಪವನ್ನು ಪರಿಶೀಲಿಸಿ.' }, related_evidence_ids: ['ev_lantern'] },
        { level: 3, text: { en: 'Arthur altered the timetable and left his lantern behind.', hi: 'Arthur ने टाइमटेबल बदला और लालटेन छोड़ दी।', kn: 'Arthur ವೇಳಾಪಟ್ಟಿ ಬದಲಾಯಿಸಿದ್ದಾರೆ.' }, related_evidence_ids: ['ev_ledger_carbon', 'ev_lantern'] },
      ],
      contradictions: [
        {
          id: 'c_arthur_time',
          title: 'Locked Tower Claim Broken',
          suspect_id: 'suspect_grant',
          evidence_id: 'ev_ledger_carbon',
          statement_excerpt: 'I locked the tower at 10:45 PM.',
          explanation: { en: 'Carbon sheet and warm lantern place him on Platform 9 after 10:45 PM.', hi: 'कार्बन शीट और गर्म लालटेन उसे 10:45 के बाद वहां दिखाते हैं।', kn: 'ದೀಪ ಮತ್ತು ಕಾರ್ಬನ್ ಶೀಟ್ ಅವರನ್ನು 10:45 ರ ನಂತರ ಅಲ್ಲಿ ತೋರಿಸುತ್ತವೆ.' },
        },
      ],
    },
  },
];
