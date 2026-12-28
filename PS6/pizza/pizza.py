from tabulate import tabulate
import sys
import csv 

def main(): 
    if sys.argv[1].endswith(".csv"):
        with open(sys.argv[1], "r", newline = "") as file:
            table = csv.reader(file)
            print(tabulate(table, headers=  "firstrow", tablefmt="grid"))
    else: 
        sys.exit("Issue with file")
    


if __name__ == "__main__": 
    main()