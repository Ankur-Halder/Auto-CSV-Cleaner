# Auto-CSV-Clener

## Description

Auto-CSV-Clener is a Python-based automation tool that streamlines the data preprocessing pipeline for CSV datasets. It simplifies data cleaning by automatically handling missing values, encoding categorical variables, scaling numerical features, and dropping irrelevant or user-specified columns. This utility is ideal for data analysts and machine learning enthusiasts looking for a quick and consistent way to prepare raw datasets for modeling.

---

## Features

* Import any CSV file via file path input
* Drop user-specified columns
* Automatically drop columns with more than 30% missing values
* Fill missing values:

  * Categorical: Filled with mode
  * Numerical: Filled with mean
* Encode categorical features using Label Encoding
* Standardize numerical features using StandardScaler
* Export cleaned data to `Export/clean_data.csv`

---

## Requirements

* Python 3.x
* pandas
* numpy
* scikit-learn

Install dependencies using:

```bash
pip install pandas numpy scikit-learn
```

---

## How to Use

1. Clone the repository:

```bash
git clone https://github.com/Ankur-Halder/Auto-CSV-Clener.git
```

2. Run the script:

```bash
python main.py
```

3. Follow the CLI prompts:

   * Enter the path of your dataset (CSV file)
   * Choose columns to remove by selecting their index numbers from the list

4. Cleaned CSV will be saved at:

```
Export/clean_data.csv
```

---

## Example

```
Enter the Path of Your File: sample_data.csv
Import Successfully.
Here are the columns that are found in the Dataset
1 -> id
2 -> name
3 -> age
4 -> salary
5 -> gender
Write The column Numbers Seperated by Comma: 1,2
Dropping column as specified: id
Dropping column as specified: name
Dataset Cleaned and Export Succesfully
```

---

## License

This project is licensed under the MIT License.

---

## Author

**Ankur Halder**
GitHub: [Ankur-Halder](https://github.com/Ankur-Halder)
Email: [ankurhalder451@gmail.com](mailto:ankurhalder451@gmail.com)
