HARRY = 20
HERMIONE = 25
RON = 18
DRACO = 30

def calc_points(points):
  total = sum(*points)
  return total

def sort_students():
  
  gryffindor = calc_points(HARRY,RON,HERMIONE)
  slytherin = calc_points(DRACO)

  print(f"Puntos de Gryffindor: \n", gryffindor)
  print(f"Puntos de Slytherin: \n", slytherin)


sort_students()
