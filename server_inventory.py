# # # server_name = 'web-01'
# # # port = 8080
# # # cpu_usage = 72.5

# # # print(f'server_name: {server_name}')
# # # print(f'Port:{port}')
# # # print(f'CPU usage:{cpu_usage}')


# # servers = ['cache-03', 'db-02', 'app-01 ']

# # servers.sort()

# # print(servers)



# # sort_servers = ['web-02', 'api-01', 'db-03', 'app-02']

# # sort_servers.sort()

# # print(sort_servers)


# # server_list = ['web-03', 'api-02', 'db-01']

# # server_list.insert(3,'app-01')

# # server_list.remove('web-03')

# # server_list.sort()

# # print(server_list)
# # print(len(server_list))

# # server = {
# #     'name': 'web-02',
# #     'env' : 'development',
# #     'cpu': 43.8
# # }

# # server['status'] = 'running'

# # server['cpu'] = 82.3

# # server['owner'] = 'David'

# # print(server.get('owner', 'not assigned'))

# # server['owner'] = 'Grace'

# # print(server.get('owner', 'not assigned'))

# # print(server)

# # server = {
# #     'name': 'web-02',
# #     'env' : 'development',
# #     'cpu': 43.8
# # }

# # server['owner'] = 'Grace'

# # print(server.keys())
# # print('owner' in server)
# # print('location' in server)

# server = [
#     {
#         'name': 'web-01',
#         'env': 'prod',
#         'cpu': 72.5,
#         'status': 'running',
#         'owner': 'David'
#     },
#     {
#         'name': 'db-01',
#         'env': 'prod',
#         'cpu': 41.0,
#         'status': 'running',
#         'owner': 'Grace'
#     },
#     {
#         'name': 'web-02',
#         'env': 'dev',
#         'cpu': 12.3,
#         'status': 'running',
#     },
#     {
#         'name': 'app-01',
#         'env': 'prod',
#         'cpu': 86.4,
#         'status': 'running',
#     }, 
#     {
#         'name': 'backup-01',
#         'env': 'staging',
#         'cpu': 22.0,
#         'status': 'stopped',
#         'owner': 'joseph'
#     }
# ]



# print(len(server))

# print(f'This is the name of the first server - ',server[0]['name'])

# print(f'This is the environment of the third server - ', server[2]['env'])

# print('owner' in server[0])

# print('owner' in server[1])


# server[1]['owner'] = 'Esther'

# server [3]['owner'] = 'Ubani'

# server [3] ['cpu'] = 91.2

# server [4] ['status'] = 'running'

# print(server)

# print(server[0])

# print(server[0])

# print(server[0].keys(('owner', 'unassigned')))

