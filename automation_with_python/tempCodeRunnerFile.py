for i in range(2, Sheet.max_row +1):
    cell = Sheet.cell(i,3)
    corrected_price = cell.value *0.9
    corrected_price_cell = Sheet.cell(i,4)
    corrected_price_cell.value = corrected_price