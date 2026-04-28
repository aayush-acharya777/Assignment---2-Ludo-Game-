import tkinter as tk
import random
from tkinter import messagebox

class LudoGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Ludo - Basic Version")
        
        # Game State
        self.players = ["Red", "Blue", "Yellow", "Green"]
        self.current_player_idx = 0
        self.dice_value = 0
        self.can_roll = True
        
        # Setup UI
        self.canvas = tk.Canvas(root, width=600, height=600, bg="white")
        self.canvas.pack(pady=20)
        
        self.info_label = tk.Label(root, text="Red's Turn", font=("Arial", 16), fg="red")
        self.info_label.pack()
        
        self.dice_btn = tk.Button(root, text="Roll Dice", command=self.roll_dice, font=("Arial", 12))
        self.dice_btn.pack(pady=10)
        
        self.draw_board()
        self.setup_pieces()

    def draw_board(self):
        """Draws a simplified Ludo grid layout."""
        # Draw Base Squares
        self.canvas.create_rectangle(0, 0, 240, 240, fill="#ffcccc", outline="black") # Red
        self.canvas.create_rectangle(360, 0, 600, 240, fill="#cce5ff", outline="black") # Blue
        self.canvas.create_rectangle(0, 360, 240, 600, fill="#ccffcc", outline="black") # Green
        self.canvas.create_rectangle(360, 360, 600, 600, fill="#ffffcc", outline="black") # Yellow
        
        # Draw Home Path (Simplified)
        self.canvas.create_rectangle(240, 240, 360, 360, fill="gray", outline="black")
        
        # Grid lines for the paths
        for i in range(15):
            # Vertical paths
            self.canvas.create_line(240 + (i % 3) * 40, 0, 240 + (i % 3) * 40, 600)
            # Horizontal paths
            self.canvas.create_line(0, 240 + (i % 3) * 40, 600, 240 + (i % 3) * 40)

    def setup_pieces(self):
        """Places one piece for each player at their starting base."""
        self.pieces = {
            "Red": self.canvas.create_oval(60, 60, 100, 100, fill="red"),
            "Blue": self.canvas.create_oval(460, 60, 500, 100, fill="blue"),
            "Yellow": self.canvas.create_oval(460, 460, 500, 500, fill="yellow"),
            "Green": self.canvas.create_oval(60, 460, 100, 500, fill="green")
        }

    def roll_dice(self):
        if not self.can_roll:
            return
            
        self.dice_value = random.randint(1, 6)
        self.dice_btn.config(text=f"Rolled: {self.dice_value}")
        self.can_roll = False
        
        # Auto-move logic for this basic version
        self.root.after(500, self.move_piece)

    def move_piece(self):
        player = self.players[self.current_player_idx]
        piece = self.pieces[player]
        
        # Simple movement: Move horizontally/vertically based on player
        move_dist = self.dice_value * 10
        
        if player == "Red":
            self.canvas.move(piece, move_dist, 0)
        elif player == "Blue":
            self.canvas.move(piece, 0, move_dist)
        elif player == "Yellow":
            self.canvas.move(piece, -move_dist, 0)
        elif player == "Green":
            self.canvas.move(piece, 0, -move_dist)
            
        self.next_turn()

    def next_turn(self):
        self.current_player_idx = (self.current_player_idx + 1) % 4
        next_p = self.players[self.current_player_idx]
        
        colors = {"Red": "red", "Blue": "blue", "Yellow": "#d4af37", "Green": "green"}
        self.info_label.config(text=f"{next_p}'s Turn", fg=colors[next_p])
        self.dice_btn.config(text="Roll Dice")
        self.can_roll = True

if __name__ == "__main__":
    root = tk.Tk()
    game = LudoGame(root)
    root.mainloop()
