import time

print("Starting app: (prints a line for every 2s)", flush= True)

i= 0

try:
    while  True:
        i =i + 1
        print(f"tick {i}", flush=True)
        time.sleep(2)

except KeyboardInterrupt:
    print("Keyboard interrupt, exiting the app")