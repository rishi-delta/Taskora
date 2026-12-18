import json

FILE_PATH = "data/members.json"


def load_members():
    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_members(members):
    with open(FILE_PATH, "w") as file:
        json.dump(members, file, indent=4)


def generate_member_id(members):
    if len(members) == 0:
        return "M001"
    last_id = members[-1]["member_id"]
    number = int(last_id[1:]) + 1
    return "M" + str(number).zfill(3)


def find_member(member_id):
    member_id = member_id.strip().upper()
    members = load_members()
    for m in members:
        if m["member_id"].upper() == member_id:
            return m
    return None


def add_member():
    members = load_members()
    print("\n--- ADD TEAM MEMBER ---")
    name = input("Enter member name: ").strip()

    if name == "":
        print("Member name cannot be empty.")
        return

    member_id = generate_member_id(members)
    new_member = {
        "member_id": member_id,
        "name": name
    }

    members.append(new_member)
    save_members(members)
    print("Team member added!")
    print("Member ID:", member_id)


def view_members():
    members = load_members()
    print("\n--- TEAM MEMBERS ---")
    if len(members) == 0:
        print("No team members found.")
        return

    for m in members:
        print(m["member_id"], "-", m["name"])
