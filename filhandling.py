from pathlib import  Path
import os

def readfileandfolder():
    path= Path('')
    items=list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1}:{items}")


def createfile():
    try:
        readfileandfolder()
        name = input("please tell your file name:-")
        p =Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data= input("what you want to write in this file:-")
                fs.write(data)
        else:
            print("this file alerady exist")
        
        print(f"file is craeted succesfully")
    except Exception as err:
        print(f"wn error occures{err}")

def readfile():
    try:
            readfileandfolder()
            name = input("which file you want to read:-")
            p =Path(name)
            if p.exists() and p.is_file():
                with open(p,'r') as fs:
                    data=fs.read()
                    print(data)
                    
                print("readed successfully")
            else:
                print("file doesn't exist ")


    except Exception as err:
        print(f"your error on ocuured{err}") 


def updatefile():
    try:
        readfileandfolder()
        name=input("tell which  fill you want to update:-")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press the 1 for changing a name of your file:-")
            print("press the 2 overwriting the data of your file:-")
            print("press the 3 for the appending some content in your file-")

            res = int(input("take response :-"))
            if res==1:
                name2=input("enter a new name:-")
                p2=Path(name2)
                p.rename(p2)
                print("name is updated")

            if res ==2:
                with open(p,"w") as fs:
                    data =input("tell what you want to write this is overwrite data:-")
                    fs.write(data)
                    print("updated successfully")
            if res ==3:
                with open(p,'a') as fs:
                    data=input("write to attach data:-")
                    fs.write(" "+data)
                    print("data is appended successfully")
    except Exception as err:
        print(f"error occured on {err}")

def deletefile():
    try:
        readfileandfolder() 
        name=input("which file yu eant to delete:-")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(p)

            print("file removes successfully")
        else:
            print("no such file exist")
        
    except Exception as err:
        print(f"the error occured on {err}")
        
    
    



print("press 1 for create file ")
print("press 2 for reading file")
print("press 3 for update file ")
print("press 4 for deletion a file")

cheak=input("enter a  your response:-")

if cheak=="1":
   createfile()

if cheak=="2":
    readfile()
if cheak=="3":
    updatefile()

if cheak=="4":
    deletefile()
            