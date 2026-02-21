import time
import copy
import random
import os
import keyboard
from colorama import Fore, Style

#settimgs
ghostBlocksOption = True
legacyMode = False
relaxMode = False
blockDelayOg = 1

#default stuff
e = "⬛"
if legacyMode:
    e = f"{Fore.BLACK}{e}{Style.RESET_ALL}"
blockDefaults = ([0,[-1,3],[-1,4],[-1,5],[-1,6]], 
                 [1,[-2,4],[-2,5],[-1,4],[-1,5]], 
                 [2, [-2,4],[-1,3],[-1,4],[-1,5]],
                 [3,[-2,3],[-2,4],[-1,4],[-1,5]],
                 [4,[-2,4],[-2,5],[-1,3],[-1,4]],
                 [5,[-2,5],[-1,5],[-1,4],[-1,3]],
                 [6,[-2,3],[-1,3],[-1,4],[-1,5]])

blockCol = [x for x in "🟦🟨🟪🟥🟩🟧🟫"]
blockDelay = 1 #delay before the block moves down

board = [[e for x in range(0,10)] for x in range(0,20)]
blockRotateState = 0
seeds = [x for x in range(0,7)]
random.shuffle(seeds)
currentBlock = copy.deepcopy(blockDefaults[seeds[0]])
seeds.pop(0)
timer = time.time() #when timer > 0, make it fall by 1 square
ghostBlock = []
def ghost_blockC(gC):
    if not ghostBlocksOption:
        return []
    
    ghost_block = copy.deepcopy(currentBlock)
    collide = False
    while not collide:
        cpGhost = copy.deepcopy(ghost_block)
        for x in range(1,5):
            ghost_block[x][0] += 1
            if ghost_block[x][0] < 0:
                ""
            elif ghost_block[x][0] == 20:
                collide = True
            elif board[ghost_block[x][0]][ghost_block[x][1]] != e:
                collide = True
    ghost_block = cpGhost
    return ghost_block

#function to display everything
def view(t):
    #create display copy
    os.system('cls')
    display = copy.deepcopy(board)

    notVis = True

    for x in currentBlock[1:]:
        if x[0] >= 0:
            notVis = False
            break

    if not notVis:
        for x in ghostBlock[1:]:
            if x[0] >= 0:
                display[x[0]][x[1]] = "🔳"

    for x in currentBlock[1:]:
        if x[0] >= 0:
            display[x[0]][x[1]] = blockCol[currentBlock[0]]
    
    #print everything
    for x in display:
        buffer = "".join(x)
        print(buffer)
    
    #timeout
    time.sleep(t)

def valid(c):
    for x in c:
        if x[0] > 19:
            return False
        if x[1] < 0:
            return False
        if x[1] > 9:
            return False
        if board[x[0]][x[1]] != e:
            if x[0] >= 0:
                return False
    return True

currentBlock = copy.deepcopy(blockDefaults[seeds[0]])
blockRotateState = 0
def collideTrigger():
    for x in globals()["currentBlock"][1:]:
        board[x[0]][x[1]] = blockCol[currentBlock[0]]

    #seeds 
    if len(globals()["seeds"]) == 0:
        globals()["seeds"] = [x for x in range(0,7)]
    random.shuffle(globals()["seeds"])
    globals()["currentBlock"] = copy.deepcopy(blockDefaults[globals()["seeds"][0]])
    globals()["blockRotateState"] = 0
    globals()["seeds"].pop(0)

    globals()["ghostBlock"] = ghost_blockC(globals()["ghostBlock"])

    view(0.5)

    while True:
        found = False
        for x in [19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]:
            c = 0
            for y in range(0,10):
                if board[x][y] != e:
                    c = c + 1
            
            if c == 0:
                break
            elif c == 10:
                if globals()["blockDelayOg"] > 0.1 and relaxMode == False:
                    globals()["blockDelayOg"] = globals()["blockDelayOg"] - (1/100)
                board.pop(x)
                board.reverse()
                board.append([e for x in range(0,10)])
                board.reverse()  
                found = True  

        if not found:
            break                
    
    globals()["ghostBlock"] = ghost_blockC(globals()["ghostBlock"])

while True:
    board = [[e for x in range(0,10)] for x in range(0,20)]
    blockRotateState = 0
    seeds = [x for x in range(0,7)]
    random.shuffle(seeds)
    currentBlock = copy.deepcopy(blockDefaults[seeds[0]])
    seeds.pop(0)
    timer = time.time()
    ghostBlock = ghost_blockC(ghostBlock)

    view(0)
    end = False
    while not end:
        if keyboard.is_pressed("esc"):
            os.system('cls')
            print("Paused")
            input()
            view(0)
        #left-right movement
        if keyboard.is_pressed("right"):
            collide = False
            for x in range(1,5):
                currentBlock[x][1] += 1
                if currentBlock[x][1] > 9:
                    collide = True
                elif board[currentBlock[x][0]][currentBlock[x][1]] != e:
                    if currentBlock[x][0] >= 0:
                        collide = True
            
            if collide:
                for x in range(1,5):
                    currentBlock[x][1] -= 1
            
            ghostBlock = ghost_blockC(ghostBlock)

            view(0.1)

        if keyboard.is_pressed("left"):
            collide = False
            for x in range(1,5):
                currentBlock[x][1] -= 1
                if currentBlock[x][1] < 0:
                    collide = True
                elif board[currentBlock[x][0]][currentBlock[x][1]] != e:
                    if currentBlock[x][0] >= 0:
                        collide = True
            
            if collide:
                for x in range(1,5):
                    currentBlock[x][1] += 1

            ghostBlock = ghost_blockC(ghostBlock)

            view(0.1)

        #rotate
        if keyboard.is_pressed("space"):
            save_state = copy.deepcopy(currentBlock)
            if currentBlock[0] == 0:
                num = ("12","01","10","21")
                sign = (("-++-","++--"),("++--","++--"),("+--+","+--+"),("+--+","--++"))

                for x in range(0,4):
                    currentBlock[x+1][0] += int(f"{sign[x][blockRotateState%2][blockRotateState]}{num[x][blockRotateState%2]}")
                    currentBlock[x+1][1] += int(f"{sign[x][(blockRotateState+1)%2][blockRotateState]}{num[x][(blockRotateState+1)%2]}")
            
            elif currentBlock[0] == 1:
                ""

            elif currentBlock[0] == 2:
                num = ("11","11","00","11")
                sign = (("++--","+--+"),("-++-","++--"),("+--+","+--+"),("+--+","--++"))

                for x in range(0,4):
                    currentBlock[x+1][0] += int(f"{sign[x][0][blockRotateState]}{num[x][0]}")
                    currentBlock[x+1][1] += int(f"{sign[x][1][blockRotateState]}{num[x][1]}")

            elif currentBlock[0] == 3:
                num = ("02","11","00","11")
                sign = (("++--","++--"),("++--","+--+"),("++++","++++"),("+--+","--++"))

                for x in range(0,4):
                    if x == 0:
                        currentBlock[x+1][(blockRotateState+1)%2] += int(f"{sign[x][(blockRotateState+1)%2][blockRotateState]}{num[x][1]}")
                    else:
                        currentBlock[x+1][0] += int(f"{sign[x][0][blockRotateState]}{num[x][0]}")
                        currentBlock[x+1][1] += int(f"{sign[x][1][blockRotateState]}{num[x][1]}")

            elif currentBlock[0] == 4:
                num = ("11","22","11","00")
                sign = (("++--","+--+"),("+--+","+--+"),("-++-","++--"),("++++","++++"))

                for x in range(0,4):
                    if x == 1:
                        currentBlock[x+1][blockRotateState%2] += int(f"{sign[x][blockRotateState%2][blockRotateState]}{num[x][1]}")
                    else:
                        currentBlock[x+1][0] += int(f"{sign[x][0][blockRotateState]}{num[x][0]}")
                        currentBlock[x+1][1] += int(f"{sign[x][1][blockRotateState]}{num[x][1]}")

            elif currentBlock[0] == 5:
                num = ("22","11","00","11")
                sign = (("+--+","+--+"),("+--+","--++"),("++++","++++"),("-++-","++--"))

                for x in range(0,4):
                    if x == 0:
                        currentBlock[x+1][blockRotateState%2] += int(f"{sign[x][blockRotateState%2][blockRotateState]}{num[x][1]}")
                    else:
                        currentBlock[x+1][0] += int(f"{sign[x][0][blockRotateState]}{num[x][0]}")
                        currentBlock[x+1][1] += int(f"{sign[x][1][blockRotateState]}{num[x][1]}")

            elif currentBlock[0] == 6:
                num = ("22","11","00","11")
                sign = (("++--","++--"),("-++-","++--"),("++++","++++"),("+--+","--++"))

                for x in range(0,4):
                    if x == 0:
                        currentBlock[x+1][(blockRotateState+1)%2] += int(f"{sign[x][(blockRotateState+1)%2][blockRotateState]}{num[x][1]}")
                    else:
                        currentBlock[x+1][0] += int(f"{sign[x][0][blockRotateState]}{num[x][0]}")
                        currentBlock[x+1][1] += int(f"{sign[x][1][blockRotateState]}{num[x][1]}")

            if not valid([x for x in currentBlock[1:]]):
                currentBlock = save_state
            else:
                blockRotateState += 1       

            if blockRotateState == 4:
                blockRotateState = 0

            ghostBlock = ghost_blockC(ghostBlock)

            view(0.2)

            
        #quick move down
        if keyboard.is_pressed("down"):
            instaFall = False
            if keyboard.is_pressed("shift"):
                instaFall = True
            if instaFall:
                currentBlock = copy.deepcopy(ghostBlock)
                view(0.1)
                collideTrigger()
            else:
                blockDelay = blockDelayOg/10
        else:
            blockDelay = blockDelayOg

        #moving block down
        if time.time() - timer > blockDelay:
            timer =  time.time()
            collide = False
            for x in range(1,5):
                currentBlock[x][0] += 1
                if currentBlock[x][0] < 0:
                    ""
                elif currentBlock[x][0] == 20:
                    collide = True
                elif board[currentBlock[x][0]][currentBlock[x][1]] != e:
                    collide = True
            
            #new block generation
            if collide:
                for x in range(1,5):
                    currentBlock[x][0] -= 1
                collideTrigger()
                view(0.2)

            else:
                view(0)
        
        #check end state
        for x in range(0,10):
            if board[0][x]!= e:
                end = True
                break
        
    view(1)
    print("Block out!")
    time.sleep(1)
    