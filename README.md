# Food Delivery Dispatch Simulator

**Course:** Data Structures and Algorithms  
**Language:** C (C11)  
**Authors:**
- PUTTA SHANKAR PRASAD Y N — 4EV25CS149
- RAHUL GOWDA S — 4EV25CS152

## Files
- `food_delivery_dispatch.c` — complete source code
- `4EV25CS149-4EV25CS152.pdf` — five-page A4 mini-project report
- `food_delivery_dispatch` — locally compiled executable (rebuild it when needed)

## Requirements
A C compiler such as GCC.

## Compile
Open a terminal in this directory and run:

```bash
gcc -std=c11 -Wall -Wextra -Wpedantic -O2 food_delivery_dispatch.c -o food_delivery_dispatch
```

## Run

```bash
./food_delivery_dispatch
```

Enter the number of locations (2–10), then enter the adjacency matrix one cell at a time. Location 0 is the dispatch hub. Use 1 for a directed road and 0 when no road exists. Use menu options to place an order, dispatch the next order, list pending orders, or exit.

## Data structures
- **Adjacency matrix:** stores directed road connections.
- **Circular queue:** stores accepted orders in FIFO order.
- **Structure:** groups each order ID with its destination.
- **Breadth-First Search:** checks whether a destination is reachable from hub 0 before accepting an order.

## Limitations
This is a console-based academic simulation. It does not connect to live maps, GPS, restaurants, payments, or delivery agents, and it does not calculate shortest paths or travel times.
