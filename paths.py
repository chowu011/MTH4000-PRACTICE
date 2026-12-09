import math

# Section 1: Square Grid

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

def up(l):
    last_val = l[-1]
    new_point = (last_val[0], (last_val[1]+1))
    l.append(new_point)

def down(l):
    last_val = l[-1]
    new_point = (last_val[0], (last_val[1]-1))
    l.append(new_point)

def right(l):
    last_val = l[-1]
    new_point = (last_val[0]+1, (last_val[1]))
    l.append(new_point)

def left(l):
    last_val = l[-1]
    new_point = (last_val[0]-1, (last_val[1]))
    l.append(new_point)


# Section 2: Triangular Grid

# Integer Verifier: Checks input belongs to Z.
def valid_input(pt):
    return isinstance(pt[0], int) and isinstance(pt[1], int)
    


def triangle_test(pt, qt):
    allowed_vals_triangle = [(2,0), (-2,0), (1,1), (-1,1), (1,-1), (-1,-1)]
    if not (valid_input(pt) and valid_input(qt)):
        return False
    d1 = pt[0]-pt[1]
    d2 = qt[0]-qt[1]
    if d1 % 2 != 0 or d2 % 2 != 0:
        return False
    x_diff = qt[0]-pt[0]
    y_diff = qt[1]-pt[1]
    difference = (x_diff, y_diff)
    return difference in allowed_vals_triangle

def tlp_test(l):
    for i in range(len(l)-1):
        if not triangle_test(l[i], l[i+1]):
            return False
    return True

def up_right(l):
    last_val = l[-1]
    new_point = (last_val[0]+1, (last_val[1]+1))
    l.append(new_point)

def up_left(l):
    last_val = l[-1]
    new_point = (last_val[0]-1, (last_val[1]+1))
    l.append(new_point)

def down_right(l):
    last_val = l[-1]
    new_point = (last_val[0]+1, (last_val[1]-1))
    l.append(new_point)

def down_left(l):
    last_val = l[-1]
    new_point = (last_val[0]-1, (last_val[1]-1))
    l.append(new_point)

def coordinate_scaler(l):
    new_l = []
    for pt in l:
        new_c = (pt[0], pt[1] * math.sqrt(3))
        new_l.append(new_c)
    return new_l

# Section 3 - Hexagonal Lattice Paths

def hexagon_test(pt, qt):
    allowed_r = [2,4]
    allowed_A = ((2,0), (-1,1), (-1,-1))
    allowed_B = ((-2,0), (1,1), (1,-1))
    if not (valid_input(pt) and valid_input(qt)):
        return False
    r1 = (pt[0]-3*pt[1]) % 6
    r2 = (qt[0]-3*qt[1]) % 6
    if r1 not in allowed_r or r2 not in allowed_r:
        return False
    x_diff = (qt[0]-pt[0])
    y_diff = (qt[1]-pt[1])
    difference = (x_diff, y_diff)
    if r1 == 2:
        return difference in allowed_A
    else:
        return difference in allowed_B

def hlp_test(l):
    for i in range(len(l)-1):
        if not hexagon_test(l[i], l[i+1]):
            return False
    return True

# Section 4: String Encodings

def string_encoder(l):
    directions = {
        (2,0): "r",
        (-2,0): "l",
        (1,1): "ur",
        (-1,1): "ul",
        (1,-1): "dr",
        (-1,-1): "dl"
    }
    string_path = []
    for i in range(len(l)-1):
        x_diff = l[i+1][0]-l[i][0]
        y_diff = l[i+1][1]-l[i][1]
        difference = (x_diff, y_diff)
        label = directions[difference]
        string_path.append(label)

    final = " ".join(string_path)

    return final

# Section 4:  decoder

def string_decoder(s, *, origin=(0,0)):
    reverse_directions = {
        "r": (2,0),
        "l": (-2,0),
        "ur": (1,1),
        "ul": (-1,1),
        "dr": (1,-1),
        "dl": (-1,-1)
    }
    labels = s.split()
    path = [origin]
    for label in labels:
        displacement = reverse_directions[label]
        current_p = path[-1]
        new_x = current_p[0] + displacement[0]          
        new_y = current_p[1] + displacement[1]
        new_p = (new_x, new_y)
        path.append(new_p)

    return path

# Section 5: Self Avoiding Walks

def saw_test(l):
    nums = set(l)
    return (len(l) == len(nums))


def saw_sum(l, m):
    if not (saw_test(l) and saw_test(m)): 
        return False
    if not l or not m:
        return False
    if l[-1] != m[0]: # what if either argument is an empty list? 
        return False
    combined_p = l + m[1:] 
    if not saw_test(combined_p):
        return False
    return combined_p
