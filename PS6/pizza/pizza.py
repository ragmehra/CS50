from tabulate import tabulate
import sys
import csv 

def main(): 
    if len(sys.argv) != 2: 
        sys.exit("Incorrect number of arguments")
    elif sys.argv[1].endswith(".csv"): 
        try: 
            with open(sys.argv[1], "r", newline = "") as file:
                table = csv.reader(file)
                print(tabulate(table, headers=  "firstrow", tablefmt="grid"))
        except FileNotFoundError: 
            sys.exit("File not found")
    else:
        sys.exit("Not a csv")
    
    


if __name__ == "__main__": 
    main()