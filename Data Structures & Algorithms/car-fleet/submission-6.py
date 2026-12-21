class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        stack = []
        time = []

        for i in range(len(position)):
            time.append((target - position[i]) / speed[i])
        
        combined_list = sorted(list(zip(position, time)), reverse=True)
        
        for value in combined_list:
            while not stack or value[1] > stack[-1][1]:
                stack.append(value)
                  
        return len(stack)