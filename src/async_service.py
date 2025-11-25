"""
Async service for testing asynchronous code.
"""
import asyncio
from typing import List, Dict, Optional
import time


class AsyncDataFetcher:
    """Async service for fetching data."""
    
    async def fetch_data(self, url: str) -> Dict:
        """Simulate async data fetching."""
        await asyncio.sleep(0.1)  # Simulate network delay
        return {'url': url, 'status': 'success', 'data': f'Data from {url}'}
    
    async def fetch_multiple(self, urls: List[str]) -> List[Dict]:
        """Fetch data from multiple URLs concurrently."""
        tasks = [self.fetch_data(url) for url in urls]
        return await asyncio.gather(*tasks)
    
    async def fetch_with_timeout(self, url: str, timeout: float) -> Optional[Dict]:
        """Fetch data with timeout."""
        try:
            return await asyncio.wait_for(self.fetch_data(url), timeout=timeout)
        except asyncio.TimeoutError:
            return None
    
    async def fetch_with_retry(self, url: str, max_retries: int = 3) -> Dict:
        """Fetch data with retry logic."""
        for attempt in range(max_retries):
            try:
                return await self.fetch_data(url)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                await asyncio.sleep(0.1 * (attempt + 1))
        return {}


class AsyncProcessor:
    """Async processor for batch operations."""
    
    async def process_item(self, item: int) -> int:
        """Process single item."""
        await asyncio.sleep(0.01)
        return item * 2
    
    async def process_batch(self, items: List[int]) -> List[int]:
        """Process items in batch."""
        tasks = [self.process_item(item) for item in items]
        return await asyncio.gather(*tasks)
    
    async def process_with_callback(self, item: int, callback) -> int:
        """Process item and call callback."""
        result = await self.process_item(item)
        if callback:
            await callback(result)
        return result


class AsyncQueue:
    """Async queue for producer-consumer pattern."""
    
    def __init__(self, maxsize: int = 0):
        self.queue = asyncio.Queue(maxsize=maxsize)
    
    async def put(self, item) -> None:
        """Put item in queue."""
        await self.queue.put(item)
    
    async def get(self) -> any:
        """Get item from queue."""
        return await self.queue.get()
    
    def task_done(self) -> None:
        """Mark task as done."""
        self.queue.task_done()
    
    async def join(self) -> None:
        """Wait for all tasks to complete."""
        await self.queue.join()
    
    def qsize(self) -> int:
        """Get queue size."""
        return self.queue.qsize()


class AsyncCache:
    """Simple async cache implementation."""
    
    def __init__(self, ttl: float = 60.0):
        self.cache: Dict = {}
        self.ttl = ttl
        self.timestamps: Dict = {}
    
    async def get(self, key: str) -> Optional[any]:
        """Get value from cache."""
        if key in self.cache:
            # Check if expired
            if time.time() - self.timestamps[key] < self.ttl:
                return self.cache[key]
            else:
                # Expired, remove from cache
                del self.cache[key]
                del self.timestamps[key]
        return None
    
    async def set(self, key: str, value: any) -> None:
        """Set value in cache."""
        self.cache[key] = value
        self.timestamps[key] = time.time()
    
    async def delete(self, key: str) -> bool:
        """Delete value from cache."""
        if key in self.cache:
            del self.cache[key]
            del self.timestamps[key]
            return True
        return False
    
    async def clear(self) -> None:
        """Clear all cache."""
        self.cache.clear()
        self.timestamps.clear()


async def async_factorial(n: int) -> int:
    """Calculate factorial asynchronously."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    
    await asyncio.sleep(0.001)  # Simulate async operation
    return n * await async_factorial(n - 1)


async def async_fibonacci(n: int) -> int:
    """Calculate fibonacci number asynchronously."""
    if n < 0:
        raise ValueError("Fibonacci not defined for negative numbers")
    if n <= 1:
        return n
    
    await asyncio.sleep(0.001)
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
