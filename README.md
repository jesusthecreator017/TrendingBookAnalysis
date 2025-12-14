# 📚 Bestselling Books Analysis

A lightweight data analysis project exploring Amazon bestselling books using **Python** and **pandas**.

---

## 📊 Dataset
The dataset contains Amazon bestselling books with the following features:
- **Title** – Book name  
- **Author** – Book author  
- **Rating** – Amazon user rating  
- **Reviews** – Number of user reviews  
- **Price** – Book price (as of 2020)  
- **Publication Year** – Year the book ranked  
- **Genre** – Fiction or Non-Fiction  

---

## 🔍 Analysis Performed
- Inspected dataset structure and summary statistics  
- Removed duplicate entries  
- Cleaned and renamed columns  
- Analyzed:
  - 📖 **Most frequent authors**
  - ⭐ **Average rating by genre**

---

## 📁 Output Files
Analysis results are exported to:
- `out/author_counts.csv`
- `out/avg_rating_by_genre.csv`

---

## 🛠️ Tech Stack
- Python  
- pandas  

---

## ▶️ How to Run
```bash
pip install pandas
python analysis.py
