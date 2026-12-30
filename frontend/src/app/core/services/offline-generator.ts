import { OfflineCaseDef, OfflineLang } from './offline-cases.data';

const SCENARIOS = [
  { loc: 'City Hotel', room: 'Room 402', motive: 'missing money report', logObj: 'Spare Key Log', traceObj: 'Bent Key Tag', theme: 'mansion_study', bg: 'mansion-study' },
  { loc: 'River Gallery', room: 'Main Hall', motive: 'fake painting swap', logObj: 'Alarm Code Log', traceObj: 'Blue Paint Drop', theme: 'museum_vault', bg: 'museum-vault' },
  { loc: 'Greenwood Office', room: 'Corner Office', motive: 'secret client list', logObj: 'Side Door Card Log', traceObj: 'Brass Lapel Pin', theme: 'cyber_lab', bg: 'cyber-lab' },
  { loc: 'Old Library', room: 'Reading Room', motive: 'rare map theft', logObj: 'Window Latch Log', traceObj: 'Torn Glove Fiber', theme: 'mansion_grounds', bg: 'mansion-grounds' },
  { loc: 'Harbor Depot', room: 'Locker Hall', motive: 'lost mail bag', logObj: 'Master Key Log', traceObj: 'Grease Smudge Card', theme: 'train_station', bg: 'train-station' },
];

const NAMES = [
  { name: 'David', occ: 'Partner', avatar: 'michael-carter' },
  { name: 'Anna', occ: 'Assistant', avatar: 'emily-wilson' },
  { name: 'Tom', occ: 'Manager', avatar: 'daniel-wilson' },
  { name: 'Maya', occ: 'Guard', avatar: 'clara-reyes' },
  { name: 'Sam', occ: 'Accountant', avatar: 'arav-mehta' },
  { name: 'Lisa', occ: 'Curator', avatar: 'sarah-brown' },
  { name: 'Ravi', occ: 'Engineer', avatar: 'victor-hale' },
  { name: 'Arthur', occ: 'Clerk', avatar: 'arthur-grant' },
];

const THEME_BY_CAT: Record<string, { theme: string; bg: string }> = {
  murder_mystery: { theme: 'mansion_study', bg: 'mansion-study' },
  grand_theft: { theme: 'museum_vault', bg: 'museum-vault' },
  missing_person: { theme: 'train_station', bg: 'train-station' },
  cybercrime: { theme: 'cyber_lab', bg: 'cyber-lab' },
  corporate_conspiracy: { theme: 'cyber_lab', bg: 'cyber-lab' },
  supernatural: { theme: 'mansion_grounds', bg: 'mansion-grounds' },
  cold_case: { theme: 'train_station', bg: 'train-station' },
};

/**
 * Validated procedural offline mystery generator (NO external AI required).
 * Always clearly marked `is_mock_generated: true` and `id` prefixed `offline_gen_`.
 */
export function generateOfflineProceduralCase(params: {
  category: string;
  difficulty: string;
  language: OfflineLang;
  existingTitles: string[];
  suspectCount?: number;
}): OfflineCaseDef {
  const seed = Math.floor(Math.random() * 1_000_000);
  const tag = seed.toString(36).toUpperCase().slice(0, 4).padStart(4, 'X');
  const scenario = SCENARIOS[seed % SCENARIOS.length];
  const themeChoice = THEME_BY_CAT[params.category] || { theme: scenario.theme, bg: scenario.bg };
  const targetCount =
    params.suspectCount ||
    (params.difficulty === 'rookie' ? 3 : params.difficulty === 'expert' ? 5 : params.difficulty === 'legendary' ? 6 : 4);
  const count = Math.max(3, Math.min(6, targetCount));

  const rot = (seed >> 3) % NAMES.length;
  const chosen = [...NAMES.slice(rot), ...NAMES.slice(0, rot)].slice(0, count);
  const culpritIdx = seed % count;
  const id = `offline_gen_${tag.toLowerCase()}_${Date.now().toString(36)}`;

  let titleEn = `The Secret at ${scenario.loc} #${tag}`;
  if (params.existingTitles.includes(titleEn)) {
    titleEn = `Hidden Clue at ${scenario.loc} #${tag}B`;
  }

  const suspects = chosen.map((p, i) => {
    const isCulprit = i === culpritIdx;
    const sid = `off_sus_${i + 1}`;
    return {
      id: sid,
      name: p.name,
      age: 26 + ((i * 7 + rot) % 28),
      occupation: p.occ,
      role_type: (p.occ === 'Guard' || p.occ === 'Clerk' ? 'witness' : 'suspect') as 'suspect' | 'witness',
      relationship_to_victim: p.occ,
      personality: isCulprit ? 'Confident but hides facts' : 'Calm and helpful',
      background: `Was present at ${scenario.loc} that night.`,
      avatar_url: p.avatar,
      alibi_public: {
        en: isCulprit ? 'I left before 9:45 PM.' : 'I stayed in the main hall.',
        hi: isCulprit ? 'मैं रात 9:45 से पहले चला गया था।' : 'मैं मुख्य हॉल में था।',
        kn: isCulprit ? 'ನಾನು ರಾತ್ರಿ 9:45 ಕ್ಕೆ ಮೊದಲೇ ಹೋದೆ.' : 'ನಾನು ಮುಖ್ಯ ಹಾಲ್‌ನಲ್ಲಿದ್ದೆ.',
      },
      known_facts: [`The ${scenario.room} closed at 10:00 PM.`, `Only staff could use the ${scenario.logObj}.`],
      reveal_on_evidence: (isCulprit
        ? {
            ev_log: {
              en: `Okay, I returned at 10:12 PM over the ${scenario.motive}.`,
              hi: `ठीक है, मैं रात 10:12 बजे ${scenario.motive} के कारण वापस आया था।`,
              kn: `ಸರಿ, ನಾನು 10:12 ಕ್ಕೆ ಮರಳಿದ್ದೆ.`,
            },
            ev_trace: {
              en: `Fine, that ${scenario.traceObj} is mine. I dropped it there.`,
              hi: `हां, वह ${scenario.traceObj} मेरा है। जल्दबाजी में गिर गया।`,
              kn: `ಹೌದು, ಆ ${scenario.traceObj} ನನ್ನದೇ.`,
            },
          }
        : {}) as Record<string, Record<OfflineLang, string>>,
      is_culprit: isCulprit,
    };
  });

  const culprit = suspects[culpritIdx];
  const result: OfflineCaseDef = {
    id,
    case_number: `MC-OFF-${tag}`,
    title: {
      en: titleEn,
      hi: `${scenario.loc} #${tag} का रहस्य`,
      kn: `${scenario.loc} #${tag} ರಹಸ್ಯ`,
    },
    category: params.category,
    difficulty: params.difficulty,
    location: { en: `${scenario.loc} (${tag})`, hi: `${scenario.loc} (${tag})`, kn: `${scenario.loc} (${tag})` },
    time_period: 'Present Day — Offline Case',
    briefing: {
      en: `[Offline Procedural Mystery] Trouble happened at ${scenario.loc} after 10:00 PM over a ${scenario.motive}. ${count} people were near ${scenario.room}.\n\nOne person claims they left before 9:45 PM, yet the ${scenario.logObj} shows a return at 10:12 PM.\n\nExplore the scene, question suspects, and catch who lied.`,
      hi: `[ऑफ़लाइन प्रक्रियात्मक केस] रात 10:00 बजे के बाद ${scenario.loc} में ${scenario.motive} से जुड़ी घटना हुई। ${count} लोग वहां मौजूद थे।\n\nएक व्यक्ति कहता है वह 9:45 से पहले गया, पर ${scenario.logObj} दिखाता है कोई 10:12 पर वापस आया।`,
      kn: `[ಆಫ್‌ಲೈನ್ ಕೇಸ್] ರಾತ್ರಿ 10:00 ರ ನಂತರ ${scenario.loc} ನಲ್ಲಿ ${scenario.motive} ಘಟನೆ ನಡೆಯಿತು. ${count} ಜನರು ಅಲ್ಲಿದ್ದರು.\n\nಒಬ್ಬರು 9:45 ಕ್ಕೆ ಮೊದಲೇ ಹೋದೆ ಎನ್ನುತ್ತಾರೆ, ಆದರೆ ${scenario.logObj} 10:12 ರ ಪ್ರವೇಶ ತೋರಿಸುತ್ತದೆ.`,
    },
    incident_summary: {
      en: `Find who returned to ${scenario.room} at 10:12 PM.`,
      hi: `पता लगाएं कि रात 10:12 बजे ${scenario.room} में कौन लौटा।`,
      kn: `ರಾತ್ರಿ 10:12 ಕ್ಕೆ ${scenario.room} ಗೆ ಯಾರು ಮರಳಿದರು ಎಂದು ಪತ್ತೆಹಚ್ಚಿ.`,
    },
    victim_profile: { name: 'John', age: 48, occupation: 'Owner', details: `Planned to report the ${scenario.motive}.`, time_of_death_window: '10:05 PM – 10:35 PM' },
    objectives: {
      en: [`Search ${scenario.room} for clues.`, 'Question all suspects.', 'Catch who lied using the log and trace clue.'],
      hi: [`${scenario.room} में सुराग खोजें।`, 'सभी संदिग्धों से सवाल पूछें।', 'लॉग और सुराग से झूठ पकड़ें।'],
      kn: [`${scenario.room} ನಲ್ಲಿ ಸುಳಿವು ಹುಡುಕಿ.`, 'ಎಲ್ಲರನ್ನೂ ಕೇಳಿ.', 'ದಾಖಲೆಯಿಂದ ಸುಳ್ಳು ಪತ್ತೆಹಚ್ಚಿ.'],
    },
    is_curated: false,
    is_daily: false,
    is_mock_generated: true,
    suspects,
    evidence: [
      {
        id: 'ev_log',
        title: { en: scenario.logObj, hi: scenario.logObj, kn: scenario.logObj },
        category: 'security_record',
        description: {
          en: `Shows ${culprit.name}'s access entered at 10:12 PM.`,
          hi: `दिखाता है ${culprit.name} का कोड रात 10:12 पर दर्ज हुआ।`,
          kn: `${culprit.name} ಅವರ ಪ್ರವೇಶ 10:12 ಕ್ಕೆ ದಾಖಲಾಗಿದೆ.`,
        },
        document_text: `22:12 ENTRY  ${scenario.room.toUpperCase()}  USER: ${culprit.name.toUpperCase()}\n22:31 EXIT`,
        location_label: 'Security Desk',
        discovery_time_label: '11:15 PM',
        is_initial: true,
        related_suspect_ids: [culprit.id],
      },
      {
        id: 'ev_trace',
        title: { en: scenario.traceObj, hi: scenario.traceObj, kn: scenario.traceObj },
        category: 'physical_object',
        description: {
          en: `A ${scenario.traceObj} belonging to ${culprit.name}, found inside ${scenario.room}.`,
          hi: `${scenario.room} में ${culprit.name} का ${scenario.traceObj} मिला।`,
          kn: `${scenario.room} ನಲ್ಲಿ ${culprit.name} ಅವರ ${scenario.traceObj} ಸಿಕ್ಕಿದೆ.`,
        },
        document_text: `Found near door lock. Linked to ${culprit.name}.`,
        location_label: scenario.room,
        discovery_time_label: '11:30 PM',
        is_initial: false,
        related_suspect_ids: [culprit.id],
      },
      {
        id: 'ev_memo',
        title: { en: 'Private Note', hi: 'निजी नोट', kn: 'ಖಾಸಗಿ ಟಿಪ್ಪಣಿ' },
        category: 'document',
        description: {
          en: `Mentions checking ${culprit.name}'s file about the ${scenario.motive}.`,
          hi: `${scenario.motive} पर ${culprit.name} की फाइल जांचने का जिक्र।`,
          kn: `${scenario.motive} ಬಗ್ಗೆ ${culprit.name} ಫೈಲ್ ಪರಿಶೀಲಿಸುವ ಟಿಪ್ಪಣಿ.`,
        },
        document_text: `TOMORROW 9 AM: Review ${culprit.name} — ${scenario.motive}.`,
        location_label: scenario.room,
        discovery_time_label: '11:25 PM',
        is_initial: false,
        related_suspect_ids: [culprit.id],
      },
    ],
    scenes: [
      {
        id: `scene_off_${tag.toLowerCase()}`,
        title: { en: `${scenario.loc} — ${scenario.room}`, hi: `${scenario.loc} — ${scenario.room}`, kn: `${scenario.loc} — ${scenario.room}` },
        description: { en: 'Tap glowing spots to collect clues.', hi: 'सुराग खोजने के लिए चमकती जगह टैप करें।', kn: 'ಸುಳಿವು ಪಡೆಯಲು ಗುರುತುಗಳನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ.' },
        theme: themeChoice.theme,
        background_asset: themeChoice.bg,
        hotspots: [
          {
            id: 'hs_off_memo',
            x: 0.42,
            y: 0.56,
            width: 0.14,
            height: 0.14,
            label: { en: 'Desk Note', hi: 'मेज का नोट', kn: 'ಮೇಜಿನ ಟಿಪ್ಪಣಿ' },
            description: { en: 'A folded note left on the table.', hi: 'मेज पर रखा एक मुड़ा हुआ नोट।', kn: 'ಮೇಜಿನ ಮೇಲಿನ ಟಿಪ್ಪಣಿ.' },
            evidence_id: 'ev_memo',
          },
          {
            id: 'hs_off_trace',
            x: 0.68,
            y: 0.58,
            width: 0.14,
            height: 0.14,
            label: { en: scenario.traceObj, hi: scenario.traceObj, kn: scenario.traceObj },
            description: { en: 'A dropped object near the doorway.', hi: 'दरवाजे के पास गिरी एक वस्तु।', kn: 'ಬಾಗಿಲು ಬಳಿ ಬಿದ್ದ ವಸ್ತು.' },
            evidence_id: 'ev_trace',
          },
        ],
      },
    ],
    solution: {
      culprit_id: culprit.id,
      motive: {
        en: `${culprit.name} tried to hide the ${scenario.motive}.`,
        hi: `${culprit.name} ने ${scenario.motive} छिपाने की कोशिश की।`,
        kn: `${culprit.name} ${scenario.motive} ಮರೆಮಾಚಲು ಪ್ರಯತ್ನಿಸಿದರು.`,
      },
      motive_keywords: [...scenario.motive.split(' '), 'hide', 'money', 'secret', 'report'],
      explanation: {
        en: `${culprit.name} claimed to leave before 9:45 PM, yet the ${scenario.logObj} proves entry at 10:12 PM and the ${scenario.traceObj} was left in ${scenario.room}.`,
        hi: `${culprit.name} ने 9:45 से पहले जाने का दावा किया, पर ${scenario.logObj} 10:12 की एंट्री दिखाता है और ${scenario.traceObj} वहीं मिला।`,
        kn: `${culprit.name} 9:45 ಕ್ಕೆ ಮೊದಲೇ ಹೋದೆ ಎಂದರು, ಆದರೆ ${scenario.logObj} 10:12 ರ ಪ್ರವೇಶ ತೋರಿಸುತ್ತದೆ.`,
      },
      required_evidence_ids: ['ev_log', 'ev_trace', 'ev_memo'],
      authoritative_timeline: [
        { time: '9:45 PM', event: `${culprit.name} claims to leave early.` },
        { time: '10:12 PM', event: `${culprit.name} enters ${scenario.room}.` },
      ],
      hint_ladder: [
        { level: 1, text: { en: `Check the ${scenario.logObj} after 10:00 PM.`, hi: `10:00 के बाद ${scenario.logObj} देखें।`, kn: `10:00 ರ ನಂತರ ${scenario.logObj} ನೋಡಿ.` }, related_evidence_ids: ['ev_log'] },
        { level: 2, text: { en: `Collect the note and ${scenario.traceObj}.`, hi: `नोट और ${scenario.traceObj} खोजें।`, kn: `ಟಿಪ್ಪಣಿ ಮತ್ತು ${scenario.traceObj} ಸಂಗ್ರಹಿಸಿ.` }, related_evidence_ids: ['ev_memo', 'ev_trace'] },
        { level: 3, text: { en: `Every clue links back to ${culprit.name}.`, hi: `सभी सुराग ${culprit.name} की ओर इशारा करते हैं।`, kn: `ಎಲ್ಲಾ ಸುಳಿವುಗಳು ${culprit.name} ಅವರನ್ನು ಸೂಚಿಸುತ್ತವೆ.` }, related_evidence_ids: ['ev_log', 'ev_trace'] },
      ],
      contradictions: [
        {
          id: `c_off_${tag}`,
          title: 'Early-Exit Story Broken',
          suspect_id: culprit.id,
          evidence_id: 'ev_log',
          statement_excerpt: 'I left before 9:45 PM.',
          explanation: {
            en: `${scenario.logObj} recorded ${culprit.name}'s access at 10:12 PM.`,
            hi: `${scenario.logObj} में 10:12 PM दर्ज है।`,
            kn: `${scenario.logObj} 10:12 PM ತೋರಿಸುತ್ತದೆ.`,
          },
        },
      ],
    },
  };

  // Validate integrity before returning (ensures every procedural case is solvable).
  const validCulprit = result.suspects.some((s) => s.id === result.solution.culprit_id);
  const evIds = new Set(result.evidence.map((e) => e.id));
  const validEv = result.solution.required_evidence_ids.every((eid) => evIds.has(eid));
  if (!validCulprit || !validEv) {
    throw new Error('Offline procedural mystery failed internal validation.');
  }
  return result;
}
