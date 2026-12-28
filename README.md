# Restaurant Analytics and Rating Prediction

**An End-to-End Data Science and Machine Learning Project**

Developed as part of the **Cognifyz Technologies Data Science Internship Program**.

---

## 1. Project Overview

This project focuses on analyzing restaurant-related data to identify patterns in restaurant distribution, customer preferences, pricing, ratings and service availability.

The project applies data analysis, exploratory data analysis, feature engineering, data visualization and supervised machine learning to extract meaningful insights from a restaurant dataset.

Additionally, an interactive web-based analytics dashboard was developed using Streamlit and Plotly. The dashboard allows users to explore restaurant information, compare different attributes, filter records and estimate restaurant ratings using a trained Random Forest regression model.

### Live Dashboard

Explore the deployed application:

[Launch Restaurant Intelligence Dashboard](https://restaurant-intelligence-thejss10.streamlit.app/)

### Project Objectives

- Analyze restaurant distribution across different cities.
- Explore restaurant ratings and pricing patterns.
- Identify popular cuisines based on customer engagement.
- Investigate table booking and online delivery availability.
- Understand relationships between restaurant characteristics and customer ratings.
- Develop and evaluate regression models for restaurant rating prediction.
- Build an interactive dashboard to present analytical findings.

---

## 2. Dataset Description

The project uses a restaurant dataset containing information about restaurant locations, cuisines, pricing, customer ratings, customer votes and available services.

### Dataset Statistics

| Attribute | Details |
|---|---:|
| Original Records | 9,551 |
| Original Features | 21 |
| Processed Features | 25 |
| Cities Represented | 141 |
| Missing Cuisine Values | 9 |
| Duplicate Records | 0 |
| Restaurants with Zero Ratings | 2,148 |
| Rated Restaurant Records | 7,403 |

### Important Dataset Features

| Feature | Description |
|---|---|
| Restaurant ID | Unique restaurant identifier |
| Restaurant Name | Name of the restaurant |
| City | City in which the restaurant is located |
| Address | Restaurant address |
| Locality | Restaurant locality |
| Cuisines | Cuisine types offered |
| Average Cost for Two | Average estimated dining cost for two people |
| Price Range | Restaurant price category |
| Aggregate Rating | Overall restaurant rating |
| Rating Color | Colour classification of the rating |
| Rating Text | Text classification of the rating |
| Votes | Number of customer votes |
| Has Table Booking | Availability of table booking |
| Has Online Delivery | Availability of online delivery |

### Data Preprocessing

The dataset was examined and prepared before conducting the analysis.

The preprocessing workflow included:

- Inspecting dataset dimensions and column information.
- Identifying missing values.
- Checking for duplicate records.
- Examining categorical and numerical features.
- Separating rated and unrated restaurants for machine learning.
- Preparing categorical variables for model training.
- Creating additional features through feature engineering.

Restaurants with an aggregate rating of zero were treated as unrated records and excluded from the predictive modelling dataset.

The original dataset was retained, while the processed dataset was saved separately.

---

## 3. Technologies and Tools

The project was developed using Python and its data science ecosystem.

| Technology | Application |
|---|---|
| Python | Primary programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts and visualizations |
| Scikit-learn | Machine learning and model evaluation |
| Streamlit | Interactive dashboard development |
| Joblib | Saving and loading trained models |
| Jupyter Notebook | Data analysis and experimentation |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project hosting |

---

## 4. Project Structure

The project is organized into separate directories for datasets, internship tasks, machine learning models and the interactive dashboard.

```text
Cognifyz_Internship/
│
├── Dataset/
│   ├── Dataset .csv
│   └── Processed_Restaurant_Data.csv
│
├── Level_2/
│   ├── Task_1.ipynb
│   ├── Task_2.ipynb
│   └── Task_3.ipynb
│
├── Level_3/
│   ├── Task_1.ipynb
│   ├── Task_2.ipynb
│   ├── Task_3.ipynb
│   ├── Task_3_Charts/
│   │   ├── rating_histogram.png
│   │   ├── rating_boxplot.png
│   │   ├── city_ratings.png
│   │   ├── cuisine_ratings.png
│   │   ├── price_ratings.png
│   │   ├── votes_ratings.png
│   │   ├── booking_ratings.png
│   │   └── correlation_heatmap.png
│   └── restaurant_rating_model.pkl
│
├── Dashboard/
│   ├── app.py
│   └── restaurant_model_bundle.pkl
│
├── screenshots/
│   ├── overview.png
│   ├── restaurant_analysis.png
│   ├── customer_preferences.png
│   ├── service_analysis.png
│   └── rating_prediction.png
│
├── README.md
└── requirements.txt
```

---

# 5. Internship Tasks and Implementation

The project covers six tasks from Level 2 and Level 3 of the Cognifyz Data Science Internship Program.

## Level 2: Data Analysis and Feature Engineering

### Task 1: Restaurant Services Analysis

Analyzed the availability of table booking and online delivery services among restaurants.

The analysis focused on:

- Distribution of restaurants offering table booking.
- Distribution of restaurants offering online delivery.
- Comparison of average restaurant ratings based on table booking availability.
- Relationship between price range and online delivery availability.

**Key Findings**

| Analysis | Result |
|---|---:|
| Restaurants offering table booking | 12.12% |
| Restaurants without table booking | 87.88% |
| Restaurants offering online delivery | 25.66% |
| Restaurants without online delivery | 74.34% |
| Average rating with table booking | 3.44 |
| Average rating without table booking | 2.56 |

Online delivery availability varied across price categories, with the highest availability observed in Price Range 2.

### Task 2: Price Range Analysis

Explored restaurant pricing patterns and investigated their relationship with aggregate ratings.

The analysis included:

- Distribution of restaurants across different price ranges.
- Identification of the most common price category.
- Calculation of average ratings for each price range.
- Comparison of restaurant ratings across pricing categories.
- Visualization of price range and rating patterns.

The analysis helped identify differences in restaurant distribution and customer ratings across pricing segments.

### Task 3: Feature Engineering

Created additional features to improve the dataset and prepare it for further analysis and machine learning.

The following features were engineered:

| Feature | Description |
|---|---|
| Restaurant Name Length | Number of characters in the restaurant name |
| Address Length | Number of characters in the restaurant address |
| Has Table Booking | Binary representation of table booking availability |
| Has Online Delivery | Binary representation of online delivery availability |

Categorical service attributes were converted into numerical representations:

- Yes = 1
- No = 0

The processed dataset was saved as `Processed_Restaurant_Data.csv`.

---

## Level 3: Machine Learning and Visualization

### Task 1: Predictive Modeling

Developed regression models to estimate restaurant aggregate ratings using restaurant characteristics and customer engagement information.

#### Dataset Preparation

Restaurants with zero aggregate ratings were excluded from the predictive modelling dataset.

The resulting dataset contained 7,403 rated restaurant records.

The following features were selected:

- Price Range
- Average Cost for Two
- Votes
- Has Table Booking
- Has Online Delivery
- Restaurant Name Length
- Address Length
- City
- Cuisines

Categorical features, particularly City and Cuisines, were converted into numerical representations using one-hot encoding.

The resulting feature matrix contained 1,863 features.

#### Training and Testing

The dataset was divided into training and testing subsets.

| Dataset | Records |
|---|---:|
| Training Set | 5,922 |
| Testing Set | 1,481 |
| Total | 7,403 |

#### Models Implemented

Three regression algorithms were trained and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

#### Model Evaluation

The models were evaluated using three regression metrics:

**Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted ratings.

**Root Mean Squared Error (RMSE):** Measures prediction error while penalizing larger errors more heavily.

**R² Score:** Measures how much of the variation in the target variable is explained by the model.

#### Model Performance Results

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 0.300058 | 0.383887 | 0.523510 |
| Decision Tree Regressor | 0.291031 | 0.398277 | 0.487116 |
| Random Forest Regressor | **0.257408** | **0.347121** | **0.610408** |

The Random Forest Regressor achieved the lowest MAE and RMSE and the highest R² score among the evaluated models.

Therefore, it was selected as the final model for the dashboard prediction feature.

The trained model was saved using Joblib for subsequent integration.

### Task 2: Customer Preference Analysis

Analyzed customer preferences using cuisine information and customer votes.

The analysis included:

- Identifying the most popular cuisines based on total customer votes.
- Calculating average restaurant ratings for individual cuisines.
- Identifying highly rated cuisines.
- Comparing cuisine popularity and customer engagement.
- Filtering cuisines based on a minimum restaurant count to improve comparison reliability.

Cuisine information was separated into individual cuisine categories to enable cuisine-level analysis.

### Task 3: Data Visualization

Created visualizations to explore restaurant characteristics and identify patterns in the dataset.

The following visualizations were developed:

| Visualization | Purpose |
|---|---|
| Rating Histogram | Understand the distribution of restaurant ratings |
| Rating Boxplot | Examine rating spread and potential outliers |
| City Ratings | Compare average restaurant ratings across cities |
| Cuisine Ratings | Compare ratings across cuisine categories |
| Price Ratings | Investigate ratings across price ranges |
| Votes vs Ratings | Examine the relationship between customer votes and ratings |
| Booking Ratings | Compare ratings based on table booking availability |
| Correlation Heatmap | Explore relationships between numerical features |

The charts were generated using Python visualization libraries and saved as image files for documentation.

---

# 6. Interactive Restaurant Analytics Dashboard

In addition to the internship notebook tasks, an interactive dashboard was developed using Streamlit and Plotly.

The dashboard integrates restaurant data analysis, interactive visualizations, filtering functionality and the trained machine learning model into a single application.

### Dashboard Sections

#### 1. Overview

Provides a summary of the restaurant dataset.

Features:

- Total number of restaurants.
- Average aggregate rating.
- Total customer votes.
- Number of cities represented.
- Restaurant rating distribution.
- Restaurant distribution by price range.
- Top cities by restaurant count.

#### 2. Restaurant Analysis

Allows users to explore restaurant information through interactive filters.

Features:

- City selection.
- Price range filtering.
- Total restaurants in the filtered dataset.
- Average restaurant rating.
- Average cost for two.
- Average rating by price range.
- Restaurant count by city.
- Interactive restaurant records table.
- Download filtered restaurant records as CSV.

#### 3. Customer Preferences

Provides insights into cuisine popularity and customer preferences.

Features:

- Top 10 most popular cuisines based on customer votes.
- Highest-rated cuisines.
- Cuisine-level average rating comparison.
- Restaurant count for each cuisine.
- Cuisine analysis table.

#### 4. Service Analysis

Examines restaurant service availability and its relationship with customer ratings.

Features:

- Table booking availability distribution.
- Online delivery availability distribution.
- Average ratings based on table booking availability.
- Online delivery availability across price ranges.

#### 5. Rating Prediction

Integrates the trained Random Forest regression model into the dashboard.

Users can provide restaurant information through an interactive form.

Input features include:

- Restaurant Name
- City
- Price Range
- Average Cost for Two
- Cuisine
- Restaurant Address
- Table Booking Availability
- Online Delivery Availability
- Number of Customer Votes

The application processes the input, applies categorical encoding, aligns the features with the model's training feature structure and generates a predicted aggregate rating.

The prediction result is displayed on a scale of 0 to 5, together with a rating category.

---

# 7. Dashboard Screenshots

The following screenshots demonstrate the application's interface and functionality.

### Overview

![Restaurant Analytics Overview](screenshots/overview.png)

### Restaurant Analysis

![Restaurant Analysis](screenshots/restaurant_analysis.png)

### Customer Preferences

![Customer Preferences](screenshots/customer_preferences.png)

### Service Analysis

![Service Analysis](screenshots/service_analysis.png)

### Rating Prediction

![Rating Prediction](screenshots/rating_prediction.png)

---

# 8. Installation and Execution

Follow these instructions to run the project locally.

### Prerequisites

- Python 3.10 or later.
- Visual Studio Code or another Python development environment.
- Git.
- Required Python libraries.

### Step 1: Clone the Repository

```bash
git clone https://github.com/thejss10/Restaurant-Analytics-and-Rating-Prediction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Restaurant-Analytics-and-Rating-Prediction
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run Dashboard/app.py
```

Alternatively, on Windows systems using the Python launcher:

```powershell
py -m streamlit run Dashboard/app.py
```

The application will start locally and provide a URL to access the dashboard through a web browser.

---

# 9. Requirements

The project uses the following Python packages:

```text
pandas
numpy
matplotlib
seaborn
plotly
scikit-learn
streamlit
joblib
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# 10. Model Limitations and Considerations

The rating prediction model is an experimental regression model developed using historical restaurant information.

The following limitations should be considered:

- Predictions depend on the features supplied to the model.
- Customer votes are included as an input feature. This information may not be available when evaluating a newly opened restaurant.
- City and cuisine categories are encoded using the categories present in the training dataset.
- The model's performance is based on the selected training and testing split.
- Predicted ratings are estimates and should not be interpreted as guaranteed customer ratings.
- The model demonstrates predictive modelling on the available dataset rather than establishing causal relationships between restaurant attributes and customer ratings.

---

# 11. Key Learnings

This project provided practical experience in the following areas:

- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Handling missing values and categorical variables.
- Feature engineering.
- Data visualization and interpretation.
- Regression-based machine learning.
- Model evaluation using MAE, RMSE and R².
- One-hot encoding and feature alignment.
- Saving and loading trained machine learning models.
- Developing interactive dashboards using Streamlit.
- Integrating machine learning models into applications.
- Organizing and documenting a complete data science project.

---

# 12. Future Improvements

Potential areas for further development include:

- Improving model performance through hyperparameter optimization.
- Evaluating additional regression algorithms.
- Exploring alternative feature selection techniques.
- Developing more detailed geographical analysis.
- Improving dashboard filtering and data exploration capabilities.
- Evaluating model performance on additional restaurant datasets.
- Investigating prediction approaches that do not depend on customer vote counts.

---

# 13. Author

**Thejus M**

Electronics and Communication Engineering Student

Data Science Intern – Cognifyz Technologies

GitHub: [thejss10](https://github.com/thejss10)

LinkedIn: [Add your LinkedIn profile URL]

---

# 14. Acknowledgement

This project was developed as part of the Cognifyz Technologies Data Science Internship Program.

I would like to acknowledge Cognifyz Technologies for providing the opportunity to work on practical data analysis, visualization and machine learning tasks.

---

**Project:** Restaurant Analytics and Rating Prediction  
**Domain:** Data Science and Machine Learning  
**Primary Language:** Python  
**Dashboard Framework:** Streamlit  
**Machine Learning Algorithm:** Random Forest Regression