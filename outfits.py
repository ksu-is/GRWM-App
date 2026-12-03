# GRWM App - Outfit Management
outfits = []
def create_outfit(name, clothing_items, occasion):
    """Create an outfit using selected clothing items."""
    outfit = {
        "name": name,
        "items": clothing_items,
        "occasion": occasion
    }
    outfits.append(outfit)
    print(f"Outfit '{name}' created successfully.")
def display_outfits():
    """Display all saved outfits."""
    if not outfits:
        print("No outfits have been created yet.")
        return
    print("\n--- Saved Outfits ---")
    for index, outfit in enumerate(outfits, start=1):
        print(f"\n{index}. {outfit['name']}")
        print(f"Occasion: {outfit['occasion']}")
        print("Clothing items:")
        for item in outfit["items"]:
            print(f"- {item}")
def find_outfits_by_occasion(occasion):
    """Find outfits matching a specific occasion."""
    matches = [
        outfit for outfit in outfits
        if outfit["occasion"].lower() == occasion.lower()
    ]
    if not matches:
        print(f"No outfits found for {occasion}.")
        return
    for outfit in matches:
        print(f"{outfit['name']}: {', '.join(outfit['items'])}")
      
