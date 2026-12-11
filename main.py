import os

# entry for make.fun revised after reading it back
ENTRY = 'The appliances have unionised: the kettle gives advice, the vacuum holds opinions, and the fridge just filed for custody of the leftovers.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
