import json
from pathlib import Path
from datetime import date
import wardrobe as w
import outfits as o

DATA = Path(__file__).with_name('grwm_data.json')
planner = []

def load_data():
    if DATA.exists():
        data = json.loads(DATA.read_text())
        w.wardrobe[:] = data['wardrobe']
        o.outfits[:] = data['outfits']
        planner[:] = data['planner']

def save_data():
    DATA.write_text(json.dumps({'wardrobe': w.wardrobe, 'outfits': o.outfits, 'planner': planner}, indent=2))

def required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('Please enter a value.')

def choose_items():
    w.display_wardrobe()
    if not w.wardrobe:
        return []
    try:
        numbers = list(dict.fromkeys(int(n.strip()) for n in input('Clothing numbers (comma separated): ').split(',')))
        if not all(1 <= n <= len(w.wardrobe) for n in numbers):
            raise ValueError
        return [w.wardrobe[n-1]['name'] for n in numbers]
    except ValueError:
        print('Invalid clothing selection.')
        return []

def plan_outfit():
    o.display_outfits()
    if not o.outfits:
        return
    try:
        number = int(input('Outfit number: '))
        if not 1 <= number <= len(o.outfits):
            raise ValueError
        day = date.fromisoformat(input('Date (YYYY-MM-DD): ')).isoformat()
    except ValueError:
        print('Invalid outfit number or date.')
        return
    planner.append({'date': day, 'outfit': o.outfits[number-1]['name']})
    print('Outfit planned.')

def main():
    load_data()
    while True:
        print('\n=== GRWM | Your Wardrobe, Your Style ===')
        print('1. Add clothing\n2. View wardrobe\n3. Remove clothing\n4. Create outfit\n5. View outfits\n6. Find outfits by occasion\n7. Plan outfit\n8. View planner\n9. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            w.add_clothing(required('Name: '), required('Category: '), required('Color: '), required('Occasion: '))
        elif choice == '2':
            w.display_wardrobe()
        elif choice == '3':
            w.display_wardrobe()
            try:
                w.remove_clothing(int(input('Item number: ')))
            except ValueError:
                print('Enter a valid number.')
        elif choice == '4':
            items = choose_items()
            if items:
                o.create_outfit(required('Outfit name: '), items, required('Occasion: '))
        elif choice == '5':
            o.display_outfits()
        elif choice == '6':
            o.find_outfits_by_occasion(required('Occasion: '))
        elif choice == '7':
            plan_outfit()
        elif choice == '8':
            if not planner:
                print('No outfits planned yet.')
            for entry in sorted(planner, key=lambda entry: entry['date']):
                print(f"{entry['date']}: {entry['outfit']}")
        elif choice == '9':
            save_data()
            print('See you next time!')
            break
        else:
            print('Choose a number from 1 to 9.')
        save_data()

if __name__ == '__main__':
    main()
