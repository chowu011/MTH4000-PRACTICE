def square_test(pt, qt):
    allowed_vals = [(0,1), (1,0), (-1,0), (0,-1)]
    x_diff = qt[0]-pt[0]
    y_diff = qt[1]-pt[1]
    difference = (x_diff, y_diff)
    if difference in allowed_vals:
        return True
    return False

def slp_test(l):
    for i in range(len(l)-1):
        if not square_test(l[i], l[i+1]):
            return False
    return True
