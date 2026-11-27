# =====================================================================
#  MULTIPLAYER UNO CARD GAME (Command Line)
#  Data Structures used:
#     1. Array (Python List)  -> the deck and every player's hand
#     2. Stack                -> the discard pile (last card played is on top)
#     3. Circular Queue       -> decides whose turn it is (round-robin)
#
#  HOW TO RUN:   python uno_game.py
#  HOW TO PLAY:  2 to 6 players share ONE computer and take turns.
#                When it is your turn, type the number of the card you
#                want to play, or type 0 to draw a card from the deck.
# =====================================================================

import random   # only needed to shuffle the deck

# The four colors in UNO
COLORS = ["Red", "Yellow", "Green", "Blue"]


# =====================================================================
#  PART 1: THE CARD
#  Every card has a color and a value.
#  Examples:  Red 5,  Blue Skip,  Wild (color is "Wild")
# =====================================================================
class Card:
    def __init__(self, color, value):
        self.color = color      # "Red", "Yellow", "Green", "Blue" or "Wild"
        self.value = value      # "0"-"9", "Skip", "Reverse", "Draw Two", "Wild", "Wild Draw Four"

    def is_wild(self):
        # A wild card is any card whose color is "Wild"
        return self.color == "Wild"

    def __str__(self):
        # This decides how a card looks when we print it
        if self.is_wild():
            return self.value               # e.g. "Wild Draw Four"
        return self.color + " " + self.value    # e.g. "Red 5"


# =====================================================================
#  PART 2: THE STACK  (used for the DISCARD PILE)
#  A stack works like a pile of plates: you can only add to the top
#  and look at / remove from the top.   (Last In, First Out)
# =====================================================================
class Stack:
    def __init__(self):
        self.items = []             # a Python list stores the cards

    def push(self, card):
        # Put a card on top of the pile            -> O(1)
        self.items.append(card)

    def pop(self):
        # Take the top card off the pile           -> O(1)
        return self.items.pop()

    def peek(self):
        # Look at the top card WITHOUT removing it -> O(1)
        return self.items[-1]

    def size(self):
        return len(self.items)


# =====================================================================
#  PART 3: THE CIRCULAR QUEUE  (used for PLAYER TURNS)
#  Imagine the players sitting in a circle. After the last player,
#  the turn goes back to the first player. We do this with the
#  "%" (modulo) operator, which wraps the position back to 0.
#
#  "current" remembers whose turn it is.
#  "direction" is +1 (normal order) or -1 (reversed order).
# =====================================================================
class CircularQueue:
    def __init__(self):
        self.players = []           # list of players sitting in the circle
        self.current = 0            # position of the player whose turn it is
        self.direction = 1          # 1 = clockwise, -1 = counter-clockwise

    def add_player(self, player):
        # Add a player to the circle
        self.players.append(player)

    def size(self):
        return len(self.players)

    def get_current(self):
        # Who is playing right now?                -> O(1)
        return self.players[self.current]

    def peek_next(self):
        # Who plays after the current player?      -> O(1)
        next_position = (self.current + self.direction) % len(self.players)
        return self.players[next_position]

    def move_next(self):
        # Pass the turn to the next player         -> O(1)
        # "% len" makes the position wrap around the circle
        self.current = (self.current + self.direction) % len(self.players)

    def skip(self):
        # Skip one player: just move forward one extra time -> O(1)
        self.move_next()

    def reverse(self):
        # Flip the direction of play               -> O(1)
        self.direction = -self.direction


# =====================================================================
#  PART 4: THE PLAYER
#  A player has a name and a hand (a list of cards).
# =====================================================================
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []              # the cards this player is holding


# =====================================================================
#  PART 5: THE DECK
#  These functions build and manage the deck (a list of cards).
# =====================================================================
def create_deck():
    # Builds a standard 108-card UNO deck
    deck = []
    for color in COLORS:
        deck.append(Card(color, "0"))                # one "0" per color
        for number in range(1, 10):                  # two of each 1-9 per color
            deck.append(Card(color, str(number)))
            deck.append(Card(color, str(number)))
        for action in ["Skip", "Reverse", "Draw Two"]:   # two of each action per color
            deck.append(Card(color, action))
            deck.append(Card(color, action))
    for i in range(4):                               # four Wild + four Wild Draw Four
        deck.append(Card("Wild", "Wild"))
        deck.append(Card("Wild", "Wild Draw Four"))
    return deck


def draw_card(deck, discard_pile):
    # Takes ONE card from the top of the deck       -> O(1)
    # If the deck is empty, we refill it using the old discard pile.
    if len(deck) == 0:
        if discard_pile.size() <= 1:
            return None                      # no cards left anywhere
        top_card = discard_pile.pop()        # keep the top card aside
        while discard_pile.size() > 0:       # move the rest back to the deck
            deck.append(discard_pile.pop())
        random.shuffle(deck)
        discard_pile.push(top_card)          # put the top card back
        print("(The deck was empty, so the discard pile was shuffled back into it.)")
    return deck.pop()                        # take the top card of the deck


# =====================================================================
#  PART 6: CARD VALIDATION
#  Decides whether a card is allowed to be played.
# =====================================================================
def can_play(card, top_card, active_color):
    if card.is_wild():                       # Wild and Wild Draw Four can always be played
        return True
    if card.color == active_color:           # color matches
        return True
    if card.value == top_card.value:         # number (or action name) matches
        return True
    return False


# =====================================================================
#  PART 7: SMALL HELPER FUNCTIONS FOR INPUT / OUTPUT
# =====================================================================
def ask_number(message, low, high):
    # Keeps asking until the user types a whole number between low and high
    while True:
        answer = input(message)
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print("Invalid input. Please enter a number from", low, "to", high)


def choose_color():
    # Used when a Wild card is played: the player picks the new color
    print("Choose a color:")
    for i in range(len(COLORS)):
        print(" ", i + 1, "-", COLORS[i])
    choice = ask_number("Your choice: ", 1, 4)
    return COLORS[choice - 1]


def show_hand(player, top_card, active_color):
    # Prints the player's cards with numbers, and marks the playable ones
    print("\nYour cards:")
    for i in range(len(player.hand)):
        card = player.hand[i]
        mark = ""
        if can_play(card, top_card, active_color):
            mark = "   <- playable"
        print(" ", i + 1, "-", card, mark)
    print("  0 - Draw a card from the deck")


# =====================================================================
#  PART 8: THE MAIN GAME
# =====================================================================
def play_game():
    print("=" * 40)
    print("          WELCOME TO UNO!")
    print("=" * 40)

    # ---- Step 1: Register 2-6 players and put them in the Circular Queue ----
    number_of_players = ask_number("How many players (2-6)? ", 2, 6)
    queue = CircularQueue()
    for i in range(number_of_players):
        name = input("Enter name of player " + str(i + 1) + ": ").strip()
        if name == "":
            name = "Player" + str(i + 1)     # default name if left empty
        queue.add_player(Player(name))

    # ---- Step 2: Create and shuffle the deck ----
    deck = create_deck()
    random.shuffle(deck)

    # ---- Step 3: Deal 7 cards to every player ----
    for i in range(7):
        for player in queue.players:
            player.hand.append(draw_card(deck, Stack()))

    # ---- Step 4: Create the discard pile (a Stack) and flip the first card ----
    discard_pile = Stack()
    first_card = deck.pop()
    while first_card.value in ["Skip", "Reverse", "Draw Two", "Wild", "Wild Draw Four"]:
        # To keep the start simple, the first card must be a number card.
        # If it is not, put it at the bottom of the deck and flip another.
        deck.insert(0, first_card)
        first_card = deck.pop()
    discard_pile.push(first_card)
    active_color = first_card.color          # the color that must be matched

    # ---- Step 5: Game statistics (counters) ----
    total_turns = 0
    total_cards_played = 0
    total_cards_drawn = 0                    # cards drawn by choice or as a penalty
    winner = None

    # ---- Step 6: The game loop. It repeats until someone wins ----
    while winner is None:
        player = queue.get_current()         # whose turn is it? (Circular Queue)
        top_card = discard_pile.peek()       # what is the top card? (Stack)
        total_turns += 1

        # Hide the previous player's cards before showing the next ones
        print("\n" + "-" * 40)
        input("Pass the device to " + player.name + " and press Enter...")
        print("\nTop card: " + str(top_card) + "     Active color: " + active_color)
        print(player.name + "'s turn.")

        # Show how many cards everyone else has
        for other in queue.players:
            if other is not player:
                print("  " + other.name + " has " + str(len(other.hand)) + " cards")

        show_hand(player, top_card, active_color)

        # ---- Ask the player what they want to do ----
        card_to_play = None
        while card_to_play is None:
            choice = ask_number("Pick a card number (0 to draw): ", 0, len(player.hand))

            if choice == 0:
                # The player draws one card from the deck
                new_card = draw_card(deck, discard_pile)
                if new_card is None:
                    print("No cards left to draw. Your turn is skipped.")
                    break
                player.hand.append(new_card)
                total_cards_drawn += 1
                print("You drew: " + str(new_card))
                # If the new card can be played, let the player choose to play it
                if can_play(new_card, top_card, active_color):
                    answer = input("You can play it! Play it now? (y/n): ").lower()
                    if answer == "y":
                        card_to_play = new_card
                        player.hand.remove(new_card)
                break    # turn ends after drawing
            else:
                chosen = player.hand[choice - 1]
                if can_play(chosen, top_card, active_color):
                    card_to_play = chosen
                    player.hand.remove(chosen)
                else:
                    print("You can't play that card. Try again.")

        # ---- If a card was played, put it on the discard pile and apply its effect ----
        if card_to_play is not None:
            discard_pile.push(card_to_play)  # Stack push
            total_cards_played += 1
            print(player.name + " played: " + str(card_to_play))

            # The active color becomes the card's color (Wild lets the player choose)
            if card_to_play.is_wild():
                active_color = choose_color()
                print("The new color is " + active_color)
            else:
                active_color = card_to_play.color

            # --- Special action cards ---
            if card_to_play.value == "Skip":
                skipped = queue.peek_next()
                print(skipped.name + " is skipped!")
                queue.skip()                 # skip the next player

            elif card_to_play.value == "Reverse":
                queue.reverse()              # flip the direction
                print("Direction reversed!")
                if queue.size() == 2:
                    # With only 2 players, Reverse works like Skip
                    queue.skip()

            elif card_to_play.value == "Draw Two":
                victim = queue.peek_next()
                print(victim.name + " draws 2 cards and loses their turn!")
                for i in range(2):
                    extra = draw_card(deck, discard_pile)
                    if extra is not None:
                        victim.hand.append(extra)
                        total_cards_drawn += 1
                queue.skip()                 # the victim loses their turn

            elif card_to_play.value == "Wild Draw Four":
                victim = queue.peek_next()
                print(victim.name + " draws 4 cards and loses their turn!")
                for i in range(4):
                    extra = draw_card(deck, discard_pile)
                    if extra is not None:
                        victim.hand.append(extra)
                        total_cards_drawn += 1
                queue.skip()                 # the victim loses their turn

            # --- UNO alert: one card left ---
            if len(player.hand) == 1:
                print("\n*** UNO! " + player.name + " has only one card left! ***")

            # --- Winner check: no cards left ---
            if len(player.hand) == 0:
                winner = player
                break                        # stop the game loop

        # ---- Pass the turn to the next player (Circular Queue) ----
        queue.move_next()

    # ---- Step 7: Announce the winner and show the statistics ----
    print("\n" + "=" * 40)
    print("   " + winner.name + " WINS THE GAME!")
    print("=" * 40)
    print("Game Statistics")
    print("  Total turns played :", total_turns)
    print("  Total cards played :", total_cards_played)
    print("  Total cards drawn  :", total_cards_drawn)
    print("  Winner             :", winner.name)


# =====================================================================
#  PART 9: COMPLEXITY ANALYSIS (time taken by the main operations)
#  n = number of cards in a player's hand
#
#    Operation                    Data Structure     Complexity
#    ---------------------------------------------------------
#    Move to next turn            Circular Queue     O(1)
#    Skip a player                Circular Queue     O(1)
#    Access current player        Circular Queue     O(1)
#    Play a card (push)           Stack              O(1)
#    View top card (peek)         Stack              O(1)
#    Draw card from deck          Array (list)       O(1)
#    Search playable card in hand Array traversal    O(n)
#
#  O(1) means "always the same, very fast".
#  O(n) means "takes longer when the hand has more cards".
# =====================================================================


# This line starts the game when you run the file
if __name__ == "__main__":
    play_game()
