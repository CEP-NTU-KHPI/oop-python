import time

class Timer():
    def __init__(self):
        self.elapsed = 0.0
        self._counter = time.perf_counter
        self._start = None

    def start(self):
        if self._start is not None:
            raise RuntimeError('Already started')
        self._start = self._counter()

    def stop(self):
        if self._start is None:
            raise RuntimeError('Not started')
        end = self._counter()
        self.elapsed += end - self._start
        self._start = None

    def reset(self):
        self.elapsed = 0.0

    @property
    def running(self):
        return self._start is not None

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *args):
        self.stop()

if __name__ == "__main__":
    with Timer() as tm:
        time.sleep(5)
    print(tm.elapsed)
