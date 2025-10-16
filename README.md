# 📚 Smart Library Search Optimization using Optimal Binary Search Tree (OBST)

## 🎯 Aim
To construct an **Optimal Binary Search Tree (OBST)** that minimizes the average search time for frequently accessed book IDs in a university's digital library system.

---

## 🧠 Problem Statement
The digital library stores book IDs in a binary search tree for efficient lookup.  
To minimize the average search time:
- Each book ID has a probability of successful search `p[i]`.
- Each gap between book IDs has a probability of unsuccessful search `q[i]`.

The goal is to determine the **minimum expected search cost** and **optimal BST structure**.

---

## 🧮 Example Input

Number of Book IDs (n): 4
Keys: 10 20 30 40
P[i]: 0.1 0.2 0.4 0.3
Q[i]: 0.05 0.1 0.05 0.05 0.1
