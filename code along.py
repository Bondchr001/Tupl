# player position on a grid (x, y)
player_position = (10,20)
cursor_position = (25,)
empty_tuple = ()
player_position_3d = (10, 20, 30)
# index:              0   1   2    #plural for index is indices

print(f"player position is {player_position}")
print(f"cursor position is {cursor_position}")
print(f"empty tuple is {empty_tuple}")
print(f"3D player position is {player_position_3d}")

print(f"x coordinate of 3D player position is {player_position_3d[0]}")

for index in range(3):
    print(f"{index} is {player_position_3d[index]}")