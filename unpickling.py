#program to demonstrate unpickling concept in python
import pickle


with open("person.txt","rb") as f:
    p=pickle.load(f)

print("UnPickling completed",p)