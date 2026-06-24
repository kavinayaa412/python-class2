data=[{"name":"kavi",
"email":"kavi@gmail.com",
"marks":[99,98,99,100,100]},
    
    {"name":"reethika",
    "email":"reethika@gmail.com",
    "marks":[99,98,99,90,100]},

    {"name":"pavithra",
    "email":"pavithra@gmail.com",
    "marks":[99,98,99,80,100]}]

for student in data:
    total=0
    for marks in student["marks"]:
        total+=marks
    print(f"{student['name']}: {total}")