def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    list_str = []
    string : str = ''
    for i in range(dim):
        string = string + '.'
    for i in range(dim):
        list_str.append(string)
    
    for row ,(im, col)in enumerate(stars):
        string = ''
        if(dim < stars[row][0] or dim < stars[row][1]):
            continue
        for i, lal in enumerate(list_str[stars[row][0]]):
            if i == stars[row][1]:
                string = string + '*'
            else:
                string = string + list_str[stars[row][0]][i]
        list_str[stars[row][0]] = string
        
    return list_str


print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))  # Expected: ['*..', '.*.', '..*']
print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))  # Expected: ['.*.', '***', '.*.']
print(constellation_mapper([], 2))  # Expected: ['..', '..']
print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))  # Expected: ['*.', '.*']
print(constellation_mapper([(0, 0), (5, 5)], 3))  # Expected: ['*..', '...', '...']
print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))  # Expected: ['...', '***', '...']