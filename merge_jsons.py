import json

def normalize_name(name: str) -> str:
    """Normalize tarot card names by removing leading 'The '."""
    if name.lower().startswith("the "):
        return name[4:].strip()
    return name.strip()

def merge_tarot_files(base_path: str, extra_path: str, output_path: str):
    """
    Merge interpretation data from extra_path into base_path by matching card names.
    Normalizes names by removing leading 'The'.
    Saves the merged result to output_path.
    """

    # Load base tarot file
    with open(base_path, "r", encoding="utf-8") as f:
        base_data = json.load(f)

    # Load extra tarot file
    with open(extra_path, "r", encoding="utf-8") as f:
        extra_data = json.load(f)

    # Extract card lists
    base_cards = base_data.get("cards", [])
    extra_cards = extra_data.get("tarot", [])

    # Build lookup dictionary for interpretations by normalized name
    extra_lookup = {
        normalize_name(card["name"]): card
        for card in extra_cards
    }

    # Merge interpretation into base cards
    for card in base_cards:
        normalized = normalize_name(card.get("name", ""))
        if normalized in extra_lookup:
            extra_card = extra_lookup[normalized]
            if "interpretation" in extra_card:
                card["interpretation"] = extra_card["interpretation"]

        # Optionally update the base card's name to the normalized form
        card["name"] = normalized

    # Save merged output
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(base_data, f, indent=2, ensure_ascii=False)

    print(f"Merged tarot file saved to {output_path}")

if __name__ == "__main__":
    merge_tarot_files(
    base_path="tarot.json",
    extra_path="tarot_interpretation.json",
    output_path="tarot_merged.json"
    )
