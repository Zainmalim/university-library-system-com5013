class HashTable:
    """Custom Hash Table using Separate Chaining to handle collisions.

    Provides O(1) average-case insert, search, and delete operations.
    Supports arbitrary-length keys (including >64-bit integer ISBNs).
    """

    def __init__(self, capacity: int = 1024):
        self.capacity = max(1, capacity)
        self.buckets: list[list[tuple[str, object]]] = [[] for _ in range(self.capacity)]
        self.size = 0

    def _hash(self, key: str) -> int:
        """Polynomial rolling hash to distribute keys evenly across buckets."""
        if key is None:
            return 0
        key_str = str(key)
        hash_value = 0
        prime = 31
        for char in key_str:
            hash_value = (hash_value * prime + ord(char)) % self.capacity
        return hash_value

    def insert(self, key: str, value: object) -> None:
        """Insert or update a key-value pair in the hash table."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1

    def get(self, key: str) -> object | None:
        """Retrieve the value associated with a key, or None if not found."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return None

    def delete(self, key: str) -> bool:
        """Remove a key-value pair. Returns True if removed, False if not found."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def get_all_values(self) -> list:
        """Return a flat list of all stored values."""
        values = []
        for bucket in self.buckets:
            for _, value in bucket:
                values.append(value)
        return values

    def __len__(self) -> int:
        return self.size
