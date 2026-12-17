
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




servers_new = [
    {'name': 'web-01', 'status': 'running', 'cpu': 65},
    {'name': 'db-01', 'status': 'stopped', 'cpu': 0},
    {'name': 'app-03', 'status': 'updating', 'cpu': 82},
    {'name': 'web-02', 'status': 'paused', 'cpu': 97},
    {'name': 'cache-01', 'status': 'running', 'cpu': 40}
]



# for server in servers_new:
#     if server['status'] == 'stopped':
#         continue
#     print(server)
        

#     if server['cpu'] >= 95:
#         print(f'CRITICAL: High CPU usage detected = {server['cpu']}')
#         break
  

#simple server status checker

#REUSABLE FUNCTIONS 
def status_checker(server_name, server_status):
    if server_status == 'running':
        print(f'{server_name} is functional')
    elif server_status == 'stopped':
        print(f'{server_name} has been stopped')
    elif server_status == 'paused':
        print(f'{server_name} has been paused')
    elif server_status == 'updating':
        print(f'{server_name} is currently updating')
    else:
        print(f'{server_name} has an unknown status')



for server in servers_new:
    status_checker(server['name'], server['status'])





  