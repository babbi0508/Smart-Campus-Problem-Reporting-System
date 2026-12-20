def rule_analysis(title,description,category):
    text=(title+" "+description+" "+category).lower()
    urgent_words=["fire","spark","shock","exposed wire","flood","burst","smoke","emergency"]
    high_words=["not working","leak","broken","unsafe","no water","no power","internet down"]
    priority="High" if any(x in text for x in urgent_words) else ("Medium" if any(x in text for x in high_words) else "Normal")
    summary=f"{category} issue reported: {title.strip()}. Location and details should be checked by the assigned campus team."
    return {"priority":priority,"summary":summary}

def analyze_complaint(title,description,category):
    # LangGraph is used when installed; deterministic fallback keeps the app usable offline.
    try:
        from langgraph.graph import StateGraph, END
        from typing import TypedDict
        class State(TypedDict):
            title:str; description:str; category:str; priority:str; summary:str
        def analyze(state):
            result=rule_analysis(state["title"],state["description"],state["category"])
            return {"priority":result["priority"],"summary":result["summary"]}
        graph=StateGraph(State)
        graph.add_node("analyze",analyze); graph.set_entry_point("analyze"); graph.add_edge("analyze",END)
        app=graph.compile()
        return app.invoke({"title":title,"description":description,"category":category,"priority":"","summary":""})
    except Exception:
        return rule_analysis(title,description,category)
