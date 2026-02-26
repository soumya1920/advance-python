participants_set = set()     
participants_dict = {}          

def add_participant():
    name = input("Enter participant name: ").strip()

    if name in participants_set:
        print("Duplicate entry rejected! Participant already exists.\n")
    else:
        participants_set.add(name)
        participants_dict[name] = "Registered"
        print("Participant added successfully!\n")

def show_participants():
    if not participants_dict:
        print(" No participants registered till now\n")
    else:
        print("\n Registered Participants:")
        for name, status in participants_dict.items():
            print(f"- {name} ({status})")
        print()

while True:
    print("---- Event Tracker System ----")
    print("1. Add Participant")
    print("2. Show Participants")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        add_participant()
    elif choice == "2":
        show_participants()
    elif choice == "3":
        print("Already Exit !!")
        break
    else:
        print(" Invalid\n")
