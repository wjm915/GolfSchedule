#!/usr/bin/python

import sys

# Global Data Structurer

set = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

map = [[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],
       [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]]


def showMap():
    for r in range(1,17):
        for c in range(1,17):
            if map[r][c] == 0:
                print(".", end=' ')                
            else:
                print(map[r][c], end=' ')
        print("")
        
    print("\n");
    return


def showMap2():
    for r in range(1,17):
        for c in range(1,17):
            match map[r][c]:
                case 0:
                    print(".", end=' ')                
                case 9:
                    print("\\", end=' ')                
                case _:
                    print(map[r][c], end=' ')
        print("")
        
    print("\n");
    return


def zeroMap():
    for r in range(1,17):
        for c in range(1,17):
            map[r][c] = 0;

    for r in range(1,17):
        map[r][r] = 9
        
    return


def showSet():
    print("Set: ", end=' ')
    for c in range(1,17):
        print(set[c], end=' ')

    print("\n");
    return


def showGroup(group):
    print("group: ", end=' ')
    for c in group:
        print(c, end=' ')

    print("\n");
    return


def zeroSet():
    for c in range(1,17):
        set[c] = 0;

    return


def checkMap(item, group):
    #showGroup(group)
    for r in group:
        if item > 0 and r > 0:
            if item != r:
                #print("r:", r, "item:", item, "map:", map[r][item])
                if map[r][item] != 0:
                    #print("False")
                    return False
                
    #print("True")
    return True


def updateMap(group, gIndex):
    for r in group:
        for c in group:
            if c != r:
                map[r][c] = gIndex
                
    return


def showGroupings(set):
    groupIndices = [1,2,3,4]
    print("** Groupings:", end=' ')
    for gIndex in groupIndices:
        i = 1
        while i<17:
            if set[i] == gIndex:
                print(i, end=' ')
            i = i + 1
        print('|', end=' ')
    print()
    return
        


#------- Main -------------
# Initialize the main data structures

# Create a four set of four: [(1,2,3,4),(5,6,7,8),(9,10,11,12),(13,14,15,16)]
# Let' write the algorithm
# 1. reset the set[] & map[] arrays to all zeros
zeroMap()

for s in [1,2,3,4,5]:
    zeroSet()
    #showSet()
    groupIndices = [1,2,3,4]
    for gIndex in groupIndices:
        #print("Set:", s, "Group: ", gIndex)
        group = [0,0,0,0,0]

        #find empty slot in set matrix
        #print("Top")
        count = 0
        i = 1
        while (i < 17 and count < 4):
            #print("i:", i, "count:", count)
            if set[i] == 0:
                if checkMap(i, group):
                    group[count] = i
                    updateMap(group, gIndex)
                    set[i] = gIndex
                    count = count + 1
                    #print("  *** Setting count ***")
                else:
                    group[count] = 0
            i = i + 1
        # End while i loop
            
    #showMap()
    #showSet()
    showGroupings(set)

#showMap()
sys.exit()
    # End for count loop
    
