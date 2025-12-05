#program to demonstrate pickling concept in python
import pickle
person={"name":"abc","age":20,"country":"India"}

with open("person.txt","wb") as f:
    pickle.dump(person,f)

print("Pickling completed")