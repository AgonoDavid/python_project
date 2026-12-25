#intermediate python task

#TASK 1

from utils import server_checker, server_user_checker

# servers = [
#     {"name": "web-01", "status": "running", "cpu": 45, "owner": "David"},
#     {"name": "db-01", "status": "stopped", "cpu": 0, "owner": "Grace"},
#     {"name": "app-01", "status": "running", "cpu": 85, "owner": "Ubani"},
#     {"name": "web-02", "status": "running", "cpu": 92},
#     {"name": "cache-01", "status": "maintenance", "cpu": 30, "owner": "Joy"},
#     {"name": "db-02", "status": "running", "cpu": 78, "owner": "Ngozi"}
# ]

# running_server = 0
# stopped_server = 0
# server_under_maintenance = 0

# for server in servers:
#     server_checker(server)

#     if 'owner' not in server:
#         print(f"{server['name']}: is missing an owner")

#     if server['status'] == 'running':
#         running_server += 1
#     elif server['status'] == 'stopped':
#         stopped_server += 1
#     elif server['status'] =='maintenance':
#         server_under_maintenance += 1
#     else:
#         print('SERVER STATUS MISSING')
        


# print(f"Servers with RUNNING status {running_server}")
# print(f"Servers with STOPPED status {stopped_server}")
# print(f"Servers with MAINTENANCE status {server_under_maintenance}")
# print(f"Servers monitored: {len(servers)}")





#TASK 2

users = [
    {"name": "David", "role": "admin", "active": True},
    {"name": "Grace", "role": "viewer", "active": True},
    {"name": "Ubani", "role": "admin", "active": False},
    {"name": "Ngozi", "active": True},
    {"name": "Joy", "role": "editor", "active": True},
    {"name": "Peter", "role": "admin", "active": True}
]

total_active_users = 0
total_inactive_users = 0
total_admin = 0


#FIRST TASK OF TASK 2
for user in users:
    print(f"{user['name']} account status is active: {user['active']} ")


#SECOND TASK OF TASK 2

for user in users:
    server_user_checker(user)

    if user['active'] == True:
       total_active_users += 1

    else:
        total_inactive_users += 1

    try:
        user['role'] == 'admin'
        total_admin += 1
    except KeyError:
        print(f"{user['name']}: user role not admin")

print(f"Total number of active users {total_active_users}")
print(f"Total number of In-active users {total_inactive_users}")
print(f"Total number of admin users {total_admin}")



























# import math 

# # print(math.sqrt(144))
# # print(math.sqrt(81))

# from math import sqrt, ceil

# from utils import calculate_percentage

# result_new = calculate_percentage(30, 50)

# print(result_new)

# result = sqrt(74)

# print(ceil(result))

# import requests

# # response = requests.get("https://www.hargondigital.com")

# # print("Status code:", response.status_code)
# # print("Website content:")
# # print(response.text[:1000])

# import json

# with open('access_inventory.json', 'r') as file:
#     data = json.load(file)
#     access_records = data['access_records']


# #TASK 2

# for data in access_records:
#     print(f'my name is {data['user']}, my server is {data ['server']} and my role is {data ['role']}')


# #TASK 3

# for status in access_records:
#     if status['active'] == False:
#         print(f'My username is {status ['user']} and my server is {status['server']} my record is {status ['active']}')


# #TASK 4

# admin_access = 0
# write_access = 0
# read_access = 0

# for count in access_records:
#     if count['role'] == 'admin':
#         admin_access += 1
#     elif count['role'] == 'write':
#         write_access += 1
#     elif count['role'] == 'read':
#         read_access += 1
#     else:
#       print('None')

# print(admin_access)
# print(write_access)
# print(read_access)

# #TASK 5

# for access in access_records:
#     if access['role'] == 'admin' and access['active'] == False:
#         print(f'{access ['user']}')

# #TASK 6

# print(f'Total access records: {len(access_records)}')


# total_active_account = 0
# total_inactive_account = 0
# total_admin_account = 0

# for count in access_records:
#     if count['active'] == True:
#         total_active_account += 1
#     if count['active'] == False:
#         total_inactive_account += 1
#     if count['role'] == 'admin':
#          total_admin_account += 1
#     else:
#         print('null')


# print(total_active_account)
# print(total_inactive_account)
# print(total_admin_account)


# servers = [
#     {"name": "web-01", "status": "running", "owner": "David"},
#     {"name": "db-01", "status": "stopped", "owner": "Grace"},
#     {"name": "app-03", "status": "running"}
# ]


# def check_server(server_data):

#     if server_data['status'] =='stopped':
#         print(f'{server_data['name']}: Server is stopped')
#     else:
#         try:
#             server_owner = server_data['owner']
#         except KeyError:
#             print(f'{server_data['name']}: owner is missing')
#         else:
#             print(f'{server_data['name']}: server owner is {server_owner}')


# for server in servers:

#     check_server(server)



# configurations = [
#     {"server": "web-01", "environment": "production", "config": "loaded"},
#     {"server": "db-01", "environment": "testing"},
#     {"server": "app-03", "environment": "production", "config": "missing"},
#     {"server": "cache-01", "environment": "development", "config": "loaded"}
# ]


# def check_configuration(config_data):

#     if config_data['environment'] == 'testing':
#         print(f"{config_data['server']}: Testing environment detected")

#     else:
#         try:
#             config_status = config_data['config']

#         except KeyError:
#             print(f"{config_data['server']}: configuration is missing")

#         else:
#             if config_status == 'loaded':
#                 print(f"{config_data['server']}: Configuration loaded successfully")
#             else:
#                 print(f"{config_data['server']}: configuration is missing")


# for config in configurations:

#     check_configuration(config)

# def check_server(server_data):

#     if server_data['status'] == 'stopped':
#         print('Server is stopped')
#     elif server_data ['status'] == 'running':
#         print(f"{server_data['cpu']}")

#     try:
#         running_cpu = int(server_data['cpu'])

#     except ValueError:
#         print(f'invalid cpu value {running_cpu}')

#     else:
#         if running_cpu >= 80:
#             print('HIGH CPU')
#         else:
#             print('NORMAL CPU')

#             print(check_server(server_data))
      






# def check_cpu(cpu_usage):
#     if cpu_usage >= 80:
#         return 'High'
#     elif   cpu_usage < 80:
#         return 'Normal'


# def check_status(server_status):
#     if server_status == "running":
#         return 'Operational'
#     else:
#         return 'Not Operational'


# high_cpu_servers = []


# for servers in servers:
#     if check_cpu(servers['cpu']) == 'High':
#         high_cpu_servers.append(servers['name'])        
#     stored_cpu_data = check_cpu(servers['cpu'])  
#     stored_status_data = check_status(servers['status'])
#     print(f'{servers['name']}: CPU {stored_cpu_data} | {stored_status_data}') 
   

# print(high_cpu_servers)




# try:
#     cpu_usage = int(input('Enter Server CPU Usage'))

# except ValueError:
#     print('Invalid input. Please enter a number')

# else: 
#     if cpu_usage >= 80:
#         print(f'WARNING: High CPU usage at {cpu_usage}%')
#     else:
#         print(f'CPU Usage is normal at {cpu_usage}%')


#     print('CPU check completed')



# for server in servers_new:
#     if server['status'] == 'stopped':
#         continue
#     print(server)


#     if server['cpu'] >= 95:
#         print(f'CRITICAL: High CPU usage detected = {server['cpu']}')
#         break


# simple server status checker

# #REUSABLE FUNCTIONS
# def status_checker(server_name, server_status):
#     if server_status == 'running':
#         print(f'{server_name} is functional')
#     elif server_status == 'stopped':
#         print(f'{server_name} has been stopped')
#     elif server_status == 'paused':
#         print(f'{server_name} has been paused')
#     elif server_status == 'updating':
#         print(f'{server_name} is currently updating')
#     else:
#         print(f'{server_name} has an unknown status')


# for server in servers_new:
#     status_checker(server['name'], server['status'])



# users = [
#     {"name": "David", "role": "admin", "active": True},
#     {"name": "Grace", "role": "viewer", "active": True},
#     {"name": "Ubani", "role": "admin", "active": False},
#     {"name": "Ngozi", "active": True},
#     {"name": "Joy", "role": "editor", "active": True}
# ]

# def check_user(user_data):

#     if user_data['active'] == False:
#         print(f"{user_data['name']}: Account is inactive")

#     else:
#         try:
#             user_role = user_data['role']
#         except KeyError:
#             print(f"{user_data['name']} User role is missing")
#         else:
#             if user_role == 'admin':
#                 print(f"{user_data['name']}: Admin access granted")
#             else:
#                 print(f"{user_data['name']}: Standard access granted")


# for client_data in users:

#     check_user(client_data)


#exceptions

# resources = [
#     {"name": "web-server-01", "status": "running", "region": "UK"},
#     {"name": "database-01", "status": "stopped", "region": "US"},
#     {"name": "app-server-01", "status": "running"},
#     {"name": "storage-01", "status": "running", "region": "UK"},
#     {"name": "backup-server-01", "status": "maintenance", "region": "EU"}
# ]


# def check_resource(resource_data):
#     if resource_data['status'] == 'stopped':
#         print(f"{resource_data['name']}: Resource is stopped")
#     elif resource_data['status'] == 'maintenance':
#         print(f"{resource_data['name']}: Resource is under maintenance")
#     else:
#         try:
#             resource_region = resource_data['region']
#         except KeyError:
#             print(f"{resource_data['name']}: Region information is missing")
#         else:
#             if resource_region == 'UK':
#                 print(f"{resource_data['name']} Region is in the UK region")
#             else:
#                 print(f"{resource_data['name']}: Resource is in another region")

#         finally:
#             print(f"{resource_data['name']}: Resource check completed")


# for retrieved_resource_data in resources:
#     check_resource(retrieved_resource_data)



