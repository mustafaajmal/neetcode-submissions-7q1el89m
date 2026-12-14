class MovingAverage:
    def __init__(self, size: int):
        self.size = size
        self.queue = []

    def next(self, val: int) -> float:
        size, queue = self.size, self.queue
        queue.append(val)
        # calculate the sum of the moving window
        window_sum = sum(queue[-size:])

        return window_sum / min(len(queue), size)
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
