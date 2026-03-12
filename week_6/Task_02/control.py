# This function should take it 5 inputs, the distance values from the rover's four sensors and the collision danger
# threshold, and determine the action the rover must take to avoid any collisions.
def choose_action(s1, s2, s3, s4, t):
    if s1 <= t:
        if s2 <= t:
            if s3 <= t:
                if s4 <= t:
                    return 'Trapped'
                else:
                    return 'W'
            elif s4 <= t:
                return 'S'
            else:
                return 'SW'
        elif s3 <= t:
            if s4 <= t:
                return 'E'
            else:
                return 'E or W'
        elif s4 <= t:
            return 'SE'
        else:
            return 'S'
    elif s2 <= t:
        if s3 <= t:
            if s4 <= t:
                return 'N'
            else:
                return 'NW'
        elif s4 <= t:
            return 'N or S'
        else:
            return 'W'
    elif s3 <= t:
        if s4 <= t:
            return 'NE'
        else:
            return 'N'
    elif s4 <= t:
        return 'E'
    else:
        return 'Continue'
s1 = 0.101
s2 = 0.110
s3 = 0.011
s4 = 1.001
t = 0.1
direction = choose_action(s1, s2, s3, s4, t)
print(direction)