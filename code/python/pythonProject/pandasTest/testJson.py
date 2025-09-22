import queue

# 创建一个队列
q = queue.Queue()

# 消费者
def consumer(q):
    while True:
        message = q.get()
        if message is None:
            break
        print(f"Consumed: {message}")
        q.task_done()

# 启动消费者
import threading
consumer_thread = threading.Thread(target=consumer, args=(q,))
consumer_thread.start()

# 生产者
def producer(q):
    for i in range(10):
        message = f"Message {i}"
        q.put(message)
        print(f"Produced: {message}")
    q.put(None)  # 信号消费者结束

producer(q)
q.join()  # 等待所有任务完成
consumer_thread.join()