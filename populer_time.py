import json
import os
import pandas as pd
import csv

def analize(value_received):
    # Accept either "file.json" or "datasets/file.json"; build path without doubling
    value_received = value_received.strip()
    if os.path.dirname(value_received):
        json_path = value_received
    else:
        json_path = os.path.join("datasets", value_received)
    with open(json_path) as f:
        data = json.load(f)
    print("URL: ",data["searchString"])
    print("Title: ",data["title"])
    print("category: ",data["categoryName"])
    print("Address: ", data["address"])
    print("Country Code: ", data["countryCode"])
    print("Web: ",data["website"])
    print("Location: ","Latitude: ",data["location"]["lat"]," ", "Longtude:", data['location']['lng'])
    print("*********************************************************************")
    rows = []
    for day, hours_data in data["popularTimesHistogram"].items():
        for hour_data in hours_data:
            row = {
                "Day": day,
                "Hour": hour_data["hour"],
                "OccupancyPercent": hour_data["occupancyPercent"]
            }
            rows.append(row)
    df = pd.DataFrame(rows)
    def day_to_number(day):
        days = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa']
        return days.index(day)
    sorted_data = sorted(rows, key=lambda x: (day_to_number(x['Day']), x['Hour']))
    print("+-----+-------+---------------------+")
    print("| Day |  Hour | OccupancyPercent    |")
    print("+-----+-------+---------------------+")
    for row in sorted_data[:10]:
        print(f"| {row['Day']:3} | {row['Hour']:5} | {row['OccupancyPercent']:19} |")
    print("+-----+-------+---------------------+\n")

    os.makedirs("csv", exist_ok=True)
    os.makedirs("excel", exist_ok=True)
    safe_title = data["title"].replace(" ", "")
    csv_file_path = os.path.join("csv", safe_title + ".csv")
    excel_file_path = os.path.join("excel", safe_title + ".xlsx")
    with open(csv_file_path, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=sorted_data[0].keys())
        writer.writeheader()
        writer.writerows(sorted_data)
    # Excel: pivot so columns = days, rows = hours
    df_long = pd.DataFrame(sorted_data)
    day_order = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa']
    df_pivot = df_long.pivot(index='Hour', columns='Day', values='OccupancyPercent')
    df_pivot = df_pivot.reindex(columns=[d for d in day_order if d in df_pivot.columns])
    df_pivot.index.name = 'Hour'
    df_pivot.to_excel(excel_file_path, engine="openpyxl")
    result = f"Data has been written to:\n  CSV:   '{csv_file_path}'\n  Excel: '{excel_file_path}'\n"
    return result