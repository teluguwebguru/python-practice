#first get patient details from patient module and then start treatment
import patient as p

name,pblm=p.getpatientdetails()
print(f"Patient Name: {name}")
print(f"Patient Problem: {pblm}")

print("start treatment")
