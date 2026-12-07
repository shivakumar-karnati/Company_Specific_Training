# Day 1 – Company Specific Training

## Overview

Day 1 focused on learning Python-based application development, Streamlit fundamentals, and introductory concepts of Generative AI and Retrieval Augmented Generation (RAG).

The practical sessions covered interactive web applications, chatbot development, document loading, text preprocessing, and embedding generation using LangChain and HuggingFace.

## Technologies & Libraries

- Python
- Streamlit
- Ollama
- Gemma
- LangChain
- LangChain Community
- HuggingFace
- Sentence Transformers
- NumPy
- Pandas
- Matplotlib

## Topics Covered

### 1. Streamlit Fundamentals

Learned how to develop interactive web applications using Streamlit.

Topics:
- Streamlit installation and setup.
- Display elements and text.
- Input widgets.
- Text input and number input.
- Buttons and checkboxes.
- Selectbox and radio buttons.
- File uploading.
- Creating login forms.

### 2. AI Chatbot Development

Explored the development of an AI chatbot using Python, Streamlit, and Ollama.

Technologies:
- Streamlit for the user interface.
- Ollama for running local language models.
- Gemma as the language model.

### 3. LangChain Introduction

Explored LangChain components for working with documents and language models.

Topics:
- Document loaders.
- TextLoader for text files.
- PyPDFLoader for PDF documents.
- Loading and extracting document content.

### 4. PDF Document Processing

Practised loading PDF documents using LangChain Community.

Implemented:
- Loading PDF files.
- Extracting text from PDF pages.
- Accessing document content.
- Understanding document metadata.

### 5. HuggingFace Embeddings

Explored text embeddings using HuggingFace and Sentence Transformers.

Model used:

`sentence-transformers/all-MiniLM-L6-v2`

Learned:
- Converting text into numerical vectors.
- Generating embeddings.
- Understanding the role of embeddings in semantic search and RAG applications.

### 6. Introduction to RAG

Explored the basic concepts of Retrieval Augmented Generation (RAG).

Understanding the workflow:

1. Load documents.
2. Extract document content.
3. Split text into smaller chunks.
4. Generate embeddings.
5. Store embeddings in a vector database.
6. Retrieve relevant information.
7. Generate answers using an LLM.

## Project Files

| File | Description |
|---|---|
| `chatbot.py` | Streamlit-based chatbot practice |
| `streamlitControlls.py` | Streamlit widgets and controls |
| `pre_processing.ipynb` | Data preprocessing experiments |
| `cppQ&A.ipynb` | C++ question-answering practice |
| `prac_research_pdf(RAG).ipynb` | PDF processing and RAG experiments |
| `CppData.txt` | C++ text data |
| `testing_data.pdf` | Sample PDF used for document loading and processing |

## Key Learnings

- Developed an understanding of Streamlit application development.
- Learned to create interactive web application components.
- Explored local LLM execution using Ollama.
- Understood how to integrate Gemma with Python applications.
- Learned how to load text and PDF documents using LangChain.
- Explored HuggingFace embedding generation.
- Understood the basic workflow of Retrieval Augmented Generation.

## Tools Used

- Visual Studio Code
- Python
- Jupyter Notebook
- Git and GitHub
- Ollama

## Day 1 Outcome

Completed practical exercises covering Streamlit, Python-based chatbot development, document loading, preprocessing, and introductory RAG concepts.

This repository contains the code, notebooks, and practice files developed during Day 1 of company-specific training.

---

**Training Progress:** Day 1 Completed



# Day 2 – Data Preprocessing and Linear Regression

## Overview

Day 2 of my Company-Specific Training focused on learning data preprocessing techniques and understanding Linear Regression using Python.

I also continued working with the C++ Q&A application.

## Topics Covered

### 1. Data Preprocessing

Learned how to prepare datasets before applying machine learning algorithms.

Topics include:

- Loading datasets using Pandas.
- Handling missing values using `SimpleImputer`.
- Encoding categorical data using `OneHotEncoder`.
- Using `ColumnTransformer`.
- Preparing input features and output labels.

### 2. Linear Regression

Learned the fundamentals of Linear Regression, a supervised machine learning algorithm used to predict continuous numerical values.

Topics include:

- Introduction to Linear Regression.
- Understanding independent and dependent variables.
- Training a Linear Regression model.
- Making predictions using the trained model.
- Understanding the relationship between input and output variables.

### 3. C++ Q&A Application

Continued working on a C++ question-and-answer application using Python.

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Jupyter Notebook
- Streamlit (for the application)

## Project Structure

```text
day_2/
│
├── cppApp.py
├── CppData.txt
├── data_preprocessing2.ipynb
└── linear_regression.ipynb
```

## Files Description

| File Name | Description |
|---|---|
| `cppApp.py` | C++ Q&A application |
| `CppData.txt` | C++ reference data |
| `data_preprocessing2.ipynb` | Data preprocessing practice |
| `linear_regression.ipynb` | Linear Regression implementation |

## Learning Outcome

By the end of Day 2, I gained practical experience with:

- Preparing datasets for machine learning.
- Handling missing values.
- Encoding categorical variables.
- Understanding the fundamentals of Linear Regression.
- Working with Python machine learning libraries.

## Conclusion

Day 2 helped me strengthen my understanding of data preprocessing and machine learning fundamentals. I will continue building my practical knowledge through the upcoming training sessions.

---

**Company-Specific Training – Day 2**

*Learning, Practicing, and Building Every Day!*


# Day 3 – Polynomial Regression

## Overview
On Day 3 of my Company-Specific Training, I focused on understanding Polynomial Regression and practicing Machine Learning concepts using Python and Scikit-learn.

I explored how regression models work, how polynomial features are created, and how models can be used to make predictions.

## Topics Covered

- Introduction to Polynomial Regression
- Understanding Linear Regression
- Polynomial Features
- Polynomial Regression using Scikit-learn
- Selecting Polynomial Degree
- Model Training using `fit()`
- Making Predictions using `predict()`
- Data Visualization using Matplotlib
- Model Evaluation:
  - R² Score
  - Mean Absolute Error (MAE)
  - Mean Squared Error (MSE)
  - Root Mean Squared Error (RMSE)

## Files Included

| File Name | Description |
|---|---|
| `polynomial_regression.ipynb` | Implementation and practice of Polynomial Regression. |
| `project_1.ipynb` | Practical project work using concepts learned during training. |

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Learning Outcomes

- Understood the working of Polynomial Regression.
- Learned how to transform input features using `PolynomialFeatures`.
- Trained regression models using Scikit-learn.
- Learned how to make predictions using trained models.
- Compared Linear and Polynomial Regression.
- Understood different regression evaluation metrics.

## Conclusion

Day 3 helped me strengthen my understanding of regression algorithms and gain practical experience in implementing Machine Learning models using Python.

# Day 4 – Clustering

## Overview
On Day 4 of my Company-Specific Training, I focused on understanding Clustering, an Unsupervised Machine Learning technique.

I explored how clustering algorithms group similar data points and practiced customer segmentation using the K-Means Clustering algorithm.

## Topics Covered

- Introduction to Unsupervised Learning
- Introduction to Clustering
- K-Means Clustering
- Understanding Centroids
- Selecting the Number of Clusters
- Elbow Method
- Within-Cluster Sum of Squares (WCSS)
- Customer Segmentation
- Cluster Visualization
- Silhouette Score for Cluster Evaluation

## Dataset Used

**Mall Customers Dataset**

The dataset contains customer information, including:

- Customer ID
- Gender
- Age
- Annual Income
- Spending Score

The main objective was to group customers based on their Annual Income and Spending Score.

## File Included

| File Name | Description |
|---|---|
| `clustering.ipynb` | Implementation and practice of Clustering using K-Means. |

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Learning Outcomes

- Understood the difference between Supervised and Unsupervised Learning.
- Learned how K-Means Clustering works.
- Understood how to select the number of clusters using the Elbow Method.
- Learned how to train a K-Means model.
- Practiced customer segmentation.
- Visualized different customer groups.
- Learned how to evaluate clustering using the Silhouette Score.

## Conclusion

Day 4 helped me understand Unsupervised Machine Learning and how clustering algorithms can be used to identify patterns and group similar customers.


# Day 5 – Python Libraries Practice

## Overview
On Day 5 of my Company-Specific Training, I focused on practicing important Python libraries used in Data Science and Machine Learning.

I worked with NumPy, Pandas, and Matplotlib to understand numerical operations, data manipulation, and data visualization.

I also worked on a practical project using the concepts learned.

## Topics Covered

### 1. NumPy
- Introduction to NumPy
- Creating Arrays
- Array Operations
- Array Indexing and Slicing
- Mathematical Operations
- Array Manipulation

### 2. Pandas
- Introduction to Pandas
- Series and DataFrames
- Reading CSV Files
- Exploring Datasets
- Selecting Rows and Columns
- Data Filtering
- Handling Missing Values
- Data Manipulation

### 3. Matplotlib
- Introduction to Data Visualization
- Creating Line Plots
- Scatter Plots
- Bar Charts
- Adding Titles and Labels
- Customizing Graphs
- Visualizing Data

### 4. Practical Project
Applied Python library concepts through practical project work.

## Files Included

| File Name | Description |
|---|---|
| `numpyPractice.ipynb` | Practice of NumPy operations and array manipulation. |
| `pandasPractice.ipynb` | Practice of data handling and manipulation using Pandas. |
| `matplotlib_practice.ipynb` | Practice of data visualization using Matplotlib. |
| `project.ipynb` | Practical project work using Python libraries. |

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

## Learning Outcomes

- Learned how to work with NumPy arrays.
- Practiced numerical and mathematical operations.
- Learned how to load and manipulate datasets using Pandas.
- Understood Series and DataFrames.
- Practiced creating different types of visualizations using Matplotlib.
- Improved practical Python programming skills.
- Applied Python library concepts in project work.

## Conclusion

Day 5 helped me improve my Python programming skills and understand how NumPy, Pandas, and Matplotlib are used in Data Science and Machine Learning.