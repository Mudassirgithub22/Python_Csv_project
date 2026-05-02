import csv
def read_sales_data(FilePath='Sales_data.csv'):
    try:
        with open(FilePath, 'r') as file:
            reader = csv.DictReader(file)
            data=list(reader)
    except FileNotFoundError:
        print("The file was not found. Please check the file path and try again.")
    return data;

Data=read_sales_data()
# print(Data)

def Analyse_sales(Data):
    try:  
        tolal_sales=0
        Full_farm_data=[]
        for rawdata in Data:
            if rawdata["SalesAmount"]=="N/A":
                continue
            tolal_sales+=int(rawdata["SalesAmount"])
            Full_farm_data.append([{"Dept":rawdata["Department"],"SalesAmmount":rawdata["SalesAmount"]}])

        # print(Full_farm_data)
        return(Full_farm_data,tolal_sales)
    except ValueError:
        print("Value not Found")


Total_Sales_data=Analyse_sales(Data)  
# print(f"Total Sales: {Total_Sales_data}")

def Generate_report(Total_Sales_data):
    try:
        with open('Sales_report.txt', 'w') as file:
           file.write((f"Total Sales Amount:{Total_Sales_data}"))
        with open('Sales_report.txt', 'r') as file:
            Final_data=file.read()
            print(Final_data)
    except FileNotFoundError:
        print("An error occurred while writing the report")

Generate_report(Total_Sales_data)