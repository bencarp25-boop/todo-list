#import modules
import sys
import time

#create an empty list to store users saved tasks
savedTasks = []

#define a function which allows user to generate a new task and assign it to the savedTasks list
def newTask():
    newtask = input('\nPlease enter your new task:\n\n')

    taskAdd = savedTasks.append(newtask)

#define a function which allows the user to view savedTasks in correct format
def viewTask():
    print(*savedTasks, sep='\n')

#define a function which deletes a task from savedTasks if found. If not found - else statement is executed
def delTask():
    deltask = input('\nWhich item would you like to remove:\n')

    #checks if task the user wants to remove is in savedTasks.
    if deltask in savedTasks:
        savedTasks.remove(deltask)
    else:
        #if user input is not found in savedTasks - print error message
        print('\nTask not found in database.')

        
#while loop for continuation
while True:

    #prompts user to enter which option they would like
    option = input('\nTo-Do List Menu\n1 - Add a new task\n2 - View tasks\n3 - Delete tasks\n\nPlease enter your option\n')


    #if user wants to add a new task - calls newTask(). Asks user if they would like to exit or go back to menu
    if option == '1':
        newTask()
        
        userExit = input('\n1 - Go back to menu\n\n2 - Exit\n')
        
        if userExit == '1':
            continue #return to menu (start of while loop)
        else:
            sys.exit() #exit
    
    #if user wants to view current tasks - calls viewTask(). Asks user if they would like to exit or go back to menu
    elif option == '2':
        viewTask()
        time.sleep(3) #wait 3 seconds after showing user the current tasks
        
        userExit2 = input('\n1 - Go back to menu\n\n2 - Exit\n')
        
        if userExit2 == '1':
            continue
        else:
            sys.exit()
    
    #if user wants to delete task(s) - calls delTask(). Asks user if they would like to exit or go back to menu
    elif option == '3':
        delTask()
        
        userExit3 = input('\n1 - Go back to menu\n\n2 - Exit\n')
        
        if userExit3 == '1':
            continue
        else:
            sys.exit()
    else:
        #if user enters anything other than 1,2 or 3 - show an error message and exit code
        print('Error. Not recognized.')
        sys.exit()



 

