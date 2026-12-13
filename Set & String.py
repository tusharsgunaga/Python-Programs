s = "programming is fun and programming is interesting"
l = s.lower()
spl = l.split()
sets = set(spl)
print("The set is: ", sets)
if "programming" in sets:
    print("programming is present in the set")
print("Total unique words: ", len(sets))