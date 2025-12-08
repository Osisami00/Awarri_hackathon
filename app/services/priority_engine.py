from ..utils.awari_client import AwariClient
awari = AwariClient()

async def generate_priorities(payload: dict):
    """
    payload contains bills, alerts, budgets, goals, transactions
    returns: { priorities: [...], explanation: "..." }
    """
    prompt = PROMPT_TEMPLATES["priorities"].format(
        bills=payload.get("bills", []),
        alerts=payload.get("alerts", []),
        budgets=payload.get("budgets", []),
        goals=payload.get("goals", {}),
        transactions=payload.get("transactions", [])[:30]
    )
    llm_text = await awari.generate(prompt, max_tokens=150)
    # Optionally parse LLM text into list
    return {"raw": llm_text}
