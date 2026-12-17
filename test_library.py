import time
from library_system import LibrarySystem
from models import Book


def test_empty_library():
    print("1. Testing empty library...")
    lib = LibrarySystem()
    assert lib.find_book_by_isbn("9780134685991") is None
    assert lib.remove_book("9780134685991") is False
    assert lib.list_sorted_books(key="title") == []
    assert "not found" in lib.borrow_book("student1", "9780134685991").lower()
    assert "not found" in lib.return_book("student1", "9780134685991").lower()
    print("   PASS: Empty library handled cleanly.")


def test_zero_and_null_values():
    print("2. Testing zero and null/empty values...")
    lib = LibrarySystem()
    zero_book = Book(isbn="0", title="", author="", year=0, copies=0)
    lib.add_book(zero_book)

    assert lib.find_book_by_isbn("0") is not None
    assert lib.find_book_by_isbn(None) is None
    msg = lib.borrow_book("student1", "0")
    assert "waitlist" in msg.lower()
    print("   PASS: Zero and null values handled cleanly.")


def test_large_over_64bit_isbn():
    print("3. Testing large (>64-bit) ISBN integers...")
    lib = LibrarySystem()
    # 128-bit+ integer well beyond 64-bit max (2^64 - 1 = 18,446,744,073,709,551,615)
    huge_isbn = str(2**128 + 1234567890123456789)
    book = Book(isbn=huge_isbn, title="Big Integer Algorithms", author="Knuth", year=2026, copies=2)
    lib.add_book(book)

    found = lib.find_book_by_isbn(huge_isbn)
    assert found is not None and found.title == "Big Integer Algorithms"
    print(f"   PASS: Handled {len(huge_isbn)}-digit (>64-bit) ISBN.")


def test_borrow_return_and_waitlist():
    print("4. Testing borrow, return, and FIFO waitlist...")
    lib = LibrarySystem()
    book = Book(isbn="9780262033848", title="CLRS Algorithms", author="Cormen et al.", year=2022, copies=1)
    lib.add_book(book)

    assert "approved" in lib.borrow_book("u1", "9780262033848").lower()
    assert "position 1" in lib.borrow_book("u2", "9780262033848").lower()
    assert "position 2" in lib.borrow_book("u3", "9780262033848").lower()

    ret_msg = lib.return_book("u1", "9780262033848")
    assert "u2" in ret_msg
    print("   PASS: FIFO waitlist order preserved.")


def test_merge_sort():
    print("5. Testing Merge Sort by title and year...")
    lib = LibrarySystem()
    lib.add_book(Book("1", "Zebra Systems", "Author Z", 2020))
    lib.add_book(Book("2", "Algorithms Unlocked", "Author A", 2013))
    lib.add_book(Book("3", "Clean Code", "Author C", 2008))

    by_title = [b.title for b in lib.list_sorted_books(key="title")]
    assert by_title == ["Algorithms Unlocked", "Clean Code", "Zebra Systems"]

    by_year = [b.year for b in lib.list_sorted_books(key="year")]
    assert by_year == [2008, 2013, 2020]
    print("   PASS: Merge Sort ordering verified.")


def test_one_million_items():
    print("6. Testing 1,000,000 items in HashTable...")
    # Using a larger capacity keeps load factor low for O(1) average lookup
    lib = LibrarySystem(capacity=1_000_003)
    count = 1_000_000

    start_insert = time.perf_counter()
    for i in range(count):
        lib.catalogue.insert(f"ISBN-{i}", f"Book Title {i}")
    insert_time = time.perf_counter() - start_insert

    start_lookup = time.perf_counter()
    target = lib.catalogue.get(f"ISBN-{count - 1}")
    lookup_time = time.perf_counter() - start_lookup

    assert target == f"Book Title {count - 1}"
    assert len(lib.catalogue) == count
    print(f"   PASS: Inserted {count:,} items in {insert_time:.2f}s | Lookup in {lookup_time * 1000:.4f}ms.")


if __name__ == "__main__":
    test_empty_library()
    test_zero_and_null_values()
    test_large_over_64bit_isbn()
    test_borrow_return_and_waitlist()
    test_merge_sort()
    test_one_million_items()
    print("\nALL TESTS PASSED SUCCESSFULLY.")
