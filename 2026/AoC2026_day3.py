#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 09:27:23 2026

@author: mrutala
"""

from pathlib import Path
# Useful to keep the path to the data directory around
dir_path = Path('/Users/mrutala/projects/Advent-of-Code/2026/')

# Read the instructions
puzzle_input = (Path(dir_path/'AoC2026_day3_inputs1.txt')
                .read_text(encoding="utf-8")
                .splitlines()
                )

# %% Part 1
"""
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?

Your puzzle answer was 288.
"""
n_squares = 0
for side_len in range(len(puzzle_input[0])):
    upper_left      = ''.join([_[:-side_len] for _ in puzzle_input][:-side_len])
    upper           = ''.join([_[:-side_len] for _ in puzzle_input][side_len:])
    shift_left      = ''.join([_[side_len:] for _ in puzzle_input][:-side_len])
    shift_diagonal  = ''.join([_[side_len:] for _ in puzzle_input][side_len:])

    n_squares += sum(c1 == c2 == c3 == c4 == '#' for c1, c2, c3, c4 in zip(upper_left, upper, shift_left, shift_diagonal))
    
print("There are {} squares in the puzzle input".format(n_squares))

# %% Part 2
"""
--- Part Two ---

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#

This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######

Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

Your puzzle answer was 1164.
"""
# Ugh... brute force time?
coords = []
for i_row, row in enumerate(puzzle_input):
    for j_col, col in enumerate(row):
        if col == '#':
            coords.append((i_row, j_col))

n_squares = 0
for i, first_corner in enumerate(coords):
    remaining_coords = coords[i+1:]

    for second_corner in remaining_coords:
        # Using the first and second corner, generate the third and fourth
        delta_row = second_corner[0] - first_corner[0]
        delta_col = second_corner[1] - first_corner[1]
        
        third_corner = first_corner[0] + delta_col, first_corner[1] - delta_row
        fourth_corner = second_corner[0] + delta_col, second_corner[1] - delta_row
        
        # If both other corners are present, then there is a square!
        if (third_corner in remaining_coords) & (fourth_corner in remaining_coords):
            n_squares += 1

print("There are {} squares in the puzzle input".format(n_squares))

