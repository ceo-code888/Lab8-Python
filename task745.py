import os
files = [item for item in os.listdir(".") if os.path.isfile(item)]
print(files)