#!/usr/bin/env python3

from advent_of_code import AdventOfCode

from util.grid import Grid

from pprint import pprint

adc = AdventOfCode(__file__)


class Part1:
    def __init__(self):
        self.grid = Grid()
        self.square_list = set()
        pass

    def is_square(self, x, y, l):
        # print("----")
        try:
            return all(
                [
                    self.grid.get(x, y) == "#",
                    self.grid.get(x + l, y) == "#",
                    self.grid.get(x, y + l) == "#",
                    self.grid.get(x + l, y + l) == "#",
                ]
            )
        except:
            return False

    def look_for_square(self, x, y):
        for l in range(1,self.grid.width):
            # print(l)
            if self.is_square(x, y, l):
                print("yay")
                self.square_list.add(f"x: {x}, y: {y}, l:{l}")
        pass

    def run(self):
        input = adc.get_input()
        # input = adc.get_input(tag="test")
        # print(input)
        print("Running")
        self.grid.load(input)
        self.grid.print()

        for x in range(self.grid.width):
            for y in range(self.grid.height):
                # print(self.grid.get(x, y))
                self.look_for_square(x, y)
        pprint(self.square_list)
        print(f"Number of squares: {len(self.square_list)}")


class Part2:
    def __init__(self):
        pass

    def run(self):
        input = adc.get_input(tag="part2")
        print(input)
        print("Running")


if __name__ == "__main__":
    part1 = Part1()

    part1.run()

    # part2 = Part2()

    # part2.run()
