import json
with open("data/emps.json" ,"r") as f:
    emp = json.load(f) 

def validate_id(empid):
    return isinstance(empid ,int) and not isinstance(empid,bool) and empid > 0

def validate_name(empname):
    return isinstance(emp ,str) and len(empname.strip()) > 0 

def validate_dept(empdept):
    return isinstance(empdept ,str) and len(empdept.strip()) > 0

def validate_sal(empsal):
    return isinstance(empsal,(int,float)) and not isinstance(empsal,None) and empsal > 0
