tasks = ["Clean the bathroom","Homework","Revision"]
# #add a new task
# tasks.append("Skincare")
# #View all tasks 
# for task in tasks:
#     print(task)
# #remove task
# tasks.remove ("Homework")
# for task in tasks:
#     print(task)

print("Welcome to your To-do list")
while True:
    print("1. View all tasks ")
    print("2. Add a task ")
    print("3. Remove a task ")
    userchoice= int(input("Pick"))
    if userchoice== 1:
        for task in tasks:
            print(task)
    elif userchoice== 2:
            tasks.append (input("Add a task make yourself busy ya so lazy"))
    elif userchoice== 3:
            tasks.remove (input("Have you done it or just being lazy1"))
