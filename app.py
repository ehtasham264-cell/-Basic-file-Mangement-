import os

def create_file(filename):
    try:
        with open(filename,'x') as f:
            print(f"file  is '{filename}' is created")
    except FileExistsError:
        print(f"'{filename}'is already exits")
    except Exception as E:
        print("An error is accured",E)           
    
def view_all_files():
    file= os.listdir()
    if not file:
        print("No file Found")
    else:
        print("\n files in directory")
        for files in file:
            print(files)

def delete_files(filename):
    try:
        os.remove(filename)  
        print("files has been delete Succesfully") 
    except FileNotFoundError:   
        print(f"{filename}is not found")  
    except Exception as E:
        print("An Error Accurred")            

def read_files(filename):
    try:
        with open('simple.txt','r') as f:
            content=f.read()  
            print(f"Content of {filename}is:\n{content}")  
    except FileNotFoundError:
        print("file is not Foound")

    except Exception as E:
        print("An Error Accured") 

def edit_file(filename):
    try:
        with open('simple.txt','x') as f:
            content=input("Enter data to add:") 
        f.write(content+"\n")
        print(f"content added{filename} Successfully!")              

    except FileNotFoundError:
        print(f"{filename} is not Found")
    except Exception as E:
        print("An error Accured") 

def main():
    while True:
        print("_____FILE MANAGEMENT APP_____")  
        print("1: To create a file")
        print("2: To View a file")            
        print("3: To delete a file")
        print("4: To Read all files")              
        print("5: To edia a file")
        print("6 : E_X_I_T ")
        choice=input("Enter  value Between 1-6 :")
        if choice=="1":
            filename=input("Enter File_Name :")
            create_file(filename)
        elif choice=="2":
            view_all_files()
        elif choice=="3":
            filename=input("Enter file name to delete:")
            delete_files(filename)
        elif choice=="4":
            filename=input("Enter file name to Read :")
            read_files(filename)    
        elif choice=="5":
            filename=input("Enter filename to edit:")
            edit_file(filename)
        elif choice=="6":
            print("EXIT FROM Files")    

        else:
            print("INVALID SYNTAX!!!!!!!!!")  

if __name__=="__main__":
    main()
