import re

class Dial:
    def __init__(self, initial_position=0):
        self.position = initial_position  # Initial position of the dial

    def turn(self, steps: int, left: bool = False) -> int:
        """
        Turn the dial a certain number of steps.
        :param steps: Number of steps to turn the dial.
        :param left: Direction to turn the dial. True for left, False for right.
        :return: New position of the dial after turning.
        """
        if left:
            self.position = (self.position - steps) % 100
        else:
            self.position = (self.position + steps) % 100
        return self.position
    
    def advanced_turn(self, steps: int, left: bool = False) -> int:
        """
        Advanced version of turning the dial
        instead of returning last position, this one returns the number
        of times the dial crosses 0
        :param steps: number of times to turn the dial
        :param left: whether to turn the dial left 
        :return: number of times the dial landed on number 0
        """
        zero_landed_times = 0
        for _ in range(steps):
            if self.turn(1, left) == 0:
                zero_landed_times +=1
        return zero_landed_times


# The password is not unlocking the dial but rather, *number* of times dial is left at 0 after any rotation

def load_instructions_from_file(file_path: str) -> list:
    with open(file_path, 'r') as file:
        instructions = [line.strip() for line in file.readlines()]
    return instructions

def translate_instruction(instruction: str) -> tuple[int, bool]:
    match = re.match(r'^(L|R)(\d+)$', instruction)
    if not match:
        raise ValueError(f"Invalid instruction format: {instruction}")
    direction = match.group(1)
    steps = int(match.group(2))
    return (steps, direction == 'L')

def decipher_password(dial: Dial, instructions: list) -> int:
    password_count = 0
    for instruction in instructions:
        steps, left = translate_instruction(instruction)
        new_position = dial.turn(steps, left)
        if new_position == 0:
            password_count += 1
    return password_count

def advanced_decipher_password(dial: Dial, instructions: list) -> int:
    password_count = 0
    for instruction in instructions:
        steps, left = translate_instruction(instruction)
        password_count += dial.advanced_turn(steps, left)
    return password_count

if __name__ == "__main__":
    dial = Dial(50)
    instructions_path = "input.txt"
    instructions = load_instructions_from_file(instructions_path)
    password = advanced_decipher_password(dial, instructions)
    print(f"The deciphered password is: {password}")

    # NOTE: correct solution! good job! (part1)
    # correct solution for part 2 as well!
