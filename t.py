words = "Hello Hi Bye Goodbye List Array".split()
dict = {}

for i in range(0, len(words), 2):
    dict[words[i]] = words[i + 1]

print(dict)

def sino(dict, key) -> str:
    for k, v in dict.items():
        print(k, v)
        if v == key:
            return k
        

print (sino(dict, 'Array'))