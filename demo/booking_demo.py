"""Synthetic booking qualification demo."""
REQUIRED=("name","service","date","phone")
def qualify(details):
    missing=[field for field in REQUIRED if not str(details.get(field,"")).strip()]
    if missing:
        return {"status":"needs_info","missing":missing,"next_question":f"Please share your {missing[0]}."}
    if details.get("complaint") or details.get("special_request"):
        return {"status":"human_handoff","reason":"request needs a person"}
    return {"status":"ready_to_book","summary":f"{details['service']} for {details['name']} on {details['date']}"}
