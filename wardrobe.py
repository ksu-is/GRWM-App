
# GRWM App - Wardrobe Management

wardrobe = []
def add_clothing(name, category, color, occasion):
    """Add a clothing item to the wardrobe."""
    item = {
        "name": name,
        "category": category,
        "color": color,
        "occasion": occasion
    }
    wardrobe.append(item)
    print(f"{name} added to your wardrobe.")
def display_wardrobe():
    """Display all clothing items in the wardrobe."""
    if not wardrobe:
        print("Your wardrobe is empty.")
        return
    print("\n--- My Wardrobe ---")
    for index, item in enumerate(wardrobe, start=1):
        print(
            f"{index}. {item['name']} | "
            f"{item['category']} | {item['color']} | "
            f"{item['occasion']}"
        )
def remove_clothing(item_number):
    """Remove an item using its displayed number."""
    if 1 <= item_number <= len(wardrobe):
        removed = wardrobe.pop(item_number - 1)
        print(f"{removed['name']} removed.")
    else:
        print("Invalid item number.")
