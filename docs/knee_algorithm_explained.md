# Knee Finder in Plain Words

We want to find the "knee" in a battery's life curve. The knee is the spot where the line that used to go down slowly suddenly drops faster, like a bend in a roller coaster. The updated code now tries to do this even if the file you hand it uses different column names or is very short.

## How the data gets ready
- We look at the column names in your file and guess which ones mean cycle number, capacity, cell id, and time. We do this by looking for friendly words such as "cycle", "capacity", "cell", or "time" in the headers.
- If the file does not have a cell id, we give every row the name `cell_1` so we have something to group by.
- If cycle numbers are missing, we count rows (0, 1, 2, ...) so the code still has an order to follow.
- We keep the data in order and smooth the capacity a little so tiny wiggles do not fool the eye.

## How the knee is guessed
- **Biggest Drop Helper:** We first find the single biggest step down in capacity. This works even on very short files and gives us at least one guess.
- **Piecewise Lines:** We slide a pretend hinge along the curve and see where two straight lines fit best together. The hinge spot is a possible knee.
- **Kneedle Bump Finder:** We stretch the curve to fit a 0 to 1 box and look for a bump where the curve rises above a straight diagonal line. That bump points to a knee.
- **Ruptures Change Finder:** When the extra library is installed, we also let it search for the biggest change in the curve.

## How the final answer is picked
- All knee guesses are turned back into the real cycle numbers.
- We let the guesses vote. If most of them land in about the same place, that place is the winner.
- The code also reports a "confidence" score that tells you how many methods agreed. More agreement means more trust.

This explanation matches the line-by-line comments inside `src/bkl/knee.py`, which spell out what each step in the code is doing in kid-friendly language.
