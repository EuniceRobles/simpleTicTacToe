total = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
index = 0
sym = "X"
win = False

def board():
    print("\n• - • - • - •") 
    for x in total:
        num=0
        print("| ",end="")
        if num%3==0:
            for y in x:
                print(y,end="")
                print(" | ",end="")
            print("\n• - • - • - •") 
        num=++num

def turn(index):
    index= index-1
    index1 = index//3
    index2 = index%3
    if total[index1][index2] == "O" or total[index1][index2] == "X":
        raise sameTileException()
        player = askQ()
    else:        
        total[index1][index2] = sym
    
    return total

def switchPlayer(x):
    if x == "X":
        sym = "O"
    if x == "O":
        sym = "X"
        
    return sym
    
def winning():
    if total[0][0] == total[0][1] and total[0][0] == total[0][2]:
        win = True
    elif total[0][0] == total[1][0] and total[0][0] == total[2][0]:
        win = True
    elif total[0][0] == total[1][1] and total[0][0] == total[2][2]:
        win = True
    elif total[0][1] == total[1][1] and total[0][1] == total[2][1]:
        win = True
    elif total[0][2] == total[1][2] and total[0][2] == total[2][2]:
        win = True
    elif total[0][2] == total[1][1] and total[0][2] == total[2][0]:
        win = True
    elif total[0][2] == total[1][2] and total[0][2] == total[2][2]:
        win = True
    elif total[1][0] == total[1][1] and total[1][0] == total[1][2]:
        win = True
    elif total[2][0] == total[2][1] and total[2][0] == total[2][2]:
        win = True
    else:
        win = False
    
    return win

def askQ():
    player = int(input(f"It's {sym}'s turn. Which tile would do pick? "))
    return player

class sameTileException(Exception):
    """This tile is taken!"""

    
    
print(f"Let's play Tic Tac Toe! It's {sym}'s turn.")
board()
while win == False:
    try:
        player = askQ()
    except ValueError:
        print("Value Error: Please choose between numbers 1-9!")
    except IndexError:
        print("Index Error: Please choose between numbers 1-9!")        
            
    turn(player)
    sym = switchPlayer(sym)
    win = winning()
    board()
sym = switchPlayer(sym)
print(f"Player {sym} won!")

    
    

