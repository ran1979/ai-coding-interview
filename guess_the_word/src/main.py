"""Demo: play a few guesses by hand, then try the solver."""

from puzzle import Puzzle
from solver import Solver


def main():
    puzzle = Puzzle("apple")
    for word in ["crane", "maple", "apple"]:
        if puzzle.won or puzzle.lost:
            break
        feedback = puzzle.guess(word)
        print(word, [match.value for match in feedback])
    print("won:", puzzle.won, "guesses:", puzzle.num_guesses)

    try:
        print("solver used", Solver().solve(Puzzle("grape")), "guesses")
    except NotImplementedError as error:
        print("solver:", error)


if __name__ == "__main__":
    main()
