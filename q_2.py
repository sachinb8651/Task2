

value=[]
while True:
    user_input=input("Enter a value: ")
    value.append(user_input)
    ask=input("You want to add more element ?(Y/N):").lower()
    if ask !='y':
        break
typvalue=[]
for i in value:
    val = i.strip()
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        val =val[1:-1]
    if val.lower()=="true":
        datatype="boolean"
        converted =True
    elif val.lower() =="false":
        datatype="boolean"
        converted=False
    else:
        try:
            converted=int(val)
            datatype="int"
        except ValueError:
            try:
                converted=float(val)
                datatype="float"
            except ValueError:
                converted = val
                datatype ="string"

    typvalue.append((i,datatype,converted))
print()
print("Summary Table---\n")

for i,datatype,converted in typvalue:
    print(f"values:{i} ||  infered_type : {datatype} || converted_value: {converted}")


