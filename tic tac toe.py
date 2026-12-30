grid=[]
Current_player="X"
for i in range(3):
#grid creating
     row=["-"]*3
     #print(" ".join(row))
     grid.append(row)
#printing grid
def sand_witch():
 for i in grid:
     print("|".join(i))

sand_witch()
#print(" ".join(i))

print(("It's {}'s turn".format(Current_player)))

row=int(input("What row do you want to choose?:(0-2):"))
col=int(input("What col do you want to choose?:(0-2):"))
grid[row][col]=Current_player
sand_witch()
current_player="O"
