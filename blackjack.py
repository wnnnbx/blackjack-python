import random

suits = ['Spades', 'Hearts', 'Diamonds', 'Clubs']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

def build_deck():
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append((rank, suit))
    random.shuffle(deck)
    return deck

def card_value(rank):
    if rank in ['J', 'Q', 'K']:
        return 10
    elif rank == 'A':
        return 11
    else:
        return int(rank)

def hand_value(hand):
    value = 0
    aces = 0
    for rank, suit in hand:
        value += card_value(rank)
        if rank == 'A':
            aces += 1
    while value > 21 and aces > 0:
        value -= 10
        aces -= 1
    return value

def display_hand(hand, name, hide_second=False):
    print(f"\n{name}'s hand:")
    for i, (rank, suit) in enumerate(hand):
        if hide_second and i == 1:
            print("  [Hidden Card]")
        else:
            print(f"  {rank} of {suit}")
    if hide_second:
        print(f"  Score: {card_value(hand[0][0])} + ?")
    else:
        print(f"  Score: {hand_value(hand)}")

def play_game():
    deck = build_deck()
    player_hand = []
    dealer_hand = []

    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())

    print("\n" + "="*40)
    display_hand(dealer_hand, "Dealer", hide_second=True)
    display_hand(player_hand, "You")

    if hand_value(player_hand) == 21:
        print("\nBlackjack! You win!")
        return

    while True:
        print("\nWhat do you want to do?")
        print("  1 - Hit")
        print("  2 - Stand")
        choice = input("Your choice: ").strip()

        if choice == '1':
            player_hand.append(deck.pop())
            display_hand(player_hand, "You")
            if hand_value(player_hand) > 21:
                print("\nBust! You went over 21. You lose.")
                return
            elif hand_value(player_hand) == 21:
                print("\nYou have 21!")
                break
        elif choice == '2':
            break
        else:
            print("Please enter 1 or 2.")

    print("\nDealer's turn...")
    display_hand(dealer_hand, "Dealer")
    while hand_value(dealer_hand) < 17:
        print("Dealer hits.")
        dealer_hand.append(deck.pop())
        display_hand(dealer_hand, "Dealer")

    player_score = hand_value(player_hand)
    dealer_score = hand_value(dealer_hand)

    print("\n" + "="*40)
    print(f"Your score: {player_score}")
    print(f"Dealer score: {dealer_score}")

    if dealer_score > 21:
        print("Dealer busts! You win!")
    elif player_score > dealer_score:
        print("You win!")
    elif player_score < dealer_score:
        print("Dealer wins. Better luck next time!")
    else:
        print("It's a draw!")

def main():
    print("Welcome to Blackjack!")
    while True:
        play_game()
        print("\nPlay again?")
        again = input("Enter 'yes' or 'no': ").strip().lower()
        if again != 'yes':
            print("Thanks for playing!")
            break

main()