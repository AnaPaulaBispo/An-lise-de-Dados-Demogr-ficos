import pandas as pd

def calculate_demographic_data(print_data=True):
    df = pd.read_csv('data/adult.data.csv')
    race_count = df['race'].value_counts()
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)
    total_count = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round((bachelors_count / total_count) * 100, 1)
    higher_education_levels = ['Bachelors', 'Masters', 'Doctorate']
    higher_education = df[df['education'].isin(higher_education_levels)]
    lower_education = df[~df['education'].isin(higher_education_levels)]
    higher_education_rich = round(
        len(higher_education[higher_education['salary'] == '>50K']) / len(higher_education) * 100, 1
    )
    lower_education_rich = round(
        len(lower_education[lower_education['salary'] == '>50K']) / len(lower_education) * 100, 1
    )
    min_work_hours = df['hours-per-week'].min()
    num_min_workers = len(df[df['hours-per-week'] == min_work_hours])
    rich_min_workers = len(
        df[(df['hours-per-week'] == min_work_hours) & (df['salary'] == '>50K')]
    )
    rich_percentage = round((rich_min_workers / num_min_workers) * 100, 1)
    country_salary_counts = df.groupby(['native-country', 'salary']).size().unstack(fill_value=0)
    country_salary_counts['total'] = country_salary_counts['>50K'] + country_salary_counts['<=50K']
    country_salary_counts['percentage_rich'] = (country_salary_counts['>50K'] / country_salary_counts['total']) * 100
    highest_earning_country = country_salary_counts['percentage_rich'].idxmax()
    highest_earning_country_percentage = round(country_salary_counts['percentage_rich'].max(), 1)
    india_high_earners = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_high_earners['occupation'].mode()[0]

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work hours: {min_work_hours} hours/week")
        print(f"Percentage of people who work minimum hours and have a salary of >50K: {rich_percentage}%")
        print(f"Country with highest percentage of rich people: {highest_earning_country}")
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupation in India for those who earn >50K:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
