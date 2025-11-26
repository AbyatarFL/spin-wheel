# 🎡 DSPK Door Prize Session -- Streamlit App

This Streamlit application is designed to manage a **dual-wheel door
prize system** for events such as company gatherings.\
It allows you to upload two different participant lists, spin each
wheel, animate the selection process, and automatically remove selected
winners from both wheels.

------------------------------------------------------------------------

## ✨ Features

### 🎯 Two Independent Prize Wheels

-   **Wheel 1** -- Regular door prizes\
-   **Wheel 2** -- Grand prizes\
-   Each wheel loads its own Excel file.

### 📂 Excel File Support

Upload `.xlsx` files containing: - **Name** (required) - **Info**
(optional)

If only one column is provided, it will be treated as `Name`.

### 🎡 Realistic Spin Animation

Each draw includes: - Rapid name flickering - Final selection reveal -
Mini winner announcement box - Confetti animation & Streamlit balloons

### 🔁 Automatic Cross-Wheel Removal

When a name is selected from either wheel: - It is automatically removed
from **both wheels** to avoid double-winning.

### 🎉 Visual Prize Tracking

Each wheel shows the **last selected winners** in a styled highlight
box.

### 🥇 Pie-Chart Wheel Visualization

Participants appear in a **Plotly pie chart**, acting as a visual wheel.

### 🔄 Full Reset Control

A button is available to reset the entire session, clearing: - Uploaded
lists\
- Wheel states\
- Selected winner history

------------------------------------------------------------------------

## 📦 Installation

### 1. Clone / download this project:

``` bash
git clone <your-repo-url>
cd doorprize-app
```

### 2. Install dependencies:

``` bash
pip install streamlit pandas plotly openpyxl
```

### 3. Run the App:

``` bash
streamlit run app.py
```

------------------------------------------------------------------------

## 📁 Excel Format Example

### Option A (2 columns)

  Name            Info
  --------------- -----------
  John Doe        Dept A
  Maria Lestari   VIP Guest

### Option B (1 column)

  Name
  ---------------
  John Doe
  Maria Lestari

------------------------------------------------------------------------

## 🚀 Usage Flow

1.  Upload Excel files for **Wheel 1** and **Wheel 2**\
2.  Choose how many winners to select\
3.  Click **Spin**\
4.  Enjoy the animation and winner reveal\
5.  Selected participants are removed from both wheels\
6.  Continue until all names are exhausted\
7.  Use **Reset Everything** to restart

------------------------------------------------------------------------

## 🛠️ Notes

-   The app uses `session_state` to persist data during runtime\
-   Selected names never repeat due to cross-wheel removal\
-   The system supports selecting multiple winners in one click\
-   Spinning effect duration can be adjusted in the `spin_animation()`
    function

------------------------------------------------------------------------

## 📜 License

This project is free to use and modify for your event or organization.

------------------------------------------------------------------------

## 🙌 Credits

Developed with ❤️ using: - Streamlit\
- Python\
- Plotly
