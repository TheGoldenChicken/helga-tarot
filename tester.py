from llama_cpp import Llama

llm = Llama(
    model_path="models/gemma-3-4b-it-Q4_K_M.gguf",
    mmproj_path="models/mmproj-model-f16.gguf",
    n_ctx=10000,
)

with open("tarot_cards/c01.jpg", "rb") as f:
    image_bytes = f.read()

response = llm.create_chat_completion(
    messages=[
        {"role": "system", "content": "You are a helpful vision assistant."},
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Yo metal man, whassa this image?"},
                {"type": "image", "image": image_bytes},
            ],
        },
    ]
)

print(response["choices"][0]["message"]["content"])
print(response)