/*
 * FOOD DELIVERY DISPATCH SIMULATOR
 * Data Structures and Algorithms - Mini Project
 * Authors: PUTTA SHANKAR PRASAD Y N (4EV25CS149)
 *          RAHUL GOWDA S (4EV25CS152)
 *
 * Concepts: adjacency matrix, circular queue, BFS, structures,
 *           arrays, functions, and input validation.
 */
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>
#include <string.h>

#define MAX_NODES 10
#define MAX_ORDERS 50
#define INPUT_SIZE 128

typedef struct {
    int order_id;
    int destination;
} Order;

static int graph[MAX_NODES][MAX_NODES];
static int node_count;
static Order orders[MAX_ORDERS];
static int front = 0;
static int rear = -1;
static int order_count = 0;
static int next_order_id = 1001;

/* Reads a complete line and accepts only a valid integer. */
static int read_int(const char *prompt, int *value)
{
    char input[INPUT_SIZE];
    char *end;
    long parsed;

    printf("%s", prompt);
    if (fgets(input, sizeof(input), stdin) == NULL)
        return 0;

    errno = 0;
    parsed = strtol(input, &end, 10);
    if (end == input || errno == ERANGE || parsed < INT_MIN || parsed > INT_MAX) {
        printf("Invalid input. Enter a whole number.\n");
        return 0;
    }

    while (*end == ' ' || *end == '\t' || *end == '\r' || *end == '\n')
        end++;
    if (*end != '\0') {
        printf("Invalid input. Enter only one whole number.\n");
        return 0;
    }

    *value = (int)parsed;
    return 1;
}

static int enqueue_order(Order order)
{
    if (order_count >= MAX_ORDERS)
        return 0;

    rear = (rear + 1) % MAX_ORDERS;
    orders[rear] = order;
    order_count++;
    return 1;
}

static int dequeue_order(Order *order)
{
    if (order_count == 0)
        return 0;

    *order = orders[front];
    front = (front + 1) % MAX_ORDERS;
    order_count--;

    if (order_count == 0) {
        front = 0;
        rear = -1;
    }
    return 1;
}

/* BFS checks whether a directed route exists from hub node 0. */
static int check_route(int destination)
{
    int visited[MAX_NODES] = {0};
    int bfs_queue[MAX_NODES];
    int head = 0, tail = 0;

    visited[0] = 1;
    bfs_queue[tail++] = 0;

    while (head < tail) {
        int current = bfs_queue[head++];
        int neighbour;

        if (current == destination)
            return 1;

        for (neighbour = 0; neighbour < node_count; neighbour++) {
            if (graph[current][neighbour] == 1 && !visited[neighbour]) {
                visited[neighbour] = 1;
                bfs_queue[tail++] = neighbour;
            }
        }
    }
    return 0;
}

static void create_order(void)
{
    int destination;
    Order order;

    if (order_count >= MAX_ORDERS) {
        printf("Order queue is full. Dispatch an order before adding another.\n");
        return;
    }

    if (!read_int("Enter destination node (0 is the hub): ", &destination))
        return;

    if (destination < 0 || destination >= node_count) {
        printf("Destination must be between 0 and %d.\n", node_count - 1);
        return;
    }

    if (!check_route(destination)) {
        printf("No route exists from hub 0 to node %d. Order rejected.\n", destination);
        return;
    }

    order.order_id = next_order_id++;
    order.destination = destination;
    if (enqueue_order(order))
        printf("Order %d accepted for destination node %d.\n", order.order_id, destination);
}

static void dispatch_next(void)
{
    Order order;

    if (!dequeue_order(&order)) {
        printf("No pending orders to dispatch.\n");
        return;
    }
    printf("Dispatching order %d to node %d.\n", order.order_id, order.destination);
}

static void show_pending(void)
{
    int i;

    if (order_count == 0) {
        printf("There are no pending orders.\n");
        return;
    }

    printf("\nPending orders (First In, First Out):\n");
    for (i = 0; i < order_count; i++) {
        int index = (front + i) % MAX_ORDERS;
        printf("Order %d -> destination node %d\n",
               orders[index].order_id, orders[index].destination);
    }
}

static int read_graph(void)
{
    int i, j, edge;

    printf("\nEnter the road connections as a %d x %d adjacency matrix.\n",
           node_count, node_count);
    printf("Enter 1 if a directed road exists; otherwise enter 0.\n");
    printf("Location 0 is the delivery hub.\n");

    for (i = 0; i < node_count; i++) {
        for (j = 0; j < node_count; j++) {
            char prompt[80];
            (void)snprintf(prompt, sizeof(prompt), "Road from %d to %d (0/1): ", i, j);

            if (!read_int(prompt, &edge)) {
                j--;
                continue;
            }
            if (edge != 0 && edge != 1) {
                printf("Enter only 0 or 1.\n");
                j--;
                continue;
            }
            graph[i][j] = edge;
        }
    }
    return 1;
}

int main(void)
{
    int choice = 0;

    printf("==========================================\n");
    printf("       FOOD DELIVERY DISPATCH SYSTEM\n");
    printf("==========================================\n");

    for (;;) {
        if (read_int("Enter number of locations (2-10): ", &node_count) &&
            node_count >= 2 && node_count <= MAX_NODES)
            break;
        printf("Number of locations must be between 2 and %d.\n", MAX_NODES);
    }

    read_graph();

    do {
        printf("\n------------- MAIN MENU -------------\n");
        printf("1. Place a new delivery order\n");
        printf("2. Dispatch next order\n");
        printf("3. Show pending orders\n");
        printf("4. Exit\n");

        if (!read_int("Enter choice: ", &choice))
            continue;

        switch (choice) {
            case 1:
                create_order();
                break;
            case 2:
                dispatch_next();
                break;
            case 3:
                show_pending();
                break;
            case 4:
                printf("Simulator closed.\n");
                break;
            default:
                printf("Invalid choice. Select a number from 1 to 4.\n");
        }
    } while (choice != 4);

    return EXIT_SUCCESS;
}
