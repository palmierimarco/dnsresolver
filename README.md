1. run 'fping -ag <subnet> | tee -a hosts' to create "hosts" text file with ip address alive
2. remove empty lines from "hosts" text file
3. run 'python resolve2excel.py' to create excel file 