import labsample1 as w


def test_get_longest_workout():
    workouts = w.load_csv()
    longest = w.get_longest_workout(workouts)
    assert longest['activity']=='Cycling'
    assert longest['duration'] == 75.0

def test_calc_total_duration():
    workouts = w.load_csv()
    total = w.calc_total_duration(workouts)
    assert total == 853.0

def test_calc_average_duration():
    workouts = w.load_csv()
    average = w.calc_average_duration(workouts)
    assert average == 42.65