import math
import re
from itertools import product

class Microwave:
  value = 0
  maxed_out = False

  def __str__(self):
    return str(self.value)
  
  def __update__(self, value):
    if len(str(value)) <= 4:
      self.value = value
    else:
      self.maxed_out = True
  
  def number(self, inp: int):
    answer = self.value
    if self.value != 0:
      answer *= 10
    answer += inp
    self.__update__(answer)

  def multiply(self, inp: int):
    answer = self.value * inp
    self.__update__(answer)

  def divide(self, inp: int):
    answer = math.floor(self.value / inp)
    self.__update__(answer)

  def replace(self, inp: tuple[int, int]):
    answer = int(str(self.value).replace(str(inp[0]), str(inp[1])))
    self.__update__(answer)

  def oct(self, _):
    answer = int(format(self.value, "o"))
    self.__update__(answer)

  def bksp(self, _):
    answer = math.floor(self.value / 10)
    self.__update__(answer)

def classify(instruction_raw):
  instruction = re.sub(r"\[|\]", "", instruction_raw)

  if "*" in instruction:
    _, op = instruction.split("*")
    return ("multiply", int(op))
  elif "/" in instruction:
    _, op = instruction.split("/")
    return ("divide", int(op))
  elif "->" in instruction:
    a, b = instruction.split("->")
    return ("replace", (int(a), int(b)))
  elif "oct" == instruction:
    return ("oct", None)
  elif "bksp" == instruction:
    return ("bksp", None)
  else:
    return ("number", int(instruction))



def main(inp: str):
  instructions_raw = [instruction for instruction in inp.split(" ")]
  print(instructions_raw)

  length = 0
  results = {}
  while True:
    length+=1
    added = False

    combinations = list(product(instructions_raw, repeat=length))
    # print("combinations", combinations)
    for combination in combinations:
      instructions = [classify(instruction) for instruction in combination]
      # print("instructions", instructions)
      microwave = Microwave()
      for instruction in instructions:
        func, op = instruction
        function = getattr(microwave, func)
        function(op)

      # print(results)
      # print(microwave)
      # input("Click enter to continue.")
      if microwave.value > 0:
        if microwave.value not in results:
          results[microwave.value] = [microwave.value]
          added = True

    # print(results)
    # print(added)
    # input("Click enter to continue.")
    if not added:
      break

  answer = sum(list(results.values()))
  print(answer, "(too high)" if answer > 35332647 else "", "(too low)" if answer < 35332647 else "", "(correct)" if answer == 35332647 else "")

      



test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
puzzle_input = "[*7] [*8] [bksp] [0->1] [1->9] [oct] [8] [/2] [9]"
main(test_input)
# main(puzzle_input)
