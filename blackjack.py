import random


# ─────────────────────────────────────────────
# Advanced Topic 1: Classes (OOP)
# ─────────────────────────────────────────────

class Card:
    """Represents a single playing card with a rank and suit."""

    SUITS = ['Spades', 'Hearts', 'Diamonds', 'Clubs']
    RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def value(self):
        """Return the numerical value of the card (Ace counts as 11 initially)."""
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)


class Deck:
    """Represents a standard 52-card deck."""

    def __init__(self):
        """Build and shuffle a full deck of 52 cards."""
        self.cards = [Card(rank, suit) for suit in Card.SUITS for rank in Card.RANKS]
        random.shuffle(self.cards)

    def deal(self):
        """Deal one card from the top of the deck."""
        return self.cards.pop()

    def cards_remaining(self):
        """Return how many cards are left in the deck."""
        return len(self.cards)


class Player:
    """Represents the human player."""

    def __init__(self, name="You"):
        self.name = name
        self.hand = []

    def add_card(self, card):
        """Add a card to the player's hand."""
        self.hand.append(card)

    def hand_value(self):
        """
        Calculate the total value of the hand.
        Aces automatically switch from 11 to 1 to avoid busting.
        """
        total = sum(card.value() for card in self.hand)
        aces = sum(1 for card in self.hand if card.rank == 'A')
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def is_bust(self):
        """Return True if the player has gone over 21."""
        return self.hand_value() > 21

    def show_hand(self):
        """Display all cards in the player's hand."""
        print(f"\n{self.name}'s hand:")
        for card in self.hand:
            print(f"   {card}")
        print(f"   Score: {self.hand_value()}")


class Dealer(Player):
    """
    Represents the dealer.
    Inherits from Player but has special rules:
    - One card is hidden at the start.
    - Must keep hitting until reaching 17 or above.
    """

    def __init__(self):
        super().__init__(name="Dealer")

    def show_hand(self, hide_second=False):
        """
        Display the dealer's hand.
        If hide_second is True, the second card stays hidden.
        """
        print(f"\n{self.name}'s hand:")
        for i, card in enumerate(self.hand):
            if hide_second and i == 1:
                print("   [Hidden Card]")
            else:
                print(f"   {card}")
        if hide_second:
            print(f"   Score: {self.hand[0].value()} + ?")
        else:
            print(f"   Score: {self.hand_value()}")

    def should_hit(self):
        """Dealer hits if hand value is below 17 (standard casino rule)."""
        return self.hand_value() < 17


# ─────────────────────────────────────────────
# Advanced Topic 2: Exception Handling
# ─────────────────────────────────────────────

def get_player_choice():
    """
    Prompt the player to choose Hit or Stand.
    Keeps asking until a valid input (1 or 2) is given.
    Raises ValueError internally if input is invalid.
    """
    while True:
        try:
            print("\nWhat do you want to do?")
            print("   1 - Hit")
            print("   2 - Stand")
            choice = input("Your choice: ").strip()
            if choice not in ['1', '2']:
                raise ValueError("Please enter 1 or 2.")
            return choice
        except ValueError as e:
            print(f"   Invalid input: {e}")


def ask_play_again():
    """
    Ask the player if they want to play another round.
    Keeps asking until a valid input is given.
    """
    while True:
        try:
            answer = input("\nPlay again? (yes / no): ").strip().lower()
            if answer not in ['yes', 'no', 'y', 'n']:
                raise ValueError("Please type yes or no.")
            return answer in ['yes', 'y']
        except ValueError as e:
            print(f"   Invalid input: {e}")


# ─────────────────────────────────────────────
# Game Logic
# ─────────────────────────────────────────────

def display_separator():
    """Print a visual separator line."""
    print("\n" + "=" * 42)


def deal_starting_hands(deck, player, dealer):
    """Deal two cards each to the player and dealer."""
    player.add_card(deck.deal())
    dealer.add_card(deck.deal())
    player.add_card(deck.deal())
    dealer.add_card(deck.deal())


def player_turn(deck, player, dealer):
    """
    Handle the player's turn.
    Player keeps choosing Hit or Stand until they bust or stand.
    Returns False if the player busts, True otherwise.
    """
    while True:
        dealer.show_hand(hide_second=True)
        player.show_hand()

        if player.hand_value() == 21:
            print("\n   21! Perfect hand.")
            return True

        choice = get_player_choice()

        if choice == '1':
            new_card = deck.deal()
            player.add_card(new_card)
            print(f"\n   You drew: {new_card}")
            if player.is_bust():
                player.show_hand()
                print("\n   Bust! You went over 21.")
                return False
        else:
            return True


def dealer_turn(deck, dealer):
    """
    Handle the dealer's turn.
    Dealer keeps hitting until reaching 17 or above.
    """
    print("\n   Dealer's turn...")
    dealer.show_hand()

    while dealer.should_hit():
        new_card = deck.deal()
        dealer.add_card(new_card)
        print(f"\n   Dealer drew: {new_card}")
        dealer.show_hand()


def determine_winner(player, dealer):
    """
    Compare final scores and print the result.
    """
    p_score = player.hand_value()
    d_score = dealer.hand_value()

    display_separator()
    print(f"   Your score:   {p_score}")
    print(f"   Dealer score: {d_score}")
    display_separator()

    if dealer.is_bust():
        print("   Dealer busts — You win! 🎉")
        return 'win'
    elif p_score > d_score:
        print("   You win! 🎉")
        return 'win'
    elif p_score < d_score:
        print("   Dealer wins. Better luck next time!")
        return 'loss'
    else:
        print("   It's a draw!")
        return 'draw'


def play_round(wins, losses, draws):
    """
    Run a single round of Blackjack.
    Returns updated win/loss/draw counts.
    """
    deck = Deck()
    player = Player()
    dealer = Dealer()

    display_separator()
    print(f"   Cards remaining: {deck.cards_remaining()}")
    deal_starting_hands(deck, player, dealer)

    if player.hand_value() == 21:
        dealer.show_hand()
        player.show_hand()
        print("\n   Blackjack! You win! 🎉")
        return wins + 1, losses, draws

    player_standing = player_turn(deck, player, dealer)

    if player_standing:
        dealer_turn(deck, dealer)
        result = determine_winner(player, dealer)
    else:
        result = 'loss'

    if result == 'win':
        wins += 1
    elif result == 'loss':
        losses += 1
    else:
        draws += 1

    print(f"\n   Record — Wins: {wins}  Losses: {losses}  Draws: {draws}")
    return wins, losses, draws


def main():
    """Main function — runs the game loop."""
    print("=" * 42)
    print("        Welcome to Blackjack!")
    print("   Get to 21 without going over.")
    print("   Dealer hits below 17.")
    print("=" * 42)

    wins, losses, draws = 0, 0, 0

    while True:
        wins, losses, draws = play_round(wins, losses, draws)
        if not ask_play_again():
            print("\n   Thanks for playing! Final record:")
            print(f"   Wins: {wins}  Losses: {losses}  Draws: {draws}")
            print("=" * 42)
            break


main()
