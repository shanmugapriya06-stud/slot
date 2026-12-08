from django.http import HttpResponse

def timetable_view(request):
    timetable = {
        'Monday': ['Maths', 'Python', 'Python Lab', 'Python Lab', 'Lunch', 'FWAD', 'FWAD Lab', 'FWAD Lab'],
        'Tuesday': ['FWAD', 'Maths', 'Physics', 'Physics', 'Lunch', 'Python', 'English', 'Sports'],
        'Wednesday': ['Python', 'Maths', 'FWAD', 'FWAD', 'Lunch', 'Physics Lab', 'Physics Lab', 'Library'],
        'Thursday': ['English', 'Python', 'Maths', 'FWAD', 'Lunch', 'Physics', 'Maths', 'Mentor'],
        'Friday': ['FWAD Lab', 'FWAD Lab', 'Python', 'Maths', 'Lunch', 'Physics', 'English', 'Project'],
    }

    rows = ""
    for day, subjects in timetable.items():
        rows += f"<tr><td><b>{day}</b></td>"
        for sub in subjects:
            color = "background:#ffcc80;" if sub == "Lunch" else ""
            rows += f"<td style='{color}'>{sub}</td>"
        rows += "</tr>"

    html = f"""
    <html><head><title>Time Table</title>
    <style>
        body{{font-family:Arial;text-align:center;background:#f4f4f4;}}
        h1{{color:#1a237e;}}
        table{{margin:auto;border-collapse:collapse;background:white;width:95%;}}
        th,td{{border:1px solid #333;padding:12px;}}
        th{{background:#1a237e;color:white;}}
    </style></head>
    <body>
    <h1>SAVEETHA ENGINEERING COLLEGE</h1>
    <h2>Semester Time Table - Semester III</h2>
    <table>
    <tr><th>Day / Period</th><th>I</th><th>II</th><th>III</th><th>IV</th><th>Lunch</th><th>V</th><th>VI</th><th>VII</th></tr>
    {rows}
    </table></body></html>
    """
    return HttpResponse(html)