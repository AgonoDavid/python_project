def calculate_percentage(part, total):
    return round(part / total * 100, 1)



def server_checker(server_data):

    if server_data['cpu'] >= 80:
        print(f"{server_data['name']}: Has HIGH CPU {server_data['cpu']}")

    else:
        print(f"{server_data['name']}: CPU is Normal")


def server_user_checker(server_user_data):
    try:
        if server_user_data['role'] == 'admin':
            print(f"{server_user_data['name']} is an admnistrator")
        else:
            print(f"{server_user_data['name']} is a {server_user_data['role']} user")

    except KeyError:
        print(f"{server_user_data['name']} necessary role is missing, CRITICAL")

    else:
        if server_user_data['active'] == True:
            print(f"{server_user_data['name']} has been granted administrator access")
        elif server_user_data['role'] != "admin":
            print(f"{server_user_data['name']} has been granted standard access")
        elif server_user_data['active'] == False:
            print(f"{server_user_data['name']} has been denied administrator access")
        