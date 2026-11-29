def get_next_location(matrix):
    prev= curr = None

    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c]==1:
                prev=(r,c)
            if matrix[r][c]==2:
                curr=(r,c)
    dr =curr[0]-prev[0]
    dc =curr[1]-prev[1]

    rows =len(matrix)
    cols=len(matrix[0])
    if curr[0]+ dr<0 or curr[0]+dr >=rows:
        dr=-dr
    if  curr[1] +dr<0 or curr[1] +dc>=cols:
        dc=-dc

    return [curr[0]+ dr,curr[1]+dc]

print(get_next_location([[0,0,0,0], [0,0,0,0], [0,1,2,0], [0,0,0,0]]))
print(get_next_location([[0,0,0,0], [0,0,1,0], [0,2,0,0], [0,0,0,0]]))