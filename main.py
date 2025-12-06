from google_sheets import get_data
from data_model import GeographicDataTable

sheet_id = "12846JbH2PwR0wN8eLVnosg4xujw-04gKyyD6RuElc-4"

data = get_data(sheet_id, "Дані", "A1", "O301")
table = GeographicDataTable(data.get("values", []))
data = table.process_data(3, 12)



#for point in data:
#    print(point)



