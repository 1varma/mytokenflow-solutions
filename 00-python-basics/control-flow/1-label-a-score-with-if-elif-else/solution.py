def grade(score):
    if score >= 0.8:
        return 'pass'
    elif score >= 0.5 and score < 0.8:
        return 'review'
    elif score < 0.5:
        return 'fail'
