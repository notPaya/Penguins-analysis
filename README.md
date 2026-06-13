# 🐧 Penguin Analysis — Palmer Penguins Dataset

A statistical and visual analysis of the **Palmer Penguins** dataset using Python.  
The project covers exploratory data analysis (EDA), statistical tests, and visualizations across penguin species.

---

## 📁 Project Structure

```
penguins-analiza/
│
├── Penguins.py        # Main Python script — all analysis
├── penguins.csv       # Dataset (344 penguins, 8 variables)
└── README.md
```

---

## 📊 Dataset

**Palmer Penguins** contains data on 344 penguins from 3 Antarctic islands, collected between 2007 and 2009.

| Variable            | Description                          |
|---------------------|--------------------------------------|
| `species`           | Species (Adelie, Chinstrap, Gentoo)  |
| `island`            | Island (Torgersen, Biscoe, Dream)    |
| `bill_length_mm`    | Bill length (mm)                     |
| `bill_depth_mm`     | Bill depth (mm)                      |
| `flipper_length_mm` | Flipper length (mm)                  |
| `body_mass_g`       | Body mass (g)                        |
| `sex`               | Sex                                  |
| `year`              | Year of measurement                  |

---

## 🔍 What the Project Does

### 1. Data Loading & Cleaning
- Loading the dataset and inspecting its structure (`head`, `info`, `describe`)
- Identifying and removing missing values

### 2. Descriptive Statistics
- Mean, median, and standard deviation grouped by species
- Coefficient of variation (CV%) for body mass

### 3. Visualizations
- **Histogram** of flipper length (overall and by species)
- **Violin plots** for 4 measurements across species
- **Scatter plot** with regression line (flipper length vs. body mass)
- **Correlation heatmap** of numeric variables
- **Pairplot** — all variable combinations colored by species

### 4. Statistical Tests
- **Pearson correlation** between flipper length and body mass
- **Independent t-test** (Adelie vs. Chinstrap) for flipper length
- **Cohen's d** — effect size

---

## 🛠️ Installation & Usage

### Requirements
- Python 3.8+
- pip

### Install dependencies

```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Run

```bash
python Penguins.py
```

---

## 📦 Libraries Used

| Library      | Purpose                            |
|--------------|------------------------------------|
| `pandas`     | Data manipulation and analysis     |
| `numpy`      | Numerical operations               |
| `matplotlib` | Base plotting                      |
| `seaborn`    | Statistical visualizations         |
| `scipy`      | Statistical tests                  |

---

## 📈 Key Findings

- Gentoo penguins have the **largest body mass** and **longest flippers**
- There is a **strong positive correlation** between flipper length and body mass (r ≈ 0.87)
- The t-test reveals a **statistically significant difference** in flipper length between Adelie and Chinstrap species

---

## 👤 Author

> Project developed as part of a Python and data analysis course.
