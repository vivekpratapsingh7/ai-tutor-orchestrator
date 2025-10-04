def adapt_for_teaching_style(params: dict, teaching_style: str) -> dict:
    # modify request parameters depending on teaching style
    if not teaching_style:
        return params
    if teaching_style == "direct":
        params.setdefault("note_taking_style", "outline")
    elif teaching_style == "visual":
        params["include_analogies"] = True
        params["include_examples"] = True
    elif teaching_style == "socratic":
        params["desired_depth"] = "basic"
    elif teaching_style == "flipped":
        params["note_taking_style"] = "structured"
    return params
