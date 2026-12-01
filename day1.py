#!/usr/bin/env python3

from advent_of_code import AdventOfCode
from pprint import pprint

adc = AdventOfCode(__file__)


class Part1:
    def __init__(self):
        pass
        self.storage = dict()

    def parse_and_add(self, line: str):
        if len(line) < 1:
            return
        if line not in self.storage.keys():
            self.storage[line] = 0
        self.storage[line] += 1

    def key_func(self, n):
        pprint(n)
        return n[1]

    def run(self):
        # input = adc.get_input(tag="test")
        input = adc.get_input()
        print(input)
        print("Running")
        for line in input.split("\n"):
            self.parse_and_add(line.strip())
        pprint(self.storage)

        sorted_list = sorted(self.storage.items(), key=self.key_func)

        top_3 = sorted_list[-3:]

        pprint(top_3)

        mult = 1
        for n in top_3:
            mult = mult * int(n[0])
            print(mult)

        print(mult)


class Part2:
    def __init__(self):
        pass
        self.storage = dict()

    def parse_and_add(self, line: str):
        if len(line) < 1:
            return
        if line not in self.storage.keys():
            self.storage[line] = 0
        self.storage[line] += 1

    def key_func(self, n):
        pprint(n)
        return n[1]

    def run(self):
        # input = adc.get_input(tag="test")
        input = adc.get_input()
        print(input)
        print("Running")
        for line in input.split("\n"):
            self.parse_and_add(line.strip())
        pprint(self.storage)

        sorted_list = sorted(self.storage.items(), key=self.key_func)

        bottom_3 = sorted_list[:3]

        pprint(bottom_3)

        mult = 1
        for n in bottom_3:
            mult = mult * int(n[0])
            print(mult)

        print(mult)

if __name__ == "__main__":
    part1 = Part1()

    part1.run()

    part2 = Part2()

    part2.run()
