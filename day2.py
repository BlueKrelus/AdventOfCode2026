#!/usr/bin/env python3

from advent_of_code import AdventOfCode

adc = AdventOfCode(__file__)


way_point_map = "roygbv"


class Part1:
    def __init__(self):
        pass

    def travel_from_to(self, w_start: str, w_stop: str) -> int:
        # print("----------")
        a_index = way_point_map.index(w_start)
        b_index = way_point_map.index(w_stop)
        print(f"a:{a_index} to b:{b_index}")
        if a_index == b_index:
            return len(way_point_map)
        if a_index < b_index:
            return b_index - a_index
        if a_index > b_index:
            return (len(way_point_map) - a_index) + b_index
        return -999

    def run(self):
        input = adc.get_input().strip()
        # input = "roygbv"
        # input = "vbgyor"
        # input = "vvvvvv"
        print(input)
        print("Running")
        start_point = "r"
        steps = 0
        for c in input:
            print("--------")
            print(c)
            new_steps = self.travel_from_to(start_point, c)
            print(f"taking {new_steps} steps")
            steps += new_steps
            start_point = c

        print(steps)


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
