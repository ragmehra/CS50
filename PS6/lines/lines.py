import sys

def main(): 
    if len(sys.argv) <= 1: 
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2: 
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"): 
        sys.exit("Not a python file")

    try: 
        with open(sys.argv[1], "r") as file: 
            lines = file.readlines()
            tally = 0 
            for line in lines: 
                if line.strip().startswith("#") or line.strip() == "": 
                    continue
                else: 
                    tally += 1

            print(f"{tally}")
        
    except FileNotFoundError: 
        sys.exit("File not found")
    









if __name__ == "__main__": 
    main()