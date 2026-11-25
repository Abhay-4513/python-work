with open("CHAPTER 9/PRACTICE SET/log.txt") as f:
    content1 = f.read()

with open("CHAPTER 9/PRACTICE SET/poem.txt") as f:
    content2 = f.read()

if content1 == content2:
    print("The files are identical.")
else:
    print("The files are different.")






# with open("this_copy.txt") as f:
#     content1 = f.read()

# with open("this.txt") as f:
#     content2 = f.read()

# if content1 == content2:
#     print("The files are identical.")
# else:
#     print("The files are different.")
