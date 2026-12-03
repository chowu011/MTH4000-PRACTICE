def square_test(pt, qt):
    allowed_vals = [(0,1), (1,0), (-1,0), (0,-1)]
    x_diff = qt[0]-pt[0]
    y_diff = qt[1]-pt[1]
    difference = (x_diff, y_diff)
    if difference in allowed_vals:
        return True
    return False