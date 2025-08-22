import pandas as pd


def calculate_demographic_data(print_data=True):
    # Lê os dados do arquivo CSV
    df = pd.read_csv('adult.data.csv')

    # Quantas pessoas de cada raça estão representadas neste conjunto de dados?
    race_count = df['race'].value_counts()

    # Qual é a idade média dos homens?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # Qual é a porcentagem de pessoas que possuem bacharelado?
    percentage_bachelors = round((df['education'] == 'Bachelors').sum() / len(df) * 100, 1)

    # Qual a porcentagem de pessoas com educação avançada que ganham mais de 50K?
    # Qual a porcentagem de pessoas sem educação avançada que ganham mais de 50K?

    # com e sem educação `Bachelors`, `Masters`, ou `Doctorate`
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education

    # porcentagem com salário >50K
    higher_education_rich = round((df[higher_education & (df['salary'] == '>50K')].shape[0] / df[higher_education].shape[0]) * 100, 1)
    lower_education_rich = round((df[lower_education & (df['salary'] == '>50K')].shape[0] / df[lower_education].shape[0]) * 100, 1)

    # Qual é o número mínimo de horas que uma pessoa trabalha por semana (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # Qual a porcentagem de pessoas que trabalham o número mínimo de horas por semana e têm um salário superior a 50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]

    rich_percentage = round((num_min_workers[num_min_workers['salary'] == '>50K'].shape[0] / num_min_workers.shape[0]) * 100, 1)

    # Qual país tem a maior porcentagem de pessoas que ganham >50K?
    country_stats = df.groupby('native-country')['salary'].apply(lambda x: (x == '>50K').sum() / len(x) * 100)
    highest_earning_country = country_stats.idxmax()
    highest_earning_country_percentage = round(country_stats.max(), 1)

    # Identifique a ocupação mais popular para aqueles que ganham >50K na Índia.
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    # NÃO MODIFIQUE ABAIXO DESTA LINHA
    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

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
