'''
Login Authenticaton System
A company wants to store user credentials
write aprogram:
1.Register user into user.txt
2.login using username and password
3.validate the credentials from file
4.handle invalied login attempts
'''

class  loinSystem:
    def resiter(self):
        username = input("enter the Username:")
        password = input("enter the password:")
        with open("user. txt","a") as file:
            file.write(
                username + " " +password="\n"
            )
        print("Registration Succeful")
    def login(self):
        tyr:
        usernamr = input("Enter username:")
        password = input("enter the password:")  
        found = False
        with open("user.txt","r")as file:
            for line in file:
                username,password =line.strip().split()
                if (username == u and
                     password == p):
                    found = True
                    break
        if found:
            print("login Succeful")
        else:
            print("Invalid credentials")
    except: fileNotFoundError as e:
            print(e)
obj = LoginSystem()
obj.register()
obj.
       

