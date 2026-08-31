# =========================
# 1. CONSTANTS
# =========================

STARTING_SEEDS = 6
PITS_PER_PLAYER = 6
TOTAL_PITS = 12


# =========================
# 2. CREATE BOARD
# =========================

def create_board():
    return [STARTING_SEEDS] * TOTAL_PITS


# =========================
# 3. DISPLAY BOARD
# =========================

def show_board(board, player1_score, player2_score):

    print()
    print("=" * 45)
    print("              PALLANGUZHI")
    print("=" * 45)

    print()
    print("Player 2 Score:", player2_score)
    print()

    print("          PLAYER 2")
    print("       6  5  4  3  2  1")

    print("      ", end="")

    for i in range(11, 5, -1):
        print(f"[{board[i]:2}]", end=" ")

    print()
    print()

    print("      ", end="")

    for i in range(0, 6):
        print(f"[{board[i]:2}]", end=" ")

    print()

    print("       1  2  3  4  5  6")
    print("          PLAYER 1")

    print()
    print("Player 1 Score:", player1_score)

    print("=" * 45)
    print()


# =========================
# 4. VALIDATE MOVE
# =========================

def valid_move(board, player, pit):

    if player == 1:

        return (
            pit in range(0, 6)
            and board[pit] > 0
        )

    else:

        return (
            pit in range(6, 12)
            and board[pit] > 0
        )


# =========================
# 5. RELAY SOWING
# =========================

def relay_move(board, start_pit):

    current_pit = start_pit

    while True:

        # Pick up all seeds
        seeds = board[current_pit]

        board[current_pit] = 0

        # Sow the seeds
        while seeds > 0:

            current_pit = (
                current_pit + 1
            ) % TOTAL_PITS

            board[current_pit] += 1

            seeds -= 1

        # Look at next pit
        next_pit = (
            current_pit + 1
        ) % TOTAL_PITS

        # If next pit contains seeds,
        # pick them up and continue
        if board[next_pit] > 0:

            current_pit = next_pit

        else:

            # Next pit is empty
            # Capture from the pit after it

            capture_pit = (
                next_pit + 1
            ) % TOTAL_PITS

            captured = board[capture_pit]

            board[capture_pit] = 0

            return captured


# =========================
# 6. CHECK ROUND END
# =========================

def round_finished(board):

    player1_empty = (
        sum(board[0:6]) == 0
    )

    player2_empty = (
        sum(board[6:12]) == 0
    )

    return (
        player1_empty
        or player2_empty
    )


# =========================
# 7. COLLECT REMAINING SEEDS
# =========================

def collect_remaining_seeds(
    board,
    player1_score,
    player2_score
):

    player1_remaining = sum(
        board[0:6]
    )

    player2_remaining = sum(
        board[6:12]
    )

    player1_score += (
        player1_remaining
    )

    player2_score += (
        player2_remaining
    )

    # Empty the board
    for i in range(TOTAL_PITS):
        board[i] = 0

    return (
        player1_score,
        player2_score
    )


# =========================
# 8. SHOW WINNER
# =========================

def show_winner(
    player1_score,
    player2_score
):

    print()
    print("=" * 40)
    print("              GAME OVER")
    print("=" * 40)

    print(
        "Player 1 Score:",
        player1_score
    )

    print(
        "Player 2 Score:",
        player2_score
    )

    print()

    if player1_score > player2_score:

        print("PLAYER 1 WINS!")

    elif player2_score > player1_score:

        print("PLAYER 2 WINS!")

    else:

        print("THE GAME IS A DRAW!")

    print("=" * 40)


# =========================
# 9. GET PLAYER INPUT
# =========================

def get_player_move(
    board,
    current_player
):

    while True:

        try:

            choice = int(
                input(
                    f"Player {current_player}, "
                    "choose pit 1-6: "
                )
            )

            # Check input is between 1 and 6
            if choice < 1 or choice > 6:

                print(
                    "Please choose a number "
                    "between 1 and 6."
                )

                continue

            # -------------------------
            # Player 1
            # -------------------------

            if current_player == 1:

                selected_pit = (
                    choice - 1
                )

            # -------------------------
            # Player 2
            # -------------------------

            else:

                selected_pit = (
                    choice + 5
                )

            # Check pit has seeds
            if not valid_move(
                board,
                current_player,
                selected_pit
            ):

                print(
                    "That pit is empty. "
                    "Choose another pit."
                )

                continue

            return selected_pit

        except ValueError:

            print(
                "Please enter a number "
                "from 1 to 6."
            )


# =========================
# 10. MAIN GAME
# =========================

def play_game():

    board = create_board()

    player1_score = 0
    player2_score = 0

    current_player = 1

    while True:

        show_board(
            board,
            player1_score,
            player2_score
        )

        # Check round end
        if round_finished(board):

            player1_score, player2_score = (
                collect_remaining_seeds(
                    board,
                    player1_score,
                    player2_score
                )
            )

            break

        # Ask player to choose a pit
        selected_pit = get_player_move(
            board,
            current_player
        )

        # Play the move
        captured = relay_move(
            board,
            selected_pit
        )

        print()

        if captured > 0:

            print(
                f"Player {current_player} "
                f"captured {captured} seeds!"
            )

        else:

            print(
                f"Player {current_player} "
                "did not capture any seeds."
            )

        # Add captured seeds to score
        if current_player == 1:

            player1_score += captured

            current_player = 2

        else:

            player2_score += captured

            current_player = 1

    # Show final empty board
    show_board(
        board,
        player1_score,
        player2_score
    )

    # Show winner
    show_winner(
        player1_score,
        player2_score
    )


# =========================
# 11. START PROGRAM
# =========================

if __name__ == "__main__":
    play_game()