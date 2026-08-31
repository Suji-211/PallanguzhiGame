import tkinter as tk
from tkinter import messagebox
import math


# ============================================================
# CONSTANTS
# ============================================================

STARTING_SEEDS = 7
PITS_PER_PLAYER = 7
TOTAL_PITS = PITS_PER_PLAYER * 2

ANIMATION_DELAY = 300


# ============================================================
# MAIN GAME CLASS
# ============================================================

class PallanguzhiGame:

    def __init__(self, root):

        self.root = root

        self.root.title("Pallanguzhi")
        self.root.geometry("1200x720")
        self.root.configure(bg="#f4ead7")


        # ====================================================
        # GAME DATA
        # ====================================================

        self.board = [
            STARTING_SEEDS
        ] * TOTAL_PITS


        self.player1_score = 0

        self.player2_score = 0


        # Player 1 starts
        self.current_player = 1


        # ====================================================
        # ANIMATION DATA
        # ====================================================

        self.animating = False

        self.seeds_in_hand = 0

        self.animation_current_pit = 0


        # Create screen
        self.create_ui()


        # Draw board
        self.draw_board()


    # ========================================================
    # CREATE USER INTERFACE
    # ========================================================

    def create_ui(self):

        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        title = tk.Label(
            self.root,
            text="PALLANGUZHI",
            font=(
                "Arial",
                30,
                "bold"
            ),
            bg="#f4ead7",
            fg="#6b3518"
        )

        title.pack(
            pady=15
        )


        # ====================================================
        # SCORE AREA
        # ====================================================

        info_frame = tk.Frame(
            self.root,
            bg="#f4ead7"
        )

        info_frame.pack()


        # ----------------------------------------------------
        # PLAYER 1 SCORE
        # ----------------------------------------------------

        self.player1_label = tk.Label(
            info_frame,
            text="Player 1 Score\n0",
            font=(
                "Arial",
                14,
                "bold"
            ),
            width=18,
            height=3,
            bg="#dff0d8",
            fg="#1f4f1f"
        )

        self.player1_label.grid(
            row=0,
            column=0,
            padx=20
        )


        # ----------------------------------------------------
        # TURN LABEL
        # ----------------------------------------------------

        self.turn_label = tk.Label(
            info_frame,
            text=(
                "Player 1's Turn\n"
                "Choose pit 1 - 7"
            ),
            font=(
                "Arial",
                15,
                "bold"
            ),
            width=28,
            height=3,
            bg="#ffe6a6",
            fg="#8b1a1a"
        )

        self.turn_label.grid(
            row=0,
            column=1,
            padx=20
        )


        # ----------------------------------------------------
        # PLAYER 2 SCORE
        # ----------------------------------------------------

        self.player2_label = tk.Label(
            info_frame,
            text="Player 2 Score\n0",
            font=(
                "Arial",
                14,
                "bold"
            ),
            width=18,
            height=3,
            bg="#d9edf7",
            fg="#1a355e"
        )

        self.player2_label.grid(
            row=0,
            column=2,
            padx=20
        )


        # ====================================================
        # GAME CANVAS
        # ====================================================

        self.canvas = tk.Canvas(
            self.root,
            width=1100,
            height=390,
            bg="#f4ead7",
            highlightthickness=0
        )

        self.canvas.pack(
            pady=15
        )


        # Detect left mouse click
        self.canvas.bind(
            "<Button-1>",
            self.canvas_clicked
        )


        # ====================================================
        # MESSAGE AREA
        # ====================================================

        self.message_label = tk.Label(
            self.root,
            text=(
                "Player 1: "
                "click one of your pits."
            ),
            font=(
                "Arial",
                13
            ),
            bg="#f4ead7",
            fg="#5d351b"
        )

        self.message_label.pack(
            pady=5
        )


        # ====================================================
        # BUTTONS
        # ====================================================

        button_frame = tk.Frame(
            self.root,
            bg="#f4ead7"
        )

        button_frame.pack(
            pady=10
        )


        # ----------------------------------------------------
        # NEW GAME BUTTON
        # ----------------------------------------------------

        tk.Button(
            button_frame,
            text="New Game",
            width=14,
            font=(
                "Arial",
                12,
                "bold"
            ),
            command=self.new_game
        ).grid(
            row=0,
            column=0,
            padx=10
        )


        # ----------------------------------------------------
        # RULES BUTTON
        # ----------------------------------------------------

        tk.Button(
            button_frame,
            text="Rules",
            width=14,
            font=(
                "Arial",
                12,
                "bold"
            ),
            command=self.show_rules
        ).grid(
            row=0,
            column=1,
            padx=10
        )


        # ----------------------------------------------------
        # EXIT BUTTON
        # ----------------------------------------------------

        tk.Button(
            button_frame,
            text="Exit",
            width=14,
            font=(
                "Arial",
                12,
                "bold"
            ),
            command=self.root.destroy
        ).grid(
            row=0,
            column=2,
            padx=10
        )


    # ========================================================
    # DRAW BOARD
    # ========================================================

    def draw_board(self):

        # Remove old drawing
        self.canvas.delete(
            "all"
        )


        # ====================================================
        # WOODEN BOARD
        # ====================================================

        self.canvas.create_rectangle(
            35,
            40,
            1065,
            345,
            fill="#9a5b2c",
            outline="#5a2d14",
            width=6
        )


        # ----------------------------------------------------
        # MIDDLE DIVIDER
        # ----------------------------------------------------

        self.canvas.create_line(
            55,
            192,
            1045,
            192,
            fill="#4d250f",
            width=6
        )


        # Dictionary to remember
        # the centre of each pit.
        self.pit_centers = {}


        # Starting X position
        start_x = 110


        # Space between pits
        gap = 145


        # ====================================================
        # PLAYER 2
        # TOP ROW
        # ====================================================

        for col in range(
            PITS_PER_PLAYER
        ):

            # Internal board indexes:
            #
            # 13, 12, 11, 10, 9, 8, 7
            pit_index = (
                TOTAL_PITS
                - 1
                - col
            )


            x = (
                start_x
                +
                col * gap
            )

            y = 115


            # Store pit position
            self.pit_centers[
                pit_index
            ] = (
                x,
                y
            )


            # Draw pit
            self.draw_pit(
                pit_index,
                x,
                y
            )


            # Display Player 2 pit numbers
            #
            # 7 6 5 4 3 2 1
            self.canvas.create_text(
                x,
                55,
                text=str(
                    PITS_PER_PLAYER
                    - col
                ),
                font=(
                    "Arial",
                    13,
                    "bold"
                ),
                fill="#173d7a"
            )


        # ====================================================
        # PLAYER 1
        # BOTTOM ROW
        # ====================================================

        for col in range(
            PITS_PER_PLAYER
        ):

            # Internal indexes:
            #
            # 0, 1, 2, 3, 4, 5, 6
            pit_index = col


            x = (
                start_x
                +
                col * gap
            )

            y = 270


            # Store pit position
            self.pit_centers[
                pit_index
            ] = (
                x,
                y
            )


            # Draw pit
            self.draw_pit(
                pit_index,
                x,
                y
            )


            # Player 1 pit numbers
            #
            # 1 2 3 4 5 6 7
            self.canvas.create_text(
                x,
                335,
                text=str(
                    col + 1
                ),
                font=(
                    "Arial",
                    13,
                    "bold"
                ),
                fill="#174f17"
            )


        self.update_labels()


    # ========================================================
    # DRAW ONE PIT
    # ========================================================

    def draw_pit(
        self,
        pit_index,
        x,
        y
    ):

        outline_colour = "#4b240f"


        # ----------------------------------------------------
        # HIGHLIGHT PLAYER 1 PITS
        # ----------------------------------------------------

        if (
            self.current_player == 1
            and
            pit_index < PITS_PER_PLAYER
            and
            not self.animating
        ):

            outline_colour = "#ffd43b"


        # ----------------------------------------------------
        # HIGHLIGHT PLAYER 2 PITS
        # ----------------------------------------------------

        elif (
            self.current_player == 2
            and
            pit_index >= PITS_PER_PLAYER
            and
            not self.animating
        ):

            outline_colour = "#ffd43b"


        # ----------------------------------------------------
        # DRAW PIT
        # ----------------------------------------------------

        self.canvas.create_oval(
            x - 55,
            y - 50,
            x + 55,
            y + 50,
            fill="#6f3b1c",
            outline=outline_colour,
            width=5
        )


        # Number of seeds in pit
        count = self.board[
            pit_index
        ]


        # Draw seeds
        self.draw_seeds(
            x,
            y,
            count
        )


        # Show exact number
        self.canvas.create_text(
            x,
            y,
            text=str(count),
            font=(
                "Arial",
                16,
                "bold"
            ),
            fill="white"
        )


    # ========================================================
    # DRAW SEEDS
    # ========================================================

    def draw_seeds(
        self,
        x,
        y,
        count
    ):

        # Only draw maximum of
        # 14 seed pictures.
        #
        # The number in the centre
        # still shows the real total.
        display_count = min(
            count,
            14
        )


        if display_count == 0:

            return


        radius_x = 31

        radius_y = 24


        for i in range(
            display_count
        ):

            angle = (
                2
                * math.pi
                * i
                / display_count
            )


            seed_x = (
                x
                +
                math.cos(
                    angle
                )
                * radius_x
            )


            seed_y = (
                y
                +
                math.sin(
                    angle
                )
                * radius_y
            )


            self.canvas.create_oval(
                seed_x - 7,
                seed_y - 5,
                seed_x + 7,
                seed_y + 5,
                fill="#24140c",
                outline="#0d0704",
                width=1
            )


    # ========================================================
    # HANDLE MOUSE CLICK
    # ========================================================

    def canvas_clicked(
        self,
        event
    ):

        # Do not allow clicking
        # while seeds are moving.
        if self.animating:

            return


        selected_pit = None


        # ----------------------------------------------------
        # FIND WHICH PIT WAS CLICKED
        # ----------------------------------------------------

        for (
            pit,
            center
        ) in self.pit_centers.items():

            x, y = center


            distance = math.sqrt(

                (
                    event.x - x
                ) ** 2

                +

                (
                    event.y - y
                ) ** 2
            )


            if distance <= 55:

                selected_pit = pit

                break


        # No pit clicked
        if selected_pit is None:

            return


        # ----------------------------------------------------
        # CHECK VALID MOVE
        # ----------------------------------------------------

        if not self.valid_move(
            self.current_player,
            selected_pit
        ):

            self.message_label.config(
                text=(
                    "Invalid move. "
                    "Choose a non-empty "
                    "pit on your side."
                )
            )

            return


        # Start sowing
        self.start_relay_animation(
            selected_pit
        )


    # ========================================================
    # VALID MOVE
    # ========================================================

    def valid_move(
        self,
        player,
        pit
    ):

        # ----------------------------------------------------
        # PLAYER 1
        #
        # Internal pits:
        # 0 - 6
        # ----------------------------------------------------

        if player == 1:

            return (
                pit in range(
                    0,
                    PITS_PER_PLAYER
                )

                and

                self.board[
                    pit
                ] > 0
            )


        # ----------------------------------------------------
        # PLAYER 2
        #
        # Internal pits:
        # 7 - 13
        # ----------------------------------------------------

        return (
            pit in range(
                PITS_PER_PLAYER,
                TOTAL_PITS
            )

            and

            self.board[
                pit
            ] > 0
        )


    # ========================================================
    # START MOVE
    # ========================================================

    def start_relay_animation(
        self,
        start_pit
    ):

        # Seeds now moving
        self.animating = True


        # ----------------------------------------------------
        # PICK UP ALL SEEDS
        # ----------------------------------------------------

        self.seeds_in_hand = (
            self.board[
                start_pit
            ]
        )


        # Empty selected pit
        self.board[
            start_pit
        ] = 0


        # Remember starting pit
        self.animation_current_pit = (
            start_pit
        )


        self.message_label.config(
            text=(
                f"Player "
                f"{self.current_player} "
                f"picked up "
                f"{self.seeds_in_hand} "
                "seeds."
            )
        )


        # Redraw empty pit
        self.draw_board()


        # Start placing seeds
        self.root.after(
            ANIMATION_DELAY,
            self.drop_next_seed
        )


    # ========================================================
    # DROP ONE SEED
    # ========================================================

    def drop_next_seed(self):

        # Safety check
        if not self.animating:

            return


        # ----------------------------------------------------
        # IF NO SEEDS LEFT
        # ----------------------------------------------------

        if self.seeds_in_hand <= 0:

            self.root.after(
                ANIMATION_DELAY,
                self.check_relay
            )

            return


        # ----------------------------------------------------
        # MOVE TO NEXT PIT
        # ----------------------------------------------------

        self.animation_current_pit = (
            self.animation_current_pit
            + 1
        ) % TOTAL_PITS


        # ----------------------------------------------------
        # ADD ONE SEED
        # ----------------------------------------------------

        self.board[
            self.animation_current_pit
        ] += 1


        # Remove one seed
        # from player's hand
        self.seeds_in_hand -= 1


        # Redraw board
        self.draw_board()


        # Force screen update
        self.root.update_idletasks()


        self.message_label.config(
            text=(
                "Seed placed. "
                f"{self.seeds_in_hand} "
                "seed(s) left."
            )
        )


        # ----------------------------------------------------
        # CONTINUE SOWING
        # ----------------------------------------------------

        if self.seeds_in_hand > 0:

            self.root.after(
                ANIMATION_DELAY,
                self.drop_next_seed
            )


        else:

            # Current handful finished
            self.root.after(
                ANIMATION_DELAY,
                self.check_relay
            )


    # ========================================================
    # CHECK RELAY OR CAPTURE
    # ========================================================

    def check_relay(self):

        if not self.animating:

            return


        # ----------------------------------------------------
        # NEXT PIT AFTER LAST SEED
        # ----------------------------------------------------

        next_pit = (
            self.animation_current_pit
            + 1
        ) % TOTAL_PITS


        # ====================================================
        # NEXT PIT HAS SEEDS
        # ====================================================

        if self.board[
            next_pit
        ] > 0:


            # Pick up all seeds
            self.seeds_in_hand = (
                self.board[
                    next_pit
                ]
            )


            # Empty the pit
            self.board[
                next_pit
            ] = 0


            # This becomes our
            # new current position
            self.animation_current_pit = (
                next_pit
            )


            self.message_label.config(
                text=(
                    "Relay! Picked up "
                    f"{self.seeds_in_hand} "
                    "seeds."
                )
            )


            self.draw_board()


            # Continue sowing
            self.root.after(
                ANIMATION_DELAY,
                self.drop_next_seed
            )


        # ====================================================
        # NEXT PIT IS EMPTY
        # ====================================================

        else:


            # Look at pit after
            # the empty pit.
            capture_pit = (
                next_pit
                + 1
            ) % TOTAL_PITS


            # Seeds to capture
            captured = (
                self.board[
                    capture_pit
                ]
            )


            # Empty capture pit
            self.board[
                capture_pit
            ] = 0


            # ------------------------------------------------
            # ADD CAPTURED SEEDS TO SCORE
            # ------------------------------------------------

            if self.current_player == 1:

                self.player1_score += (
                    captured
                )


            else:

                self.player2_score += (
                    captured
                )


            # ------------------------------------------------
            # DISPLAY RESULT OF TURN
            # ------------------------------------------------

            if captured > 0:

                self.message_label.config(
                    text=(
                        f"Player "
                        f"{self.current_player} "
                        f"captured "
                        f"{captured} seeds!"
                    )
                )


            else:

                self.message_label.config(
                    text=(
                        f"Player "
                        f"{self.current_player}'s "
                        "turn is finished."
                    )
                )


            self.draw_board()


            # Wait before next player
            self.root.after(
                700,
                self.finish_turn
            )


    # ========================================================
    # FINISH TURN
    # ========================================================

    def finish_turn(self):

        # Animation finished
        self.animating = False

        self.seeds_in_hand = 0


        # ----------------------------------------------------
        # CHECK IF ROUND HAS FINISHED
        # ----------------------------------------------------

        if self.round_finished():

            self.finish_game()

            return


        # ----------------------------------------------------
        # CHANGE PLAYER
        # ----------------------------------------------------

        if self.current_player == 1:

            self.current_player = 2


        else:

            self.current_player = 1


        self.message_label.config(
            text=(
                f"Player "
                f"{self.current_player}: "
                "click one of your pits."
            )
        )


        self.draw_board()


    # ========================================================
    # CHECK ROUND FINISHED
    # ========================================================

    def round_finished(self):

        # ----------------------------------------------------
        # PLAYER 1 PITS
        #
        # Indexes 0 to 6
        # ----------------------------------------------------

        player1_empty = (

            sum(
                self.board[
                    0:PITS_PER_PLAYER
                ]
            )

            == 0
        )


        # ----------------------------------------------------
        # PLAYER 2 PITS
        #
        # Indexes 7 to 13
        # ----------------------------------------------------

        player2_empty = (

            sum(
                self.board[
                    PITS_PER_PLAYER:
                    TOTAL_PITS
                ]
            )

            == 0
        )


        return (
            player1_empty
            or
            player2_empty
        )


    # ========================================================
    # FINISH GAME
    # ========================================================

    def finish_game(self):

        # ----------------------------------------------------
        # COLLECT PLAYER 1 REMAINING SEEDS
        # ----------------------------------------------------

        self.player1_score += sum(
            self.board[
                0:PITS_PER_PLAYER
            ]
        )


        # ----------------------------------------------------
        # COLLECT PLAYER 2 REMAINING SEEDS
        # ----------------------------------------------------

        self.player2_score += sum(
            self.board[
                PITS_PER_PLAYER:
                TOTAL_PITS
            ]
        )


        # Empty all pits
        self.board = [
            0
        ] * TOTAL_PITS


        self.animating = False

        self.seeds_in_hand = 0


        self.draw_board()


        # ----------------------------------------------------
        # DETERMINE WINNER
        # ----------------------------------------------------

        if (
            self.player1_score
            >
            self.player2_score
        ):

            result = (
                "Player 1 wins!"
            )


        elif (
            self.player2_score
            >
            self.player1_score
        ):

            result = (
                "Player 2 wins!"
            )


        else:

            result = (
                "The game is a draw!"
            )


        # ----------------------------------------------------
        # SHOW RESULT
        # ----------------------------------------------------

        messagebox.showinfo(
            "Game Over",
            (
                f"{result}\n\n"

                f"Player 1: "
                f"{self.player1_score}\n"

                f"Player 2: "
                f"{self.player2_score}"
            )
        )


    # ========================================================
    # UPDATE LABELS
    # ========================================================

    def update_labels(self):

        # ----------------------------------------------------
        # PLAYER 1 SCORE
        # ----------------------------------------------------

        self.player1_label.config(
            text=(
                "Player 1 Score\n"
                f"{self.player1_score}"
            )
        )


        # ----------------------------------------------------
        # PLAYER 2 SCORE
        # ----------------------------------------------------

        self.player2_label.config(
            text=(
                "Player 2 Score\n"
                f"{self.player2_score}"
            )
        )


        # ----------------------------------------------------
        # CURRENT TURN
        # ----------------------------------------------------

        if self.animating:

            self.turn_label.config(
                text=(
                    f"Player "
                    f"{self.current_player}'s "
                    "Turn\n"

                    "Seeds moving..."
                )
            )


        else:

            self.turn_label.config(
                text=(
                    f"Player "
                    f"{self.current_player}'s "
                    "Turn\n"

                    f"Choose pit 1 - "
                    f"{PITS_PER_PLAYER}"
                )
            )


    # ========================================================
    # NEW GAME
    # ========================================================

    def new_game(self):

        # Don't restart while
        # a move is happening.
        if self.animating:

            messagebox.showinfo(
                "Please Wait",
                (
                    "Wait until the current "
                    "move finishes."
                )
            )

            return


        # ----------------------------------------------------
        # RESET ALL 14 PITS
        # ----------------------------------------------------

        self.board = [
            STARTING_SEEDS
        ] * TOTAL_PITS


        # Reset scores
        self.player1_score = 0

        self.player2_score = 0


        # Player 1 starts
        self.current_player = 1


        # Reset animation
        self.animating = False

        self.seeds_in_hand = 0

        self.animation_current_pit = 0


        self.message_label.config(
            text=(
                "Player 1: "
                "click one of your pits."
            )
        )


        self.draw_board()


    # ========================================================
    # RULES
    # ========================================================

    def show_rules(self):

        rules = (
            "PALLANGUZHI RULES\n\n"

            "1. Each player has 7 pits.\n\n"

            "2. Each pit begins with "
            "7 seeds.\n\n"

            "3. Player 1 uses the "
            "bottom 7 pits.\n\n"

            "4. Player 2 uses the "
            "top 7 pits.\n\n"

            "5. Click a non-empty pit "
            "on your side.\n\n"

            "6. All seeds from that pit "
            "are picked up.\n\n"

            "7. Seeds are placed one "
            "at a time into the "
            "following pits.\n\n"

            "8. If the next pit contains "
            "seeds, pick them up "
            "and continue sowing.\n\n"

            "9. If the next pit is empty, "
            "capture the seeds from "
            "the following pit.\n\n"

            "10. Captured seeds are "
            "added to the player's score.\n\n"

            "11. The player with the "
            "most seeds wins."
        )


        messagebox.showinfo(
            "How to Play",
            rules
        )


# ============================================================
# START PROGRAM
# ============================================================

root = tk.Tk()

game = PallanguzhiGame(
    root
)

root.mainloop()