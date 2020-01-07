from flask import Flask
from sudoku import SudokuTable

app = Flask(__name__)

@app.route("/")
def hello():
    initial_conditions = [[8,0,2,0,5,0,7,0,1],
                          [0,0,7,0,8,2,4,6,0],
                          [0,1,0,9,0,0,0,0,0],
                          [6,0,0,0,0,1,8,3,2],
                          [5,0,0,0,0,0,0,0,9],
                          [1,8,4,3,0,0,0,0,6],
                          [0,0,0,0,0,4,0,2,0],
                          [0,9,5,6,1,0,3,0,0],
                          [3,0,8,0,9,0,6,0,7]]
    sudoku_table = SudokuTable(initial_conditions)
    result = sudoku_table.solve_the_sudoku_game2()
    
    return result
    #return f"<h1 style='color:blue'>{result} Hello There!</h1>"

if __name__ == "__main__":
    app.run(host='0.0.0.0')
