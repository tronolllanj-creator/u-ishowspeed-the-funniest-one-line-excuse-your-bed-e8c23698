# Bed's excuse: weighted blanket legal drama traps owner
import os

LINE = "Your weighted blanket filed a restraining order against your ankles after last Tuesday's 3 AM kick — I'm legally bound to detain you."

output_dir = "/output"
file_path = output_dir + os.sep + "entry.txt"

os.makedirs(output_dir, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
