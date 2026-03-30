register = []

def student_register(student):

    id = int(input("enter the student id: "))
    name = (input("enter the student name: "))
    age = int(input("enter the student age: "))
    program = (input("enter the student program: "))
    state = input("the student is active/inactive? ")

    student = {
        "s_id" : id,
        "s_name" : name,
        "s_age" : age,
        "s_program" : program,
        "s_state" : state
    }
    register.append(student)
    print (" ")
    print (f"student {name} registered with id number {id}")
    print (" ")
    return

def student_list(register):
    if not register:
        print(" ")
        print("REGISTER IS EMPTY")
        print(" ")
    else:
        print(" ")
        print("STUDENT LIST")
        print(" ")
        for s in register:
            print(f"student id: {s["s_id"]} | student name: {s["s_name"]} | student age: {s["s_age"]} | student program: {s["s_program"]} | student state: {s["s_state"]}")
    print("")
    return

def search_student():
    search_st = input("enter student to search: ")
    for i in register:
        if search_st == 

def update_info_student():
    print("1. id number")
    print("2. student name")
    print("3. student age")
    print("4. student program")
    print("5. student state")
    
    update = (input("choose the option that you want to update"))
                                                     

                      

def menu():
    cont = True
    while cont:
        print ("----- WELCOME TO HIGH SCHOOL -----")
        print (" ")
        print ("choose the option that you want to do")
        print (" ")
        print ("1. register a new student")
        print ("2. consult student list")
        print ("3. search student id/name")
        print ("4. update student information")

        print(" ")
        choose = (input("choose an option: "))
        print (" ")

        if choose == "1":
            student_register()
        elif choose == "2":
            student_list()
        elif choose == "3":
            search_student()
        elif choose == "4":
            update_info_student()
         #   cont = False
       # else:
        #    print("Invalid option. Please try again.")
menu ()