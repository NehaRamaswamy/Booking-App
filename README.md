# 🎬 Movie Ticket Booking System

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)

A simple yet elegant **console-based movie ticket booking application** built in Python. This system allows users to book tickets for multiple movies through different booking platforms (BookMyShow and Paytm). It leverages the **Singleton design pattern** to ensure that each movie's ticket inventory is shared and persistent across sessions, preventing overbooking and maintaining state.

Perfect for learning OOP concepts, design patterns, and basic input validation in Python!

## ✨ Features

- **Three Exciting Movies**: Book tickets for *Movie1* (150 seats), *Movie2* (200 seats), or *Movie3* (180 seats).
- **Dual Booking Platforms**: Choose between *BookMyShow* (`Bookmys()`) or *Paytm* (`Paytm()`) interfaces – both offer the same seamless experience.
- **Singleton Pattern**: Ensures only one instance per movie class, so ticket counts are updated globally and persist across multiple bookings.
- **User -Friendly Input**: Interactive console prompts for movie selection and ticket count.
- **Validation & Feedback**: Checks for valid ticket counts (1 to available seats) and provides success/error messages.
- **No External Dependencies**: Pure Python – runs anywhere with Python 3.8+.

## 🛠️ Tech Stack

- **Language**: Python 3.8+
- **Design Pattern**: Singleton (implemented via decorator)
- **Input Handling**: Built-in `input()` and `print()` for console interaction

## Booking Flow
- User selects a platform (`Bookmys() or Paytm()`).
- Choose a movie (1-3).
- Enter ticket count – system validates and deducts from available seats.
- Bookings are persistent: If you book 5 tickets for Movie1 via BookMyShow, Paytm will see only 145 left!
