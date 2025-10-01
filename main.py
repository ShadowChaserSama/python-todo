# TO DO LIST APP MADE BY ALI

import json

data = {}


# Database
def save_datas():
    with open('data2.json','w',encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=4)

with open('data2.json','r',encoding='utf-8') as f:
    data = json.load(f)
    
# Functions
class Task():
    def __str__(self):
        return str(data['tasks'])
    
    def show(self):
        for i in data.get('tasks',[]):
            print(f' - {i}')
            
    def add(self,name):
        if not name in data['tasks']:
            data['tasks'].append(name)
            save_datas()
            print('Successfuly added task!')
        else:
            print('Already, There is same name task in system!')
            
    def delete(self,name):
        if name in data['tasks']:
            data['tasks'].remove(name)
            save_datas()
            print('Successfuly deleted task!')
        else:
            print('Already, There isn\'t this task in system!')
    
    def change(self,oldname,newname):
        if oldname in data['tasks']:
            data['tasks'][data['tasks'].index(oldname)] = newname
            save_datas()
            print('Successfuly changed task!')
        else:
            print('Task not found!')
    
    def addpassword(self,password):
        if data.get('password', None):
            oldpass = input('You have already password please enter old password: ')
            if oldpass == data.get('password', None):
                data['password'] = password
                save_datas()
                print('Password successfuly changed!')
            else:
                print('You enter wrong password!')
        else:
            data['password'] = password
            save_datas()
            print('Password successfuly added!')

Tasks = Task()
def menu():
    while True:
        print(f"""
    **********************************
    *         TO DO LIST APP         *
    **********************************
    *       [1] - Add Task           *
    *       [2] - Delete Task        *
    *       [3] - Change Task        *
    *       [4] - Show Tasks         *
    *       [5] - Close App          *
    **********************************
    *       [0] - Reset database     *
    *       [9] - Add password       *
    **********************************
    *     MADE BY ALI ZULBALAYEV     *
    **********************************
            """)
        try:
            choice = int(input('Enter the number: '))
            if choice == 1:
                name = input('Enter task name: ')
                Tasks.add(name)
            elif choice == 2:
                name = input('Enter task name: ')
                Tasks.delete(name)
            elif choice == 3:
                oldname = input('Enter curently task name: ')
                newname = input('Enter new task name: ')
                Tasks.change(oldname,newname)
            elif choice == 4:
                Tasks.show()
            elif choice == 0:
                data['tasks'] = []
                save_datas()
                print('Successfuly Reseted Database!')
            elif choice == 9:
                password = input('Enter your password: ')
                Tasks.addpassword(password)
            elif choice == 5:
                print('App closed!')
                break
            else:
                print('Error: Enter a valid number!')
        except:
            print('Error: Something went wrong!')

if data.get('password', None):
    password_s = input('Enter the password: ')
    if password_s == data.get('password', None):    
        menu()
    else:
        print('you enter wrong password!')
else:
    menu()
