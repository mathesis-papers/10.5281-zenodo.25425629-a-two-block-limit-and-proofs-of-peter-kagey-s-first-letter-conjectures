"""Finite checks for the inversion identity and the major-index block formulas."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, prod


def subsets(values):
    values = tuple(values)
    return (subset for size in range(len(values) + 1)
            for subset in combinations(values, size))


def block_count(length, threshold, cuts):
    if not cuts:
        return int(threshold == 0)
    return comb(length - threshold, cuts[0]) * prod(
        comb(length - left, right - left)
        for left, right in zip(cuts, cuts[1:])
    )


def tail_count(length, weight, threshold):
    return sum(
        (-1) ** (len(descents) - len(cuts))
        * block_count(length, threshold, cuts)
        for descents in subsets(range(1, weight + 1)) if sum(descents) == weight
        for cuts in subsets(descents)
    )


def mahonian_counts(length, max_weight):
    counts = [1] + [0] * max_weight
    for width in range(1, length + 1):
        counts = [sum(counts[max(0, weight - width + 1):weight + 1])
                  for weight in range(max_weight + 1)]
    return counts


def evaluate(coefficients, length):
    value = 0
    for coefficient in coefficients:
        value = value * length + coefficient
    return value


def main():
    tails_checked = inversions_checked = examples_checked = 0
    joint_checked = structure_checked = diagonals_checked = 0
    shifted_checked = 0
    previous = {}
    for length in range(1, 9):
        by_descents = Counter()
        weighted = Counter()
        classes = {k: set() for k in range(1, length)}
        major_first = Counter()
        inversion_sums = Counter()
        inversion_first = Counter()
        descent_singletons = Counter()
        for word in permutations(range(1, length + 1)):
            descents = tuple(position for position, (left, right) in
                             enumerate(zip(word, word[1:]), 1) if left > right)
            major = sum(descents)
            by_descents[descents] += 1
            weighted[descents] += word[0]
            if major in classes:
                classes[major].add(word)
            inversion = sum(left > right for left, right in combinations(word, 2))
            major_first[major, word[0]] += 1
            inversion_sums[inversion] += word[0]
            inversion_first[inversion, word[0]] += 1
            if len(descents) == 1:
                descent_singletons[descents[0]] += 1
        for cuts, value in previous.items():
            assert by_descents[tuple(i + 1 for i in cuts)] == value
            shifted_checked += 1
        previous = weighted
        for k, group in classes.items():
            letters = tuple(range(1, length + 1))
            blocks = {s + tuple(i for i in letters if i not in s)
                      for s in combinations(letters, k)}
            p, q = Fraction(1, len(group)), Fraction(1, len(blocks))
            distance = sum(abs((w in group)*p - (w in blocks)*q)
                           for w in group | blocks) / 2
            size = comb(length, k)
            count = mahonian_counts(length, k)[k]
            assert len(group) == count
            assert distance == 1 - Fraction(size - 1, max(size, count))
        max_weight = length * (length - 1) // 2
        counts = mahonian_counts(length - 1, max_weight)
        for weight in range(max_weight + 1):
            for letter in range(1, length + 1):
                residual = weight - letter + 1
                assert inversion_first[weight, letter] == (
                    counts[residual] if residual >= 0 else 0)
                joint_checked += 1
        for weight in range(1, length):
            assert descent_singletons[weight] == comb(length, weight) - 1
            structure_checked += 1
        for weight, expected in enumerate(mahonian_counts(length + 1, length - 1)):
            assert inversion_sums[weight] == expected, (length, weight)
            inversions_checked += 1
        for weight in range(1, length + 1):
            for threshold in range(length + 1):
                actual = sum(major_first[weight, letter]
                             for letter in range(threshold + 1, length + 1))
                assert tail_count(length, weight, threshold) == actual, (
                    length, weight, threshold)
                tails_checked += 1

    examples = (
        ((1, 1, -2), (1, -1)),
        ((1, 0, -1, -6), (1, -1, -2)),
        ((1, 6, -13, -18, 0), (1, 0, -7, 0)),
        ((1, 20, -45, -80, -16, 0), (1, 2, -13, -14, 0)),
    )
    for weight, (numerator, denominator) in enumerate(examples, 1):
        for length in range(weight, 2 * weight + 2):
            count = tail_count(length, weight, 0)
            weighted_sum = sum(tail_count(length, weight, cutoff)
                               for cutoff in range(length))
            assert evaluate(numerator, length) == factorial(weight + 1) * weighted_sum
            assert evaluate(denominator, length) == factorial(weight) * count
            examples_checked += 1

    def polynomial_value(weight, diagonal):
        coefficients = [1] + [0] * diagonal
        for factor in range(1, diagonal + 1):
            for power in range(diagonal, factor - 1, -1):
                coefficients[power] -= coefficients[power - factor]
        total = 0
        for offset in range(diagonal + 1):
            elementary = [1] + [0] * (diagonal - offset)
            for integer in range(weight - offset):
                for degree in range(diagonal - offset, 0, -1):
                    elementary[degree] += integer * elementary[degree - 1]
            total += (coefficients[offset] * factorial(weight) // factorial(weight - offset)
                      * elementary[-1])
        return total

    diagonal_formulas = (
        lambda k: 1,
        lambda k: Fraction(k*k - 3*k, 2),
        lambda k: Fraction(3*k**4 - 22*k**3 + 21*k*k - 2*k, 24),
        lambda k: Fraction(k**6 - 13*k**5 + 37*k**4 + 13*k**3 - 134*k*k + 96*k, 48),
    )
    for diagonal, formula in enumerate(diagonal_formulas):
        for weight in range(diagonal, 3 * diagonal + 1):
            assert polynomial_value(weight, diagonal) == formula(weight)
            diagonals_checked += 1

    print(f"Shifted descent sets: {shifted_checked} cases for initial lengths 1 through 7.")
    print(f"Two-block distances: {structure_checked} exact comparisons for 1 <= k < n <= 8.")
    print(f"Inversion numerator: {inversions_checked} pairs with 0 <= k < n <= 8.")
    print(f"Major-index tail: {tails_checked} triples with 1 <= k <= n <= 8, 0 <= a <= n.")
    print(f"Example polynomials: {examples_checked} evaluations for 1 <= k <= 4.")
    print(f"Inversion first-letter counts: {joint_checked} pairs of statistics and letters across 1 <= n <= 8.")
    print(f"Singleton descent sets: {structure_checked} pairs with 1 <= k < n <= 8.")
    print(f"Mahonian diagonals: {diagonals_checked} polynomial evaluations for 0 <= m <= 3.")


if __name__ == '__main__':
    main()

