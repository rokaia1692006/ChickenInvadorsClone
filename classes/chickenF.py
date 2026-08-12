def wing_f():
    frame_counts = {1: 15, 2: 14, 3: 13, 4: 8}
    frames = []
    for group in sorted(frame_counts):
        for n in range(1, frame_counts[group] + 1):
            frames.append(f"chickenwingsflap/sprite-{group}-{n}")
    return frames

def head_f():
    frames = []
    for n in range(1, 15):
        frames.append(f"chickenheads/sprite-1-{n}")
    return frames

def clothe_f(group):
    frames = []
    for n in range(1, 9):
        frames.append(f"chickenclothe/sprite-{group}-{n}")
    return frames

def random_cloth():
    import random
    return random.randint(1, 6)