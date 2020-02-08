from flask import Flask
try:    
    from sudoku import SudokuTable
except:
    pass
from flask import request

app = Flask(__name__)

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
    import sys
    sys.path.append('../src/')
    from sudoku import SudokuTable
    app.run(host='127.0.0.1')
