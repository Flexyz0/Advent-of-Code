
# Part 1

t = 0

hands = open('input.txt').read().split('\n')

mapping = {'2': '2', '3': '3', '4': '4', '5': '5', '6': '6', '7': '7', '8': '8', '9': '9', 'T': '10', 'J': '1', 'Q': '12', 'K': '13', 'A': '14'}
def handFinder(hand):
    counts = [hand.count(card) for card in hand if card != '1']
    
    if 5 in counts:
        return 6
    if 4 in counts:
        return 5 + hand.count('1')
    if 3 in counts:
        if '1' in hand:
            return 4 + hand.count('1')
        if 2 in counts:
            return 4
        return 3
    if counts.count(2) == 4:
        if '1' in hand:
            return 3 + hand.count('1')
        return 2
    if 2 in counts:
        if '1' in hand:
            if hand.count('1') >= 2:
                return 3 + hand.count('1')
            return 2 + hand.count('1')
        return 1 + hand.count('1')
    if '1' in hand:
        if hand.count('1') == 3:
            return 5
        if hand.count('1') == 1:
            return 1
        if hand.count('1') == 4:
            return 6
        return 1 + hand.count('1')
    return 0

handCards = []
bets = []
for hand in hands:
    handCards.append([mapping[char] for char in hand.split()[0]])
    bets.append(int(hand.split()[1]))

plays = []
for hand in range(len(handCards)):
    plays.append((handFinder(handCards[hand]), handCards[hand], bets[hand]))

plays.sort(key=lambda x: (x[0], int(x[1][0]), int(x[1][1]), int(x[1][2]), int(x[1][3]), int(x[1][4])))

for rank, (strength, cards, bid) in enumerate(plays, 1):
    t += rank * bid

print(f"Part 2 : {t}")