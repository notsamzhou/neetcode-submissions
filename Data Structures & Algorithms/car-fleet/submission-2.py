class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars.sort(key = lambda x: -x[0])

        prev = -math.inf
        res = 0
        for car in cars:

            timeToDest = (target - car[0]) / car[1]

            if prev >= timeToDest:
                continue

            res += 1
            prev = timeToDest

        return res