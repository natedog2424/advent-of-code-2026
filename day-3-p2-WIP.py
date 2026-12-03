import math

input = """\
#######
#######
#######
#######
#######
#######
#######\
"""

# Quick notes:
# - Rotated squares are much more challenging
# - First thoughts are infinite rotation and positions means every combination nCr(n,4) must be tested which is factorial growth and would take forever on meaningfully sized datasets
# - Segmenting the grid space wouldn't help I don't think since the squares can be any size
# - There must be some optimizations to be had by the fact that they are on an integer grid
# - At the moment my only idea is building a quadtree first and traversing that to accelerate checks
# - I can build it as a go like momoization
# - I can also take advantage of rotational symmetry similar to how I did for p1
# - Once I have 2 trees the potential matching pair is trivial to find.
# - Finding pairs TL to TR doesn't need to go past 45deg because a pair of >45deg means it's not actually TL and TR
# - 


# Naive approach:
# Find coordinates for all trees
# For each combination of 4 trees
  # If they make a square
    # Add to count

def get_distance(t1, t2):
  dist = math.sqrt(pow((t2[0]-t1[0]),2) + pow((t2[1]-t1[1]),2))
  print(f"Dist between {t1} and {t2} is {dist}")
  return dist

def count_squares_naive():
  """
  Naively count squares by iterating over all combinations

  - Does not account for rotational symmetry
  - No form of memoization
  """
  count = 0

  # Save coords of all trees
  trees = []
  
  lines = input.split('\n')
  for line_idx in range(len(lines)):
    line = lines[line_idx]
    
    for char_idx in range(len(line)):
      char = line[char_idx]
      if char != '#':
        continue
      trees.append((char_idx, line_idx))
      
  # Iterate over each combination
  for i in range(len(trees)):
    t1 = trees[i]
    for j in range(i+1, len(trees)):
      t2 = trees[j]
      for k in range(j+1, len(trees)):
        t3 = trees[k]
        for l in range(k+1, len(trees)):
          t4 = trees[l]

          # Add a count if this is a square
          # TODO
          if False
            print(
              f"Square at "\
              f"{t1}, "\
              f"{t2}, "\
              f"{t3}, "\
              f"{t4} "\
              )
            count += 1

  return count

squares = count_squares_naive()
print("===========================")
print(f"There are {squares} squares")
