import pandas as pd

def calculate_demographic_data(file_path='adult.data.csv'):
    # Read the dataset
    df = pd.read_csv(file_path)

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    total_people = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

    # 4. Percentage of people with advanced education making >50K
    advanced_edu = ['Bachelors', 'Masters', 'Doctorate']
    advanced_edu_df = df[df['education'].isin(advanced_edu)]
    higher_education_rich = round((len(advanced_edu_df[advanced_edu_df['salary'] == '>50K']) / len(advanced_edu_df)) * 100, 1)

    # 5. Percentage of people without advanced education making >50K
    non_advanced_df = df[~df['education'].isin(advanced_edu)]
    lower_education_rich = round((len(non_advanced_df[non_advanced_df['salary'] == '>50K']) / len(non_advanced_df)) * 100, 1)

    # 6. Minimum number of hours a person works per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of people who work minimum hours and earn >50K
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage_min_workers = round((len(min_workers[min_workers['salary'] == '>50K']) / len(min_workers)) * 100, 1)

    # 8. Country with highest percentage of people earning >50K
    country_counts = df['native-country'].value_counts()
    rich_country_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_rich_percentage = (rich_country_counts / country_counts * 100).round(1)
    highest_earning_country = country_rich_percentage.idxmax()
    highest_earning_country_percentage = country_rich_percentage.max()

    # 9. Most popular occupation for those who earn >50K in India
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax() if not india_rich.empty else None

    # Return all results in a dictionary
    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage_min_workers': rich_percentage_min_workers,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }