#DICTIONARY
d = {"Name":"Tan","Age": 22,"City":"London"}
#ACCESSING
print(d["Age"])
print(d["City"])
#UPDATE
d["Name"]="Tom"
print(d)
#ADD
d["Job"]="Engineer"
d["Experience"]=2
print(d)
#REMOVE
del d["Experience"]
print(d)
#CLEAR
d.clear()
print(d)
#COPY
a={"name":"Guido","age":65,"city":"Paris"}
b=a.copy()
print(b)
#GET
b.get('name')
print(b.get('name'))
#ITEMS
print(b.items( ))
#KEYS
print(b.keys())
#VALUES
print(b.values())
#POP
print(b.pop('city'))
#POPITEM
print(b.popitem())