print("---- BLOOD DỔN SCREENING SYSTEM -----")
donor_age = int(input("Enter donor's age :"))
donor_weight = float(input("Enter donor's kg"))

# kiểm tra điều kiện , phải dùng and
if donor_age >= 18 and donor_weight >= 50:
    print("Result : eligible . please proceed")
else: 
    print("Result: not eligible")

#and True khi 2 điều đúng
# or True khi 1 trong 2 điều kiện đúng