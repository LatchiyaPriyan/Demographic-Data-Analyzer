Python 3.9.6 (tags/v3.9.6:db3ff76, Jun 28 2021, 15:26:21) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # How many people of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # What is the average age of men?
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    # What percentage of people with advanced education (Bachelors, Masters, Doctorate) make >50K?
    advanced_education = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    higher_education = df[advanced_education]
    higher_education_rich = round(
        (higher_education["salary"] == ">50K").mean() * 100, 1
    )

    # What percentage of people without advanced education make >50K?
    lower_education = df[~advanced_education]
    lower_education_rich = round(
        (lower_education["salary"] == ">50K").mean() * 100, 1
    )

    # What is the minimum number of hours a person works per week?
    min_work_hours = df["hours-per-week"].min()

    # What percentage of people who work minimum hours per week earn >50K?
    min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_percentage = round(
        (min_workers["salary"] == ">50K").mean() * 100, 1
    )

    # What country has the highest percentage of people earning >50K?
    country_salary = (
        df.groupby("native-country")["salary"]
        .apply(lambda x: (x == ">50K").mean() * 100)
    )

    highest_earning_country = country_salary.idxmax()
    highest_earning_country_percentage = round(country_salary.max(), 1)

    # Most popular occupation for those earning >50K in India
    india_rich = df[
        (df["native-country"] == "India") & (df["salary"] == ">50K")
    ]
    top_IN_occupation = india_rich["occupation"].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print(
            "Percentage with higher education that earn >50K:",
            higher_education_rich,
        )
        print(
            "Percentage without higher education that earn >50K:",
            lower_education_rich,
        )
        print("Min work time:", min_work_hours)
        print(
            "Percentage of rich among those who work fewest hours:",
            rich_percentage,
        )
        print("Country with highest percentage of rich:", highest_earning_country)
        print(
            "Highest percentage of rich people in country:",
            highest_earning_country_percentage,
        )
        print("Top occupations in India for those who earn >50K:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }
