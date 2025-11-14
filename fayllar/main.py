# #1
# matn=input("Matn kiritinng: ")
# fayl=open("foydalanuvchi","w")
# print(fayl.writelines(matn))

# #2
# fayl=open("foydalanuvchi","r")
# text=fayl.read()
# print(text.upper())

# fayl.close()

# #3
# with open("text.txt","w") as f:
#     f.writelines(["1-qator\n","2-qator\n","3-qator\n","4-qator\n","5-qator\n"])
# with open("text.txt","r") as f:
#     text=f.readlines()
#     print(text)

# #4                                xatoooooooooooo
# with open("text.txt","r") as f:
#     read=f.readlines()
#     bolak=read.split()
#     if bolak>5:
#         print(bolak)

# #5
# with open("text.txt","a+") as f:
#     write=f.write("Salom dunyo\n")
#     read=f.read()
#     print(read)