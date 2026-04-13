import xlrd

def getNLUfromXlsx(path):
    xlsxData = xlrd.open_workbook(path).sheet_by_index(0)
    nrows = xlsxData.nrows  # 行
    ncols = xlsxData.ncols  # 列
    iLabelData = -1
    iIntent = -1
    for iCols in range(ncols):
        if xlsxData.cell(0, iCols).value == '标注数据':
            iLabelData = iCols
        elif xlsxData.cell(0, iCols).value == 'intent':
            iIntent = iCols
        else:
            pass
    if iLabelData == -1 or iIntent == -1:
        return None
    labelList=[]
    intentList=[]
    for iRows in range(1, nrows):
        labelData = ' '.join(xlsxData.cell(iRows, iLabelData).value.split())
        intent = ' '.join(xlsxData.cell(iRows, iIntent).value.split())
        labelList.append(labelData)
        intentList.append(intent)
    return labelList,intentList