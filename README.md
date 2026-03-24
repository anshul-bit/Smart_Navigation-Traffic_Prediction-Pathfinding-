# Smart_Navigation-Traffic_Prediction-Pathfinding-
# 🚦 Smart Navigation System using AI & Machine Learning

## 📌 Overview

This project implements an **intelligent navigation system** that computes the optimal route between locations using **A* search algorithm** combined with **Machine Learning-based traffic prediction**.

Unlike traditional shortest-path systems, this project focuses on finding the **fastest route** by dynamically adjusting edge weights based on predicted traffic conditions.

---

## 🎯 Key Features

* 🧠 **AI-Based Pathfinding** using A* Algorithm
* 📊 **Machine Learning (Linear Regression)** for traffic-aware cost prediction
* 🗺️ **Interactive Map GUI** (click to select source & destination)
* 🎨 **Multiple Path Visualization** with unique colors
* 📌 **Legend Display** showing route mappings
* 🔁 **Multi-query support** (compare multiple routes simultaneously)
* 📏 **Distance Calculation** for each route

---

## 🧩 Concepts Used

### 🔹 Artificial Intelligence

* Intelligent Agents
* Search Algorithms (A*)
* Heuristic-based optimization

### 🔹 Machine Learning

* Linear Regression
* Feature-based prediction (distance + traffic)

### 🔹 Data Structures

* Graphs (Nodes & Edges)
* Weighted Graph traversal

### 🔹 Mathematics & Statistics

* Cost functions
* Distance computation
* Optimization

---

## 🏗️ Project Structure

```
project/
│
├── graph.py          # Graph creation and traffic assignment
├── model.py          # Machine Learning model (Linear Regression)
├── astar_algo.py     # A* pathfinding implementation
├── main.py           # GUI + execution + visualization
```

---

## ⚙️ How It Works

1. A graph representing a city is created

2. Each road has:

   * Distance
   * Traffic level

3. A **Linear Regression model** predicts travel time:

   ```
   Time = f(distance, traffic)
   ```

4. These predicted times are used as weights

5. The **A*** algorithm computes the fastest path

6. The result is displayed visually on a map

---

## 🖱️ How to Use

1. Run the program:

   ```bash
   python main.py
   ```

2. Click on any node → selects **source**

3. Click another node → selects **destination**

4. The system will:

   * Compute optimal path
   * Display it in a unique color
   * Add it to the legend

5. Repeat clicks to analyze multiple routes

---

## 🎥 Example Usage

* Airport → Temple
* Temple → Theater
* Library → Junction

Each path:

* appears in a different color
* is stored and visualized simultaneously

---

## 🚀 Installation

Install required libraries:

```bash
pip install networkx matplotlib scikit-learn
```

---

## ⚠️ Limitations

* Traffic data is simulated (not real-time)
* Map is a conceptual graph (not real-world GPS)
* Linear regression is basic (can be improved)

---

## 🔮 Future Improvements

* Real-time traffic integration
* Reinforcement learning for adaptive routing
* Animated vehicle simulation
* Web-based interface (React + Flask)
* Integration with real map APIs

---

## 🧠 Learning Outcomes

* Understanding of A* search algorithm
* Practical use of Machine Learning in optimization
* Combining AI + ML in a real-world problem
* Visualization of graph-based systems

---

## 👨‍💻 Author

**Anshul Kumar**
B.Tech CSE Student 25BCE10448

---

## ⭐ Final Note

This project demonstrates how **AI and Machine Learning can work together** to solve real-world problems like traffic navigation by going beyond simple shortest-path algorithms and incorporating dynamic conditions.

---
