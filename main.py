import json
with open ('servers.json') as servers_file:
    data = json.load(servers_file)
server_instances = data["server_instances"]

def get_server_status(server_instances):
    offline_servers = []
    for server in server_instances:
        if server["status"] == "offline":
            offline_servers.append(server["name"])
            print(f"{server['name']} is offline")
        else:
            continue
get_server_status(server_instances)

    
    