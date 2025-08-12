import os
import random
with open("words.txt") as f:
    word=f.read().splitlines()
    print(type((word)))
flags=0

def bulk_rename_file(folder_path):
    try:
        for count, file_name in enumerate(os.listdir(folder_path), start=1):
            old_file_path = os.path.join(folder_path, file_name)
            txt = os.path.splitext(file_name)[1]
            random_word = random.choice(word)
            new_file_path = os.path.join(folder_path, f"{random_word}{count}{txt}")

            if old_file_path != new_file_path:
                os.rename(old_file_path, new_file_path)
            else:
                print("same file name")
            flags = 1
    except:
        print("invalid folder path")

    if flags:
        print("completed...")

#Calling  the function.
folder_path = r"C:\Users\rizwa\OneDrive\Desktop\cars"
bulk_rename_file(folder_path)

