[ START ]
   │
   ▼
┌──────────────────────────────────────────────┐
│ 1. SETUP PHASE                               │
│ - Define list of files: [f1, f2, f3, f4, f5] │
│ - Initialize: Total_Lines = 0                │
└──────────────────────────────────────────────┘
   │
   ▼
┌──────────────────────────────────────────────┐
│ 2. CREATE WORKER POOL                        │
│ - ThreadPoolExecutor(max_workers=5)          │
│ - (Spawns 5 background threads simultaneously)│
└──────────────────────────────────────────────┘
   │
   ▼
┌──────────────────────────────────────────────┐
│ 3. DISPATCH TASKS (The .map() function)      │
│ - Assign f1 to Thread 1                      │
│ - Assign f2 to Thread 2                      │
│ - Assign f3 to Thread 3                      │
│ - Assign f4 to Thread 4                      │
│ - Assign f5 to Thread 5                      │
└──────────────────────────────────────────────┘
   │
   ├─────────────┬─────────────┬─────────────┬─────────────┐
   ▼             ▼             ▼             ▼             ▼
┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐
│Thread 1│    │Thread 2│    │Thread 3│    │Thread 4│    │Thread 5│
├────────┤    ├────────┤    ├────────┤    ├────────┤    ├────────┤
│Open f1 │    │Open f2 │    │Open f3 │    │Open f4 │    │Open f5 │
│Count L │    │Count L │    │Count L │    │Count L │    │Count L │
│Return  │    │Return  │    │Return  │    │Return  │    │Return  │
└───┬────┘    └───┬────┘    └───┬────┘    └───┬────┘    └───┬────┘
   │             │             │             │             │
   └─────────────┴─────────────┼─────────────┴─────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────┐
│ 4. GATHER RESULTS (The results iterator)     │
│ - Wait for all 5 threads to finish           │
│ - Collect results: [100, 200, 150, 300, 50]  │
└──────────────────────────────────────────────┘
   │
   ▼
┌──────────────────────────────────────────────┐
│ 5. AGGREGATION PHASE                         │
│ - Loop through results                       │
│ - Total_Lines = Total_Lines + result         │
└──────────────────────────────────────────────┘
   │
   ▼
┌──────────────────────────────────────────────┐
│ 6. OUTPUT                                    │
│ - Print("Total Lines: 800")                  │
└──────────────────────────────────────────────┘
   │
   ▼
[ END ]
