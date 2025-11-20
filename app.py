from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "tictactoe_secret"  # Required for session data

# Winning combinations
WIN_PATTERNS = [
    [0,1,2],[3,4,5],[6,7,8],  # Rows
    [0,3,6],[1,4,7],[2,5,8],  # Columns
    [0,4,8],[2,4,6]           # Diagonals
]

def check_winner(board):
    for a, b, c in WIN_PATTERNS:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]
    if "" not in board:
        return "Draw"
    return None

@app.route("/", methods=["GET", "POST"])
def index():
    if "board" not in session:
        session["board"] = [""] * 9
        session["current_player"] = "X"

    board = session["board"]
    current_player = session["current_player"]
    winner = check_winner(board)

    if request.method == "POST" and winner is None:
        move = int(request.form["move"])
        if board[move] == "":
            board[move] = current_player
            winner = check_winner(board)
            session["current_player"] = "O" if current_player == "X" else "X"
            session["board"] = board

    if request.form.get("reset"):
        session.clear()
        return redirect(url_for("index"))

    return render_template("index.html", board=board, current_player=session["current_player"], winner=winner)

if __name__ == "__main__":
    app.run(debug=True)