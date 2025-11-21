def time_string(hours, minutes, time_format):
    if time_format == '24':
        return f"{hours:02d}:{minutes:02d}"
    
    elif time_format == '12':
        if hours < 12:
            suffix = 'am'
        else:
            suffix = 'pm'
        
        if hours == 0:
            display_hour = 12
        elif hours > 12:
            display_hour = hours - 12
        else:
            display_hour = hours
        
        return f"{display_hour:02d}:{minutes:02d}{suffix}"

print(time_string(0, 5, '24'))
print(time_string(11, 15, '12'))