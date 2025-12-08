from ..utils.awari_client import AwariClient
awari = AwariClient()

async def get_market_brief(context: dict = None):
    prompt = PROMPT_TEMPLATES["market_brief"].format(context=context or {})
    llm_text = await awari.generate(prompt, max_tokens=120)
    return {"brief": llm_text}
