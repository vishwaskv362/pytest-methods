"""
Test 15: Async Testing
========================
This module demonstrates async testing with pytest-asyncio.
"""
import pytest
import asyncio
from src.async_service import AsyncDataFetcher, AsyncProcessor, AsyncQueue, AsyncCache
from src.async_service import async_factorial, async_fibonacci


# ============================================================================
# BASIC ASYNC TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_async_data_fetcher():
    """Test basic async data fetching."""
    fetcher = AsyncDataFetcher()
    result = await fetcher.fetch_data("https://api.example.com/data")
    
    assert result["status"] == "success"
    assert "api.example.com" in result["url"]


@pytest.mark.asyncio
async def test_async_fetch_multiple():
    """Test fetching multiple URLs concurrently."""
    fetcher = AsyncDataFetcher()
    urls = [
        "https://api.example.com/1",
        "https://api.example.com/2",
        "https://api.example.com/3"
    ]
    
    results = await fetcher.fetch_multiple(urls)
    
    assert len(results) == 3
    assert all(r["status"] == "success" for r in results)


@pytest.mark.asyncio
async def test_async_with_timeout():
    """Test async operation with timeout."""
    fetcher = AsyncDataFetcher()
    result = await fetcher.fetch_with_timeout("https://api.example.com", timeout=1.0)
    
    assert result is not None


@pytest.mark.asyncio
async def test_async_timeout_exceeded():
    """Test timeout handling."""
    fetcher = AsyncDataFetcher()
    result = await fetcher.fetch_with_timeout("https://slow-api.example.com", timeout=0.01)
    
    # Should return None on timeout
    assert result is None


# ============================================================================
# ASYNC PROCESSOR TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_async_processor():
    """Test async item processing."""
    processor = AsyncProcessor()
    result = await processor.process_item(5)
    
    assert result == 10  # 5 * 2


@pytest.mark.asyncio
async def test_async_batch_processing():
    """Test async batch processing."""
    processor = AsyncProcessor()
    items = [1, 2, 3, 4, 5]
    
    results = await processor.process_batch(items)
    
    assert results == [2, 4, 6, 8, 10]


@pytest.mark.asyncio
async def test_async_with_callback():
    """Test async processing with callback."""
    processor = AsyncProcessor()
    callback_results = []
    
    async def callback(value):
        callback_results.append(value)
    
    result = await processor.process_with_callback(5, callback)
    
    assert result == 10
    assert 10 in callback_results


# ============================================================================
# ASYNC QUEUE TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_async_queue():
    """Test async queue operations."""
    queue = AsyncQueue()
    
    # Put items
    await queue.put(1)
    await queue.put(2)
    await queue.put(3)
    
    assert queue.qsize() == 3
    
    # Get items
    item1 = await queue.get()
    item2 = await queue.get()
    
    assert item1 == 1
    assert item2 == 2


@pytest.mark.asyncio
async def test_async_queue_producer_consumer():
    """Test producer-consumer pattern with async queue."""
    queue = AsyncQueue()
    results = []
    
    async def producer():
        for i in range(5):
            await queue.put(i)
            await asyncio.sleep(0.01)
    
    async def consumer():
        for _ in range(5):
            item = await queue.get()
            results.append(item)
            queue.task_done()
    
    # Run producer and consumer concurrently
    await asyncio.gather(producer(), consumer())
    
    assert len(results) == 5
    assert sorted(results) == [0, 1, 2, 3, 4]


# ============================================================================
# ASYNC CACHE TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_async_cache_set_get():
    """Test async cache set and get."""
    cache = AsyncCache(ttl=60.0)
    
    await cache.set("key1", "value1")
    result = await cache.get("key1")
    
    assert result == "value1"


@pytest.mark.asyncio
async def test_async_cache_expiration():
    """Test cache expiration."""
    cache = AsyncCache(ttl=0.1)  # 100ms TTL
    
    await cache.set("key", "value")
    assert await cache.get("key") == "value"
    
    # Wait for expiration
    await asyncio.sleep(0.2)
    
    # Should be None after expiration
    assert await cache.get("key") is None


@pytest.mark.asyncio
async def test_async_cache_delete():
    """Test cache deletion."""
    cache = AsyncCache()
    
    await cache.set("key", "value")
    assert await cache.get("key") == "value"
    
    deleted = await cache.delete("key")
    assert deleted is True
    assert await cache.get("key") is None


@pytest.mark.asyncio
async def test_async_cache_clear():
    """Test clearing entire cache."""
    cache = AsyncCache()
    
    await cache.set("key1", "value1")
    await cache.set("key2", "value2")
    await cache.set("key3", "value3")
    
    await cache.clear()
    
    assert await cache.get("key1") is None
    assert await cache.get("key2") is None
    assert await cache.get("key3") is None


# ============================================================================
# ASYNC MATHEMATICAL FUNCTIONS
# ============================================================================

@pytest.mark.asyncio
async def test_async_factorial():
    """Test async factorial calculation."""
    result = await async_factorial(5)
    assert result == 120


@pytest.mark.asyncio
async def test_async_factorial_zero():
    """Test async factorial of 0."""
    result = await async_factorial(0)
    assert result == 1


@pytest.mark.asyncio
async def test_async_factorial_negative():
    """Test async factorial with negative number."""
    with pytest.raises(ValueError):
        await async_factorial(-5)


@pytest.mark.asyncio
async def test_async_fibonacci():
    """Test async Fibonacci calculation."""
    result = await async_fibonacci(10)
    assert result == 55  # 10th Fibonacci number


@pytest.mark.asyncio
async def test_async_fibonacci_sequence():
    """Test async Fibonacci sequence."""
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    
    results = []
    for n in range(10):
        result = await async_fibonacci(n)
        results.append(result)
    
    assert results == expected


# ============================================================================
# ASYNC EXCEPTION HANDLING
# ============================================================================

@pytest.mark.asyncio
async def test_async_exception():
    """Test exception handling in async functions."""
    with pytest.raises(ValueError):
        await async_factorial(-1)


# ============================================================================
# ASYNC CONCURRENT OPERATIONS
# ============================================================================

@pytest.mark.asyncio
async def test_async_concurrent_execution():
    """Test concurrent async execution."""
    async def task(n):
        await asyncio.sleep(0.01)
        return n * 2
    
    # Run tasks concurrently
    results = await asyncio.gather(
        task(1),
        task(2),
        task(3),
        task(4),
        task(5)
    )
    
    assert results == [2, 4, 6, 8, 10]


@pytest.mark.asyncio
async def test_async_wait():
    """Test asyncio.wait for multiple tasks."""
    async def task(n):
        await asyncio.sleep(0.01)
        return n
    
    tasks = [asyncio.create_task(task(i)) for i in range(5)]
    done, pending = await asyncio.wait(tasks)
    
    assert len(done) == 5
    assert len(pending) == 0


# ============================================================================
# ASYNC FIXTURES
# ============================================================================

@pytest.fixture
async def async_fetcher():
    """Async fixture for AsyncDataFetcher."""
    fetcher = AsyncDataFetcher()
    yield fetcher
    # Cleanup if needed


@pytest.mark.asyncio
async def test_with_async_fixture(async_fetcher):
    """Test using async fixture."""
    result = await async_fetcher.fetch_data("https://api.example.com")
    assert result["status"] == "success"


# ============================================================================
# EVENT LOOP TESTING
# ============================================================================

@pytest.mark.asyncio
async def test_event_loop():
    """Test event loop is available."""
    loop = asyncio.get_event_loop()
    assert loop is not None
    assert loop.is_running()


# ============================================================================
# ASYNC CONTEXT MANAGERS
# ============================================================================

class AsyncResource:
    """Async context manager for testing."""
    
    async def __aenter__(self):
        await asyncio.sleep(0.01)
        return "resource"
    
    async def __aexit__(self, *args):
        await asyncio.sleep(0.01)


@pytest.mark.asyncio
async def test_async_context_manager():
    """Test async context manager."""
    async with AsyncResource() as resource:
        assert resource == "resource"
