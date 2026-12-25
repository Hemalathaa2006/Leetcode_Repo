class Solution(object):
    def queensAttacktheKing(self, queens, king):
        """
        :type queens: List[List[int]]
        :type king: List[int]
        :rtype: List[List[int]]
        """
        queen_set = set(tuple(q) for q in queens)

        directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1),
        (-1, -1), (-1, 1),
        (1, -1), (1, 1)
        ]

        result = []

        for dx, dy in directions:
            x = king[0] + dx
            y = king[1] + dy

            while 0 <= x < 8 and 0 <= y < 8:

                if (x, y) in queen_set:
                    result.append([x, y])
                    break

                x += dx
                y += dy

        return(result)
        