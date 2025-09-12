def maxDistToClosest(seats):
    n = len(seats)
    prev = -1
    max_dist = 0

    for i in range(n):
        if seats[i] == 1:
            if prev == -1:
                # блок нулей в начале
                max_dist = max(max_dist, i)
            else:
                # блок нулей между двумя 1
                max_dist = max(max_dist, (i - prev) // 2)
            prev = i

    # блок нулей в конце
    max_dist = max(max_dist, n - 1 - prev)

    return max_dist
