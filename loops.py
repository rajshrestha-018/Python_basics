#WHILE LOOP

# i=1
# while i<=5:
#     print(i * '#')
#     i+=1
# i=5

# while i>0:
#     print(i * '#')
#     i-=1

# --------------------------------------
#FOR LOOP

#1 to 20 
# for i in range(1,21):
#     print(i)

#1 to 20 => even

# for i in range(1,21):
#     if i%2==0:
#         print(i)
 
# for i in range(2,21,2): # start, stop, step
#     print(i)

#----------------------------------------
#BREAK AND CONTINUE

# for i in range(1,31):
#        if(i==21):
#           continue
#        if(i%3==0):
#           print(i) 

for i in range(1,51):
       if(i==30):
          break
       if(i%5==0):
          print(i) 