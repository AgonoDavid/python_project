def calculate_percentage(part, total):
    return round(part / total * 100, 1)



def server_checker(server_data):

    if server_data['cpu'] >= 80:
        print(f"{server_data['name']}: Has HIGH CPU {server_data['cpu']}")

    else:
        try:
            user_role_missing = server_data['owner']
        except KeyError:
            print(f"{user_role_missing}: is missing")
        else:
            if server_data['owner'] in server_data:
                print(f"Owner of {server_data['name']} is {server_data['owner']}: ")
