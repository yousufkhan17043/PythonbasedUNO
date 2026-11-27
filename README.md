# UNO Card Game

**Group members:** M. Yousuf Khan (24K-5024), Umaima Taha (24K-5004), Mehreen Imran Khan (24K-5026)

## How to Run
Terminal version: python uno_game.py
Browser version: open the .html file in Chrome
or open link below and play on google sites

https://sites.google.com/d/18Y3SMzPdHQKS9jKBrqzpJbOuEnNIIwpV/p/13VKdTfDgtxQX0gAJSToYp9QD26jgJ6nW/edit?pli=1

UNO Game: User Manual
Multiplayer UNO Card Game in Python (Circular Queues, Stacks and Arrays)


1. About This Game
This is a command-line version of the card game UNO. Two to six people share one computer and take turns. The game deals the cards, keeps track of whose turn it is, checks that every move follows the rules, and announces the winner.
You do not need to know programming to play. The later sections of this manual explain how the code works, one small piece at a time, for readers who are curious or who need to understand the project.


3. How to Run the Game
Install Python 3 from python.org (any recent version works).
Save the game file (`uno_game.py`) in a folder.
Open a terminal or command prompt in that folder.
Type the following and press Enter:
```
python uno_game.py
```
No extra libraries need to be installed. The game only uses `random`, which comes with Python.


3. How to Play

3.1 Starting
The game asks how many players there are (2 to 6) and each player's name. Every player is dealt 7 cards. One number card is turned face up to start the discard pile.

3.2 Taking a Turn
Before each turn the game says "Pass the device to ...". This keeps your cards hidden from the others. When the right player is ready, press Enter. You will then see:
the top card of the discard pile and the active color,
how many cards each other player has,
your own cards, numbered, with `<- playable` next to the ones you may play.
Then type one of these:
A card number to play that card.
0 to draw one card from the deck. If the card you drew can be played, the game asks whether you want to play it right away (`y` or `n`).

3.3 Which Cards Can Be Played?
A card is playable if any of these is true:
Its color matches the active color.
Its number or action name matches the top card (for example Blue 7 on Red 7).
It is a Wild or Wild Draw Four card (these can always be played).

3.4 Special Cards
Card	What it does
Skip	The next player loses their turn.
Reverse	The direction of play flips. With only 2 players it works like Skip.
Draw Two	The next player draws 2 cards and loses their turn.
Wild	You choose the new active color.
Wild Draw Four	You choose the new color, and the next player draws 4 cards and loses their turn.
When a Wild card is played, the game shows a menu: type 1 for Red, 2 for Yellow, 3 for Green or 4 for Blue.

3.5 UNO Alert and Winning
When a player is left with exactly one card, the game prints an UNO! alert.
The first player to play all their cards wins immediately.
The game then shows statistics: total turns played, total cards played, total cards drawn, and the winner.

3.6 If the Deck Runs Out
The game automatically shuffles the old discard pile (except the top card) back into the deck, so play can continue.

5. How the Code Is Organized
The code is a recipe. Python reads it from top to bottom. It is split into parts, and each part has one job:
Part	Name in the code	Job

1	`Card`	Describes one card (color and value).

2	`Stack`	The discard pile.

3	`CircularQueue`	Decides whose turn it is.

4	`Player`	A player's name and hand.

5	`create_deck`, `draw_card`	Builds the deck and draws cards.

6	`can_play`	Checks if a move is legal.

7	`ask_number`, `choose_color`, `show_hand`	Small helpers for typing and printing.

8	`play_game`	The main game that connects everything.

Three data structures (ways of organizing information) are the heart of the project:
Data structure	Used for	Real-life picture
Array (Python list)	The deck and each player's hand	A row of numbered boxes holding cards
Stack	The discard pile	A pile of cards: you only touch the top one
Circular queue	Player turns	Friends sitting in a circle; after the last person it goes back to the first

7. Code Walkthrough
This section shows real pieces of the code with a plain explanation after each one. Lines starting with `#` are comments: notes for humans that Python ignores.

5.1 The Starting Lines
```python
import random

COLORS = ["Red", "Yellow", "Green", "Blue"]
```
`import random` borrows Python's built-in tool for randomness. We need it to shuffle the deck.
`COLORS` is a list: four names stored in one variable. A variable is a labelled box that holds something. The code uses this list whenever it needs the colors.

5.2 Part 1: The Card
```python
class Card:
    def __init__(self, color, value):
        self.color = color
        self.value = value

    def is_wild(self):
        return self.color == "Wild"

    def __str__(self):
        if self.is_wild():
            return self.value
        return self.color + " " + self.value
```
A class is a blueprint. `Card` is the blueprint for every card in the game. Each real card made from it is called an object.
`__init__` runs when a card is created. It stores the card's `color` and `value`, for example color `Red` and value `5`.
`is_wild` answers yes or no: is this card a Wild card? Wild cards have the color `"Wild"`.
`__str__` decides how a card looks when printed. A Red 5 prints as `Red 5`. A Wild card prints only its name.

5.3 Part 2: The Stack (Discard Pile)
```python
class Stack:
    def __init__(self):
        self.items = []

    def push(self, card):
        self.items.append(card)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]
```
A stack works like a pile of plates: you add and remove only at the top. The last card placed is the first one you can take back (this is called Last In, First Out).
`self.items = []` creates an empty list that holds the cards.
`push` puts a card on top of the pile. This happens every time someone plays a card.
`pop` takes the top card off. It is used when the deck is empty and the discard pile has to be reused.
`peek` only looks at the top card without removing it. The game uses it to know which card must be matched. `[-1]` means "the last item in the list".

5.4 Part 3: The Circular Queue (Player Turns)
```python
class CircularQueue:
    def __init__(self):
        self.players = []
        self.current = 0
        self.direction = 1

    def move_next(self):
        self.current = (self.current + self.direction) % len(self.players)
```
Imagine the players sitting in a circle. After the last player, the turn goes back to the first player. That is why it is called circular.
`players` is the list of everyone in the game.
`current` is a position number showing whose turn it is (0 is the first player).
`direction` is `1` for normal order and `-1` for reversed order.
`%` (modulo) gives the remainder of a division. It is the trick that makes the circle: with 4 players, position 3 plus 1 is 4, and 4 % 4 is 0, so the turn wraps back to the first player.
The other actions are one-liners built on the same idea:
```python
    def get_current(self):
        return self.players[self.current]

    def peek_next(self):
        next_position = (self.current + self.direction) % len(self.players)
        return self.players[next_position]

    def skip(self):
        self.move_next()

    def reverse(self):
        self.direction = -self.direction
```
`get_current` tells us who is playing now.
`peek_next` looks at who is next without moving the turn. It is used to find who must draw cards.
`skip` simply moves forward one extra time, so one player is jumped over.
`reverse` flips `1` into `-1` (and back), so the circle runs the other way.

5.5 Part 4: The Player
```python
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
```
A player is just a name and a `hand`, which is a list of the cards they are holding.

5.6 Part 5: The Deck
```python
def create_deck():
    deck = []
    for color in COLORS:
        deck.append(Card(color, "0"))
        for number in range(1, 10):
            deck.append(Card(color, str(number)))
            deck.append(Card(color, str(number)))
        for action in ["Skip", "Reverse", "Draw Two"]:
            deck.append(Card(color, action))
            deck.append(Card(color, action))
    for i in range(4):
        deck.append(Card("Wild", "Wild"))
        deck.append(Card("Wild", "Wild Draw Four"))
    return deck
```
`def` creates a function: a named set of steps you can run whenever you need it.
A `for` loop repeats steps. `for color in COLORS` means "do this once for Red, then Yellow, then Green, then Blue".
For each color the code adds one `0` card, two copies of every number from 1 to 9, and two copies each of Skip, Reverse and Draw Two.
At the end it adds four Wild and four Wild Draw Four cards.
`.append` adds an item to the end of the list. The finished deck has 108 cards, exactly like a real UNO deck.
Drawing a card:
```python
def draw_card(deck, discard_pile):
    if len(deck) == 0:
        if discard_pile.size() <= 1:
            return None
        top_card = discard_pile.pop()
        while discard_pile.size() > 0:
            deck.append(discard_pile.pop())
        random.shuffle(deck)
        discard_pile.push(top_card)
    return deck.pop()
```
The last line `return deck.pop()` is the normal case: take one card from the end of the deck list and hand it back.
The `if len(deck) == 0` part handles an empty deck. It keeps the top card aside, moves all the other discarded cards back into the deck, shuffles them, and puts the top card back.
If there are no cards anywhere, it returns `None` (meaning "nothing").

5.7 Part 6: Checking a Move
```python
def can_play(card, top_card, active_color):
    if card.is_wild():
        return True
    if card.color == active_color:
        return True
    if card.value == top_card.value:
        return True
    return False
```
This function is the rule checker. It gets the card you want to play, the top card, and the active color, then answers `True` (allowed) or `False` (not allowed):
Wild cards are always allowed.
Same color as the active color is allowed.
Same number or action name as the top card is allowed.
Anything else is not allowed.
The `==` sign means "is equal to". A single `=` means "store this value".

5.8 Part 7: Input and Output Helpers
```python
def ask_number(message, low, high):
    while True:
        answer = input(message)
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print("Invalid input. Please enter a number from", low, "to", high)
```
This function keeps asking until the player types a valid number, so typing a letter or a wrong number cannot crash the game.
`input(message)` shows a question and waits for the player to type.
`while True` repeats forever, until `return` ends it.
`isdigit()` checks that the text contains only digits.
The `if` line checks that the number is inside the allowed range.
`choose_color` shows the four colors as a numbered menu and uses `ask_number` to read the choice. `show_hand` prints your cards with numbers and adds `<- playable` using `can_play`.

5.9 Part 8: The Main Game (`play_game`)
This function connects everything above. It has seven steps.

Step 1: Register the players and fill the circular queue
```python
number_of_players = ask_number("How many players (2-6)? ", 2, 6)
queue = CircularQueue()
for i in range(number_of_players):
    name = input("Enter name of player " + str(i + 1) + ": ").strip()
    if name == "":
        name = "Player" + str(i + 1)
    queue.add_player(Player(name))
```
The game asks for the number of players, then asks each name. Each new `Player` is added to the circular queue. If a name is left empty, a default such as `Player1` is used.

Step 2 and 3: Shuffle the deck and deal 7 cards each
```python
deck = create_deck()
random.shuffle(deck)

for i in range(7):
    for player in queue.players:
        player.hand.append(draw_card(deck, Stack()))
```
The deck is built and shuffled. Then every player receives one card, seven times in a row, just like dealing in real life.

Step 4: Start the discard pile
```python
discard_pile = Stack()
first_card = deck.pop()
while first_card.value in ["Skip", "Reverse", "Draw Two", "Wild", "Wild Draw Four"]:
    deck.insert(0, first_card)
    first_card = deck.pop()
discard_pile.push(first_card)
active_color = first_card.color
```
A new empty stack is created, and the first card is flipped. To keep the start simple, the first card must be a number card. If an action card appears, it is put back at the bottom of the deck and another is flipped. `active_color` remembers which color must be matched.

Step 5: Statistics counters
```python
total_turns = 0
total_cards_played = 0
total_cards_drawn = 0
winner = None
```
These start at zero and go up during the game. `winner = None` means nobody has won yet.

Step 6: The game loop
```python
while winner is None:
    player = queue.get_current()
    top_card = discard_pile.peek()
    total_turns += 1
```
A `while` loop repeats as long as the condition is true, so this loop runs until somebody wins. At the start of every turn it asks the circular queue whose turn is it? and asks the stack what is the top card?. `+= 1` adds one to the counter.
The player then chooses a card or draws:
```python
choice = ask_number("Pick a card number (0 to draw): ", 0, len(player.hand))

if choice == 0:
    new_card = draw_card(deck, discard_pile)
    player.hand.append(new_card)
    total_cards_drawn += 1
else:
    chosen = player.hand[choice - 1]
    if can_play(chosen, top_card, active_color):
        card_to_play = chosen
        player.hand.remove(chosen)
    else:
        print("You can't play that card. Try again.")
```
Choosing `0` draws a card and adds it to the player's hand.
Any other number picks that card. We subtract 1 because the screen counts from 1 but Python lists count from 0.
`can_play` checks the move. If it is illegal, the game says so and asks again.
When a card is played, it goes on the discard pile and the active color updates:
```python
discard_pile.push(card_to_play)
total_cards_played += 1

if card_to_play.is_wild():
    active_color = choose_color()
else:
    active_color = card_to_play.color
```
Wild cards let the player choose a new color. Other cards set the color to their own.
Action cards
```python
if card_to_play.value == "Skip":
    queue.skip()

elif card_to_play.value == "Reverse":
    queue.reverse()
    if queue.size() == 2:
        queue.skip()

elif card_to_play.value == "Draw Two":
    victim = queue.peek_next()
    for i in range(2):
        victim.hand.append(draw_card(deck, discard_pile))
    queue.skip()
```
Skip moves the turn one extra step, so the next player is jumped over.
Reverse flips the direction. With 2 players that would not change anything, so it acts as a Skip.
Draw Two finds the next player (the `victim`), gives them 2 cards, and skips their turn.
Wild Draw Four works the same way with 4 cards, after the color is chosen.
UNO alert and winner check
```python
if len(player.hand) == 1:
    print("*** UNO! " + player.name + " has only one card left! ***")

if len(player.hand) == 0:
    winner = player
    break
```
`len()` counts the cards in the hand. One card triggers the alert. Zero cards means this player is the winner, and `break` leaves the loop immediately.
If nobody won, the last line of the loop passes the turn on:
```python
queue.move_next()
```

Step 7: Announce the result
```python
print(winner.name + " WINS THE GAME!")
print("  Total turns played :", total_turns)
print("  Total cards played :", total_cards_played)
print("  Total cards drawn  :", total_cards_drawn)
```
When the loop ends, the winner and the three statistics are printed.

5.10 Starting the Game
```python
if __name__ == "__main__":
    play_game()
```
This last line starts everything. It means: if this file is being run directly, call `play_game()`.
6. Complexity Analysis in Simple Words
Complexity describes how the time needed by an operation grows as the amount of data grows. Let n be the number of cards in a hand.
Operation	Data structure	Complexity
Move to next turn	Circular queue	O(1)
Skip a player	Circular queue	O(1)
Access current player	Circular queue	O(1)
Play a card (push)	Stack	O(1)
View top card (peek)	Stack	O(1)
Draw card from deck	Array	O(1)
Search for a playable card in a hand	Array traversal	O(n)
O(1) (constant time) means the operation takes the same tiny amount of time no matter how big the game is. Passing the turn is a single calculation.
O(n) (linear time) means the time grows with the number of cards. Checking a hand for playable cards must look at each card one by one, so a bigger hand takes longer.
This is why the circular queue and the stack are good choices: the most frequent actions in a game are all O(1).

7. Troubleshooting
Problem	Solution
`python` is not recognized	Install Python 3, or try `python3 uno_game.py` (or `py uno_game.py` on Windows).
"Invalid input" appears	You typed something outside the allowed range. Type one of the numbers shown.
"You can't play that card"	The card doesn't match the color or number. Choose a card marked `<- playable` or type 0 to draw.
I can see the previous player's cards	Always wait for the Pass the device message and press Enter only when the right player is ready.

9. Glossary
Term	Meaning
Variable	A labelled box that stores a value.
List (array)	An ordered collection of items, such as cards.
Function	A named set of steps that can be reused.
Class	A blueprint for making objects, such as cards or players.
Object	One real item made from a class (one specific card).
Loop	Code that repeats (`for` and `while`).
Stack	A pile where only the top item is used.
Circular queue	A line of items that wraps around from the end back to the start.
Comment	A note starting with `#` that Python ignores.
