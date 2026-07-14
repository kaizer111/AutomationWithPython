import openpyxl as xl
from openpyxl.chart import BarChart, Reference

wb=xl.load_workbook(r"D:\python\automation_with_python\transactions.xlsx")
Sheet=wb['Sheet1']

for i in range(2, Sheet.max_row +1):
    cell = Sheet.cell(i,3)
    corrected_price = cell.value *0.9
    corrected_price_cell = Sheet.cell(i,4)
    corrected_price_cell.value = corrected_price
    
values = Reference(Sheet, 
                   min_row=2, 
                   max_row=Sheet.max_row, 
                   min_col=4, 
                   max_col=4)    
chart = BarChart()
chart.add_data(values)
Sheet.add_chart(chart, 'e2')
    
wb.save(r"D:\python\automation_with_python\transactions2.xlsx")
 