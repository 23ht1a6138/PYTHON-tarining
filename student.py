def show_student():
    print("Hello student")

    #Task:Display all the files in a dir
    import os
    files = os.files()
    for files in files:
        print(files)

        #module -sys
        #provides the 
        #python interpreter

        import sys
        print(sys.version)

        print(sys.exit())
        print(sys.path())