#!/usr/bin/env python3

from advent_of_code import AdventOfCode
from enum import Enum
from pprint import pprint

adc = AdventOfCode(__file__)


class Cord:
    class Type(Enum):
        ABS = 1
        REL = 2
        BET = 3

    def __init__(self, cord_string):
        self.cord_string = cord_string

        # print(self.cord_string.split(" "))
        # if the cord_string contains 'at' then we can process it directly
        match cord_string.split(" "):
            case [key, "is", "at", pos_string]:
                self.key = key
                self.x_pos = int(pos_string.split(",")[0])
                self.y_pos = int(pos_string.split(",")[1])
                self.type = self.Type.ABS
                self.done = True
            case [key, "is", pos_string, "from", from_key]:
                self.key = key
                self.x_pos = int(pos_string.split(",")[0])
                self.y_pos = int(pos_string.split(",")[1])
                self.from_key = from_key
                self.type = self.Type.REL
                self.done = False
            case [key, "is", "between", key_A, "and", key_B]:
                self.key = key
                self.key_a = key_A
                self.key_b = key_B
                self.type = self.Type.BET
                self.done = False

        # print(self)

    def __str__(self):
        match self.type:
            case self.Type.ABS:
                return f"{self.key}, done: {self.done}, {self.type}, x: {self.x_pos} y: {self.y_pos}"
            case self.Type.REL:
                return f"{self.key}, done: {self.done}, {self.type}, rel x: {self.x_pos} rel y: {self.y_pos} from {self.from_key}"
            case self.Type.BET:
                return f"{self.key}, done: {self.done}, {self.type}, between {self.key_a} and {self.key_b}"

    def __repr__(self):
        return str(self)


cord_dict = dict()


def compile_cord(cord):
    cur = cord_dict[cord]
    if cur.done is True:
        print(f"{cord} is DONE")
        return
    match cur.type:
        case Cord.Type.ABS:
            print(cur)
            return
        case Cord.Type.REL:
            print(cur)
            from_cord = cord_dict[cur.from_key]
            print(from_cord)
            if from_cord.done is not True:
                compile_cord(from_cord.key)
            cur.type = Cord.Type.ABS
            cur.x_pos = from_cord.x_pos + cur.x_pos
            cur.y_pos = from_cord.y_pos + cur.y_pos
            cur.done = True
            return
        case cur.Type.BET:
            print(cur)
            cord_a = cord_dict[cur.key_a]
            if cord_a.done is not True:
                compile_cord(cord_a.key)
            cord_b = cord_dict[cur.key_b]
            if cord_b.done is not True:
                compile_cord(cord_b.key)

            min_x_pos = min([cord_a.x_pos, cord_b.x_pos])
            max_x_pos = max([cord_a.x_pos, cord_b.x_pos])

            min_y_pos = min([cord_a.y_pos, cord_b.y_pos])
            max_y_pos = max([cord_a.y_pos, cord_b.y_pos])

            cur.type = Cord.Type.ABS
            cur.x_pos = min_x_pos + int((max_x_pos - min_x_pos) / 2)
            cur.y_pos = min_y_pos + int((max_y_pos - min_y_pos) / 2)
            cur.done = True

            return

            return f"{self.key}, done: {self.done}, {self.type}, rel x: {self.x_pos} rel y: {self.y_pos} from {self.from_key}"

    # def __str__(self):


class Part1:
    def __init__(self):
        pass
        # cord_dict = dict()

    def run(self):
        # input = adc.get_input(tag="test")
        input = adc.get_input()
        # print(input)
        print("Running")
        for c in input.strip().split("\n"):
            # print(c)
            cord = Cord(c)
            cord_dict[cord.key] = cord

        print("Hunt begin")
        shovel = cord_dict["SHOVEL"]
        # print(shovel)
        if shovel.done is not True:
            compile_cord("SHOVEL")

        print(shovel)
        print(f"{shovel.x_pos},{shovel.y_pos}")

        # pprint(cord_dict)


class Part2:
    def __init__(self):
        pass

    def run(self):
        input = adc.get_input()
        print(input)
        print("Running")


if __name__ == "__main__":
    part1 = Part1()

    part1.run()

    # part2 = Part2()

    # part2.run()
