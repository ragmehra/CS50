import sys
import csv

def main(): 
    if len(sys.argv) == 3: 
        try:
            with open(sys.argv[1], "r") as old, open(sys.argv[2], "w") as new:
                reader = csv.DictReader(old)
                writer = csv.DictWriter(new, fieldnames=["first","last","house"])
                writer.writeheader()

                for row in reader: 
                    name = row["name"].split(",")
                    last, first = name
                    first = first.strip()
                    writer.writerow({"first": first, "last": last, "house": row["house"]})

        except FileNotFoundError: 
            sys.exit("File not found")
    else: 
        sys.exit("Incorrect number of arguments")
            
            

        



if __name__ == "__main__":
    main()