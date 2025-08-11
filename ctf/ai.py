import math
from time import time
import pymunk
from pymunk import Vec2d
import gameobjects
from collections import defaultdict, deque


# NOTE: use only 'map0' during development!

MIN_ANGLE_DIF = math.radians(3)
PATH_OFFSET = 0.25


def angle_between_vectors(vec1, vec2):
    """ Since Vec2d operates in a cartesian coordinate space we have to
        convert the resulting vector to get the correct angle for our space.
    """
    vec = vec1 - vec2
    vec = vec.perpendicular()
    return vec.angle


def periodic_difference_of_angles(tank_angle, angle_between):
    """ Returns the difference of two angles. """
    return (tank_angle % (2*math.pi)) - (angle_between % (2*math.pi))


class Ai:
    """ A simple ai that finds the shortest path to the target using
    a breadth first search. Also capable of shooting other tanks and or wooden
    boxes. """

    def __init__(self, tank,  game_objects_list,
                tanks_list, space, currentmap):
        self.tank               = tank
        self.game_objects_list  = game_objects_list
        self.tanks_list         = tanks_list
        self.space              = space
        self.currentmap         = currentmap
        self.flag = None
        self.MAX_X = currentmap.width - 1
        self.MAX_Y = currentmap.height - 1
        self.unfair = 1

        self.path = deque()
        self.move_cycle = self.move_cycle_gen()
        self.update_grid_pos()
        self.distance_then = float("inf")

    def update_grid_pos(self):
        """ This should only be called in the beginning,
            or at the end of a move_cycle. """
        self.grid_pos = self.get_tile_of_position(self.tank.body.position)

    def decide(self):
        """ Main decision function that gets called
            on every tick of the game. """
        next(self.move_cycle)
        if self.maybe_shoot():
            return True

    def maybe_shoot(self):
        """ Makes a raycast query in front of the tank. If another tank
            or a wooden box is found, then we shoot.
        """
        x = self.currentmap.width * \
            math.cos(self.tank.body.angle + (math.pi/2))
        y = self.currentmap.width * \
            math.sin(self.tank.body.angle + (math.pi/2))
        x1 = 0.5 * math.cos(self.tank.body.angle + (math.pi/2))
        y1 = 0.5 * math.sin(self.tank.body.angle + (math.pi/2))
        res = self.space.segment_query_first\
            (((self.tank.body.position[0] + x1),
            (self.tank.body.position[1] + y1)), ((self.tank.body.position[0]\
            + x), (self.tank.body.position[1] + y)),
            0, pymunk.ShapeFilter())
        if res != None:
            if hasattr(res, 'shape'):
                if isinstance(res.shape.parent, gameobjects.Tank):
                    # print("tank")
                    return True
                elif isinstance(res.shape.parent, gameobjects.Box):
                    if res.shape.parent.destructable:
                        # print("Wooden Box")
                        return True

    def turn(self, tank_angle, target_angle):
        """ Makes the tank turn from tank angle to target angle. """
        angle_dif = periodic_difference_of_angles(tank_angle, target_angle)
        if (angle_dif + 2*math.pi) % (2 * math.pi) > \
            math.pi and abs(angle_dif) > MIN_ANGLE_DIF:
            self.tank.stop_moving()
            self.tank.turn_right()
        if (angle_dif + 2*math.pi) % (2 * math.pi) < \
            math.pi and abs(angle_dif) > MIN_ANGLE_DIF:
            self.tank.stop_moving()
            self.tank.turn_left()

    def correct_angle(self, angle_tank, angle_goal):
        """ Checks if the angle is correct.
        By checking if the tanks angle compared to the goal angle
        is smaller then the angle diff variable"""
        difference = periodic_difference_of_angles(angle_goal, angle_tank)
        if MIN_ANGLE_DIF >= abs(difference):
            self.tank.stop_turning()
            return True
        else:
            return False

    def correct_position(self, next_coordinate):
        """ Checks if the position is correct.
        By checking that the dist get smaller to the target coord"""
        tank_position = self.tank.body.position
        new_distance = next_coordinate.get_distance(tank_position)
        if self.distance_then >= new_distance:
            self.distance_then = new_distance
            return True
        else:
            self.distance_then = float("inf")
            return False

    def move_cycle_gen(self):
        """ A generator that iteratively goes through all the required steps
            to move to our goal.
        """
        x = PATH_OFFSET * math.cos(self.tank.body.angle + (math.pi/2))
        y = PATH_OFFSET * math.sin(self.tank.body.angle + (math.pi/2))
        while True:
            allow_metal_boxes = False
            path = self.find_shortest_path(allow_metal_boxes)
            if not path:
                allow_metal_boxes = True
                path = self.find_shortest_path(allow_metal_boxes)
                if not path:
                    self.tank.decelerate()
                yield

            if not path:
                yield
                continue

            # Get next coordinate on path
            next_coordinate = path.popleft()
            next_coordinate += Vec2d(0.5, 0.5)
            tank_position = self.tank.body.position
            yield

            tank_angle = self.tank.body.angle  # Angle for tank
            angle_between = angle_between_vectors(tank_position,
                                        next_coordinate)
            difference = periodic_difference_of_angles\
                (tank_angle, angle_between)
            distance_then = tank_position.get_distance(next_coordinate)
            self.turn(tank_angle, angle_between)
            while not self.correct_angle(tank_angle, angle_between):
                tank_angle = self.tank.body.angle
                angle_between = angle_between_vectors \
                    (tank_position, next_coordinate)
                yield

            self.tank.accelerate()
            while self.correct_position((next_coordinate - Vec2d(x, y))):
                yield
            self.update_grid_pos()
            yield

    def find_shortest_path(self, allow_metal_boxes):
        """ A simple Breadth First Search using integer coordinates as our nodes.
            Edges are calculated as we go, using an external function.
        """
        self.update_grid_pos()
        search = {}
        shortest_path = []
        queue = deque()
        visited = set()
        starting_position = self.grid_pos
        target = self.get_target_tile()
        queue.append(starting_position)
        visited.add(starting_position.int_tuple)
        final_pos = ()
        while queue:
            node = Vec2d(queue.popleft())
            if node == target.int_tuple:
                final_pos = node.int_tuple
                while final_pos != self.grid_pos.int_tuple:
                    shortest_path.append(Vec2d(final_pos))
                    final_pos = search[final_pos]
                break
            for neighbor in self.get_tile_neighbors(node, allow_metal_boxes):
                neighbor = neighbor.int_tuple
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
                    search[neighbor] = node.int_tuple
        shortest_path = shortest_path[::-1]
        return deque(shortest_path)

    def get_target_tile(self):
        """ Returns position of the flag if we don't have it. If we do have the flag,
            return the position of our home base.
        """
        if self.tank.flag is not None:
            x, y = self.tank.start_position
        else:
            self.get_flag()  # Ensure that we have initialized it.
            x, y = self.flag.x, self.flag.y
        return Vec2d(int(x), int(y))

    def get_flag(self):
        """ This has to be called to get the flag, since we don't know
            where it is when the Ai object is initialized.
        """
        if self.flag is None:
            # Find the flag in the game objects list
            for obj in self.game_objects_list:
                if isinstance(obj, gameobjects.Flag):
                    self.flag = obj
                    break
        return self.flag

    def get_tile_of_position(self, position_vector):
        """ Converts and returns the float position
            of our tank to an integer position. """
        x, y = position_vector
        return Vec2d(int(x), int(y))

    def get_tile_neighbors(self, coord_vec, allow_metal_boxes):
        """ Returns all bordering grid squares of the input coordinate.
            A bordering square is only considered accessible if it is grass
            or a wooden box.
        """
        # Find the coordinates of the tiles' four neighbors
        neighbors = [(coord_vec + Vec2d(0, 1)),
                        (coord_vec + Vec2d(0, -1)),
                        (coord_vec + Vec2d(1, 0)),
                        (coord_vec + Vec2d(-1, 0))]

        return filter(lambda coord: self.filter_tile_neighbors\
            (coord, allow_metal_boxes), neighbors)

    def filter_tile_neighbors(self, coord, allow_metal_boxes):
        """ Checks the grid surrounding the tanks """
        coord = coord.int_tuple
        if not allow_metal_boxes:
            if coord[1] <= self.MAX_Y and coord[0] <= self.MAX_X and\
                    coord[1] >= 0 and coord[0] >= 0 and \
                    (self.currentmap.boxAt(coord[0], coord[1]) == 0 or
                        self.currentmap.boxAt(coord[0], coord[1]) == 2):
                return True
            return False
        elif allow_metal_boxes:
            if coord[1] <= self.MAX_Y and coord[0] <= self.MAX_X and \
                coord[1] >= 0 and coord[0] >= 0 and \
                (self.currentmap.boxAt(coord[0], coord[1]) == 0 or
                    self.currentmap.boxAt(coord[0], coord[1]) == 2 or
                    self.currentmap.boxAt(coord[0], coord[1]) == 3):
                return True
        return False

SimpleAi = Ai  # Legacy
