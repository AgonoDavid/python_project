import json

with open("server_inventory.json", "r") as file:
    data = json.load(file)
    servers = data["servers"]

# server = {
#     'name': 'app-03',
#     'env': 'production',
#     'cpu': 80,
#     'status': 'running'
# }

# if server['env'] in ['development', 'staging', 'production']:
#     print('production environment available')

# # #OR STATEMENT
# # if server['env'] == 'development' or server['cpu'] >= 80:
# #     print('Attention required')
# # else:
# #     print('No attention required')

# #AND STATEMENT
# # if server['env'] == "production" and server['cpu'] >= 80:
# #     print('Alert on call engineer')

# # else:
# #     print(f'All is good CPU =', server['cpu'], 'is below 80')


# #CONDITIONAL OPERATORS
# # print(server['cpu'] > 70)
# # print(server['cpu'] == 76.5)
# # print(server['cpu'] < 50)
# # print(server['status'] == 'running')

# # print(server['env'] != "development")

# # if server['cpu'] >= 90:
# #     print('CRITICAL')

# # elif server['cpu'] >= 70:
# #     print('WARNING')

# # else:
# #     print('OK')


# # environments = ['development', 'staging', 'production']

# # print('staging' in environments)
# # print('testing' in environments)

# TASK 2

# print(f"my server name is", servers[0]["name"])

# print(f"my environment is", servers[2]["env"])

# print(f"my cpu usage is ", servers[4]["cpu"])

# Total_servers = len(servers)

# Fourt_server_owner = servers[3]["owner"]

# print(Total_servers)

# print(Fourt_server_owner)


# # TASK 3

# # You made a mistake here with this particular question you asked me to assign a figure to data [0] and then you asked me to set the condition
# servers[0]["cpu"] = 95

# print(servers[0]["cpu"])

# servers[2]["env"] = "production"

# print(servers[2]["env"])

# servers[3]["status"] = "running"

# print(servers[3]["status"])

# # TASK 4

# if servers[0]["cpu"] >= 90:
#     print(f"This is CRITICAL, the current cpu usage is greater than", servers[0]["cpu"])
# elif servers[0]["cpu"] >= 70:
#     print(f"This is a WARNING, the current cpu usage is", servers[0]["cpu"])
# else:
#     print(f"CPU usage is OK", servers[0]["cpu"])


# # TASK 5
# if servers[1]["env"] == "production" and servers[1]["cpu"] > 80:
#     print("Alert the on call engineer")
# else:
#     print("No immediate alert required")


# # TASK 6
# if servers[3]["status"] == "stopped" or servers[3]["cpu"] >= 80:
#     print("Attention required")
# else:
#     print("server operating normally")

# # TASK 7
# approved_environments = ["development", "staging", "production"]

# if servers[4]["env"] in approved_environments:
#     print(f"Yes server 5", servers[4]["env"], "is present")
# else:
#     print("Its not available")

# # TASK 8

# print(servers[0].get("owner", "owner not assigned"))


##############################################################################

# NORMAL LOOP
# for server in servers:
#     if server["cpu"] >= 90:
#         print(f"CRITICAL", server["name"], "CPU Usage is", server["cpu"])
#     elif server["cpu"] >= 70:
#         print(f"WARNING", server["name"], "CPU Usage is", server["cpu"])
#     else:
#         print(f"OK", server["name"], "CPU Usage is", server["cpu"])


# COUNTING LOOP FOR LOOP
# running_servers = 0

# for server in servers:
#     if server['status'] == 'running':
#         running_servers = running_servers + 1

#         print(f"Running servers",{running_servers})


# stopped_servers = 0

# for server in servers:
#     if server['status'] == 'stopped':
#         stopped_servers = stopped_servers + 1


# print(f'Stopped servers: {stopped_servers}')

# running_servers = 0
# stopped_servers = 0

# for server in servers:
#     if server["status"] == "running":
#         running_servers = running_servers + 1
#     elif server["status"] == "stopped":
#         stopped_servers = stopped_servers + 1


# print(f"Running servers: {running_servers}")
# print(f"Stopped servers: {stopped_servers}")


# WHILE LOOP
checking_server = 1

while checking_server <=5:
    print(f'Checking Sever {checking_server}')
    checking_server = checking_server + 1

print('All checks completed')

# TASK

#TASK 1
for server in servers:
    print(f'server {server['name']}, environment: {server['env']}, CPU: {server['cpu']}, status: {server['status']}')


#TASK 2
for server in servers:
    if server['cpu'] >= 90:
        print(f'CRITICAL: {server['name']}')
    elif server['cpu'] >= 70:
        print(f'WARNING: {server['name']} ')
    else:
        print(f'OK: {server['name']}')


#TASK 3
running_server = 0
stopped_server = 0

for server in servers:
    if server['status'] == 'running':
        running_server += 1
    elif server['status'] == 'stopped':
        stopped_server += 1

print(f'Running servers: {running_server}')
print(f'Stopped servers: {stopped_server}')



#TASK 4 

approved_environments = ['development', 'staging', 'production', 'testing', 'blocked']

for server in servers:
    if server['env'] not in approved_environments:
        print(f"Unrecognised environment: {server['env']}")
    else:
        print(f"Approved environment: {server['env']}")


#TASK 5

performing_checks = 1

while performing_checks <= 5:
    print(f'Performing check {performing_checks}')
    performing_checks += 1

print('All checks completed')