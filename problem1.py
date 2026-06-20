'''
1.Accept the filename from user handle:
1.file not found
2.permission denied
3.empty file
Disply:
number of lines
number of words 


'''
class EmptyFileError(Exception):
    pass
class FileAnalyzer:
    def snslyze(self,fliename):
        try:
            file = open(filename)
            content = file.read()
            
            if content.strip() == "":
                raise EmptyFileError("File is empty")
            lines = len(content.splitlines())
            words = len(content.split())
            charectors=len(content)
            #disply the output
            print("lines:"lines)
            print("words:"words)
            print("charectors:"charectors)
            file.close
        except FileNotFoundError as e:
            print (e)
        except PermissionError as e:      
            print (e)
        except EmptyFileError as e:
            print (e)
              

if found == False
    print("NO non repeating characters were found")

    print("Hello")

def hello():
    print("HI")                  