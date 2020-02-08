import tkinter as tk

class SudokuGui():
    def __init__(self):
        self.root= tk.Tk()
        
        label_text = tk.Label(self.root, text="Sudoku solver application", fg="black", bg="red", anchor="w")
        label_text.grid(column=0, row= 0, columnspan=9)      
        self.input_fields = []
        for i in range(0,9):
            for j in range(0,9):
                new_cell = GuiCell(self.root,j,i)
                self.input_fields.append(new_cell)
        def my_command():
            pass
        button = tk.Button(self.root, text="Solve sudoku", bg="blue", fg="white", command= my_command)
        button.grid(column=0, row= 10, columnspan=9)

        self.launch_backend_application()

        self.root.mainloop()

    def launch_backend_application(self):
        import sys
        from threading import Thread
        sys.path.append('../flask/flask_uwsgi')

        import myproject as backend
        thread = Thread(target = backend.run_app_for_graphical_interface)
        thread.start()
        #thread.join()
        print("thread finished...exiting")

class GuiCell(tk.Entry):
    def __init__(self, root, row, column, default = 0, width = 3):
        super().__init__(root, width = width)
        self.grid(row=row+1, column=column)
        self.insert(0, default)
        self.row = row
        self.column = column

if __name__ == "__main__":
    gui = SudokuGui()

