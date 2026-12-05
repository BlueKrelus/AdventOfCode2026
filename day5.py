#!/usr/bin/env python3

from advent_of_code import AdventOfCode

import math
from pprint import pprint


adc = AdventOfCode(__file__)


class Fancy:
    def __init__(self):
        self.buffer = "0"

    def b_A(self, num: int):
        if self.buffer is "0":
            self.buffer = str(num)
        else:
            self.buffer += str(num)

    def b_A_mult(self, num: int):
        self.buffer = str(int(self.buffer) * num)

    def b_A_div(self, num: int):
        self.buffer = str(math.floor(float(self.buffer) / int(num)))

    def b_A_to_B(self, from_num: int, to_num: int):
        self.buffer = self.buffer.replace(str(from_num), str(to_num))

    def b_oct(self):
        self.buffer = oct(int(self.buffer))[2:]

    def b_bksp(self):
        self.buffer = self.buffer[:-1]
        if len(self.buffer) == 0:
            self.buffer = "0"

    def get_result(self) -> int:
        return int(self.buffer)

    def reset(self):
        self.buffer = "0"

    def press_sequence(self, btn_seq: list) -> int:
        self.reset()
        # print(f"sequence: {btn_seq}")
        for btn in btn_seq:
            # print(list(btn))
            match list(btn):
                case ["[", num, "]"]:
                    self.b_A(num)
                case ["[", "*", num, "]"]:
                    self.b_A_mult(int(num))
                case ["[", "/", num, "]"]:
                    self.b_A_div(num)
                case ["[", num1, "-", ">", num2, "]"]:
                    self.b_A_to_B(num1, num2)
                case ["[", "o", "c", "t", "]"]:
                    self.b_oct()
                case ["[", "b", "k", "s", "p", "]"]:
                    self.b_bksp()
            # print(self.get_result())
        return self.get_result()


def gen_mutate_list(m_list: list()):
    result = list()
    m_list = [""] + m_list
    for a in m_list:
        for b in m_list:
            for c in m_list:
                m = [a, b, c]
                while "" in m:
                    m.remove("")
                if len(m) > 0 and m not in result:
                    result.append(m)
    return result


class Part1:
    def __init__(self):
        self.buttons = list()
        self.fancy = Fancy()
        pass

    def run(self):
        print("Running")
        input = adc.get_input()
        # input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        # input = "[9] [oct] [1->9] [oct]"
        # input = "[1] [6] [/7]"

        self.buttons = input.strip().split(" ")
        print(self.buttons)
        self.fancy.press_sequence(self.buttons)

        m_list = gen_mutate_list(self.buttons)
        # pprint(m_list)
        print(f"Size of all available mutations: {len(m_list)}")

        possible_numbers = dict()

        for btn_seq in m_list:
            # print(btn_seq)
            # if btn_seq[0][2] != ']':
            # continue
            result = self.fancy.press_sequence(btn_seq)
            if result == 0:
                continue
            print("--------")
            print(btn_seq)
            print(result)
            if result not in possible_numbers.keys():
                possible_numbers[result] = btn_seq
            # if result not in possible_numbers.keys():
            #     possible_numbers[result] = list()
            # possible_numbers[result].append(btn_seq)

        pprint(possible_numbers)
        sum = 0
        for k in possible_numbers.keys():
            sum += k

        print(f"Sum of possible numbers: {sum}")


class Part2:
    def __init__(self):
        self.buttons = list()
        self.fancy = Fancy()
        pass

    def run(self):
        print("Running")
        # input = adc.get_input()
        input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        # input = "[9] [oct] [1->9] [oct]"
        # input = "[1] [6] [/7]"

        self.buttons = input.strip().split(" ")
        print(self.buttons)
        self.fancy.press_sequence(self.buttons)

        m_list = gen_mutate_list(self.buttons)
        # pprint(m_list)
        print(f"Size of all available mutations: {len(m_list)}")

        possible_numbers = dict()

        for btn_seq in m_list:
            # print(btn_seq)
            # if btn_seq[0][2] != ']':
            # continue
            result = self.fancy.press_sequence(btn_seq)
            if result == 0:
                continue
            print("--------")
            print(btn_seq)
            print(result)
            if result not in possible_numbers.keys():
                possible_numbers[result] = btn_seq
            # if result not in possible_numbers.keys():
            #     possible_numbers[result] = list()
            # possible_numbers[result].append(btn_seq)

        pprint(possible_numbers)
        sum = 0
        for k in possible_numbers.keys():
            sum += k

        print(f"Sum of possible numbers: {sum}")


if __name__ == "__main__":
    # part1 = Part1()

    # part1.run()

    part2 = Part2()

    part2.run()
