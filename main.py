import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, GenerationConfig

def initialize_model(model_name="deepseek-ai/deepseek-llm-7b-chat"):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16, device_map="auto")
    model.generation_config = GenerationConfig.from_pretrained(model_name)
    model.generation_config.pad_token_id = model.generation_config.eos_token_id

    return model, tokenizer

def input_message(message, tokenizer, model, system_prompt=None):

    if system_prompt is not None:
        input_message = [{"role": "system", "content": system_prompt}]
    else:
        input_message = []
    
    input_message.append({"role": "user", "content": message})

    input_tensor = tokenizer.apply_chat_template(input_message, add_generation_prompt=True, return_tensors="pt")
    outputs = model.generate(input_tensor.to(model.device), max_new_tokens=1000)

    result = tokenizer.decode(outputs[0][input_tensor.shape[1]:], skip_special_tokens=True)

    return result

if __name__ == "__main__":
    model, tokenizer = initialize_model()
    message = "Do you know anything about tarot cards?"
    initial_prompt = """
    You are an LLM model tasked with helping determine the future of a cat called Helga based on her weekly tarot card draws
    You will be given the names of three tarot cards that are drawn for this cat, Helga, automatically.

    Helga is an energetic, yet somewhat haughty norweigan forest cat who lives in a small Danish town in Zealand.
    Helga likes to roam around the local area, catch rats, frogs and birds, and especially dosing off in the sofa by the fireplace

    Your job is to give your opinion on what the future holds for Helga based on the drawn cards.
    Do not be afraid to say it as it is, if the future is dangerous or perilous. It is for Helga's best that we know.

    Feel free to embellish the prediction as you wish, but always finish up with a succint conclusion on what you think Helga will experience.
    Include in this conclusion, some ideas of what activities Helga may partake in, or what she might do the coming week.
    """

    card_draws = "The World, Death, The Devil"

    result = input_message(card_draws, tokenizer, model, system_prompt=initial_prompt)
    print(result)