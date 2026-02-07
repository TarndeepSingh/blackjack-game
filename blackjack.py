"""
Project: Blackjack Game
Description: A command-line Blackjack game where the player competes
against a computer dealer following standard Blackjack rules.
"""

import random
from art import logo

# Constants
BLACKJACK = 21
DEALER_STAND_LIMIT = 17
CARDS = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]


def deal_card():
    """Return a random card from the deck."""
    return random.choice(CARDS)


def calculate_score(hand):
    """
    Calculate the score of a hand.
    Returns 0 if the hand is a Blackjack.
    """
    if sum(hand) == BLACKJACK and len(hand) == 2:
        return 0  # Blackjack

    # Handle Ace as 1 if score is over 21
    while 11 in hand and sum(hand) > BLACKJACK:
        hand.remove(11)
        hand.append(1)

    return sum(hand)


def compare_scores(player_score, dealer_score):
    """Compare player and dealer scores and return the result message."""
    if player_score == dealer_score:
        return "Draw 🙃"
    elif dealer_score == 0:
        return "You lose, dealer has Blackjack 😱"
    elif player_score == 0:
        return "You win with a Blackjack 😎"
    elif player_score > BLACKJACK:
        return "You went over. You lose 😭"
    elif dealer_score > BLACKJACK:
        return "Dealer went over. You win 😁"
    elif player_score > dealer_score:
        return "You win 😃"
    else:
        return "You lose 😤"


def play_blackjack():
    """Main game logic for a single round of Blackjack."""
    print(logo)

    player_hand = [deal_card(), deal_card()]
    dealer_hand = [deal_card(), deal_card()]

    game_over = False

    while not game_over:
        player_score = calculate_score(player_hand)
        dealer_score = calculate_score(dealer_hand)

        print(f"\nYour cards: {player_hand}, current score: {player_score}")
        print(f"Dealer's first card: {dealer_hand[0]}")

        if player_score == 0 or dealer_score == 0 or player_score > BLACKJACK:
            game_over = True
        else:
            choice = input("Type 'y' to get another card, or 'n' to stand: ").lower()
            if choice == "y":
                player_hand.append(deal_card())
            else:
                game_over = True

    # Dealer draws cards according to rules
    while dealer_score != 0 and dealer_score < DEALER_STAND_LIMIT:
        dealer_hand.append(deal_card())
        dealer_score = calculate_score(dealer_hand)

    print("\n--- Final Results ---")
    print(f"Your final hand: {player_hand}, final score: {player_score}")
    print(f"Dealer's final hand: {dealer_hand}, final score: {dealer_score}")
    print(compare_scores(player_score, dealer_score))


# Game loop
while True:
    start = input("\nDo you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    if start == "y":
        print("\n" * 20)
        play_blackjack()
    else:
        print("Goodbye 👋")
        break
