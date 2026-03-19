from kipy import KiCad
from kipy.geometry import Vector2, Angle
from kipy import board_types
from kipy.util import units


board = KiCad().get_board()
footprints = board.get_selection(types=[1])
for footprint in footprints:
    
    x = (units.to_mm((footprint.position.x)))
    y = (units.to_mm((footprint.position.y)))

    x = round(x*2)/2
    y = round(y*2)/2

    footprint.position = Vector2.from_xy_mm(x, y)
    
board.update_items(footprints)