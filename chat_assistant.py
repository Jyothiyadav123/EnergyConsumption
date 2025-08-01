def ask_energy_bot(user_question: str, df, recs: list) -> str:
    question = user_question.lower()
    
    keywords = {
        "ac": ["ac", "cooling", "air conditioner"],
        "usage": ["usage", "consumption", "kwh", "power"],
        "bill": ["bill", "cost", "reduce", "save money"],
        "anomaly": ["wastage", "leak", "inefficient", "waste", "issue"],
        "forecast": ["forecast", "future", "next", "week"],
        "devices": ["fridge", "heater", "washing machine", "device", "appliance"]
    }
    
    matched = []
    for key, words in keywords.items():
        if any(word in question for word in words):
            matched.append(key)
    
    matched_recs = []
    for rec in recs:
        if any(word in rec.lower() for word in matched):
            matched_recs.append(rec)

    if not matched_recs:
        matched_recs = recs[:2]  # default

    return (
        "Based on your question, here are some tips:\n" +
        "\n".join(f"- {r}" for r in matched_recs)
    )
