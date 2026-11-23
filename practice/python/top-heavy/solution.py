def inverted_triangle(n: int) -> list[str]:
  if n <= 0:
    return []
  
  rows = []
  for i in range(n):
    asterisk = "*" * (n-i)
    rows.append(asterisk)

  return rows
