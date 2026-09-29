"""Program 2: Simple Reflex Vacuum Cleaner Agent."""

def clean(rooms, location):
    if set(rooms) != {'A', 'B'} or location not in rooms:
        raise ValueError('Use exactly rooms A and B.')
    if any(value not in ('Dirty', 'Clean') for value in rooms.values()):
        raise ValueError('Each room must be Dirty or Clean.')
    rooms = dict(rooms)
    actions = []
    while any(value == 'Dirty' for value in rooms.values()):
        if rooms[location] == 'Dirty':
            rooms[location] = 'Clean'
            actions.append(f'{location}: SUCK -> Clean')
        else:
            other = 'B' if location == 'A' else 'A'
            actions.append(f'MOVE {location} -> {other}')
            location = other
    actions.append('STOP: both rooms are clean')
    return rooms, location, actions

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    initial = {'A': 'Dirty', 'B': 'Dirty'}
    print('Initial rooms:', initial)
    print('Initial vacuum location: A')
    rooms, location, actions = clean(initial, 'A')
    for action in actions:
        print(action)
    print('Final rooms:', rooms)
    print('Final vacuum location:', location)
