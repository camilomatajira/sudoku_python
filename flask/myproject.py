from flask import Flask
from sudoku import SudokuTable
from flask import request

app = Flask(__name__)

#@app.route("/") #def hello():
#    initial_conditions = [[8,0,2,0,5,0,7,0,1],
#                          [0,0,7,0,8,2,4,6,0],
#                          [0,1,0,9,0,0,0,0,0],
#                          [6,0,0,0,0,1,8,3,2],
#                          [5,0,0,0,0,0,0,0,9],
#                          [1,8,4,3,0,0,0,0,6],
#                          [0,0,0,0,0,4,0,2,0],
#                          [0,9,5,6,1,0,3,0,0],
#                          [3,0,8,0,9,0,6,0,7]]
#    sudoku_table = SudokuTable(initial_conditions)
#    result = sudoku_table.solve_the_sudoku_game2()
#    
#    return result
#    #return f"<h1 style='color:blue'>{result} Hello There!</h1>"

@app.route("/postjson", methods = ['POST'])
def postJsonHandler():
    print (request.is_json)
    content = request.get_json()
    for k, v in content.items():
        print(v)
        print("v split")
        print(v.split(';'))
        initial_conditions = [ line.split(',') for line in v.split(';')]
        for i in range(len(initial_conditions)):
            for j in range(len(initial_conditions)):
                initial_conditions[i][j]=int(initial_conditions[i][j])
        print("initial conditions")
        print(initial_conditions)
    print (content)
    sudoku_table = SudokuTable(initial_conditions)
    result = sudoku_table.solve_the_sudoku_game2()
    return result
    return 'JSON posted'
    
if __name__ == "__main__":
    app.run(host='0.0.0.0')
