class Student:
    def __init__(self,rollno,name):
        self.rollno=rollno
        self.name=name

    def calculateAvg(self,m1,m2,m3):
        self.m1=m1
        self.m2=m2
        self.m3=m3
        avg=(self.m1+self.m2+self.m3)/3
        print(f"Average:{avg}")

    def writefile(self):
        with open('Student.txt','a') as a:
            data = {'Roll no': self.rollno, 'Name': self.name, 'Mark1': self.m1, 'Mark2': self.m2, 'Mark3': self.m3}
            a.write(str(data) + '\n')
            a.flush()

    def readfile(self):
        with open('Student.txt', 'r') as b:
            c = b.readlines()
            for line in c:
                print(line.strip())

    def search(self, r):
        try:
            with open('Student.txt', 'r') as b:
                found = False
                for line in b:
                    # Match the exact format stored in the file
                    if f"{{'Roll no': {r}," in line:
                        print("Match Found:", line.strip())
                        found = True
                        break
                if not found:
                    print("Roll no. not found")
        except FileNotFoundError:
            print("Student.txt file not found.")
        except Exception as e:
            print("An error occurred:", e)
        finally:
            print("Search complete.")

    def update(self, r, name, m1, m2, m3):
        updated = False
        with open('Student.txt', 'r') as f:
            lines = f.readlines()

        with open('Student.txt', 'w') as f:
            for line in lines:
                if f"'Roll no': {int(r)}" in line:
                    data = {'Roll no': r, 'Name': name, 'Mark1': m1, 'Mark2': m2, 'Mark3': m3}
                    f.write(str(data) + '\n')
                    updated = True
                else:
                    f.write(line)
        if updated:
            print("Record updated.")
        else:
            print("Roll number not found.")

    def delete(self, r):
        deleted = False
        lines = [] #we store non deleted lines
        with open('Student.txt', 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                d = {}
                s = line[1:-1]
                items = s.split(", ")
                for item in items:
                    key, val = item.split(": ", 1)
                    key = key.strip("' ")
                    val = val.strip("' ")
                    # convert numbers to int
                    if val.isdigit():
                        val = int(val)
                        d[key] = val

                # Check roll number to delete
                if d.get('Roll no') == int(r):
                    deleted = True
                    continue  # skip this record (delete)
                else:
                    lines.append(line + "\n")

        with open('Student.txt', 'w') as f:
            f.writelines(lines)

        if deleted:
            print("Record deleted.")
        else:
            print("Roll number not found.")

    def topper(self):
        max_avg = -1
        topper = {}

        with open("Student.txt", "r") as f:
            for line in f:
                line = line.strip()[1:-1]  # remove '{' and '}'
                items = line.split(',')

                d = {}
                for item in items:
                    key, val = item.split(':', 1)
                    key = key.strip().strip("'")
                    val = val.strip().strip("'")

                    if val.isdigit():
                        val = int(val)
                    d[key] = val

                avg = (d['Mark1'] + d['Mark2'] + d['Mark3']) / 3

                if avg > max_avg:
                    max_avg = avg
                    topper = d

        print("Topper:", topper)



while True:
    print("\nMenu")
    print("1. Add Student")
    print("2. Display All")
    print("3. Search")
    print("4. Update")
    print("5. Delete")
    print("6. Topper")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        r = int(input("Enter Roll No: "))
        n = input("Enter Name: ")
        m1 = int(input("Enter Mark1: "))
        m2 = int(input("Enter Mark2: "))
        m3 = int(input("Enter Mark3: "))
        s = Student(r, n)
        s.calculateAvg(m1, m2, m3)
        s.writefile()

    elif choice == "2":
        s = Student(0, "")  # dummy object to call method
        s.readfile()

    elif choice == "3":
        r = int(input("Enter Roll No to search: "))
        s = Student(0, "")
        s.search(r)

    elif choice == "4":
        r = input("Enter Roll No to update: ").strip()
        n = input("Enter New Name: ")
        m1 = input("Enter New Mark1: ")
        m2 = input("Enter New Mark2: ")
        m3 = input("Enter New Mark3: ")
        s = Student(0, "")
        s.update(r, n, m1, m2, m3)

    elif choice == "5":
        r = input("Enter Roll No to delete: ")
        s = Student(0, "")
        s.delete(r)

    elif choice == "6":
        s = Student(0, "")
        s.topper()

    elif choice == "7":
        print("Exiting...")
        break

    else:
        print("Invalid choice")

# s=Student(1,"laila")
# s.search(1)