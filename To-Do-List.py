#--------------  Libraries  -------------

import os

#--------------  Base List  -------------

ToDo_list = []

#--------------  İntro  -------------

intro = "Welcome To My Tools (To Do List)"
printer = intro.center(43)
print(printer.upper())

#--------------  Main Menu  -------------

while True :
    print("===== MENU =====")
    print("1. Add")
    print("2. Remove")
    print("3. Show All")
    print("4. Remove All")
    print("5. Edit")
    print("0. Exit")
    
    try :
        user_input = int(input("Choose Your Choice : "))
    except ValueError:
        print("invalid Choice ! Please Enter a Number !")
        
#--------------  Functions  -------------

    def add() :
        add_input = str(input("Your Items For Add : "))
        ToDo_list.append(add_input)
        os.system("clear")
        print("Add is Successful !")

    def show() :
        os.system("clear")
        for x in enumerate(ToDo_list):
            if len(ToDo_list) == 0:
                print("List is Empty")
            
            else:
                print(x)

    def remove() :
        os.system("clear")
            
        remove_input = input("Your Item For remove : ")
            
        if remove_input in ToDo_list:
            ToDo_list.remove(remove_input)
            print("İtem Deleted Successfully !")
        else :
            print("Your Choice İs İnvalid !")

    def remove_all():
        os.system("clear")
        list.clear()
        print("Remove All İtems İs Successful !")
        
    def edit_items():
        for x in ToDo_list :
            print(x)
            
        edit_input = int(input("Choose Number İtem For Edit : "))
        
        if edit_input > len(ToDo_list) :
            print("Your Choice is not True")
            edit_items()
        
        old_value = edit_input - 1
        
        replace_item = input("Your Edit For İtem : ")
        ToDo_list[old_value] = replace_item
        
        os.system("clear")
        
        print("İtem Edited Successful !")

#--------------  İf/Else Main Menu  -------------

    match user_input:
        case 1:
            add()
        case 2:
            remove()
        case 3:
            show()
        case 4:
            remove_all()
        case 5:
            edit_items()
        case 0:
            print("Have Good Day Sir <3")
            break

#--------------  The End (Sihdir)  -------------