import math
import re
from itertools import product


class Microwave:
  value = 0

  def __str__(self):
    return str(self.value)

  def number(self, inp: int):
    if self.value != 0:
      self.value *= 10
    self.value += inp

  def multiply(self, inp: int):
    self.value *= inp

  def divide(self, inp: int):
    self.value = math.floor(self.value / inp)

  def replace(self, inp: tuple[int, int]):
    self.value = int(str(self.value).replace(str(inp[0]), str(inp[1])))

  def oct(self, _):
    self.value = int(format(self.value, "o"))

  def bksp(self, _):
    self.value = math.floor(self.value / 10)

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

  results = []
  for length in range(0, 3):
    combinations = list(product(instructions_raw, repeat=length+1))
    # print("combinations", combinations)
    for combination in combinations:
      instructions = [classify(instruction) for instruction in combination]
      # print("instructions", instructions)
      microwave = Microwave()
      for instruction in instructions:
        func, op = instruction
        function = getattr(microwave, func)
        function(op)

      if microwave.value > 0:
        results.append(microwave.value)

  print(sum(list(set(results))))

      



test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
puzzle_input = "[*7] [*8] [bksp] [0->1] [1->9] [oct] [8] [/2] [9]"
# main(test_input)
main(puzzle_input)
