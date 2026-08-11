import json
import urllib.request
import sys

username = sys.argv[1]
url = "https://api.github.com/users/"+username+"/events"
response = urllib.request.urlopen(url)
raw_data = response.read().decode()
events = json.loads(raw_data)



for event in events:
    if(event["type"]=="PushEvent"):
        print (f'Pushed commits to {event["repo"]["name"]} at {event["created_at"]}')
    elif(event["type"]=="CreateEvent"):
        if(event["payload"]["ref_type"]=="repository"):
            print(f'Created new repository {event["repo"]["name"]}')
        elif(event["payload"]["ref_type"]=="branch"):
            print(f'Created branch {event["payload"]["ref"]} in {event["repo"]["name"]} at {event["created_at"]}')
        elif(event["payload"]["ref_type"]=="tag"):
            print(f'Created tag {event["payload"]["ref"]} in {event["repo"]["name"]} at {event["created_at"]}')
    elif(event["type"]=="WatchEvent"):
        print(f'Starred {event["repo"]["name"]} at {event["created_at"]}')
    elif(event["type"]=="IssuesEvent"):
        print(f'{event["payload"]["action"]} issue #{event["payload"]["issue"]["number"]} in {event["repo"]["name"]} at {event["created_at"]}')