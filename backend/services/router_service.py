from services.openai_service import ask_gpt

def route_ai(model_name: str, prompt: str):

    if model_name == "gemini":
        return ask_gpt(prompt)

    elif model_name == "gpt":
        return "GPT integration coming soon"

    elif model_name == "claude":
        return "Claude integration coming soon"

    else:
        return "Invalid model selected"