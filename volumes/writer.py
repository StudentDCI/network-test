from datetime import datetime
import os


os.makedirs ("/data", exist_ok=True)
path = "\data\log.txt"


with open(path, "a") as f:
    f.write(f"the file ran at {datetime.utcnow().isoformat()} \n")

print("logged to the file")    

