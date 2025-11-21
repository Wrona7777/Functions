def pts_to_grade(points):
    grade = ''
    if points >= 18:
        grade = 'Excellent'
    elif points >= 14:
        grade = 'Good'
    elif points >= 10:
        grade = 'Enough'
    elif points < 10:
        grade = 'Failed'
    
    return(grade)

final_grade = pts_to_grade(18)
print(f'Your final grade is {final_grade}')

