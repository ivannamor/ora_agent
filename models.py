from langchain_community.chat_models import init_chat_model

def get_model(config):
    # Defaulting to Gemini 3 for ORA!
    model_name = config.get("configurable", {}).get("model", "google:gemini-3-flash")
    return init_chat_model(model_name, configurable_fields="any")
