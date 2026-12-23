def calculate_percentage(part, total):
    return round(part / total * 100, 1)



def server_checker(server_data):

    if server_data['cpu'] >= 80:
        print(f"{server_data['name']}: Has HIGH CPU {server_data['cpu']}")

    else:
        print(f"{server_data['name']}: CPU is Normal")


def server_user_checker(server_user_data):

    if "role" not in server_user_data:
        print(f"{server_user_data['name']} role information is missing")

    #---------------------------------------------------------------------



    #---------------------------------------------------------------------   

    if server_user_data['active'] == True:
        print(f"{server_user_data['name']}: account is {server_user_data['active']}")
    else:
        print(f"{server_user_data['name']}: account is {server_user_data['active']}")

