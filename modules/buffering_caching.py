class BufferingCaching:

    def __init__(self):
        self.buffer = []
        self.cache = {}
        self.cache_hits = 0
        self.cache_misses = 0

    # Display current buffer and cache
    def display_status(self):
        print("BUFFERING AND CACHING SIMULATOR")
        print("--------------------------------")
        print("Buffer:", self.buffer)
        print("Cache:", self.cache)
        print("Cache Hits:", self.cache_hits)
        print("Cache Misses:", self.cache_misses)

    # Add data to the buffer
    def add_to_buffer(self, data):
        self.buffer.append(data)
        return f"{data} added to buffer."

    # Process the first item in the buffer (FIFO)
    def process_buffer(self):
        if not self.buffer:
            return "Buffer is empty."

        data = self.buffer.pop(0)
        return f"Processed: {data}"

    # Store data in the cache
    def add_to_cache(self, key, data):
        self.cache[key] = data
        return f"{key} stored in cache."

    # Access data and record cache performance
    def access_cache(self, key):
        if key in self.cache:
            self.cache_hits += 1
            return f"Cache HIT: {self.cache[key]}"

        self.cache_misses += 1
        return "Cache MISS: Data not found."

    # Calculate cache hit ratio
    def hit_ratio(self):
        total_requests = self.cache_hits + self.cache_misses

        if total_requests == 0:
            return 0

        return self.cache_hits / total_requests

    # Calculate cache miss ratio
    def miss_ratio(self):
        total_requests = self.cache_hits + self.cache_misses

        if total_requests == 0:
            return 0

        return self.cache_misses / total_requests