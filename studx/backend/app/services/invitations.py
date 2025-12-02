from typing import List, Dict


def rank_invigilators(faculty: List[Dict[str, str]], exam_id: str) -> List[Dict[str, str]]:
    for member in faculty:
        load = int(member.get("past_duties", 0))
        rating = float(member.get("reliability", 4))
        member["score"] = rating - load * 0.1
    return sorted(faculty, key=lambda item: item.get("score", 0), reverse=True)
