import tkinter as tk
import random
import time

# ____ CONSTANTS ____
CANVAS_WIDTH = 400
CANVAS_HEIGHT = 400
MOLE_SIZE = 45
TARGET_SCORE = 3000
TIME_LIMIT = 30
DELAY = 0.05

# ____GLOBAL VARIABLES____
score = 0
mole_x = 0
mole_y = 0

# Time trackers to control how long a mole stays up before jumping automatically
last_mole_move_time = 0
MOLE_SPEED = 1.0  # Mole jumps to a new hole every 1.0 second if not whacked

#  pixel coordinates for 4 simple garden mole holes
HOLES = [
    (80, 140),  # Hole 1 (Top Left)
    (260, 140),  # Hole 2 (Top Right)
    (80, 260),  # Hole 3 (Bottom Left)
    (260, 260)  # Hole 4 (Bottom Right)
]


def handle_mouse_click(event):
    """Triggers whenever the user clicks their mouse on the canvas."""
    global score, mole_x, mole_y, last_mole_move_time

    # event.x and event.y give us the exact  coordinates of your mouse click so you can play!
    click_x = event.x
    click_y = event.y

    # Check if the click coordinates fall within the boundaries of the mole circle
    if mole_x <= click_x <= (mole_x + MOLE_SIZE):
        if mole_y <= click_y <= (mole_y + MOLE_SIZE):
            score += 100

            # Whacked! Instantly jump the mole to a new random hole
            move_mole_to_random_hole()
            last_mole_move_time = time.time()  # Reset the speed clock play again please!


def move_mole_to_random_hole():
    """Picks a random hole location from our list and moves the mole coordinates."""
    global mole_x, mole_y
    random_hole = random.choice(HOLES)
    mole_x = random_hole[0]
    mole_y = random_hole[1]


def draw_garden_scenery(canvas):
    """Draws a beautiful green garden yard with four dirt mole holes."""
    # Green Grass Background
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, fill="#556B2F", outline="")

    # Title Banner at top
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, 60, fill="#8B4513", outline="")

    # Draw the 4 fixed dark dirt holes in the yard
    for hole in HOLES:
        canvas.create_oval(hole[0] - 5, hole[1] + 15,
                           hole[0] + MOLE_SIZE + 5, hole[1] + MOLE_SIZE + 5,
                           fill="#3E2723", outline="")


def draw_game_objects(canvas, time_remaining):
    """Draws the active mole character and updates the dashboard texts."""
    # Draw the Mole (Brown circle with a cute pink nose circle)
    canvas.create_oval(mole_x, mole_y, mole_x + MOLE_SIZE, mole_y + MOLE_SIZE, fill="#A0522D", outline="")
    canvas.create_oval(mole_x + 17, mole_y + 20, mole_x + 28, mole_y + 31, fill="pink", outline="")

    # Score Display (Top Left)
    canvas.create_text(90, 30, text=f"Score: {score} / {TARGET_SCORE}",
                       fill="white", font=("Helvetica", 13, "bold"))

    # Timer Display (Top Right)
    canvas.create_text(300, 30, text=f"Time Left: {time_remaining}s",
                       fill="yellow", font=("Helvetica", 13, "bold"))


def main():
    global last_mole_move_time

    window = tk.Tk()
    window.title("Garden Whack-A-Mole!")
    canvas = tk.Canvas(window, width=CANVAS_WIDTH, height=CANVAS_HEIGHT)
    canvas.pack()

    # Tell the window to trigger our function whenever the LEFT mouse button is clicked
    window.bind("<Button-1>", handle_mouse_click)

    # Initialize game clock and put the first mole on screen
    start_time = time.time()
    last_mole_move_time = time.time()
    move_mole_to_random_hole()

    game_over = False
    game_won = False

    # ____ MAIN GAME LOOP_____
    while not game_over and not game_won:
        # 1. Update the time remaining countdown
        elapsed_time = int(time.time() - start_time)
        time_remaining = TIME_LIMIT - elapsed_time

        # 2. Check if the mole has been sitting idle too long. If so, make it jump!
        if time.time() - last_mole_move_time >= MOLE_SPEED:
            move_mole_to_random_hole()
            last_mole_move_time = time.time()

        # 3. Completely clear and redraw the updated graphic frames
        canvas.delete("all")
        draw_garden_scenery(canvas)
        draw_game_objects(canvas, time_remaining)

        # 4. Evaluate game endings
        if score >= TARGET_SCORE:
            game_won = True
        elif time_remaining <= 0:
            game_over = True

        window.update()
        time.sleep(DELAY)

    # ____ END GAME OVERLAYS _____
    canvas.delete("all")
    if game_won:
        canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, fill="#556B2F", outline="")
        canvas.create_text(CANVAS_WIDTH // 2, CANVAS_HEIGHT // 2,
                           text="YOU WIN!\nGarden Saved!", fill="yellow", font=("Helvetica", 36, "bold"))
    else:
        canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, fill="black", outline="")
        canvas.create_text(CANVAS_WIDTH // 2, CANVAS_HEIGHT // 2,
                           text="GAME OVER\nMoles Win\nGarden Destroyed!", fill="red", font=("Helvetica", 28, "bold"), justify="center")

    window.update()
    window.mainloop()


if __name__ == "__main__":
    main()
#HOPE YOU ENJOYED, I SPENT SOME TIME IN THIS AND BY LEARNING AND THEN EXECUTING!
