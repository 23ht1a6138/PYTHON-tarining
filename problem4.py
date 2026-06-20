'''
a companey stores server logs in a file:
write a python program:
1.read log.txt
count:
total lines
ERROR messages
WARNING messages
INFO messages
Displaynanalysis report

Log Format:
INFO server started
ERROR database falied
WARNING Low memory
Report
Count
'''

class loganlyzer:
    def analyze_log(self):
        try:

            with open("log.txt","r") as file:
                lines = file.readlines()

                error_count = 0
                warning_count = 0
                info_count = 0
                for line in lines:
                    if 'ERROR' in line:
                        error_count +=1
                    elif 'WARNING' in line
                          warning_count +=1
                    elif 'INFO'  in line:
                        info_count +=1
                print("log Report")
                print(
                    "TotalLines:",Len(lines)
                )              
                print(Error_count)
                print(Warning_count)
                print(info_count)
        except fileNotFoundError as e:
            print(e)

obj = LogAnalyzer()
obj.analyze_logs()   




