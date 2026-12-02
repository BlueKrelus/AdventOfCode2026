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

    def travel_from_to(self, w_start: str, w_stop: str) -> int:
        # print("----------")
        a_index = way_point_map.index(w_start)
        b_index = way_point_map.index(w_stop)
        # print(f"a:{a_index} to b:{b_index}")
        if a_index == b_index:
            return len(way_point_map)
        if a_index < b_index:
            return b_index - a_index
        if a_index > b_index:
            return (len(way_point_map) - a_index) + b_index
        return -999

    def calculate_distance(self, points: str) -> int:
        start_point = "r"
        steps = 0
        for c in points:
            # print("--------")
            # print(c)
            new_steps = self.travel_from_to(start_point, c)
            # print(f"taking {new_steps} steps")
            steps += new_steps
            start_point = c
        return steps

    def rearrang(self, points: str) -> str:
        new_points = ""
        start_point = "r"

        count = len(points) + 1
        while len(points) > 0 and count > 0:
            next_to_add = None
            dist = 0
            for c in points:
                # print(c)
                d = self.travel_from_to(start_point, c)
                if d > dist:
                    dist = d
                    next_to_add = c
            new_points += next_to_add
            start_point = next_to_add
            points = points.replace(next_to_add, "", 1)
            print(new_points)
            count -= 1
            print(f"new_points: {new_points}")
            print(f"points: {points}")

        return new_points

    def run(self):
        input = adc.get_input().strip()
        # input = "vrvbvg"
        # input = "groovyyoyo"
        # input = "roygbvroygbvroygbv"
        print(input)
        print("Running")
        input = self.rearrang(input)
        print(f"New rearanged: {input}")
        print(f"distance: {self.calculate_distance(input)}")


if __name__ == "__main__":
    # part1 = Part1()

    # part1.run()

    part2 = Part2()

    part2.run()
