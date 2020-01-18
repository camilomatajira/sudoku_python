import tkinter as tk
#from tkinter import *

class SudokuGui():
    def __init__(self):
        self.row = 1
        self.window = tk.Tk()
        self.window.title("SSH debugger")
        label_text = tk.Label(self.window, text="pipi", fg="black", width=40, anchor="w")
        label_text.grid(column=0, row=self.row)      
        label_result = tk.Label(self.window, text="Pass", width=40)
        label_result.grid(column=1, row=self.row)      
        self.row += 1

        e = Entry(master)
        e.pack()
        
        e.delete(0, END)
        e.insert(0, "a default value")

        self.window.geometry('600x250')
        self.window.mainloop()


    def create_and_add_label_for_item_and_status(self, text, status):
        if status == "Pass":
            self.__create_and_add_label_for_item_pass(text)
        else:
            self.__create_and_add_label_for_item_fail(text)

    def __create_and_add_label_for_item_pass(self, text):
        label_text = tk.Label(self.window, text=text, fg="black", width=40, anchor="w")
        label_text.grid(column=0, row=self.row)      
        label_result = tk.Label(self.window, text="Pass", width=40)
        label_result.grid(column=1, row=self.row)      
        self.row += 1

    def __create_and_add_label_for_item_fail(self, text):
        label_text = tk.Label(self.window, text=text, fg="black", bg="red", width=40, anchor="w")
        label_text.grid(column=0, row=self.row)      
        label_result = tk.Label(self.window, text="Fail", fg="black", bg="red", width=40)
        label_result.grid(column=1, row=self.row)      
        self.row += 1

    def bool_to_pass_or_fail(self, boolean: str): 
        if boolean:
            return "Pass"
        return "Fail"
    
    def print_test_ssh_key_permissions(self):
        result = self.debugger.test_the_ssh_key_permissions_of_the_user()
        result = self.bool_to_pass_or_fail(result)

        test_text = "Test Private SSH keys permissions of the user" 
        self.create_and_add_label_for_item_and_status(test_text, result)

    def print_test_ssh_key_permissions_for_each_single_key(self):
        result = self.debugger.get_ssh_key_and_permissions_and_test_results()
        
        list_of_labels = []
        for i in result:
            key, permissions, test = i
            test_result = self.bool_to_pass_or_fail(test)
            self.create_and_add_label_for_item_and_status("    "+key, test_result)

    def print_is_the_contents_of_all_ssh_keys_good(self):
        result = self.debugger.is_the_contents_of_all_ssh_keys_good()
        result = self.bool_to_pass_or_fail(result)
        test_text = "Test Content of all Private SSH keys" 
        self.create_and_add_label_for_item_and_status(test_text, result)

    def print_is_the_contents_of_each_ssh_keys_good(self):
        result = self.debugger.get_ssh_keys_and_results_content_is_good()

        list_of_labels = []
        for i in result:
            key, test = i
            test_result = self.bool_to_pass_or_fail(test)
            text=f"    {key} {test_result}"
            self.create_and_add_label_for_item_and_status(text, test_result)

    def print_test_ssh_folder_permissions(self):
        result = self.debugger.test_the_ssh_folder_permissions_of_the_user()
        result = self.bool_to_pass_or_fail(result)
        test_text = "Test SSH folder permissions of the user" 
        self.create_and_add_label_for_item_and_status(test_text, result)

    def print_test_user_home_folder_permissions(self):
        result = self.debugger.test_user_home_folder_permissions()
        result = self.bool_to_pass_or_fail(result)
        test_text = "Test User home folder permissions" 
        self.create_and_add_label_for_item_and_status(test_text, result)

    def print_test_root_home_folder_permissions(self):
        result = self.debugger.test_root_home_folder_permissions()
        result = self.bool_to_pass_or_fail(result)
        test_text = "Test /home permissions" 
        self.create_and_add_label_for_item_and_status(test_text, result)

    def create_and_add_fix_button(self):
        button = tk.Button(self.window, text="Fix Permissions", bg="blue", fg="white", command= self.button_clicked)
        button.grid(column=1, row=self.row)
        self.row += 1

    def button_clicked(self):
        fixer = Fixer()
        fixer.fix_all_permissions()
        self.window.destroy()
        report = ReportGui()

class GuiCell(tk.Entry):
    def __init__(self, root, row, column, default = 0, width = 3):
        super().__init__(root, width = width)
        self.grid(row=row, column=column)
        self.insert(0, default)
        self.row = row
        self.column = column

if __name__ == "__main__":
    root= tk.Tk()
    
    #canvas1 = tk.Canvas(root, width = 800, height = 800)
    #canvas1.pack()
    
    label_text = tk.Label(root, text="Sudoku solver application", fg="black", bg="red", anchor="w")
    label_text.grid(column=0, row= 0, columnspan=9)      
    input_fields = []
    for i in range(0,9):
        for j in range(0,9):
            new_cell = GuiCell(root,j+1,i,f"{i},{j}")
            input_fields.append(new_cell)
    def my_command():
        pass
    button = tk.Button(root, text="Solve sudoku", bg="blue", fg="white", command= my_command)
    button.grid(column=0, row= 10, columnspan=9)

    root.mainloop()

