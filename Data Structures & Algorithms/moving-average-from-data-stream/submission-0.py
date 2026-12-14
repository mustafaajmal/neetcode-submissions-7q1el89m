class MovingAverage:

    def __init__(self, size: int):
        self.size = size
        self.sum = 0
        self.queue = deque()
        

    def next(self, val: int) -> float:
        self.queue.append(val)
        self.sum += val

        if len(self.queue) > self.size:
            self.sum -= self.queue[0]
            self.queue.popleft()
        
        return self.sum / len(self.queue)

"""
initialize: self.size, self.queue, self.average

 add value to queue

if the size of our queue is 1
return  val


if queue greater than size
- queue[0] from average
popleft from queue

 + val to average /2

 return average





"""


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
