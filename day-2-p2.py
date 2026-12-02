
input = "gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo"

map = {
  'r' : 0,
  'o' : 1,
  'y' : 2,
  'g' : 3,
  'b' : 4,
  'v' : 5,
}

inverse = [
  'r',
  'o',
  'y',
  'g',
  'b',
  'v'
]

counts = {
  'r' : 0,
  'o' : 0,
  'y' : 0,
  'g' : 0,
  'b' : 0,
  'v' : 0,
}

# Total up how many of each waypoint
for target in input:
  counts[target] += 1

def getDistance():
  last = 'r'
  current = 'r'
  distance = 0
  # Calculate distance from counts
  while True:
    while counts[current] == 0:
      current = inverse[(map[current] + 5) % 6]
  
      # If we reach the last letter we have exhausted all letters, return
      if current == last:
        return distance
    
    # Add transition
    distance += (6 if map[current] <= map[last] else 0) + map[current] - map[last]
    
    # Add 6 for each duplicate
    distance += 6 * ( counts[current] - 1 )

    counts[current] = 0
    last = current

print(f"Distance: {getDistance()}")
