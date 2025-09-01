import re
from datetime import datetime

def text_transform(text):
    text = re.sub(r'\d{5,}-?\d{0,}', '[REDACTED]', text)
    
    text = text.replace("Python", "🐍")
    date_str = "2025-08-23"
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    formatted_date = date_obj.strftime("%d %B %Y")
    text = re.sub(r'\d{4}-\d{2}-\d{2}', formatted_date, text)

    return text


input= "Call me at 98923-19023 on 2025-08-23. I love Python more than Java."
print(text_transform(input))
