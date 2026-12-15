servers = [
    {
        'name': 'api-01',
        'env': 'production',
        'cpu': 68.5,
        'status': 'running',
        'owner': 'Michael'
    },
    {
        'name': 'db-02',
        'env': 'production',
        'cpu': 45.2,
        'status': 'running',
        'owner': 'Sarah'
    },
    {
        'name': 'web-03',
        'env': 'development',
        'cpu': 23.4,
        'status': 'stopped'
    },
    {
        'name': 'app-02',
        'env': 'staging',
        'cpu': 88.7,
        'status': 'running'
    },
    {
        'name': 'backup-02',
        'env': 'production',
        'cpu': 15.6,
        'status': 'stopped',
        'owner': 'Daniel'
    }
]

# task 4 - 6
servers[2]['owner'] = 'Rebecca'

servers[3]['owner'] = 'James'

servers[3]['cpu'] = 74.5

servers[4]['status'] = 'running'

print(f'My database name is - ', servers[4])

print(f'Here are my key details - ', servers[4].keys())

print(f'Here are my key and value pairs', servers[4].items())

print(servers[4].get('owner', 'unassigned'))

print(servers[4].get('location', 'key_unavailable'))



# print(servers[3].items())

# print(servers[3].keys())

# print(servers[2])

# print(len(servers))

# print(servers)

# task 1 - 3

# print(len(servers))

# print(servers[1]['name'])

# print(servers[3]['cpu'])

# print('owner' in servers[0])

# print('owner' in servers[2])

# print(servers[2].get('owner', 'unassigned'))

# print(servers[3].get('owner', 'unassigned'))
