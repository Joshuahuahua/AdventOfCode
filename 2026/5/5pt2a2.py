import math
import re
from itertools import product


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


def apply_instruction(value, instruction):
  func, op = instruction

  if func == "number":
    answer = value * 10 if value != 0 else value
    answer += op
  elif func == "multiply":
    answer = value * op
  elif func == "divide":
    answer = math.floor(value / op)
  elif func == "replace":
    answer = int(str(value).replace(str(op[0]), str(op[1])))
  elif func == "oct":
    answer = int(format(value, "o"))
  elif func == "bksp":
    answer = value // 10
  else:
    answer = 0

  return answer if len(str(answer)) <= 4 else value


def main(inp: str):
  instructions = [classify(instruction) for instruction in inp.split()]

  seen = {0}
  frontier = {0}

  while frontier:
    next_frontier = set()

    for value in frontier:
      for instruction in instructions:
        result = apply_instruction(value, instruction)

        if result not in seen:
          seen.add(result)
          next_frontier.add(result)

    frontier = next_frontier

  results = seen - {0}
  answer = sum(results)

  print(answer)

  print(f"Unique reachable numbers: {len(results)}")


test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
puzzle_input = "[*7] [*8] [bksp] [0->1] [1->9] [oct] [8] [/2] [9]"
# main(test_input)
main(puzzle_input)
