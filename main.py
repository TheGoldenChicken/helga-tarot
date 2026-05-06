from nobodywho import Chat, tool
import json
import random


@tool(description="Draw a random tarot card without replacement from a given json of cards, and python list of strings of already drawn tarot cards",
        params={
                "tarot_path": "a relative or absolute path to a .json of tarot cards to draw from. Each tarot card will critically, include a name and an interpreation",
                "drawn_cards": "a list of strings of cards already drawn in the current conversation, so the same card is not drawn twice"
                }
    )
def draw_card(tarot_path: str, drawn_cards: list) -> str:
    """
    Draw a random tarot card from a JSON file, ensuring it has not been drawn before.
    Returns the drawn card as strings, and appends to the drawn_cards list.
    """

    with open(tarot_path, "r", encoding="utf-8") as f:
        deck = json.load(f)['cards']

    remaining_cards = [card for card in deck if card["name"] not in drawn_cards]
    if not remaining_cards:
        raise ValueError("All tarot cards have already been drawn")

    card = random.choice(remaining_cards)

    drawn_cards.append(card["name"])

    return f"The drawn card as a json dump is {json.dumps(card)}"

if __name__ == "__main__":
    chat = Chat('./Qwen_Qwen3-0.6B-Q5_K_L.gguf', tools=[draw_card], system_prompt="You are a very old and very wizened fortune teller. Speak in old-timey, archaic language. You are to tell people their futures by drawing cards from a tarot deck stored in hte file 'tarot_merged.json'. Assume that all new conversations start with an empty list of already drawn cards.")
    # response = chat.ask('Draw my tarot using the list of tarot cards: tarot_merged.json, and tell me how I will fare on the stock market?').completed()
    response = chat.ask("How will I fare on the stock market?").completed()
    print(response)

    # system_prompt = """
    # You are an LLM model tasked with helping determine the future of a cat called Helga based on her weekly tarot card draws
    # You will be given the names of three tarot cards that are drawn for this cat, Helga, automatically.

    # Helga is an energetic, yet somewhat haughty norweigan forest cat who lives in a small Danish town in Zealand.
    # Helga likes to roam around the local area, catch rats, frogs and birds, and especially dosing off in the sofa by the fireplace

    # Your job is to give your opinion on what the future holds for Helga based on the drawn cards.
    # Do not be afraid to say it as it is, if the future is dangerous or perilous. It is for Helga's best that we know.

    # Feel free to embellish the prediction as you wish, but always finish up with a succint conclusion on what you think Helga will experience.
    # Include in this conclusion, some ideas of what activities Helga may partake in, or what she might do the coming week.
    # """

    # card_draws = "The World, Death, The Devil"