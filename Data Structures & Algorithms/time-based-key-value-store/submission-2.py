class TimeMap:

    def __init__(self):
        self.struct = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.struct:
            self.struct[key] = []
        self.struct[key].append((timestamp, value))
        
    def get(self, key: str, timestamp: int) -> str:
        output = ''

        if key not in self.struct:
            return output

        left = 0
        right = len(self.struct[key]) - 1

        while left <= right:

            mid = (left + right) // 2

            if self.struct[key][mid][0] > timestamp:
                right = mid - 1
            
            else:
                output = self.struct[key][mid][1]
                left = mid + 1
            
        return output

        
        
