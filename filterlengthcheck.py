#   words greater than length 3
skills=["Python","Java","C","C++","PHP","JavaScript","GO","RUBY"]

print(list(filter(lambda s:len(s)>3,skills)))
