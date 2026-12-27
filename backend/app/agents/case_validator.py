"""Case Validator Agent: deterministic structural, reference, chronology, and solvability validation."""


class CaseValidatorAgent:
    def validate(self, case_data: dict) -> tuple[bool, list[str]]:
        errors: list[str] = []
        if not case_data.get("title"):
            errors.append("Missing case title.")
        suspects = case_data.get("suspects") or []
        evidence = case_data.get("evidence") or []
        scenes = case_data.get("scenes") or []
        solution = case_data.get("solution") or {}

        if len(suspects) < 3:
            errors.append("Case must include at least 3 suspects/witnesses.")
        if len(evidence) < 3:
            errors.append("Case must include at least 3 evidence items.")
        if not scenes:
            errors.append("Case must include at least 1 interactive crime scene.")

        suspect_ids = {s.get("id") for s in suspects if s.get("id")}
        evidence_ids = {e.get("id") for e in evidence if e.get("id")}

        culprit_id = solution.get("culprit_id")
        if culprit_id not in suspect_ids:
            errors.append(f"Solution culprit_id '{culprit_id}' does not match any suspect.")

        required_ev = solution.get("required_evidence_ids") or []
        if len(required_ev) < 2:
            errors.append("Solution must be supported by at least 2 independently corroborating evidence items.")
        for eid in required_ev:
            if eid not in evidence_ids:
                errors.append(f"Required evidence '{eid}' does not exist in evidence list.")

        if not solution.get("motive"):
            errors.append("Solution must define a motive.")
        if not solution.get("explanation"):
            errors.append("Solution must include an evidence-supported explanation.")
        if not solution.get("authoritative_timeline"):
            errors.append("Solution must include an authoritative timeline.")

        # Validate scene hotspots reference existing evidence
        for sc in scenes:
            for hs in sc.get("scene_configuration", {}).get("hotspots", []):
                eid = hs.get("evidence_id")
                if eid and eid not in evidence_ids:
                    errors.append(f"Scene hotspot '{hs.get('id')}' references unknown evidence '{eid}'.")

        # Validate suspect knowledge boundaries are explicitly defined
        for s in suspects:
            priv = s.get("private_character_data")
            if not isinstance(priv, dict) or "alibi" not in priv:
                errors.append(f"Suspect '{s.get('id')}' is missing private alibi/knowledge definition.")

        return len(errors) == 0, errors
