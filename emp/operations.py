import json

with open("data/emps.json" , "r") as file:
    emp = json.load(file)

def add_emp(new_Emp):
    # new_Emp = {
    #     "id" :  301, 
    #     "name" : "Varun" ,
    #     "dept" : "Finance" , 
    #     "sal" : 40000 
    # }
    emp.append(new_Emp)

    with open("data/emps.json" ,"w") as f:
        json.dump(emp , f,indent=4)

    return emp

def search(empid):
    for i in range(len(emp)):
        if empid == emp[i]["id"]:
            return emp[i]["id"], emp[i]["name"], emp[i]["dept"], emp[i]["sal"]
       
    return "ID not Found"

def update(empid, nn,nd,ns):
    for i in range(len(emp)):
        if empid == emp[i]["id"]:
            emp[i]["name"] = nn 
            emp[i]["dept"] = nd 
            emp[i]["sal"] = ns

    with open("data/emps.json" ,"w") as f:
        json.dump(emp , f,indent=4)
        return "Updated Successfully"
    return "ID not Found"

def delete(empid):
    for i in range(len(emp)):
        if empid==emp[i]["id"]:
            emp.pop(i)

            with open("data/emps.json" ,"w") as ff:
                json.dump(emp,ff,indent=4)

            return  "Deleted Successfully"

    return "ID not found"