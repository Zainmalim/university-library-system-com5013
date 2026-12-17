# University Library Management System (COM5013)

An object-oriented **University Library Management System** built in **Python** for **COM5013 Algorithms and Data Structures** (Bucks New University). The application models library storage, searching, borrowing, returning, reservation waitlists, and catalogue sorting using custom data structures and algorithms.

---

## Features
* **Fast ISBN Lookup:** Add, search, and remove library items in $O(1)$ average time using a custom **Hash Table with Separate Chaining**.
* **Catalogue Sorting:** Sort the entire catalogue by `title`, `author`, `year`, or `isbn` with guaranteed $O(n \log n)$ performance using **Merge Sort**.
* **Loan & Waitlist Management:** Borrow books with due dates, return items, and manage unavailable book reservations using a **FIFO Queue (`collections.deque`)**.
* **Interactive CLI Demo:** Run `main.py` for a menu-driven demonstration of all core features.
* **Automated Testing Suite:** Covers normal usage, edge cases, and a 1,000,000-item stress test.

---

## Data Structures & Algorithms

| Component | Chosen Approach | Average Case | Worst Case | Why It Fits |
| :--- | :--- | :--- | :--- | :--- |
| **Book Storage (ISBN Lookup)** | Custom Hash Table (Separate Chaining) | $O(1)$ | $O(n)$ | Fast lookups as the catalogue grows; handles collisions gracefully without strict capacity limits. |
| **Catalogue Sorting** | Merge Sort | $O(n \log n)$ | $O(n \log n)$ | Predictable performance across all cases and stable sorting for identical keys. |
| **Reservation Waitlist** | FIFO Queue (`collections.deque`) | $O(1)$ | $O(1)$ | Serves students strictly in the order they requested an unavailable book. |

---

## Project Structure
* `models.py` — `Book` and `Loan` OOP classes.
* `hash_table.py` — Custom `HashTable` using separate chaining and a polynomial rolling hash (supports >64-bit integer ISBNs).
* `library_system.py` — `LibrarySystem` class integrating the hash table, `merge_sort`, borrowing/returning, and FIFO waitlists.
* `main.py` — Interactive command-line interface pre-loaded with sample university books.
* `test_library.py` — Unit, edge-case, and stress tests (empty library, zero/null values, >64-bit ISBNs, FIFO ordering, Merge Sort, and 1,000,000 items).

---

## How to Run

### 1. Run the Interactive Demo
```bash
python main.py
